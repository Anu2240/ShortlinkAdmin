from pyrogram import Client, filters
from core.security import verify_request
from core.cache import grant_session_pass
def register(app: Client):
    @app.on_callback_query(filters.regex(r"^verify:"))
    async def verify_handler(client, cq):
        parts = cq.data.split(":")
        if len(parts) != 3:
            await cq.answer("Invalid", show_alert=True)
            return
        uid = int(parts[1])
        token = parts[2]
        if cq.from_user.id != uid:
            await cq.answer("Mismatch", show_alert=True)
            return
        ok = await verify_request(uid, token)
        if ok:
            await grant_session_pass(uid)
            await cq.answer("Verified", show_alert=True)
        else:
            await cq.answer("Expired", show_alert=True)
