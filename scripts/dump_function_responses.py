import sqlite3
from pathlib import Path

db = Path(__file__).resolve().parents[1] / 'agents' / 'telecom_agent' / '.adk' / 'session.db'
con = sqlite3.connect(str(db))
cur = con.cursor()
cur.execute("SELECT id, event_data FROM events WHERE event_data LIKE '%function_response%' ORDER BY id DESC LIMIT 10")
for r in cur.fetchall():
    print('id=', r[0])
    print(r[1])
    print('---')
con.close()
