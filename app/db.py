import sqlite3

conn = sqlite3.connect("runs.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS runs(
    id TEXT PRIMARY KEY,
    state TEXT
)
""")
conn.commit()


def save_run(run_id, state):
    cursor.execute("INSERT OR REPLACE INTO runs VALUES (?, ?)", (run_id, str(state)))
    conn.commit()


def load_run(run_id):
    cursor.execute("SELECT state FROM runs WHERE id = ?", (run_id,))
    row = cursor.fetchone()
    return row[0] if row else "{}"
