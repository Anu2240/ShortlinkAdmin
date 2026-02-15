from pyrogram import Client
from database.connection import Mongo
from utils.logger import log_error
async def send_failover_file(app: Client, chat_id: int, file_id: str):
    sources = await Mongo.files().find_one({"file_id": file_id}, {"source_channel_ids": 1})
    chans = sources.get("source_channel_ids", []) if sources else []
    last = None
    try:
        last = await app.send_cached_media(chat_id, file_id)
        return last
    except Exception:
        pass
    for cid in chans:
        try:
            last = await app.copy_message(chat_id, cid, file_id)
            return last
        except Exception:
            continue
    raise RuntimeError("File fetch failed")
async def broadcast_queue(app: Client, text: str):
    batch = 20
    cursor = Mongo.users().find({}, {"_id": 1})
    i = 0
    sent = 0
    async for doc in cursor:
        uid = doc["_id"]
        try:
            await app.send_message(uid, text)
            sent += 1
        except Exception:
            await log_error(app, f"Broadcast fail {uid}")
        i += 1
        if i % batch == 0:
            pct = int((sent / max(i, 1)) * 100)
            bar = "#" * (pct // 10) + "-" * (10 - (pct // 10))
            await log_error(app, f"[{bar}] {pct}%")
