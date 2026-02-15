def user_default(user_id: int):
    return {"_id": user_id, "created_at": 0, "tokens_used_date": "", "tokens_used": 0, "banned": False}
def file_default(file_id: str, sources: list[int]):
    return {"file_id": file_id, "source_channel_ids": sources}
def premium_default(user_id: int, expiry_date: int = 0):
    return {"_id": user_id, "expiry_date": expiry_date}
def settings_default():
    return {}
