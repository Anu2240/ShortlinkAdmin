from motor.motor_asyncio import AsyncIOMotorClient
from redis.asyncio import Redis
from config import CFG
class Mongo:
    _client = None
    _db = None
    @classmethod
    async def init(cls):
        if cls._client is None:
            cls._client = AsyncIOMotorClient(CFG.MONGO_URI)
            cls._db = cls._client.get_default_database() or cls._client["file_store"]
    @classmethod
    def db(cls):
        return cls._db
    @classmethod
    def users(cls):
        return cls._db["users"]
    @classmethod
    def files(cls):
        return cls._db["files"]
    @classmethod
    def premium(cls):
        return cls._db["premium"]
    @classmethod
    def settings(cls):
        return cls._db["settings"]
class RedisClient:
    _r: Redis | None = None
    @classmethod
    def instance(cls) -> Redis:
        if cls._r is None:
            cls._r = Redis.from_url(CFG.REDIS_URI, encoding="utf-8", decode_responses=True)
        return cls._r
