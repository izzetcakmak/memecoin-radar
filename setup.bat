@echo off
echo [*] Memecoin Radar kurulumu basliyor...
cd /d "%~dp0"
pip install -r requirements.txt
echo.
echo [✓] Kurulum tamamlandi!
echo.
echo Simdi config.py dosyasini ac ve su bilgileri doldur:
echo   - TELEGRAM_BOT_TOKEN
echo   - TELEGRAM_CHAT_ID
echo.
pause
