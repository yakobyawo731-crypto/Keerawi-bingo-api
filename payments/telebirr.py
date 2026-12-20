import time, uuid
from config.settings import TELEBIRR_PHONE, TELEBIRR_HOLDER
from database.connection import get_conn
from database.models.user import add_balance
from config.logging import setup_logging
log = setup_logging("payments")

def create_order(user_id: int, amount: float) -> dict:
    ref = f"KW{int(time.time())}{uuid.uuid4().hex[:5].upper()}"
    with get_conn() as c:
        c.execute(
            "INSERT INTO transactions (user_id,type,amount,status,method,reference) VALUES (?,?,?,?,?,?)",
            (user_id, "deposit", amount, "pending", "telebirr", ref)
        )
    log.info(f"deposit_created user={user_id} amount={amount} ref={ref}")
    return {
        "ok": True,
        "reference": ref,
        "message": (
            f"📱 **Telebirr – KEERAWI BINGO**\n\n"
            f"💰 **{amount:.0f} ብር**\n"
            f"📞 `{TELEBIRR_PHONE}`\n"
            f"👤 **{TELEBIRR_HOLDER}**\n"
            f"🔖 `{ref}`\n\n"
            f"1️⃣ Telebirr → ወደ `{TELEBIRR_PHONE}` ይላኩ\n"
            f"2️⃣ Reference ለአድሚን ይላኩ\n"
            f"3️⃣ አድሚን: `confirm {ref}`"
        )
    }

def confirm(reference: str) -> dict:
    with get_conn() as c:
        row = c.execute(
            "SELECT * FROM transactions WHERE reference=? AND status='pending'", (reference,)
        ).fetchone()
        if not row:
            return {"ok": False, "message": "Pending አልተገኘም"}
        c.execute("UPDATE transactions SET status='completed' WHERE reference=?", (reference,))
        add_balance(row["user_id"], play=row["amount"])
        log.info(f"deposit_confirmed ref={reference} user={row['user_id']} amount={row['amount']}")
        return {"ok": True, "user_id": row["user_id"], "amount": row["amount"],
                "message": f"✅ {row['amount']:.0f} ብር → user {row['user_id']}"}
