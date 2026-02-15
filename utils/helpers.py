import asyncio
def format_text(text: str) -> str:
    return text
async def auto_delete(app, chat_id: int, message_ids: list[int], delay: int = 60):
    async def run():
        await asyncio.sleep(delay)
        try:
            await app.delete_messages(chat_id, message_ids)
        except Exception:
            pass
    asyncio.create_task(run())
