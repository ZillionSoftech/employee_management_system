"""
connection.py
-------------
Handles the MySQL connection as a simple singleton so the rest of
the application can request a live connection/cursor without
worrying about connection setup boilerplate.
"""

import sys
import mysql.connector
from mysql.connector import Error, pooling

sys.path.append("..")
from config import DB_CONFIG


class DatabaseConnection:
    """Singleton wrapper around a MySQL connection pool."""

    _pool = None

    @classmethod
    def _init_pool(cls):
        if cls._pool is None:
            try:
                cls._pool = pooling.MySQLConnectionPool(
                    pool_name="ems_pool",
                    pool_size=5,
                    **DB_CONFIG
                )
            except Error as e:
                raise ConnectionError(
                    f"Could not connect to MySQL server: {e}\n"
                    f"Please check the settings in config.py"
                )

    @classmethod
    def get_connection(cls):
        """Return a pooled connection. Caller is responsible for closing it
        (or use it via a `with` block) to return it to the pool."""
        cls._init_pool()
        try:
            return cls._pool.get_connection()
        except Error as e:
            raise ConnectionError(f"Failed to get a DB connection: {e}")

    @classmethod
    def test_connection(cls):
        """Quick helper to verify the DB is reachable. Returns (bool, message)."""
        try:
            conn = cls.get_connection()
            if conn.is_connected():
                conn.close()
                return True, "Connection successful."
            return False, "Connection could not be established."
        except ConnectionError as e:
            return False, str(e)


if __name__ == "__main__":
    ok, msg = DatabaseConnection.test_connection()
    print(msg)
