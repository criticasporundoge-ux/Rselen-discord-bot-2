import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()

NOTIFICATION_CHANNEL_ID = int(os.getenv("NOTIFICATION_CHANNEL_ID", "0"))
CASINO_AD_CHANNEL_ID = int(os.getenv("CASINO_AD_CHANNEL_ID", "0"))
FUN_CHANNEL_ID = int(os.getenv("FUN_CHANNEL_ID", "0"))
