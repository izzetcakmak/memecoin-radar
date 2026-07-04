import sys
import io
import re
import os

# pythonw.exe (konsolsuz) ile calisirken sys.stdout None olur -> log dosyasina yaz.
# Normal python ile calisirken hem konsola hem log dosyasina yaz.
_LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "radar.log")
_logfile = open(_LOG_PATH, "a", encoding="utf-8", buffering=1)

if sys.stdout is None:
    # pythonw: konsol yok, sadece log dosyasi
    sys.stdout = _logfile
    sys.stderr = _logfile
else:
    # python: konsolu utf-8 yap, ayrica log dosyasina da ayna tut
    class _Tee:
        def __init__(self, *streams):
            self.streams = streams
        def write(self, data):
            for s in self.streams:
                try:
                    s.write(data); s.flush()
                except Exception:
                    pass
        def flush(self):
            for s in self.streams:
                try:
                    s.flush()
                except Exception:
                    pass
    _console = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stdout = _Tee(_console, _logfile)
    sys.stderr = sys.stdout

import time
import schedule
from datetime import datetime
from config import CHECK_INTERVAL_MINUTES, MIN_HYPE_SCORE, BLACKLIST_KEYWORDS
from database import init_db, is_seen, mark_seen, cleanup_old
from sources import fetch_all
from scorer import calculate_hype_score, suggest_ticker, get_hype_emoji
from telegram_bot import send_message, send_news_alert, test_connection

COIN_NEWS_PATTERNS = [
    r'\(\$[A-Z]{2,10}\)',          # ($SAHARA) ($DEUS) ($KONET) gibi ticker formatı
    r'\$[A-Z]{2,10}\b',            # $BTC $ETH $DEUS başlıkta geçiyor
    r'\b\d+[kmb]?\s*(usd|usdt)\b', # "36M USDT", "100K USD"
    r'rank #\d+',                   # "Rank #372" — coingecko tarzı
    r'\b(up|down)\s+\d+%',         # "up 15%", "down 8%"
    r'rises?\s+\d+%',
    r'falls?\s+\d+%',
    r'gains?\s+\d+%',
    r'loses?\s+\d+%',
    r'\bprice\b',
    r'\btoken\s+(price|sale|launch|listing)\b',
    r'\b(airdrop|presale|ico|ido)\b',
]
COIN_NEWS_RE = [re.compile(p, re.IGNORECASE) for p in COIN_NEWS_PATTERNS]

def is_existing_coin_news(title: str) -> bool:
    for pattern in COIN_NEWS_RE:
        if pattern.search(title):
            return True
    return False

def check_news():
    print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Tarama başlıyor...")
    items = fetch_all()
    sent_count = 0

    # Skora göre sırala, en yüksek önce
    scored = []
    for item in items:
        title = item.get("title", "").strip()
        if not title or len(title) < 10:
            continue
        if is_seen(title):
            continue
        # Blacklist kontrolü
        title_lower = title.lower()
        if any(bl in title_lower for bl in BLACKLIST_KEYWORDS):
            continue
        # Mevcut coin haberi pattern'leri — otomatik engelle
        if is_existing_coin_news(title):
            continue
        score, matched = calculate_hype_score(title, item.get("description", ""))
        scored.append((score, matched, item))

    scored.sort(key=lambda x: x[0], reverse=True)

    for score, matched, item in scored:
        if score < MIN_HYPE_SCORE:
            continue

        title = item["title"]
        desc = item.get("description", "")
        if desc.startswith("ticker:"):
            ticker = desc.split(":")[1].strip().upper()
        else:
            ticker = suggest_ticker(title)
        emoji = get_hype_emoji(score)

        print(f"  [{score:3d}] {title[:70]}...")
        send_news_alert(item, score, matched, ticker, emoji)
        mark_seen(title, item["source"])
        sent_count += 1
        time.sleep(1)  # Telegram rate limit

    print(f"[OK] {sent_count} haber gonderildi, {len(scored) - sent_count} dusuk skor/gorulmus atlandi")

def main():
    print("=" * 50)
    print("  MEMECOIN RADAR - Baslatiliyor")
    print("=" * 50)

    # Telegram bağlantısını test et
    if not test_connection():
        print("\n[!] config.py dosyasinda TELEGRAM_BOT_TOKEN ve TELEGRAM_CHAT_ID'yi kontrol et!")
        return

    init_db()
    cleanup_old()

    send_message(
        "🚀 <b>Memecoin Radar aktif!</b>\n\n"
        f"⚙️ Kontrol aralığı: {CHECK_INTERVAL_MINUTES} dakika\n"
        f"🎯 Min hype skoru: {MIN_HYPE_SCORE}/100\n\n"
        "Viral haberler düştüğünde seni anında haberdar edeceğim! 🔥"
    )

    # İlk çalışma hemen
    check_news()

    # Sonraki çalışmalar schedule ile
    schedule.every(CHECK_INTERVAL_MINUTES).minutes.do(check_news)
    schedule.every(6).hours.do(cleanup_old)

    print(f"\n[OK] Radar aktif - her {CHECK_INTERVAL_MINUTES} dakikada taranıyor")
    print("Durdurmak icin CTRL+C\n")

    while True:
        schedule.run_pending()
        time.sleep(30)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Radar durduruldu."  )
