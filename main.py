# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 15:17:53 2025

@author: KOMILOV FSH
"""

import telebot
from transliterate import to_cyrillic, to_latin

TOKEN = "8526228995:AAGIrB8AtxErdQ-OV4lsqyt_LDVzZ9ufWoI" #<-- Tokeningizni shu yerga yozing
bot = telebot.TeleBot(token=TOKEN)

# \start komandasi uchun mas'ul funksiya
@bot.message_handler(commands=['start'])
def send_welcome(message):
    username = message.from_user.username # Bu usul bilan foydalanuvchi nomini olishimiz mumkin
    xabar = f'Assalom alaykum, {username} Kirill-Lotin-Kirill botiga xush kelibsiz!'
    xabar += '\nMatningizni yuboring.'
    bot.reply_to(message, xabar)

# matnlar uchun mas'ul funksiya
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    msg = message.text
    javob = lambda msg: to_cyrillic(msg) if msg.isascii() else to_latin(msg)
    bot.reply_to(message, javob(msg))
    

if __name__ == "__main__":
    while True:
        try:
            bot.polling(non_stop=True)
        except Exception as e:
            print("Xatolik:", e)
            sleep(3)