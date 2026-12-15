import telebot
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("8847943881:AAH1QeHdaxwqyM_BoXpbmSi2UD4KC5wqKxM")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привіт! Я Echo Bot!")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(message.chat.id, message.text)

if name == "main":
    print("Бот запущений!")
    bot.infinity_polling()
