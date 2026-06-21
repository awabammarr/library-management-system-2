"""
Database module for Library Management System.
Handles SQLite database connections and schema initialization.
"""

import sqlite3
import os
from pathlib import Path


class Database:
    """Database class for managing SQLite connections and operations."""
    
    def __init__(self, db_path: str = "library.db"):
        """Initialize database connection."""
        self.db_path = db_path
        self.connection = None
        self.cursor = None
    
    def connect(self):
        """Establish database connection and initialize schema."""
        try:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
            self.cursor = self.connection.cursor()
            self._initialize_schema()
            print(f"✓ Database connected: {self.db_path}")
        except sqlite3.Error as e:
            print(f"✗ Database connection error: {e}")
            raise
    
    def disconnect(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()
            print("✓ Database disconnected")
    
    def _initialize_schema(self):
        """Create tables if they don't exist."""
        try:
            # Books table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    isbn TEXT UNIQUE NOT NULL,
                    publication_year INTEGER,
                    total_copies INTEGER NOT NULL DEFAULT 1,
                    available_copies INTEGER NOT NULL DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Members table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS members (
                    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT,
                    membership_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active INTEGER DEFAULT 1
                )
            """)
            
            # Borrowing records table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS borrowing_records (
                    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    member_id INTEGER NOT NULL,
                    book_id INTEGER NOT NULL,
                    borrow_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    due_date TIMESTAMP NOT NULL,
                    return_date TIMESTAMP,
                    status TEXT DEFAULT 'borrowed',
                    FOREIGN KEY (member_id) REFERENCES members(member_id),
                    FOREIGN KEY (book_id) REFERENCES books(book_id)
                )
            """)
            
            self.connection.commit()
        except sqlite3.Error as e:
            print(f"✗ Schema initialization error: {e}")
            raise
    
    def execute(self, query: str, params: tuple = ()):
        """Execute a database query."""
        try:
            self.cursor.execute(query, params)
            self.connection.commit()
            return self.cursor
        except sqlite3.Error as e:
            print(f"✗ Query execution error: {e}")
            raise
    
    def fetch_one(self, query: str, params: tuple = ()):
        """Fetch a single row from the database."""
        try:
            self.cursor.execute(query, params)
            return self.cursor.fetchone()
        except sqlite3.Error as e:
            print(f"✗ Fetch error: {e}")
            raise
    
    def fetch_all(self, query: str, params: tuple = ()):
        """Fetch all rows from the database."""
        try:
            self.cursor.execute(query, params)
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"✗ Fetch error: {e}")
            raise
