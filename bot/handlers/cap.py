from pyrogram import Client, filters
from pyrogram.types import Message
from bot.utils.storage import get_country_rates, get_open_countries  # নতুন import

def register_cap(app: Client):

    @app.on_message(filters.private & filters.command("cap"))
    async def cap_handler(client: Client, message: Message):
        rates = get_country_rates()        # dict { "BD": {"price":0.2,"time":3600,"status":"ON"} }
        open_countries = get_open_countries()  # list ["BD", "IN"]

        if not open_countries:
            await message.reply_text("❌ No countries are currently open.")
            return

        # Header
        text = "📋 Available Countries\n\n"
        text += f"{'Code':<6} | {'Price':<7} | {'Time':<8} | Status\n"
        text += "-" * 40 + "\n"

        # Rows
        for country in open_countries:
            data = rates.get(country)
            if data:
                price = f"{data['price']:.2f}$"
                time = f"{data['time']}s"
                status = "🟢ON" if data['status'] == "ON" else "🔴OFF"
                text += f"{country:<6} | {price:<7} | {time:<8} | {status}\n"
            else:
                text += f"{country:<6} | {'N/A':<7} | {'N/A':<8} | 🔴OFF\n"

        # Use <pre> for monospace alignment
        await message.reply_text(f"<pre>{text}</pre>", parse_mode="html")
