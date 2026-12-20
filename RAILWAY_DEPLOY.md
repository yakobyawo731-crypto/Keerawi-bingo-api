# KEERAWI BINGO v4.1 – Railway deploy

## GitHub
Username: yakobyawo731-crypto
Repos:
- Keerawi-bingo-bot  → this bot (Railway)
- Keerawi-bingo      → Web App index.html (GitHub Pages)

## Upload to Keerawi-bingo-bot (ROOT)
run.py, app.py, Procfile, requirements.txt, railway.toml,
config/, handlers/, services/, game_engine/, keyboards/, ...
Do NOT upload .env (use Railway Variables).

## Railway Variables
BOT_TOKEN=...
ADMIN_IDS=...
API_URL= (optional)
API_SECRET= (optional)

## Start Command
python run.py

## Web App URL in bot
https://yakobyawo731-crypto.github.io/Keerawi-bingo/

## Features v4.1
- PLAY wallet check before cartela buy
- Free cartelas: black ⬛ / Selected: gray ·n· / Others: 🔒
- Click again to release + refund
- Single-page live game Web App
