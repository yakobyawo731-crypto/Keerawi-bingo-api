from telegram import Update
from telegram.ext import ContextTypes
from core.decorators import admin_only, private_only
from services.deposit_service import admin_confirm

@private_only
@admin_only
async def confirm_payment(update: Update, context: ContextTypes.DEFAULT_TYPE, ref: str):
    r = admin_confirm(ref)
    await update.message.reply_text(r["message"])
    if r.get("ok"):
        try:
            await context.bot.send_message(
                r["user_id"], f"✅ +{r['amount']:.0f} ብር PLAY WALLET ገብቷል"
            )
        except Exception:
            pass
