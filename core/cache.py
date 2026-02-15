import asyncio
import time
import hashlib
from typing import Optional
from redis.asyncio import Redis
from config import CFG
from database.connection import Mongo, RedisClient
_redis: Optional[Redis] = None
def redis() -> Redis:
    global _redis
    if _redis is None:
        _redis = RedisClient.instance()
    return _redis
async def get_ban_status(user_id: int) -> bool:
    r = redis()
    key = f"ban:{user_id}"
    val = await r.get(key)
    if val is not None:
        if val == "1":
            return True
    tban = await r.ttl(f"tempban:{user_id}")
    if tban and tban > 0:
        return True
    doc = await Mongo.users().find_one({"_id": user_id}, {"banned": 1})
    banned = bool(doc.get("banned")) if doc else False
    await r.set(key, "1" if banned else "0", ex=3600)
    return banned
async def set_ban_status(user_id: int, banned: bool):
    r = redis()
    await Mongo.users().update_one({"_id": user_id}, {"$set": {"banned": banned}}, upsert=True)
    await r.set(f"ban:{user_id}", "1" if banned else "0", ex=3600)
async def get_shortener_on() -> bool:
    r = redis()
    key = "settings:shortener"
    val = await r.get(key)
    if val is not None:
        return val == "1"
    doc = await Mongo.settings().find_one({"_id": "shortener"}, {"on": 1})
    on = bool(doc.get("on")) if doc else False
    await r.set(key, "1" if on else "0", ex=300)
    return on
async def set_shortener_on(on: bool):
    r = redis()
    await Mongo.settings().update_one({"_id": "shortener"}, {"$set": {"on": on}}, upsert=True)
    await r.set("settings:shortener", "1" if on else "0", ex=300)
async def get_session_pass(user_id: int) -> bool:
    r = redis()
    key = f"session:{user_id}"
    return (await r.ttl(key)) > 0
async def grant_session_pass(user_id: int):
    r = redis()
    await r.set(f"session:{user_id}", "1", ex=86400)
def make_session_hash(user_id: int, secret: str) -> str:
    payload = f"{user_id}:{secret}:{int(time.time())}"
    return hashlib.sha256(payload.encode()).hexdigest()
async def register_activity(user_id: int) -> bool:
    r = redis()
    now = int(time.time())
    key = f"rl:{user_id}:{now}"
    val = await r.incr(key)
    if val == 1:
        await r.expire(key, 1)
    if val > 5:
        await r.set(f"tempban:{user_id}", "1", ex=600)
        return False
    return True
async def cache_fsub(user_id: int, chat_id: int, value: bool):
    r = redis()
    await r.set(f"fsub:{chat_id}:{user_id}", "1" if value else "0", ex=300)
async def get_cached_fsub(user_id: int, chat_id: int) -> Optional[bool]:
    r = redis()
    val = await r.get(f"fsub:{chat_id}:{user_id}")
    if val is None:
        return None
    return val == "1"
async def get_daily_tokens(user_id: int) -> int:
    r = redis()
    key = f"tokens:{user_id}:{time.strftime('%Y%m%d')}"
    val = await r.get(key)
    if val is not None:
        return int(val)
    doc = await Mongo.users().find_one({"_id": user_id}, {"tokens_used_date": 1, "tokens_used": 1})
    today = time.strftime("%Y%m%d")
    used = int(doc.get("tokens_used", 0)) if doc and doc.get("tokens_used_date") == today else 0
    await r.set(key, str(used), ex=86400)
    return used
async def inc_daily_tokens(user_id: int):
    r = redis()
    key = f"tokens:{user_id}:{time.strftime('%Y%m%d')}"
    used = await r.incr(key)
    await r.expire(key, 86400)
    today = time.strftime("%Y%m%d")
    await Mongo.users().update_one({"_id": user_id}, {"$set": {"tokens_used_date": today, "tokens_used": used}}, upsert=True)
