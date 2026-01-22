from database import get_db

def checkout_logic():
    db = get_db()
    events = db.execute("SELECT fee FROM events").fetchall()

    return sum(e[0] for e in events)
