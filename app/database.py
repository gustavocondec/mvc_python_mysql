from contextlib import contextmanager

import mysql.connector
from mysql.connector import pooling

from app.config import Config


_pool: pooling.MySQLConnectionPool | None = None


def _get_pool() -> pooling.MySQLConnectionPool:
    """Inicializa o recupera el pool de conexiones."""
    global _pool
    if _pool is None:
        _pool = pooling.MySQLConnectionPool(
            pool_name=Config.MYSQL_POOL_NAME,
            pool_size=Config.MYSQL_POOL_SIZE,
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            database=Config.MYSQL_DATABASE,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            autocommit=False,
        )
    return _pool


@contextmanager
def get_connection():
    """Provee conexiones usando un contexto para asegurar cierre y rollback."""
    pool = _get_pool()
    connection = pool.get_connection()
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
