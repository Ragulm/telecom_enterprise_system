import sqlite3
import json
from pathlib import Path

db = Path(__file__).resolve().parents[1] / 'agents' / 'telecom_agent' / '.adk' / 'session.db'
print('db=', db)
con = sqlite3.connect(str(db))
cur = con.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cur.fetchall()
print('tables=', tables)

try:
    cur.execute('SELECT id, app_name, user_id, state FROM sessions')
    for r in cur.fetchall():
        print('session:', r[0], r[1], r[2], 'state_len=', len(r[3] or b''))
except Exception as e:
    print('sessions query error', e)

try:
    cur.execute("PRAGMA table_info(events)")
    cols = cur.fetchall()
    print('events table columns:', cols)
    cur.execute('SELECT * FROM events ORDER BY id')
    rows = cur.fetchall()
    # Find index of likely text column (event_data, content or similar)
    col_names = [c[1] for c in cols]
    data_idx = None
    for candidate in ('event_data', 'content', 'data'):
        if candidate in col_names:
            data_idx = col_names.index(candidate)
            break
    for r in rows:
        preview = None
        if data_idx is not None and r[data_idx]:
            preview = (r[data_idx][:200])
        print('event:', r[0], r[1] if len(r) > 1 else None, preview)
except Exception as e:
    print('events query error', e)

con.close()
