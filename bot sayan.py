from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8886796125:AAHUtB52CIUI6fOZrjw6-1w1-63hEDQifMQ"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Bot Online!")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()