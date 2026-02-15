from pyrogram import Client
from config import CFG
from database.connection import Mongo
from plugins.start import register as reg_start
from plugins.admin import register as reg_admin
from plugins.premium import register as reg_premium
from plugins.callbacks import register as reg_callbacks
app = Client("file_store_bot", api_id=CFG.API_ID, api_hash=CFG.API_HASH, bot_token=CFG.BOT_TOKEN)
async def init_db():
    await Mongo.init()
def register_plugins():
    reg_start(app)
    reg_admin(app)
    reg_premium(app)
    reg_callbacks(app)
if __name__ == "__main__":
    register_plugins()
    app.run()
