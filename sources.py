import re
import requests
import feedparser
import json
from datetime import datetime
from config import SUBREDDITS, RSS_FEEDS, CRYPTOPANIC_API_KEY

def clean_title(title: str) -> str:
    """HTML tag ve gereksiz karakterleri temizle."""
    title = re.sub(r'<[^>]+>', '', title)  # HTML tagları kaldır
    title = re.sub(r'\s+', ' ', title).strip()
    return title

HEADERS = {
    "User-Agent": "Mozilla/5.0 MemeRadarBot/1.0"
}

def fetch_reddit() -> list[dict]:
    items = []
    for sub in SUBREDDITS:
        try:
            url = f"https://www.reddit.com/r/{sub}/hot.rss?limit=15"
            feed = feedparser.parse(url)
            for entry in feed.entries[:10]:
                published = entry.get("published_parsed")
                if published:
                    age_hours = (datetime.utcnow().timestamp() -
                                 datetime(*published[:6]).timestamp()) / 3600
                    if age_hours > 6:
                        continue
                title = clean_title(entry.get("title", ""))
                if not title or title.startswith("<"):
                    continue
                items.append({
                    "title": title,
                    "description": "",
                    "source": f"Reddit r/{sub}",
                    "url": entry.get("link", ""),
                    "upvotes": 0,
                    "comments": 0,
                })
        except Exception as e:
            print(f"[Reddit] {sub} hatasi: {e}")
    return items

def fetch_rss() -> list[dict]:
    items = []
    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            for entry in feed.entries[:10]:
                published = entry.get("published_parsed")
                if published:
                    age_hours = (datetime.utcnow().timestamp() -
                                 datetime(*published[:6]).timestamp()) / 3600
                    if age_hours > 2:
                        continue
                items.append({
                    "title": clean_title(entry.get("title", "")),
                    "description": entry.get("summary", "")[:200],
                    "source": feed.feed.get("title", feed_url),
                    "url": entry.get("link", ""),
                    "upvotes": 0,
                    "comments": 0,
                })
        except Exception as e:
            print(f"[RSS] {feed_url} hatası: {e}")
    return items

def fetch_cryptopanic() -> list[dict]:
    items = []
    if not CRYPTOPANIC_API_KEY:
        return items
    try:
        url = f"https://cryptopanic.com/api/v1/posts/?auth_token={CRYPTOPANIC_API_KEY}&filter=hot&public=true"
        r = requests.get(url, headers=HEADERS, timeout=10)
        if r.status_code != 200:
            return items
        results = r.json().get("results", [])
        for post in results[:20]:
            items.append({
                "title": post.get("title", ""),
                "description": "",
                "source": "CryptoPanic",
                "url": post.get("url", ""),
                "upvotes": post.get("votes", {}).get("positive", 0),
                "comments": 0,
            })
    except Exception as e:
        print(f"[CryptoPanic] Hata: {e}")
    return items

def fetch_coingecko_trending() -> list[dict]:
    items = []
    try:
        url = "https://api.coingecko.com/api/v3/search/trending"
        r = requests.get(url, headers=HEADERS, timeout=10)
        if r.status_code != 200:
            return items
        coins = r.json().get("coins", [])
        for coin in coins[:7]:
            item = coin.get("item", {})
            name = item.get("name", "")
            symbol = item.get("symbol", "")
            rank = item.get("market_cap_rank", "?")
            items.append({
                "title": f"CoinGecko Trending: {name} ({symbol}) — Rank #{rank}",
                "description": f"ticker:{symbol}",
                "source": "CoinGecko Trending",
                "url": f"https://www.coingecko.com/en/coins/{item.get('id', '')}",
                "upvotes": 0,
                "comments": 0,
            })
    except Exception as e:
        print(f"[CoinGecko] Hata: {e}")
    return items

def fetch_all() -> list[dict]:
    print("[*] Haberler cekiliyor...")
    all_items = []
    all_items.extend(fetch_reddit())
    all_items.extend(fetch_rss())
    all_items.extend(fetch_cryptopanic())
    # CoinGecko trending kaldirildi - hazir coinler, meme potansiyeli yok
    print(f"[*] Toplam {len(all_items)} haber bulundu")
    return all_items
