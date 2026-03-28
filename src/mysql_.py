from collections.abc import Sequence
from typing import Any

import pymysql
from pymysql.cursors import DictCursor
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


# --- PyMySQL connection (use env vars / secrets in real code) ---
def connect_mysql(
    host: str,
    user: str,
    password: str,
    database: str,
    *,
    port: int = 3306,
) -> pymysql.connections.Connection:
    return pymysql.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
        charset="utf8mb4",
        cursorclass=DictCursor,
        autocommit=False,
    )


def fetch_all_dicts(conn: pymysql.connections.Connection, sql: str, params: Sequence[Any] | None = None) -> list[dict[str, Any]]:
    with conn.cursor() as cur:
        cur.execute(sql, params or ())
        rows = cur.fetchall()
    return list(rows)


def execute_write(conn: pymysql.connections.Connection, sql: str, params: Sequence[Any] | None = None) -> int:
    with conn.cursor() as cur:
        cur.execute(sql, params or ())
        conn.commit()
        return int(cur.rowcount)


def executemany_insert(
    conn: pymysql.connections.Connection,
    sql: str,
    rows: Sequence[Sequence[Any]],
) -> int:
    with conn.cursor() as cur:
        cur.executemany(sql, rows)
        conn.commit()
        return int(cur.rowcount)


# --- Usage (no implicit connect at import) ---
# conn = connect_mysql("127.0.0.1", "user", "pass", "mydb")
# users = fetch_all_dicts(conn, "SELECT id, name FROM users WHERE active = %s", (1,))
# execute_write(conn, "UPDATE users SET name = %s WHERE id = %s", ("x", 1))
# executemany_insert(conn, "INSERT INTO t (a,b) VALUES (%s,%s)", [(1, 2), (3, 4)])
# conn.close()


# --- SQLAlchemy 2.x engine + text() ---
def mysql_engine(url: str) -> Engine:
    return create_engine(url, pool_pre_ping=True)


def run_scalar(engine: Engine, sql: str, params: dict[str, Any] | None = None) -> Any:
    with engine.connect() as conn:
        return conn.execute(text(sql), params or {}).scalar()


def run_rows(engine: Engine, sql: str, params: dict[str, Any] | None = None) -> list[Any]:
    with engine.connect() as conn:
        result = conn.execute(text(sql), params or {})
        return list(result.mappings())


# --- URL pattern ---
# mysql_engine("mysql+pymysql://user:pass@127.0.0.1:3306/mydb?charset=utf8mb4")
