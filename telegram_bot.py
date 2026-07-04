import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

TELEGRAM_API = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"

def send_message(text: str) -> bool:
    try:
        r = requests.post(
            f"{TELEGRAM_API}/sendMessage",
            json={
                "chat_id": TELEGRAM_CHAT_ID,
                "text": text,
                "parse_mode": "HTML",
                "disable_web_page_preview": True,
            },
            timeout=10,
        )
        return r.status_code == 200
    except Exception as e:
        print(f"[Telegram] Gönderim hatası: {e}")
        return False

def send_news_alert(item: dict, score: int, matched_keywords: list, suggested_ticker: str, emoji: str):
    title = item["title"]
    source = item["source"]
    url = item["url"]
    upvotes = item.get("upvotes", 0)

    keywords_str = ", ".join(f"#{k}" for k in matched_keywords[:5])

    msg = f"""{emoji} <b>HYPE RADAR</b> {emoji}

📰 <b>{title}</b>

🎯 Hype Skoru: <b>{score}/100</b>
💡 Önerilen Ticker: <b>${suggested_ticker}</b>
📡 Kaynak: {source}"""

    if upvotes > 0:
        msg += f"\n👍 Upvote: {upvotes:,}"

    if keywords_str:
        msg += f"\n🏷 Tetikleyen: {keywords_str}"

    if url:
        msg += f"\n🔗 <a href='{url}'>Habere Git</a>"

    msg += "\n\n🚀 <i>PumpFun'da değerlendir!</i>"

    send_message(msg)

def test_connection() -> bool:
    try:
        r = requests.get(f"{TELEGRAM_API}/getMe", timeout=10)
        if r.status_code == 200:
            data = r.json()
            name = data["result"]["first_name"]
            username = data["result"]["username"]
            print(f"[OK] Telegram baglantisi OK: @{username} ({name})")
            return True
        else:
            print(f"[HATA] Telegram hatasi: {r.text}")
            return False
    except Exception as e:
        print(f"[HATA] Telegram baglanamadi: {e}")
        return False
