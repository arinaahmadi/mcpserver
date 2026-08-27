import sqlite3

DB_PATH = "db.sqlite3"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def list_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        ORDER BY name
    """)
    rows = cursor.fetchall()
    conn.close()
    return [row["name"] for row in rows]


def describe_table(table_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name = ?",
        (table_name,)
    )
    table = cursor.fetchone()
    if not table:
        conn.close()
        return f"Table '{table_name}' not found."

    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = cursor.fetchall()
    conn.close()

    return [
        {
            "cid": col["cid"],
            "name": col["name"],
            "type": col["type"],
            "notnull": col["notnull"],
            "default_value": col["dflt_value"],
            "pk": col["pk"],
        }
        for col in columns
    ]


def get_sample_data(table_name, limit=5, order_by=None, order_dir="ASC"):
    conn = get_connection()
    cursor = conn.cursor()

    # بررسی وجود جدول
    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name = ?",
        (table_name,)
    )
    table = cursor.fetchone()
    if not table:
        conn.close()
        return f"Table '{table_name}' not found."

    # فقط ASC یا DESC
    order_dir = order_dir.upper()
    if order_dir not in ["ASC", "DESC"]:
        order_dir = "ASC"

    sql = f"SELECT * FROM {table_name}"

    if order_by:
        sql += f" ORDER BY {order_by} {order_dir}"

    sql += " LIMIT ?"

    cursor.execute(sql, (limit,))
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]
