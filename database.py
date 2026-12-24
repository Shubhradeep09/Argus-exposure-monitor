import sqlite3
from pathlib import Path

DATA = Path(__file__).parent / "data"

def path_for(domain):
    """Each company gets its own database, so results never mix."""
    DATA.mkdir(exist_ok=True)
    return DATA / f"{domain}.db"

def connect(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS findings(
        source TEXT, kind TEXT, severity TEXT, detail TEXT, location TEXT, action TEXT,
        found_at TEXT DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(source, kind, detail, location))""")
    return db

def save(db, findings):
    before = db.total_changes
    db.executemany("INSERT OR IGNORE INTO findings(source,kind,severity,detail,location,action) "
                   "VALUES(:source,:kind,:severity,:detail,:location,:action)", findings)
    db.commit()
    return db.total_changes - before
