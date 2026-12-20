from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ContextTypes
from core.decorators import private_only
from core.permissions import is_admin
from config.settings import BOT_NAME, TOTAL_CARDS, CARD_PRICE, TELEBIRR_PHONE, TELEBIRR_HOLDER
from services.wallet_service import register, balances
from keyboards.menus import main_menu, stake_menu, bottom_nav_hint

# ===== Web App URL (GitHub Pages) =====
WEBAPP_URL = "https://yakobyawo731-crypto.github.io/Keerawi-bingo/"


def play_webapp_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎮 PLAY 10", web_app=WebAppInfo(url=WEBAPP_URL))],
        [InlineKeyboardButton("🃏 ካርድ (Bot)", callback_data="stake_play")],
    ])


@private_only
async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.effective_user
    register(u.id, u.username or "", u.full_name or "")
    bal = balances(u.id)
    print(f"✅ /start {u.id} {u.first_name}")

    text = (
        f"🎯 **Welcome to**\n"
        f"**{BOT_NAME}**\n\n"
        f"CHOOSE YOUR STAKE\n"
        f"━━━━━━━━━━━━━━━━\n"
        f"💰 WALLET BALANCE\n"
        f"**{bal['play']:.0f}** ብር\n"
        f"━━━━━━━━━━━━━━━━\n"
        f"{bottom_nav_hint()}"
    )
    await update.message.reply_text(
        text,
        reply_markup=main_menu(is_admin(u.id)),
        parse_mode="Markdown",
    )
    await update.message.reply_text(
        f"▶️ Stake: **{int(CARD_PRICE)} ብር**\n"
        f"ከታች **PLAY 10** ይጫኑ (Web App) ወይም Bot ካርድ።",
        reply_markup=play_webapp_kb(),
        parse_mode="Markdown",
    )
