import telebot
import os

TOKEN = os.getenv("8571467372:AAHEWuKWwM_nifGzLSpClhiqyNX6Z_Is4EE")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Railway ပေါ်ကနေ အလုပ်လုပ်နေပါပြီ!")

bot.infinity_polling()
