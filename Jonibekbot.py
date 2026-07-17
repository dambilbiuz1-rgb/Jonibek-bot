import asyncio
from telethon import TelegramClient, events, Button

API_ID = int("33651868")
API_HASH = "dd5955c68ef4719b93c012a2a29c79d5"
BOT_TOKEN = "8771569217:AAGkhBtuGIKSCXVILiE7pJo7Mm5CLaH8QcE"

bot = TelegramClient("bot", API_ID, API_HASH)

@bot.on(events.NewMessage(pattern="/start"))
async def start(event):
    await event.respond(
        "👋 Assalomu alaykum!\n\n"
        "Botimizga xush kelibsiz!",
        buttons=[
            [Button.url("📢 Guruhga qo'shilish", "https://t.me/USERNAME")]
        ]
    )

async def main():
    await bot.start(bot_token=BOT_TOKEN)
    print("Bot ishlayapti...")
    await bot.run_until_disconnected()

asyncio.run(main())
