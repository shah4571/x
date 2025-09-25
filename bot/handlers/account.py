# bot/handlers/account.py

from pyrogram import Client, filters
from pyrogram.types import Message
from bot.utils.storage import get_user_info
from datetime import datetime

def register_account(app: Client):

    @app.on_message(filters.private & filters.command("account"))
    async def account_handler(client: Client, message: Message):
        uid = message.from_user.id
        info = get_user_info(uid)

        if not info:
            await message.reply_text(
                "❌ No account info found. Please start with /start first."
            )
            return

        verified_count = info.get('verified', 0)
        balance_usd = info.get('balance_usd', 0.0)

        # Dynamic timestamp: instant time when user clicks /account
        joined_at = datetime.now().strftime("%H:%M:%S - %Y/%m/%d")

        # Polished message with consistent emojis and formatting
        text = (
            f"🎫 Your account info:\n\n"
            f"👤 User ID: `{uid}`\n"
            f"🥅 Successfully verified accounts: {verified_count}\n"
            f"💰 Balance: ${balance_usd:.2f}\n"
            f"⏰ Joined at: {joined_at}"
        )

        await message.reply_text(
            text,
            parse_mode="markdown"
        )
