import time
from pyrogram import Client
from config import CFG
from utils.helpers import auto_delete
from core.cache import get_ban_status, register_activity, get_daily_tokens, inc_daily_tokens, get_session_pass
from core.security import create_verification_url
from utils.helpers import format_text
from utils.logger import log_error
from database.connection import Mongo
async def ensure_user(user_id: int):
    await Mongo.users().update_one({"_id": user_id}, {"$setOnInsert": {"created_at": int(time.time())}}, upsert=True)
async def gatekeeper(app: Client, message, user_id: int) -> bool:
    if not await register_activity(user_id):
        return False
    await ensure_user(user_id)
    if await get_ban_status(user_id):
        return False
    return True
async def handle_access(app: Client, message, user_id: int, file_id: str) -> bool:
    if await get_session_pass(user_id):
        return True
    used = await get_daily_tokens(user_id)
    if used < CFG.DAILY_FREE_TOKENS:
        await inc_daily_tokens(user_id)
        return True
    url, token = await create_verification_url(user_id)
    kb = [[{"text": "Open", "url": url}, {"text": "Verify", "callback_data": f"verify:{user_id}:{token}"}]]
    m = await message.reply_text(format_text("Complete verification"), reply_markup={"inline_keyboard": kb})
    await auto_delete(app, message.chat.id, [message.id, m.id])
    return False
