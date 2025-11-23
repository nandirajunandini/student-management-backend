import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager

DB_CONFIG = {
    "host": "localhost",
    "database": "student_management",
    "user": "postgres",
    "password": "Nandini@12"
}

def get_db_connection():
    conn = psycopg2.connect(cursor_factory=RealDictCursor, **DB_CONFIG)
    return conn

# Optional context manager for easy usage
@contextmanager
def db_cursor():
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        yield cur
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()
