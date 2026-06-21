"""
Models module for Library Management System.
Contains data models for Books, Members, and Borrowing Records.
"""

from datetime import datetime, timedelta
from database import Database


class Book:
    """Model for managing book records."""
    
    def __init__(self, db: Database):
        """Initialize Book model with database connection."""
        self.db = db
    
    def add_book(self, title: str, author: str, isbn: str, 
                 publication_year: int = None, total_copies: int = 1) -> int:
        """Add a new book to the library."""
        query = """
            INSERT INTO books (title, author, isbn, publication_year, total_copies, available_copies)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        try:
            self.db.execute(query, (title, author, isbn, publication_year, total_copies, total_copies))
            result = self.db.fetch_one("SELECT last_insert_rowid() as id")
            book_id = result['id']
            print(f"✓ Book added successfully (ID: {book_id})")
            return book_id
        except Exception as e:
            print(f"✗ Error adding book: {e}")
            return None
    
    def get_book(self, book_id: int):
        """Retrieve a book by ID."""
        query = "SELECT * FROM books WHERE book_id = ?"
        return self.db.fetch_one(query, (book_id,))
    
    def get_all_books(self):
        """Retrieve all books."""
        query = "SELECT * FROM books ORDER BY title"
        return self.db.fetch_all(query)
    
    def search_books(self, search_term: str):
        """Search books by title or author."""
        query = """
            SELECT * FROM books 
            WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?
            ORDER BY title
        """
        search_pattern = f"%{search_term}%"
        return self.db.fetch_all(query, (search_pattern, search_pattern, search_pattern))
    
    def update_book(self, book_id: int, title: str = None, author: str = None,
                   publication_year: int = None, total_copies: int = None) -> bool:
        """Update book information."""
        book = self.get_book(book_id)
        if not book:
            print(f"✗ Book with ID {book_id} not found")
            return False
        
        updates = []
        params = []
        
        if title is not None:
            updates.append("title = ?")
            params.append(title)
        if author is not None:
            updates.append("author = ?")
            params.append(author)
        if publication_year is not None:
            updates.append("publication_year = ?")
            params.append(publication_year)
        if total_copies is not None:
            updates.append("total_copies = ?")
            params.append(total_copies)
        
        if not updates:
            print("✗ No fields to update")
            return False
        
        params.append(book_id)
        query = f"UPDATE books SET {', '.join(updates)} WHERE book_id = ?"
        
        try:
            self.db.execute(query, tuple(params))
            print(f"✓ Book updated successfully (ID: {book_id})")
            return True
        except Exception as e:
            print(f"✗ Error updating book: {e}")
            return False
    
    def delete_book(self, book_id: int) -> bool:
        """Delete a book from the library."""
        book = self.get_book(book_id)
        if not book:
            print(f"✗ Book with ID {book_id} not found")
            return False
        
        query = "DELETE FROM books WHERE book_id = ?"
        try:
            self.db.execute(query, (book_id,))
            print(f"✓ Book deleted successfully (ID: {book_id})")
            return True
        except Exception as e:
            print(f"✗ Error deleting book: {e}")
            return False
    
    def get_available_books(self):
        """Get all books with available copies."""
        query = "SELECT * FROM books WHERE available_copies > 0 ORDER BY title"
        return self.db.fetch_all(query)


class Member:
    """Model for managing member records."""
    
    def __init__(self, db: Database):
        """Initialize Member model with database connection."""
        self.db = db
    
    def add_member(self, name: str, email: str, phone: str = None) -> int:
        """Add a new member to the library."""
        query = """
            INSERT INTO members (name, email, phone, is_active)
            VALUES (?, ?, ?, 1)
        """
        try:
            self.db.execute(query, (name, email, phone))
            result = self.db.fetch_one("SELECT last_insert_rowid() as id")
            member_id = result['id']
            print(f"✓ Member added successfully (ID: {member_id})")
            return member_id
        except Exception as e:
            print(f"✗ Error adding member: {e}")
            return None
    
    def get_member(self, member_id: int):
        """Retrieve a member by ID."""
        query = "SELECT * FROM members WHERE member_id = ?"
        return self.db.fetch_one(query, (member_id,))
    
    def get_all_members(self):
        """Retrieve all members."""
        query = "SELECT * FROM members ORDER BY name"
        return self.db.fetch_all(query)
    
    def search_members(self, search_term: str):
        """Search members by name or email."""
        query = """
            SELECT * FROM members 
            WHERE name LIKE ? OR email LIKE ?
            ORDER BY name
        """
        search_pattern = f"%{search_term}%"
        return self.db.fetch_all(query, (search_pattern, search_pattern))
    
    def update_member(self, member_id: int, name: str = None, 
                     email: str = None, phone: str = None) -> bool:
        """Update member information."""
        member = self.get_member(member_id)
        if not member:
            print(f"✗ Member with ID {member_id} not found")
            return False
        
        updates = []
        params = []
        
        if name is not None:
            updates.append("name = ?")
            params.append(name)
        if email is not None:
            updates.append("email = ?")
            params.append(email)
        if phone is not None:
            updates.append("phone = ?")
            params.append(phone)
        
        if not updates:
            print("✗ No fields to update")
            return False
        
        params.append(member_id)
        query = f"UPDATE members SET {', '.join(updates)} WHERE member_id = ?"
        
        try:
            self.db.execute(query, tuple(params))
            print(f"✓ Member updated successfully (ID: {member_id})")
            return True
        except Exception as e:
            print(f"✗ Error updating member: {e}")
            return False
    
    def delete_member(self, member_id: int) -> bool:
        """Delete a member from the library."""
        member = self.get_member(member_id)
        if not member:
            print(f"✗ Member with ID {member_id} not found")
            return False
        
        query = "DELETE FROM members WHERE member_id = ?"
        try:
            self.db.execute(query, (member_id,))
            print(f"✓ Member deleted successfully (ID: {member_id})")
            return True
        except Exception as e:
            print(f"✗ Error deleting member: {e}")
            return False
    
    def deactivate_member(self, member_id: int) -> bool:
        """Deactivate a member."""
        member = self.get_member(member_id)
        if not member:
            print(f"✗ Member with ID {member_id} not found")
            return False
        
        query = "UPDATE members SET is_active = 0 WHERE member_id = ?"
        try:
            self.db.execute(query, (member_id,))
            print(f"✓ Member deactivated successfully (ID: {member_id})")
            return True
        except Exception as e:
            print(f"✗ Error deactivating member: {e}")
            return False


class BorrowingRecord:
    """Model for managing borrowing records."""
    
    def __init__(self, db: Database):
        """Initialize BorrowingRecord model with database connection."""
        self.db = db
        self.book_model = Book(db)
    
    def borrow_book(self, member_id: int, book_id: int, 
                   days_to_borrow: int = 14) -> int:
        """Record a book borrowing transaction."""
        # Check if member exists and is active
        member = self.db.fetch_one("SELECT * FROM members WHERE member_id = ? AND is_active = 1", 
                                   (member_id,))
        if not member:
            print(f"✗ Member with ID {member_id} not found or is inactive")
            return None
        
        # Check if book exists and has available copies
        book = self.db.fetch_one("SELECT * FROM books WHERE book_id = ? AND available_copies > 0", 
                                (book_id,))
        if not book:
            print(f"✗ Book with ID {book_id} not found or no copies available")
            return None
        
        # Create borrowing record
        due_date = datetime.now() + timedelta(days=days_to_borrow)
        query = """
            INSERT INTO borrowing_records (member_id, book_id, due_date, status)
            VALUES (?, ?, ?, 'borrowed')
        """
        try:
            self.db.execute(query, (member_id, book_id, due_date.isoformat()))
            
            # Decrease available copies
            self.db.execute(
                "UPDATE books SET available_copies = available_copies - 1 WHERE book_id = ?",
                (book_id,)
            )
            
            result = self.db.fetch_one("SELECT last_insert_rowid() as id")
            record_id = result['id']
            print(f"✓ Book borrowed successfully (Record ID: {record_id})")
            return record_id
        except Exception as e:
            print(f"✗ Error borrowing book: {e}")
            return None
    
    def return_book(self, record_id: int) -> bool:
        """Record a book return transaction."""
        record = self.db.fetch_one(
            "SELECT * FROM borrowing_records WHERE record_id = ? AND status = 'borrowed'",
            (record_id,)
        )
        if not record:
            print(f"✗ Borrowing record with ID {record_id} not found or already returned")
            return False
        
        try:
            # Update borrowing record
            self.db.execute(
                "UPDATE borrowing_records SET status = 'returned', return_date = CURRENT_TIMESTAMP WHERE record_id = ?",
                (record_id,)
            )
            
            # Increase available copies
            self.db.execute(
                "UPDATE books SET available_copies = available_copies + 1 WHERE book_id = ?",
                (record['book_id'],)
            )
            
            print(f"✓ Book returned successfully (Record ID: {record_id})")
            return True
        except Exception as e:
            print(f"✗ Error returning book: {e}")
            return False
    
    def get_record(self, record_id: int):
        """Retrieve a borrowing record by ID."""
        query = "SELECT * FROM borrowing_records WHERE record_id = ?"
        return self.db.fetch_one(query, (record_id,))
    
    def get_all_records(self):
        """Retrieve all borrowing records."""
        query = """
            SELECT r.*, b.title, m.name 
            FROM borrowing_records r
            JOIN books b ON r.book_id = b.book_id
            JOIN members m ON r.member_id = m.member_id
            ORDER BY r.borrow_date DESC
        """
        return self.db.fetch_all(query)
    
    def get_member_borrowing_history(self, member_id: int):
        """Get borrowing history for a specific member."""
        query = """
            SELECT r.*, b.title, b.author
            FROM borrowing_records r
            JOIN books b ON r.book_id = b.book_id
            WHERE r.member_id = ?
            ORDER BY r.borrow_date DESC
        """
        return self.db.fetch_all(query, (member_id,))
    
    def get_overdue_books(self):
        """Get all overdue books."""
        query = """
            SELECT r.*, b.title, m.name, m.email
            FROM borrowing_records r
            JOIN books b ON r.book_id = b.book_id
            JOIN members m ON r.member_id = m.member_id
            WHERE r.status = 'borrowed' AND r.due_date < CURRENT_TIMESTAMP
            ORDER BY r.due_date ASC
        """
        return self.db.fetch_all(query)
