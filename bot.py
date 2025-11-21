import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from openai import OpenAI

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()
client = OpenAI(api_key=OPENAI_API_KEY)

async def generate_hashtags(text: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"برای متن زیر 8 هشتگ فارسی بساز:\n{text}"}]
    )
    return response.choices[0].message.content

@dp.message(F.text)
async def message_handler(msg: Message):
    await msg.answer("⏳ در حال ساخت هشتگ ...")
    hashtags = await generate_hashtags(msg.text)
    await msg.answer(hashtags)

async def main():
    print("Bot running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
