import telebot
import os

TOKEN = os.getenv("TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🔥 Bot ishga tushdi!\nXush kelibsiz!")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(message.chat.id, f"Siz yozdingiz: {message.text}")

print("Bot ishga tushdi...")
bot.infinity_polling()