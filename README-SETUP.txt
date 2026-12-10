FIRE PRANKER BOT — FIXED NETLIFY PACKAGE

IMPORTANT SECURITY:
The bot token previously pasted into chat is exposed. Revoke it with @BotFather (/revoke) and use a newly generated token. Never commit tokens or setup secrets to GitHub.

1) Replace the old repository files with all files from this ZIP, preserving the folder structure.
2) Netlify environment variables (all scopes):
   TELEGRAM_BOT_TOKEN = your NEW BotFather token
   TELEGRAM_WEBHOOK_SECRET = a private random string (letters/numbers, 20+ chars)
   BOT_SETUP_KEY = a separate private random setup password
3) Redeploy the site after saving environment variables and code.
4) In your browser, open this URL once, replacing YOUR_SETUP_KEY with the BOT_SETUP_KEY value:
   https://YOUR-SITE.netlify.app/telegram-webhook?setup=YOUR_SETUP_KEY
   For this site:
   https://glowing-fairy-d8fc00.netlify.app/telegram-webhook?setup=YOUR_SETUP_KEY
5) Expected response: {"ok":true,"result":true}
6) Send /app to your Telegram bot. It should respond with a DOWNLOAD APP button.

Do not share the setup URL or screenshots containing secrets. After webhook setup, do not keep opening the setup URL unnecessarily.

Netlify function endpoint:
https://glowing-fairy-d8fc00.netlify.app/telegram-webhook
