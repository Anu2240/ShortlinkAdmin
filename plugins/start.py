from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from core.middleware import gatekeeper, handle_access
from core.engine import send_failover_file
from utils.helpers import format_text, auto_delete
from database.connection import Mongo
def register(app: Client):
    @app.on_message(filters.command("start"))
    async def start_handler(client, message):
        uid = message.from_user.id
        if not await gatekeeper(app, message, uid):
            return
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("My Plan", callback_data="my_plan"), InlineKeyboardButton("Help", callback_data="help")]])
        m = await message.reply_text(format_text("Welcome"), reply_markup=kb)
        await auto_delete(app, message.chat.id, [message.id, m.id])
    @app.on_message(filters.command("get"))
    async def get_handler(client, message):
        uid = message.from_user.id
        if not await gatekeeper(app, message, uid):
            return
        args = message.text.split(maxsplit=1)
        if len(args) < 2:
            m = await message.reply_text(format_text("Usage: /get <file_id>"))
            await auto_delete(app, message.chat.id, [message.id, m.id])
            return
        file_id = args[1].strip()
        if await handle_access(app, message, uid, file_id):
            try:
                sent = await send_failover_file(app, message.chat.id, file_id)
                await auto_delete(app, message.chat.id, [message.id, sent.id])
            except Exception:
                pass
