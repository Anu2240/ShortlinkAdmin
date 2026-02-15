from pyrogram import Client, filters
from database.connection import Mongo
def register(app: Client):
    @app.on_message(filters.command("my_plan"))
    async def my_plan_handler(client, message):
        uid = message.from_user.id
        doc = await Mongo.users().find_one({"_id": uid}, {"tokens_used_date": 1, "tokens_used": 1})
        await message.reply_text(f"Tokens used {int(doc.get('tokens_used', 0))}")
