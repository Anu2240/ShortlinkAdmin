import hmac
import hashlib
import time
from config import CFG
from database.connection import RedisClient
def make_daily_token(user_id: int) -> str:
    date = time.strftime("%Y%m%d")
    msg = f"{user_id}:{date}".encode()
    key = CFG.SECRET_KEY.encode()
    return hmac.new(key, msg, hashlib.sha256).hexdigest()
async def create_verification_url(user_id: int) -> tuple[str, str]:
    token = make_daily_token(user_id)
    r = RedisClient.instance()
    await r.set(f"verify:{user_id}:{token}", "1", ex=900)
    base = CFG.CALLBACK_BASE or "https://example.com/verify"
    url = f"{base}?user_id={user_id}&token={token}"
    return url, token
async def verify_request(user_id: int, token: str) -> bool:
    r = RedisClient.instance()
    ok = await r.get(f"verify:{user_id}:{token}")
    if ok == "1":
        await r.delete(f"verify:{user_id}:{token}")
        return True
    return False
