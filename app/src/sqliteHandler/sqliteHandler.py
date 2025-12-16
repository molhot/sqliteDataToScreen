import sqlite3

class sqliteHandler():
    def __init__(self, db_path, table_name):
        self._table_name = table_name
        self._conn = sqlite3.connect(db_path)
        self._cursor = self._conn.cursor()

        self._init_db()

    def _init_db(self):
        sql = f'CREATE TABLE IF NOT EXISTS {self._table_name} (id INTEGER PRIMARY KEY AUTOINCREMENT,time TEXT,money INTEGER)'
        self._cursor.execute(sql)
        self._conn.commit()

    def create(self, time, money):
        sql = f'INSERT INTO {self._table_name} (time, money) VALUES ({time}, {money})'
        self._cursor.execute(sql)
        self._conn.commit()

    def read(self):
        sql = f'select * from {self._table_name}'
        rows = self._cursor.execute(sql)

        for row in rows:
            print(row)