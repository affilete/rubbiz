@echo off
cd /d "%~dp0"
echo Starting local server at http://localhost:8080
echo Open in browser: http://localhost:8080
echo.
echo For the BOT to open this in Telegram, you need HTTPS.
echo Run in another terminal: ngrok http 8080
echo Then put the https URL in bots\.env as WEBAPP_BASE_URL
echo.
python -m http.server 8080
pause
