import os
import time
from database import create_tables
from flask import Flask
from threading import Thread
from telegram.ext import Updater, CommandHandler
from telegram import Update
from telegram.ext import CallbackContext

# --- RENDER UCHUN WEB-SERVER QISMI ---
app = Flask('')
@app.route('/')
def home():
    return "Bot ishlamoqda"
def run():
    app.run(host="0.0.0.0", port=int(os.environ.get('PORT', 8080)))
def keep_alive():
    t = Thread(target=run)
    t.start()

# --- ASOSIY FUNKSIYALAR ---
def start(update: Update, context: CallbackContext):
    """/start buyrug'i uchun javob"""
    user_id = update.message.from_user.id
    update.message.reply_text(f"Assalomu alaykum! Sizning ID'ngiz: {user_id}")

# --- BOTNI ISHGA TUSHIRISH ---
def main():
    # Render uxlatib qo'ymasligi uchun web-serverni ishga tushiramiz
    keep_alive()

    # Ma'lumotlar bazasida jadvallarni yaratamiz
    create_tables()

    # Bot sozlamalari
    TOKEN = os.environ.get("BOT_TOKEN")
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    # Buyruqlarni qo'shamiz
    dp.add_handler(CommandHandler("start", start))

    # Botni ishga tushiramiz
    updater.start_polling()
    print("Bot ishga tushdi...")
    updater.idle()

if __name__ == "__main__":
    main()
