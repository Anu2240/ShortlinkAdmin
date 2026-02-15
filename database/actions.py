import time
from database.connection import Mongo
async def ensure_user(user_id: int):
    await Mongo.users().update_one({"_id": user_id}, {"$setOnInsert": {"created_at": int(time.time())}}, upsert=True)
async def set_ban(user_id: int, banned: bool):
    await Mongo.users().update_one({"_id": user_id}, {"$set": {"banned": banned}}, upsert=True)
async def get_file_sources(file_id: str):
    doc = await Mongo.files().find_one({"file_id": file_id}, {"source_channel_ids": 1})
    return doc.get("source_channel_ids", []) if doc else []
async def upsert_file(file_id: str, sources: list[int]):
    await Mongo.files().update_one({"file_id": file_id}, {"$set": {"source_channel_ids": sources}}, upsert=True)
async def set_premium(user_id: int, expiry_date: int = 0):
    await Mongo.premium().update_one({"_id": user_id}, {"$set": {"expiry_date": expiry_date}}, upsert=True)
async def get_stats():
    total = await Mongo.users().count_documents({})
    today = time.strftime("%Y%m%d")
    dau = await Mongo.users().count_documents({"tokens_used_date": today})
    prem = await Mongo.premium().count_documents({})
    free = total - prem
    revenue = await Mongo.users().count_documents({"tokens_used": {"$gt": 2}})
    return {"total": total, "dau": dau, "premium": prem, "free": free, "revenue": revenue}
