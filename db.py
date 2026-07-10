import sqlite3
from config import DB_FILE

def init_db():
    """Initializes the tracking database."""
    import os
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sent_emails (
            email TEXT PRIMARY KEY,
            sender TEXT,
            sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # In case the table already existed without 'sender' column, add it
    try:
        cursor.execute("ALTER TABLE sent_emails ADD COLUMN sender TEXT")
    except sqlite3.OperationalError:
        # Column already exists
        pass
        
    conn.commit()
    conn.close()

def is_already_sent(email):
    """Checks if an email has already been contacted."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM sent_emails WHERE email = ?", (email.strip(),))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def mark_as_sent(email, sender=None):
    """Logs a successfully sent email with the sender's email address."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO sent_emails (email, sender) VALUES (?, ?)", (email.strip(), sender))
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    finally:
        conn.close()

def get_sent_count_last_24h():
    """Counts how many emails were sent in the last 24 hours."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM sent_emails WHERE sent_at >= datetime('now', '-24 hours')")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_sent_count_since_midnight(sender):
    """Counts how many emails were sent by a specific sender since midnight today (local time)."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    # Convert sent_at (UTC) to localtime and compare with local midnight start of day
    cursor.execute(
        "SELECT COUNT(*) FROM sent_emails WHERE sender = ? AND datetime(sent_at, 'localtime') >= datetime('now', 'localtime', 'start of day')",
        (sender,)
    )
    count = cursor.fetchone()[0]
    conn.close()
    return count


