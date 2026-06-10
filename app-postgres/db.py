"""PostgreSQL database access layer (converted from Oracle/db.py).

Oracle -> PostgreSQL driver conversion:
  * python-oracledb            -> psycopg (v3) + psycopg_pool
  * oracledb.create_pool(...)  -> psycopg_pool.ConnectionPool(conninfo=...)
  * Oracle DSN host:port/service -> Postgres host/port/dbname + sslmode
Connection settings come from environment variables.
"""
import os

from dotenv import load_dotenv
from psycopg_pool import ConnectionPool

load_dotenv()

_pool: ConnectionPool | None = None


def _conninfo() -> str:
    return (
        f"host={os.getenv('PG_HOST', 'localhost')} "
        f"port={os.getenv('PG_PORT', '5432')} "
        f"dbname={os.getenv('PG_DBNAME', 'postgres')} "
        f"user={os.getenv('PG_USER', '')} "
        f"password={os.getenv('PG_PASSWORD', '')} "
        f"sslmode={os.getenv('PG_SSLMODE', 'require')}"
    )


def get_pool() -> ConnectionPool:
    """Lazily create and return a shared connection pool."""
    global _pool
    if _pool is None:
        _pool = ConnectionPool(conninfo=_conninfo(), min_size=1, max_size=4, open=True)
    return _pool


def close_pool() -> None:
    global _pool
    if _pool is not None:
        _pool.close()
        _pool = None
