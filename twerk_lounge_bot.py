from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# Your actual PayPal.Me link
PAYPAL_LINK = "https://www.paypal.com"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💳 Pay $6 with PayPal", url=PAYPAL_LINK)],
        [InlineKeyboardButton("✅ I Have Paid", callback_data="confirm_payment")]
    ]
    await update.message.reply_text(
        "👋 Welcome to twerk Lounge!\n \nAccount is twerklounge2@gmail.com \n\nTo proceed, please complete your $6 payment:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def confirm_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "Thanks for your payment! \nPost your screenshot to this account: \nhttps://t.me/+MaY6QrYogNBhYmE0 \nWe'll verify and get back to you shortly.✅"
    )

if __name__ == '__main__':
    app = ApplicationBuilder().token("8390944662:AAGhk0EZvhnFDSYoukGD8DTcY88PvOQyj_w").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(confirm_payment, pattern="confirm_payment"))

    print("Bot running...")
    app.run_polling()
