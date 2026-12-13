import sqlite3
from contextlib import closing

import os
import logging
from pathlib import Path


def _pick_db_path() -> str:
    candidates = []
    if os.getenv("DB_PATH"):
        candidates.append(Path(os.environ["DB_PATH"]))
    candidates += [
        Path("/data/bot_db.sqlite3"),
        Path(__file__).resolve().parent / "bot_db.sqlite3",
        Path("/tmp/bot_db.sqlite3"),
    ]
    for p in candidates:
        try:
            p.parent.mkdir(parents=True, exist_ok=True)
            with open(p.parent / ".write_test", "w") as f:
                f.write("ok")
            (p.parent / ".write_test").unlink()
            logging.warning("База данных: %s", p)
            return str(p)
        except OSError:
            continue
    raise RuntimeError("Нет папки с правом записи для базы данных")


DB_PATH = _pick_db_path()


def init_db():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    gender TEXT,
                    ph_num TEXT NOT NULL,
                    latitude REAL,
                    longitude REAL,
                    user_id INTEGER,
                    first_name TEXT,
                    last_name TEXT,
                    username TEXT
                );
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS user_lang (
                    user_id INTEGER PRIMARY KEY,
                    lang TEXT NOT NULL
                );
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS dates (
                    user_id INTEGER PRIMARY KEY,
                    slot_weekday INTEGER NOT NULL,
                    slot_start TEXT NOT NULL,
                    slot_end TEXT NOT NULL,
                    date TEXT NOT NULL,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
            """)



def set_lang(user_id: int, lang: str):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            conn.execute(
                "INSERT INTO user_lang (user_id, lang) VALUES (?, ?) "
                "ON CONFLICT(user_id) DO UPDATE SET lang = excluded.lang",
                (user_id, lang),
            )


def get_lang(user_id: int, default: str = "ru") -> str:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        row = conn.execute("SELECT lang FROM user_lang WHERE user_id = ?", (user_id,)).fetchone()
    return row[0] if row else default



def is_registered(user_id: int) -> bool:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        row = conn.execute("SELECT 1 FROM users WHERE user_id = ? LIMIT 1", (user_id,)).fetchone()
    return row is not None


def add_user(name, age, gender, ph_num, latitude, longitude,
             user_id=None, first_name="", last_name="", username=""):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            conn.execute(
                "INSERT INTO users (name, age, gender, ph_num, latitude, longitude, user_id, "
                "first_name, last_name, username) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (name, age, gender, ph_num, latitude, longitude, user_id, first_name, last_name, username),
            )


def list_users():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return conn.execute(
            "SELECT id, name, age, gender, ph_num, latitude, longitude, user_id, "
            "first_name, last_name, username FROM users"
        ).fetchall()


def get_user_location(user_id: int):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        row = conn.execute(
            "SELECT latitude, longitude FROM users WHERE user_id = ? ORDER BY id DESC LIMIT 1",
            (user_id,),
        ).fetchone()
    if row and row[0] is not None and row[1] is not None:
        return row
    return None


def remove_user(id: int):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            row = conn.execute("SELECT user_id FROM users WHERE id = ?", (id,)).fetchone()
            conn.execute("DELETE FROM users WHERE id = ?", (id,))
            if row:
                conn.execute("DELETE FROM dates WHERE user_id = ?", (row[0],))




def save_date(user_id: int, weekday: int, start: str, end: str, date_iso: str):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            conn.execute(
                "INSERT INTO dates (user_id, slot_weekday, slot_start, slot_end, date) "
                "VALUES (?, ?, ?, ?, ?) "
                "ON CONFLICT(user_id) DO UPDATE SET slot_weekday = excluded.slot_weekday, "
                "slot_start = excluded.slot_start, slot_end = excluded.slot_end, "
                "date = excluded.date, updated_at = CURRENT_TIMESTAMP",
                (user_id, weekday, start, end, date_iso),
            )


def get_date(user_id: int):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return conn.execute(
            "SELECT slot_weekday, slot_start, slot_end, date, updated_at FROM dates WHERE user_id = ?",
            (user_id,),
        ).fetchone()