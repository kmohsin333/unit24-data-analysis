# database.py
# Stores the clean data in SQLite and runs the SQL queries.

import sqlite3
import os


def _safe_name(name):
    """Make a column name safe for SQL (letters, numbers, underscore)."""
    safe = ""
    for ch in name:
        if ch.isalnum() or ch == "_":
            safe += ch
        else:
            safe += "_"
    if safe and safe[0].isdigit():
        safe = "_" + safe
    return safe or "col"


def create_table(conn, header):
    """Create the accidents table from the CSV header."""
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS accidents")
    columns = ", ".join('"%s" TEXT' % _safe_name(h) for h in header)
    cur.execute('CREATE TABLE accidents (%s)' % columns)
    conn.commit()


def insert_rows(conn, header, rows):
    """Insert all cleaned rows into the accidents table."""
    cur = conn.cursor()
    placeholders = ", ".join("?" for _ in header)
    colnames = ", ".join('"%s"' % _safe_name(h) for h in header)
    sql = 'INSERT INTO accidents (%s) VALUES (%s)' % (colnames, placeholders)
    for row in rows:
        values = [row.get(h, "") for h in header]
        cur.execute(sql, values)
    conn.commit()


def run_query(conn, sql):
    """Run a SQL query and return (column_names, rows)."""
    cur = conn.cursor()
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    return cols, rows


# --- analysis queries (SQL does the counting/grouping/sorting) ---

def q1_weather_severity(conn):
    return run_query(conn, """
        SELECT weather_conditions, collision_severity, COUNT(*) AS n
        FROM accidents
        GROUP BY weather_conditions, collision_severity
        ORDER BY weather_conditions, collision_severity
    """)


def q2_road_type_casualties(conn):
    return run_query(conn, """
        SELECT road_type, COUNT(*) AS accidents, SUM(CAST(number_of_casualties AS INTEGER)) AS casualties
        FROM accidents
        GROUP BY road_type
        ORDER BY casualties DESC
    """)


def q3_speed_vs_casualties(conn):
    return run_query(conn, """
        SELECT speed_limit, AVG(CAST(number_of_casualties AS REAL)) AS avg_casualties, COUNT(*) AS n
        FROM accidents
        GROUP BY speed_limit
        ORDER BY speed_limit
    """)


def q4_peak_times(conn):
    return run_query(conn, """
        SELECT day_of_week, COUNT(*) AS n
        FROM accidents
        GROUP BY day_of_week
        ORDER BY day_of_week
    """)
