# config.py — Gizli bilgiler .env dosyasindan okunur (bkz. .env.example)
import os

from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()

# CryptoPanic ücretsiz API key: https://cryptopanic.com/developers/api/
CRYPTOPANIC_API_KEY = os.getenv("CRYPTOPANIC_API_KEY", "").strip()  # opsiyonel, olmadan da çalışır

# Kaç dakikada bir kontrol edilsin
CHECK_INTERVAL_MINUTES = 3

# Minimum hype skoru (0-100 arası, bu eşiğin üstündekiler bildirilir)
MIN_HYPE_SCORE = 80

# Bu kelimelerden HERHANGİ BİRİ başlıkta varsa haber atlanır
# (zaten var olan coinler, fiyat haberleri, piyasa analizleri)
BLACKLIST_KEYWORDS = [
    # Zaten var olan coinler — bunların haberi gelmez
    "sahara ai", "bitcoin", "ethereum", "solana", "bnb", "xrp", "cardano",
    "dogecoin", "shiba inu", "pepe coin", "floki", "bonk", "wif", "popcat",
    "pudgy penguins", "pengu", "sui ", "avalanche", "polygon", "chainlink",
    "uniswap", "aave", "compound", "maker", "curve", "convex",
    "humanity protocol", "konet", "xmaquina", "slx", "solstice",
    "deus", "strategy ", "microstrategy", "coinbase", "binance", "kraken",
    "ripple", "tether", "usdt", "usdc", "stablecoin",

    # Kripto fiyat haberleri — sadece kripto bağlamında geçen kalıplar
    # (genel kelimeler kaldırıldı, normal haberleri engelliyordu)
    "market cap", "trading volume", "bullish", "bearish",
    "all-time high", "support level", "token price",
    "crypto etf", "staking", "hodl",

    # Rutin kripto sektör haberleri
    "mainnet", "testnet", "whitepaper", "tokenomics",
    "tvl", "defi protocol", "layer 2", "layer2",
]

# Reddit subredditler
SUBREDDITS = [
    # Genel viral/breaking — ana kaynaklar
    "worldnews",
    "news",
    "nottheonion",       # gerçek ama inanılmaz haberler - altın madeni
    "Unexpected",        # beklenmedik anlar
    "PublicFreakout",    # viral anlar
    "todayilearned",
    "offbeat",           # tuhaf haberler (buffalo trump tarzı)
    "interestingasfuck", # viral ilginç içerik
    "Damnthatsinteresting",
    # Spor
    "soccer",
    "sports",
    "nba",
    "mma",
    # Kripto OLAY haberleri için (fiyat değil)
    "wallstreetbets",    # genel viral finans olayları
]

# RSS kaynakları — kripto haber siteleri KALDIRILDI (fiyat haberi dolduruyor)
# Sadece genel dünya, spor, eğlence
RSS_FEEDS = [
    # Dünya haberleri
    "https://feeds.bbci.co.uk/news/rss.xml",
    "https://feeds.bbci.co.uk/news/world/rss.xml",
    "https://rss.cnn.com/rss/edition.rss",
    "https://feeds.skynews.com/feeds/rss/world.xml",
    "https://nypost.com/feed/",
    "https://www.theguardian.com/world/rss",
    # Spor
    "https://www.espn.com/espn/rss/news",
    # "https://feeds.skynews.com/feeds/rss/sports.xml",  # HTML title sorunu
    # Eğlence / Pop kültür
    "https://www.tmz.com/rss.xml",
    "https://pagesix.com/feed/",
    # Teknoloji
    "https://techcrunch.com/feed/",
    # Tuhaf / viral haberler (buffalo trump tarzı)
    "https://www.upi.com/rss/odd_news.rss",
    "https://feeds.feedburner.com/oddee",
]

# Hype keyword'leri — "flash olay" odaklı
HYPE_KEYWORDS = {
    # Şok / Beklenmedik
    "shocking": 35, "unbelievable": 35, "insane": 30, "crazy": 30,
    "unprecedented": 35, "never before": 35, "first ever": 35,
    "world record": 35, "historic": 30, "miracle": 30,
    "accidentally": 25, "unexpected": 30, "accidentally": 25,
    "freak": 25, "bizarre": 30, "weird": 25, "wild": 25,
    "gone wrong": 30, "goes viral": 35, "viral": 30,

    # Hukuki / Siyasi ani gelişme
    "pardon": 40, "pardoned": 40, "arrested": 30, "indicted": 30,
    "sentenced": 25, "acquitted": 30, "leaked": 35, "exposed": 30,
    "resignation": 30, "resigned": 30, "fired": 25, "ousted": 30,
    "assassinated": 40, "coup": 40, "impeached": 35,
    "banned": 25, "lawsuit": 20, "charged": 25, "guilty": 25,
    "innocent": 20, "scandal": 30,

    # Kripto flash olaylar
    "hack": 35, "hacked": 35, "exploit": 35, "stolen": 30,
    "rug pull": 40, "rug": 30, "scam": 25, "fraud": 25,
    "sec": 20, "prison": 30, "jail": 30, "sbf": 40,
    "do kwon": 35, "celsius": 25, "ftx": 35, "binance": 20,
    "crash": 25, "collapse": 30, "bankrupt": 30,
    "airdrop": 25, "launch": 15,

    # İsimler - hype üretebilecek
    "elon": 30, "musk": 30, "trump": 25, "biden": 20,
    "putin": 25, "taylor": 20, "kanye": 25, "ye": 15,
    "ronaldo": 25, "messi": 25, "lebron": 20,

    # Spor şok anlar
    "own goal": 30, "red card": 20, "disqualified": 30,
    "doping": 30, "cheating": 30, "fight": 20, "brawl": 30,
    "injured": 15, "knockout": 25, "upset": 20, "comeback": 20,
    "world cup": 25, "olympics": 20, "champion": 15,

    # Doğa / Uzay / Bilim tuhaf olaylar
    "earthquake": 25, "volcano": 25, "tsunami": 30,
    "alien": 35, "ufo": 35, "meteor": 30, "asteroid": 25,
    "discovered": 20, "breakthrough": 25, "cure": 25,

    # Hayvan / tuhaf viral olaylar (buffalo trump tarzı)
    "named after": 30, "zoo": 15, "rare": 15, "albino": 30,
    "escaped": 25, "spared": 20, "sacrifice": 20,
    "lookalike": 30, "resembles": 25, "mascot": 20,
    "animal": 10, "buffalo": 20, "shark": 20, "bear": 15,
    "snake": 20, "crocodile": 20, "monkey": 20,

    # Breaking sinyal kelimeleri
    "breaking": 25, "just in": 30, "developing": 20,
    "urgent": 25, "alert": 20, "exclusive": 15,

    # Genel kripto
    "bitcoin": 10, "crypto": 10, "solana": 10,
    "token": 5, "coin": 5, "defi": 8, "nft": 10,
    "ai": 15, "robot": 15,
}
