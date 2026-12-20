from payments.telebirr import create_order, confirm
from config.settings import MIN_DEPOSIT, MAX_DEPOSIT

def start_deposit(user_id, amount):
    if amount < MIN_DEPOSIT:
        return {"ok": False, "message": f"ዝቅተኛ {MIN_DEPOSIT} ብር"}
    if amount > MAX_DEPOSIT:
        return {"ok": False, "message": f"ከፍተኛ {MAX_DEPOSIT} ብር"}
    return create_order(user_id, amount)

def admin_confirm(ref):
    return confirm(ref)
