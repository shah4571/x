from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from bot.utils.storage import (
    get_user_info,
    update_user_info,
    get_all_users,
    ban_user,
    unban_user,
    set_country_rate,
    set_session_timeout,
    add_open_country,
    get_open_countries,
    delete_user,
    force_logout_users,
    get_failed_verifications,
    get_transaction_logs,
    get_user_stats,
    close_country,
    reset_session_counter,
    scheduled_broadcast,
    targeted_broadcast,
    change_2fa_password,
    toggle_country_status,
    maintenance_mode,
    view_admin_logs,
    template_messages,
    auto_session_stats
)
from bot.config import ADMIN_ID
import asyncio

# ---------------- Admin State Storage ----------------
admin_state = {}  # {admin_user_id: {"action": str}}

# ---------------- Sidebar Menu Buttons ----------------
SIDEBAR_BUTTONS = InlineKeyboardMarkup([
    [InlineKeyboardButton("👑 Admin Menu", callback_data="sidebar_admin")],
    [InlineKeyboardButton("📈 Stats", callback_data="sidebar_stats")],
    [InlineKeyboardButton("📢 Broadcast", callback_data="sidebar_broadcast")]
])

# ---------------- Admin Panel Buttons ----------------
ADMIN_PANEL_BUTTONS = InlineKeyboardMarkup([
    [InlineKeyboardButton("🌐 Set Country Price", callback_data="admin_capset")],
    [InlineKeyboardButton("⏳ Set Session Timeout", callback_data="admin_timeout")],
    [InlineKeyboardButton("🚫 Ban User", callback_data="admin_ban")],
    [InlineKeyboardButton("✅ Unban User", callback_data="admin_unban")],
    [InlineKeyboardButton("📢 Broadcast Message", callback_data="admin_broadcast")],
    [InlineKeyboardButton("🔛 Add Country", callback_data="admin_addcountry")],
    [InlineKeyboardButton("👀 View User Info", callback_data="admin_viewuser")],
    [InlineKeyboardButton("🗑 Delete User", callback_data="admin_deleteuser")],
    [InlineKeyboardButton("📊 User Stats", callback_data="admin_userstats")],
    [InlineKeyboardButton("❌ Close Country", callback_data="admin_closecountry")],
    [InlineKeyboardButton("🔒 Force Logout Users", callback_data="admin_forcelogout")],
    [InlineKeyboardButton("🕒 Auto Session Stats", callback_data="admin_sessionsstats")],
    [InlineKeyboardButton("🔁 Reset Session Counter", callback_data="admin_resetsessions")],
    [InlineKeyboardButton("📑 Scheduled Broadcast", callback_data="admin_schedbroadcast")],
    [InlineKeyboardButton("🎯 Targeted Broadcast", callback_data="admin_targetbroadcast")],
    [InlineKeyboardButton("📝 Template Messages", callback_data="admin_templates")],
    [InlineKeyboardButton("📜 View Admin Logs", callback_data="admin_viewlogs")],
    [InlineKeyboardButton("⚠️ Failed Verifications", callback_data="admin_failedverif")],
    [InlineKeyboardButton("🧾 Transaction Logs", callback_data="admin_translogs")],
    [InlineKeyboardButton("⚙️ Change 2FA Password", callback_data="admin_change2fa")],
    [InlineKeyboardButton("🔧 Maintenance Mode", callback_data="admin_maintmode")],
    [InlineKeyboardButton("🌐 Enable/Disable Country", callback_data="admin_togglecountry")],
    [InlineKeyboardButton("⬅️ Back", callback_data="admin_back")]
])

# ---------------- Commands ----------------
@Client.on_message(filters.command("admin") & filters.user(ADMIN_ID))
async def open_admin_panel(client: Client, message: Message):
    await message.reply_text("👑 Welcome to Admin Panel", reply_markup=ADMIN_PANEL_BUTTONS)

# ---------------- Callback Queries ----------------
@Client.on_callback_query(filters.user(ADMIN_ID))
async def admin_callbacks(client: Client, query: CallbackQuery):
    data = query.data
    uid = query.from_user.id

    if data == "sidebar_admin":
        await query.message.edit_text("👑 Welcome to Admin Panel", reply_markup=ADMIN_PANEL_BUTTONS)

    # ---------------- Primary Admin Actions ----------------
    elif data == "admin_capset":
        await query.message.reply("🌐 Send country code and price (e.g. BD 30)")
        admin_state[uid] = {"action": "setrate"}

    elif data == "admin_timeout":
        await query.message.reply("⏳ Send new session timeout in minutes")
        admin_state[uid] = {"action": "settimeout"}

    elif data == "admin_ban":
        await query.message.reply("🚫 Send user ID to ban")
        admin_state[uid] = {"action": "ban"}

    elif data == "admin_unban":
        await query.message.reply("✅ Send user ID to unban")
        admin_state[uid] = {"action": "unban"}

    elif data == "admin_broadcast":
        await query.message.reply("📢 Send message to broadcast")
        admin_state[uid] = {"action": "broadcast"}

    elif data == "admin_addcountry":
        await query.message.reply("🔛 Send country code to open")
        admin_state[uid] = {"action": "addcountry"}

    elif data == "admin_viewuser":
        await query.message.reply("👀 Send user ID to view info")
        admin_state[uid] = {"action": "viewuser"}

    elif data == "admin_deleteuser":
        await query.message.reply("🗑 Send user ID to delete")
        admin_state[uid] = {"action": "deleteuser"}

    elif data == "admin_userstats":
        await query.message.reply("📊 Send user ID to get stats")
        admin_state[uid] = {"action": "userstats"}

    elif data == "admin_closecountry":
        await query.message.reply("❌ Send country code to close")
        admin_state[uid] = {"action": "closecountry"}

    elif data == "admin_forcelogout":
        force_logout_users()
        await query.message.reply("🔒 All users forced logout")

    elif data == "admin_sessionsstats":
        stats = auto_session_stats()
        await query.message.reply(f"🕒 Auto Session Stats:\n{stats}")

    elif data == "admin_resetsessions":
        reset_session_counter()
        await query.message.reply("🔁 Session counters reset")

    elif data == "admin_schedbroadcast":
        await query.message.reply("📑 Send scheduled broadcast message")
        admin_state[uid] = {"action": "schedbroadcast"}

    elif data == "admin_targetbroadcast":
        await query.message.reply("🎯 Send message for targeted broadcast")
        admin_state[uid] = {"action": "targetbroadcast"}

    elif data == "admin_templates":
        template_messages()
        await query.message.reply("📝 Template messages executed")

    elif data == "admin_viewlogs":
        logs = view_admin_logs()
        await query.message.reply(f"📜 Admin Logs:\n{logs}")

    elif data == "admin_failedverif":
        failed = get_failed_verifications()
        await query.message.reply(f"⚠️ Failed Verifications:\n{failed}")

    elif data == "admin_translogs":
        logs = get_transaction_logs()
        await query.message.reply(f"🧾 Transaction Logs:\n{logs}")

    elif data == "admin_change2fa":
        await query.message.reply("⚙️ Send new 2FA password")
        admin_state[uid] = {"action": "change2fa"}

    elif data == "admin_maintmode":
        maintenance_mode(True)
        await query.message.reply("🔧 Maintenance Mode enabled")

    elif data == "admin_togglecountry":
        await query.message.reply("🌐 Send country code to toggle enable/disable")
        admin_state[uid] = {"action": "togglecountry"}

    elif data == "admin_back":
        await query.message.edit_text("👑 Admin Menu closed", reply_markup=SIDEBAR_BUTTONS)

    else:
        await query.answer("Feature not implemented yet", show_alert=True)

# ---------------- Message Handler for Admin Actions ----------------
@Client.on_message(filters.user(ADMIN_ID))
async def handle_admin_actions(client: Client, message: Message):
    user_id = message.from_user.id
    if user_id not in admin_state:
        return

    action = admin_state[user_id]["action"]
    text = message.text.strip()

    try:
        if action == "setrate":
            parts = text.split()
            country = parts[0].upper()
            price = float(parts[1])
            set_country_rate(country, price)
            await message.reply(f"✅ Rate set: {country} = {price} USD")

        elif action == "settimeout":
            timeout = int(text)
            set_session_timeout(timeout)
            await message.reply(f"⏳ Session timeout set to {timeout} minutes")

        elif action == "ban":
            ban_user(int(text))
            await message.reply(f"🚫 User {text} banned")

        elif action == "unban":
            unban_user(int(text))
            await message.reply(f"✅ User {text} unbanned")

        elif action == "broadcast":
            users = get_all_users()
            sent, failed = 0, 0
            for uid in users:
                try:
                    await client.send_message(uid, text)
                    sent += 1
                except:
                    failed += 1
            await message.reply(f"📢 Broadcast complete\n✅ Sent: {sent}\n❌ Failed: {failed}")

        elif action == "addcountry":
            country = text.upper()
            add_open_country(country)
            open_list = ", ".join(get_open_countries())
            await message.reply(f"🔛 Country added: {country}\n🌍 Open countries: {open_list}")

        elif action == "viewuser":
            uid = int(text)
            info = get_user_info(uid)
            if info:
                await message.reply(f"👤 User Info:\nID: {uid}\nSuccess: {info.get('success_count',0)}\nBalance: {info.get('balance',0)} USD")
            else:
                await message.reply("❌ User not found")

        elif action == "deleteuser":
            uid = int(text)
            delete_user(uid)
            await message.reply(f"🗑 User {uid} deleted")

        elif action == "userstats":
            uid = int(text)
            stats = get_user_stats(uid)
            await message.reply(f"📊 User Stats:\n{stats}")

        elif action == "closecountry":
            country = text.upper()
            close_country(country)
            await message.reply(f"❌ Country {country} closed")

        elif action == "schedbroadcast":
            scheduled_broadcast(text)
            await message.reply("📑 Scheduled broadcast set")

        elif action == "targetbroadcast":
            targeted_broadcast(text, [])
            await message.reply("🎯 Targeted broadcast sent")

        elif action == "change2fa":
            change_2fa_password(text)
            await message.reply("⚙️ 2FA password changed")

        elif action == "togglecountry":
            toggle_country_status(text.upper())
            await message.reply(f"🌐 Country {text.upper()} toggled")

    except Exception as e:
        await message.reply(f"❌ Error: {str(e)}")

    # Reset state
    admin_state.pop(user_id, None)
