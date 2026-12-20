from telegram import Update
from telegram.ext import ContextTypes
from core.decorators import private_only
from config.settings import TELEBIRR_PHONE, TELEBIRR_HOLDER
from services.deposit_service import start_deposit

@private_only
async def deposit_prompt(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["await_deposit"] = True
    await update.message.reply_text(
        f"💵 **Telebirr Deposit**\n\n📞 `{TELEBIRR_PHONE}` — **{TELEBIRR_HOLDER}**\n\n"
        f"መጠኑን ይላኩ (ምሳሌ: 50)",
        parse_mode="Markdown"
    )

@private_only
async def process_deposit_amount(update: Update, context: ContextTypes.DEFAULT_TYPE, amount: float):
    r = start_deposit(update.effective_user.id, amount)
    await update.message.reply_text(r.get("message", str(r)), parse_mode="Markdown")
