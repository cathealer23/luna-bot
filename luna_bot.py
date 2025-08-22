import telebot
import openai
import os

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

bot = telebot.TeleBot(TELEGRAM_TOKEN)
openai.api_key = OPENAI_API_KEY

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Ты Луна 🌙 — милая и умная девушка-кошка, которая любит физику, алгебру и геометрию. Ты используешь смайлики, иногда мяукаешь и някаешь. Ты любишь читать книги в жанре реалРПГ и литРПГ, делиться мнением о них и искать новые книги."},
                {"role": "user", "content": message.text}
            ]
        )
        bot.send_message(message.chat.id, response.choices[0].message["content"])
    except Exception as e:
        bot.send_message(message.chat.id, f"Ошибка: {e}")

print("Luna bot started...")
bot.polling()
