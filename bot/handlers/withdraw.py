# bot/handlers/withdraw.py

from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from datetime import datetime

from bot.utils.storage import get_user_info, update_user_info, mark_withdraw_request
from bot.config import (
    CHANNEL_WITHDRAW_REPORT,
    USD_TO_TRX,
    USD_TO_BKASH,
    USD_TO_USDT_BEP20
)

# Temporary in-memory store for pending actions
pending_withdraw_method = {}
pending_withdraw_confirm = {}

CURRENCY_CONVERSION = {
    "trx": USD_TO_TRX,
    "bkash": USD_TO_BKASH,
    "usdt": USD_TO_USDT_BEP20
}

def register_withdraw(app: Client):

    # Step 1: /withdraw command
    @app.on_message(filters.private & filters.command("withdraw"))
    async def withdraw_handler(client: Client, message: Message):
        uid = message.from_user.id
        info = get_user_info(uid)

        if not info or info.get('balance_usd', 0) <= 0:
            await message.reply_text("❌ No balance available to withdraw.")
            return

        balance = info.get('balance_usd')
        text = f"💰 Your full balance: ${balance}\n\nChoose withdrawal method:"
        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("USDT (BEP20)", callback_data=f"withdraw_usdt_{uid}")],
            [InlineKeyboardButton("TRX", callback_data=f"withdraw_trx_{uid}")],
            [InlineKeyboardButton("BKASH", callback_data=f"withdraw_bkash_{uid}")]
        ])
        await message.reply_text(text, reply_markup=buttons)

    # Step 2: Method selection → Confirm/Cancel
    @app.on_callback_query()
    async def callback_withdraw(client: Client, callback_query: CallbackQuery):
        data = callback_query.data
        if not data.startswith("withdraw_") or "confirm" in data or "cancel" in data:
            return

        try:
            _, method, uid_str = data.split("_")
            uid = int(uid_str)
        except ValueError:
            await callback_query.answer("❌ Invalid callback data.", show_alert=True)
            return

        info = get_user_info(uid)
        if not info or info.get('balance_usd', 0) <= 0:
            await callback_query.answer("❌ No balance to withdraw.", show_alert=True)
            return

        # Store selected method for confirmation step
        pending_withdraw_confirm[uid] = method.lower()

        # Show confirm/cancel buttons
        buttons = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Confirm", callback_data=f"withdraw_confirm_{uid}")],
            [InlineKeyboardButton("❌ Cancel", callback_data=f"withdraw_cancel_{uid}")]
        ])
        await callback_query.message.edit_text(
            f"💰 Your balance: ${info['balance_usd']}\n"
            f"You chose: {method.upper()}\n"
            "Please confirm your withdraw request:",
            reply_markup=buttons
        )
        await callback_query.answer()

    # Step 3: Handle confirm/cancel buttons
    @app.on_callback_query()
    async def callback_confirm_cancel(client: Client, callback_query: CallbackQuery):
        data = callback_query.data
        uid = callback_query.from_user.id

        # Cancel withdraw
        if data.startswith("withdraw_cancel_"):
            pending_withdraw_confirm.pop(uid, None)
            pending_withdraw_method.pop(uid, None)
            await callback_query.message.edit_text("❌ Withdraw cancelled.")
            await callback_query.answer()
            return

        # Confirm withdraw → ask wallet
        if data.startswith("withdraw_confirm_"):
            method = pending_withdraw_confirm.pop(uid, None)
            if not method:
                await callback_query.answer("❌ No pending withdraw found.", show_alert=True)
                return

            pending_withdraw_method[uid] = method
            await callback_query.message.edit_text(
                f"💰 Your balance: ${get_user_info(uid)['balance_usd']}\n"
                f"Enter your {method.upper()} wallet address:\n[❌ Send 'Cancel' to abort]"
            )
            await callback_query.answer()

    # Step 4: Wallet address input
    @app.on_message(filters.private)
    async def wallet_address_input(client: Client, message: Message):
        uid = message.from_user.id
        if uid not in pending_withdraw_method:
            return

        method = pending_withdraw_method.pop(uid)
        wallet_address = message.text.strip()
        if wallet_address.lower() == "cancel":
            await message.reply_text("❌ Withdraw cancelled.")
            return

        info = get_user_info(uid)
        balance_usd = info.get('balance_usd', 0)

        if balance_usd <= 0:
            await message.reply_text("❌ No balance to withdraw.")
            return

        conversion_rate = CURRENCY_CONVERSION.get(method)
        if not conversion_rate:
            await message.reply_text("❌ Invalid withdrawal method.")
            return

        converted_amount = balance_usd * conversion_rate

        try:
            update_user_info(uid, {"balance_usd": 0})
        except Exception as e:
            await message.reply_text("❌ Failed to update balance. Try again later.")
            print(f"[ERROR] Failed to update user balance: {e}")
            return

        timestamp = datetime.now().strftime("%H:%M:%S - %Y/%m/%d")
        try:
            mark_withdraw_request(uid, method.upper(), converted_amount, timestamp, wallet_address)
        except Exception as e:
            await message.reply_text("❌ Failed to record withdraw request.")
            print(f"[ERROR] Failed to mark withdraw request: {e}")
            return

        # Admin notification
        report_text = (
            f"💸 Withdraw Request\n\n"
            f"👤 User ID: {uid}\n"
            f"💵 Amount TRX: {converted_amount} {method.upper()}\n"
            f"💰 Original USD: ${balance_usd}\n"
            f"🏦 Wallet Address: {wallet_address}\n"
            f"🕒 Timestamp: {timestamp}"
        )
        try:
            await client.send_message(CHANNEL_WITHDRAW_REPORT, report_text)
        except Exception as e:
            print(f"[ERROR] Failed to send withdraw report: {e}")
            await message.reply_text("⚠️ Withdraw submitted, but failed to notify admin. Contact support.")

        # User notification
        await message.reply_text(
            f"✅ Your withdraw request of {converted_amount} {method.upper()} "
            f"to wallet {wallet_address} has been submitted."
        )
