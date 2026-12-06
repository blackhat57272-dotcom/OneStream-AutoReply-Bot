
import os
import logging
from telegram import Update
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    ContextTypes, filters
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")
APK_LINK = os.getenv("APK_LINK", "APK link coming soon")
VERSION = "4.0"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 Welcome to OneStream!\n\n"
        "❤️ One Platform, Unlimited Entertainment!\n\n"
        "📺 Bangladesh | India | Pakistan | UK\n\n"
        "আপনার প্রয়োজনীয় তথ্য জানতে মেসেজ করুন।"
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.lower()

    if any(x in msg for x in ["hi", "hello", "হাই", "হ্যালো"]):
        answer = "👋 Welcome to OneStream! ❤️"

    elif any(x in msg for x in ["apk", "download", "ডাউনলোড"]):
        answer = f"📥 OneStream APK\n\n📱 Version: {VERSION}\n\n{APK_LINK}"

    elif any(x in msg for x in ["version", "ভার্সন"]):
        answer = f"📱 Latest OneStream Version: {VERSION}"

    elif any(x in msg for x in ["support", "help", "সাহায্য"]):
        answer = "🛠 Support-এর জন্য Admin-এর সঙ্গে যোগাযোগ করুন।"

    else:
        answer = (
            "❤️ ধন্যবাদ OneStream-এর সঙ্গে থাকার জন্য!\n\n"
            "APK লিখুন Download Information-এর জন্য।"
        )

    await update.message.reply_text(answer)

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, reply)
    )

    app.run_polling()

if __name__ == "__main__":
    main()
