"""Oracle database access layer for the Products demo app.

Uses python-oracledb in thin mode (no Oracle client install required).
Connection settings come from environment variables.
"""
import os

import oracledb
from dotenv import load_dotenv

load_dotenv()

_pool: oracledb.ConnectionPool | None = None


def get_pool() -> oracledb.ConnectionPool:
    """Lazily create and return a shared connection pool."""
    global _pool
    if _pool is None:
        _pool = oracledb.create_pool(
            user=os.getenv("ORACLE_USER", "appuser"),
            password=os.getenv("ORACLE_PASSWORD", "AppPwd123"),
            dsn=os.getenv("ORACLE_DSN", "localhost:1521/FREEPDB1"),
            min=1,
            max=4,
            increment=1,
        )
    return _pool


def close_pool() -> None:
    global _pool
    if _pool is not None:
        _pool.close()
        _pool = None
