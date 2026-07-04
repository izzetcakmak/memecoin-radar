@echo off
echo [*] Memecoin Radar - Otomatik baslama kurulumu
cd /d "%~dp0"

schtasks /create /tn "MemeRadar" /tr "python -X utf8 \"%~dp0main.py\"" /sc onlogon /rl highest /f

echo.
echo [OK] Kurulum tamamlandi!
echo Bilgisayar her acildiginda Memecoin Radar otomatik baslar.
echo.
echo Simdi baslat:
python -X utf8 main.py
pause
