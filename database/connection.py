
import sqlite3

class DataBaseManager:
    def __init__(self, db_name='Library.db'):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS  (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                bioraphy TEXT,
                author_id TEXT UNIQUE    
            );
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Reader (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                card_number INTEGER UNIQUE
            );
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Book (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                genre TEXT,
                author_id INTEGER,
                FOREIGN KEY (author_id) REFERENCES Author(id)
            );
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS BorrowedBooks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER,
                reader_id INTEGER,
                borrow_date TEXT,
                return_date TEXT,
                FOREIGN KEY (book_id) REFERENCES Book(id),
                FOREIGN KEY (reader_id) REFERENCES Reader(id)
            );
        """)
        self.conn.commit()
        


