import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "shop.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_schema_text() -> str:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
    )
    tables = [row[0] for row in cursor.fetchall()]

    schema_lines = []
    for table in tables:
        schema_lines.append(f"Table: {table}")
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()

        for col in columns:
            col_name, col_type = col[1], col[2]
            schema_lines.append(f"  - {col_name} ({col_type})")

        schema_lines.append("")

    conn.close()
    return "\n".join(schema_lines)


def get_table_and_column_names() -> set:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
    )
    tables = [row[0] for row in cursor.fetchall()]

    names = set(t.lower() for t in tables)

    for table in tables:
        cursor.execute(f"PRAGMA table_info({table})")
        for col in cursor.fetchall():
            names.add(col[1].lower())

    conn.close()
    return names


def run_select_query(sql: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(sql)

    columns = [desc[0] for desc in cursor.description] if cursor.description else []
    rows = cursor.fetchall()

    conn.close()
    return columns, rows