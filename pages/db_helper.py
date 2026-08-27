import sqlite3
from typing import Final, Optional, Tuple

class DbHelper:
    DB_NAME: Final[str] = "toolshop_test.db"
    TABLE_NAME: Final[str] = "product_cache"

    def __init__(self):
        self.connection = sqlite3.connect(self.DB_NAME)
        self.cursor = self.connection.cursor()
        self._init_db()

    def _init_db(self):
        self.cursor.execute(f"""
            CREATE TABLE IF NOT EXISTS {self.TABLE_NAME} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                external_id TEXT NOT NULL
            )
        """)
        self.connection.commit()

    def cache_product(self, product_name: str, external_id: str) -> None:
        query = f"INSERT INTO {self.TABLE_NAME} (product_name, external_id) VALUES (?, ?)"
        self.cursor.execute(query, (product_name, external_id))
        self.connection.commit()

    def get_product_id_by_name(self, product_name: str) -> Optional[str]:
        query = f"SELECT external_id FROM {self.TABLE_NAME} WHERE product_name = ?"
        self.cursor.execute(query, (product_name,))
        result: Optional[Tuple[str]] = self.cursor.fetchone()
        return result[0] if result else None

    def clear_cache(self) -> None:
        self.cursor.execute(f"DROP TABLE IF EXISTS {self.TABLE_NAME}")
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()