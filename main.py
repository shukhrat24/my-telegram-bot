from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# =================== CONFIG ===================
BOT_TOKEN = "PASTE_YOUR_TOKEN_HERE"  # Tokenni shu yerga qo'ying
OCHIQLKANAL_URL = "https://t.me/OCHIQ_KANAL"  # ochiq kanal username
MAXFIYKANAL_URL = "https://t.me/joinchat/XXXX"  # maxfiy kanal join link
# ==============================================

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name

    text = (
        f"Assalomu aleykum, {user_name}!\n\n"
        "Quyidagi kanallarga obuna bo‘lib, "
        "«Obunani tekshirish» tugmasini bosing.\n\n"
        "Shundan so‘ng botdan to‘liq foydalana olasiz."
    )

    # Inline tugmalar
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📢 Taxt muhri", url="https://t.me/Taaxt_muhri")],
            [InlineKeyboardButton(text="📢 3D ANIME", url="https://t.me/+MkKQcjAtCy5mNDdi")],
            [InlineKeyboardButton(text="✅ Obunani tekshirish", callback_data="check_sub")]
        ]
    )

    await update.message.reply_text(text, reply_markup=keyboard)

# Obunani tekshirish tugmasi
async def check_subscription(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()  # Alert ko‘rsatadi

    # HOZIRCHA test uchun oddiy javob
    await query.message.reply_text(
        "Kechirasiz, kanallarga obuna bo'lmagansiz. "
        "Iltimos, qaytadan tekshirib,"
        "«Obunani tekshirish» tugmasini bosing."
    )

# =================== MAIN ===================
def main():
    app = ApplicationBuilder().token("8241335655:AAEYteI8AL1gBxINFbjq5YomHGNpAptN6fk").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_subscription, pattern="check_sub"))

    app.run_polling()

if __name__ == "__main__":
    main()
