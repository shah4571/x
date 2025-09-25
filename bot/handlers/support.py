from pyrogram import Client, filters
from pyrogram.types import Message

def register_support(app: Client):

    @app.on_message(filters.private & filters.command("support"))
    async def support_handler(client: Client, message: Message):
        text = "🆘 Need Help?\n\nContact: @xrd_didox"
        await message.reply_text(text)
