from pyrogram import Client, filters
from database.actions import set_ban, set_premium, get_stats
from core.engine import broadcast_queue
from config import CFG
def register(app: Client):
    @app.on_message(filters.command("ban") & filters.user(CFG.ADMIN_IDS))
    async def ban_handler(client, message):
        args = message.text.split()
        if len(args) < 2:
            return
        uid = int(args[1])
        await set_ban(uid, True)
    @app.on_message(filters.command("unban") & filters.user(CFG.ADMIN_IDS))
    async def unban_handler(client, message):
        args = message.text.split()
        if len(args) < 2:
            return
        uid = int(args[1])
        await set_ban(uid, False)
    @app.on_message(filters.command("broadcast") & filters.user(CFG.ADMIN_IDS))
    async def broadcast_handler(client, message):
        text = message.text.split(maxsplit=1)[1] if len(message.text.split(maxsplit=1)) > 1 else ""
        if not text:
            return
        await broadcast_queue(app, text)
    @app.on_message(filters.command("stats") & filters.user(CFG.ADMIN_IDS))
    async def stats_handler(client, message):
        s = await get_stats()
        await message.reply_text(f"Users {s['total']} DAU {s['dau']} Premium {s['premium']} Free {s['free']} Revenue {s['revenue']}")
    @app.on_message(filters.command("set_pro") & filters.user(CFG.ADMIN_IDS))
    async def set_pro_handler(client, message):
        parts = message.text.split()
        if len(parts) < 2:
            return
        uid = int(parts[1])
        exp = int(parts[2]) if len(parts) > 2 else 0
        await set_premium(uid, exp)
