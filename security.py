import time
import aiohttp
from typing import Optional
from config import CFG
from core.cache import redis, make_session_hash, grant_session_pass
async def create_verification_url(user_id: int) -> str:
    secret = CFG.SHORTNER_API or "secret"
    h = make_session_hash(user_id, secret)
    r = redis()
    await r.set(f"verify:{h}", str(user_id), ex=3600)
    base = CFG.CALLBACK_BASE or "https://example.com/verify"
    url = f"{base}?uid={user_id}&hash={h}"
    if CFG.SHORTNER_API:
        return url
    return url
async def verify_session(hash_value: str, user_id: int) -> bool:
    r = redis()
    val = await r.get(f"verify:{hash_value}")
    if val is None:
        return False
    if int(val) != int(user_id):
        return False
    await grant_session_pass(user_id)
    await r.delete(f"verify:{hash_value}")
    return True
