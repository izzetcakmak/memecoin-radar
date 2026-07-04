import re
from config import HYPE_KEYWORDS

def calculate_hype_score(title: str, description: str = "") -> tuple[int, list[str]]:
    """Haber başlığı ve açıklamasına göre 0-100 arası hype skoru hesaplar."""
    text = (title + " " + description).lower()
    score = 0
    matched = []

    for keyword, weight in HYPE_KEYWORDS.items():
        if keyword.lower() in text:
            score += weight
            matched.append(keyword)

    # Caps lock / ünlem işareti varsa ekstra puan
    exclamation_count = title.count("!")
    caps_words = len(re.findall(r'\b[A-Z]{2,}\b', title))
    score += min(exclamation_count * 5, 15)
    score += min(caps_words * 5, 10)

    score = min(score, 100)
    return score, list(set(matched))

def suggest_ticker(title: str) -> str:
    """Haber başlığından basit ticker önerisi üretir."""
    words = re.findall(r'\b[A-Za-z]{3,}\b', title)
    stop = {"the", "and", "for", "was", "has", "are", "with", "that",
            "this", "from", "they", "have", "will", "been", "more",
            "than", "its", "not", "but", "after", "over", "said",
            "trending", "market", "rank", "cap", "links", "bank",
            "after", "just", "loses", "buys"}

    candidates = [w.upper() for w in words if w.lower() not in stop]

    if not candidates:
        return "MEME"

    # En uzun kelimeyi al (daha akılda kalıcı)
    candidates.sort(key=len, reverse=True)
    best = candidates[0]

    # 4-6 karakter arası idealdir
    if len(best) > 6:
        return best[:6]
    return best

def get_hype_emoji(score: int) -> str:
    if score >= 80:
        return "🔥🔥🔥"
    elif score >= 60:
        return "🚀🚀"
    elif score >= 40:
        return "⚡"
    return "📰"
