"""SQLite repository per modul; tabel baru agar tidak mengubah data v1.0."""
import sqlite3,json
from contextlib import contextmanager
from config import DB_PATH
@contextmanager
def connection(path=None):
    conn=sqlite3.connect(path or DB_PATH,timeout=10)
    conn.row_factory=sqlite3.Row
    try:
        with conn: yield conn
    finally: conn.close()
def init_db(path=None):
    with connection(path) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS results_v11(
           id INTEGER PRIMARY KEY AUTOINCREMENT, student TEXT NOT NULL, module TEXT NOT NULL,
           kind TEXT NOT NULL CHECK(kind IN ('diagnostik','formatif','sumatif')),
           score REAL NOT NULL CHECK(score BETWEEN 0 AND 100), details TEXT NOT NULL,
           created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")
        conn.execute("CREATE INDEX IF NOT EXISTS ix_results_v11 ON results_v11(student,module,id)")
def save_result(student,module,kind,score,details,path=None):
    with connection(path) as conn:
        conn.execute("INSERT INTO results_v11(student,module,kind,score,details) VALUES (?,?,?,?,?)",
                    (student,module,kind,score,json.dumps(details,ensure_ascii=False)))
def get_results(student,module=None,path=None):
    with connection(path) as conn:
        if module:
            rows=conn.execute("SELECT * FROM results_v11 WHERE student=? AND module=? ORDER BY id",(student,module)).fetchall()
        else:
            rows=conn.execute("SELECT * FROM results_v11 WHERE student=? ORDER BY id",(student,)).fetchall()
    return [dict(r,details=json.loads(r["details"])) for r in rows]
