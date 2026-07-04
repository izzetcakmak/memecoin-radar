# Memecoin Radar

Erken hype yakalama radarı: Reddit ve haber kaynaklarını (opsiyonel CryptoPanic) birkaç
dakikada bir tarar, başlıkları skorlar ve **hype skoru eşiği aşan** viral olay/haberleri
Telegram'a bildirir. Halihazırda coin'i olan konular ve rutin kripto fiyat haberleri kara
listeyle elenir — amaç, henüz token'ı çıkmamış viral anları erken görmek.

## Kurulum

```bash
pip install -r requirements.txt
copy .env.example .env   # Telegram bot token + chat id gir
python main.py
```

Windows'ta arka planda çalıştırmak için `START_RADAR.bat`, açılışta otomatik başlatmak için
`install_autostart.bat` kullanılabilir (pythonw ile konsolsuz çalışır, log `radar.log`'a yazılır).

## Yapı

| Dosya | Görev |
|---|---|
| `main.py` | Ana döngü, zamanlama, log yönlendirme |
| `sources.py` | Reddit + CryptoPanic kaynak çekicileri |
| `scorer.py` | Başlık hype skorlama (0-100) |
| `database.py` | SQLite ile görülen haber takibi (tekrar bildirim yok) |
| `telegram_bot.py` | Telegram bildirim gönderimi |
| `config.py` | Eşikler, kara liste, subreddit listesi (.env'den secrets) |

## Ayarlar

`config.py` içinde: `CHECK_INTERVAL_MINUTES` (varsayılan 3), `MIN_HYPE_SCORE` (varsayılan 80),
`BLACKLIST_KEYWORDS`, `SUBREDDITS`. Gizli bilgiler `.env` dosyasında tutulur.
