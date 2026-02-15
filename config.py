import os
from dotenv import load_dotenv
load_dotenv()
class CFG:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    ADMIN_IDS = [int(i) for i in os.getenv("ADMIN_IDS", "").split(",") if i]
    API_ID = int(os.getenv("TG_API_ID"))
    API_HASH = os.getenv("TG_API_HASH")
    MONGO_URI = os.getenv("MONGO_URI")
    REDIS_URI = os.getenv("REDIS_URI", "redis://localhost:6379")
    FSUB_CHANNELS = [int(os.getenv("GROUP_CHAT_ID")), int(os.getenv("BACKUP_CHAT_ID"))]
    DB_CHANNELS = [int(os.getenv("GROUP_CHAT_ID")), int(os.getenv("BACKUP_CHAT_ID"))]
    DAILY_FREE_TOKENS = 2
    SHORTNER_API = os.getenv("AROLINK_API")
    CALLBACK_BASE = os.getenv("CALLBACK_BASE")
    LOG_CHANNEL_ID = int(os.getenv("LOG_CHANNEL_ID", "0"))
    SECRET_KEY = os.getenv("SECRET_KEY", "changeme")
