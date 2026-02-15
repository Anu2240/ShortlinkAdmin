import time
from config import CFG
async def log_info(app, text: str):
    if CFG.LOG_CHANNEL_ID:
        try:
            await app.send_message(CFG.LOG_CHANNEL_ID, f"{int(time.time())} {text}")
        except Exception:
            pass
async def log_error(app, text: str):
    if CFG.LOG_CHANNEL_ID:
        try:
            await app.send_message(CFG.LOG_CHANNEL_ID, f"ERR {int(time.time())} {text}")
        except Exception:
            pass
