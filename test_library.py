"""
Test cases for Library Management System.
Tests all CRUD operations for books, members, and borrowing records.
"""

import unittest
import os
import sqlite3
from datetime import datetime, timedelta
from database import Database
from models import Book, Member, BorrowingRecord


class TestDatabase(unittest.TestCase):
    """Test database connection and schema initialization."""
    
    def setUp(self):
        """Set up test database."""
        self.test_db_path = "test_library.db"
        self.db = Database(self.test_db_path)
        self.db.connect()
    
    def tearDown(self):
        """Clean up test database."""
        self.db.disconnect()
        if os.path.exists(self.test_db_path):
            os.remove(self.test_db_path)
    
    def test_database_connection(self):
        """Test database connection."""
        self.assertIsNotNone(self.db.connection)
        self.assertIsNotNone(self.db.cursor)
    
    def test_schema_creation(self):
        """Test that all tables are created."""
        tables = self.db.fetch_all(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
        table_names = [table['name'] for table in tables]
        
        self.assertIn('books', table_names)
        self.assertIn('members', table_names)
        self.assertIn('borrowing_records', table_names)


class TestBookModel(unittest.TestCase):
    """Test Book model CRUD operations."""
    
    def setUp(self):
        """Set up test database and models."""
        self.test_db_path = "test_library.db"
        self.db = Database(self.test_db_path)
        self.db.connect()
        self.book_model = Book(self.db)
    
    def tearDown(self):
        """Clean up test database."""
        self.db.disconnect()
        if os.path.exists(self.test_db_path):
            os.remove(self.test_db_path)
    
    def test_add_book(self):
        """Test adding a book."""
        book_id = self.book_model.add_book(
            "Test Book",
            "Test Author",
            "ISBN-001",
            2024,
            5
        )
        self.assertIsNotNone(book_id)
        
        book = self.book_model.get_book(book_id)
        self.assertEqual(book['title'], "Test Book")
        self.assertEqual(book['author'], "Test Author")
        self.assertEqual(book['isbn'], "ISBN-001")
        self.assertEqual(book['total_copies'], 5)
        self.assertEqual(book['available_copies'], 5)
    
    def test_get_book(self):
        """Test retrieving a book."""
        book_id = self.book_model.add_book(
            "Another Book",
            "Another Author",
            "ISBN-002",
            2023
        )
        
        book = self.book_model.get_book(book_id)
        self.assertIsNotNone(book)
        self.assertEqual(book['title'], "Another Book")
    
    def test_get_all_books(self):
        """Test retrieving all books."""
        self.book_model.add_book("Book 1", "Author 1", "ISBN-001")
        self.book_model.add_book("Book 2", "Author 2", "ISBN-002")
        
        books = self.book_model.get_all_books()
        self.assertEqual(len(books), 2)
    
    def test_search_books(self):
        """Test searching for books."""
        self.book_model.add_book("Python Programming", "Guido van Rossum", "ISBN-001")
        self.book_model.add_book("Java Basics", "James Gosling", "ISBN-002")
        
        results = self.book_model.search_books("Python")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['title'], "Python Programming")
    
    def test_update_book(self):
        """Test updating a book."""
        book_id = self.book_model.add_book(
            "Original Title",
            "Original Author",
            "ISBN-001"
        )
        
        success = self.book_model.update_book(
            book_id,
            title="Updated Title",
            author="Updated Author"
        )
        self.assertTrue(success)
        
        book = self.book_model.get_book(book_id)
        self.assertEqual(book['title'], "Updated Title")
        self.assertEqual(book['author'], "Updated Author")
    
    def test_delete_book(self):
        """Test deleting a book."""
        book_id = self.book_model.add_book(
            "Book to Delete",
            "Author",
            "ISBN-001"
        )
        
        success = self.book_model.delete_book(book_id)
        self.assertTrue(success)
        
        book = self.book_model.get_book(book_id)
        self.assertIsNone(book)
    
    def test_get_available_books(self):
        """Test getting available books."""
        self.book_model.add_book("Available Book", "Author", "ISBN-001", total_copies=5)
        self.book_model.add_book("Another Available", "Author", "ISBN-002", total_copies=3)
        
        available = self.book_model.get_available_books()
        self.assertEqual(len(available), 2)


class TestMemberModel(unittest.TestCase):
    """Test Member model CRUD operations."""
    
    def setUp(self):
        """Set up test database and models."""
        self.test_db_path = "test_library.db"
        self.db = Database(self.test_db_path)
        self.db.connect()
        self.member_model = Member(self.db)
    
    def tearDown(self):
        """Clean up test database."""
        self.db.disconnect()
        if os.path.exists(self.test_db_path):
            os.remove(self.test_db_path)
    
    def test_add_member(self):
        """Test adding a member."""
        member_id = self.member_model.add_member(
            "John Doe",
            "john@example.com",
            "1234567890"
        )
        self.assertIsNotNone(member_id)
        
        member = self.member_model.get_member(member_id)
        self.assertEqual(member['name'], "John Doe")
        self.assertEqual(member['email'], "john@example.com")
        self.assertEqual(member['phone'], "1234567890")
        self.assertEqual(member['is_active'], 1)
    
    def test_get_member(self):
        """Test retrieving a member."""
        member_id = self.member_model.add_member(
            "Jane Doe",
            "jane@example.com"
        )
        
        member = self.member_model.get_member(member_id)
        self.assertIsNotNone(member)
        self.assertEqual(member['name'], "Jane Doe")
    
    def test_get_all_members(self):
        """Test retrieving all members."""
        self.member_model.add_member("Member 1", "member1@example.com")
        self.member_model.add_member("Member 2", "member2@example.com")
        
        members = self.member_model.get_all_members()
        self.assertEqual(len(members), 2)
    
    def test_search_members(self):
        """Test searching for members."""
        self.member_model.add_member("Alice Smith", "alice@example.com")
        self.member_model.add_member("Bob Jones", "bob@example.com")
        
        results = self.member_model.search_members("Alice")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['name'], "Alice Smith")
    
    def test_update_member(self):
        """Test updating a member."""
        member_id = self.member_model.add_member(
            "Original Name",
            "original@example.com"
        )
        
        success = self.member_model.update_member(
            member_id,
            name="Updated Name",
            email="updated@example.com"
        )
        self.assertTrue(success)
        
        member = self.member_model.get_member(member_id)
        self.assertEqual(member['name'], "Updated Name")
        self.assertEqual(member['email'], "updated@example.com")
    
    def test_delete_member(self):
        """Test deleting a member."""
        member_id = self.member_model.add_member(
            "Member to Delete",
            "delete@example.com"
        )
        
        success = self.member_model.delete_member(member_id)
        self.assertTrue(success)
        
        member = self.member_model.get_member(member_id)
        self.assertIsNone(member)
    
    def test_deactivate_member(self):
        """Test deactivating a member."""
        member_id = self.member_model.add_member(
            "Active Member",
            "active@example.com"
        )
        
        success = self.member_model.deactivate_member(member_id)
        self.assertTrue(success)
        
        member = self.member_model.get_member(member_id)
        self.assertEqual(member['is_active'], 0)


class TestBorrowingModel(unittest.TestCase):
    """Test BorrowingRecord model operations."""
    
    def setUp(self):
        """Set up test database and models."""
        self.test_db_path = "test_library.db"
        self.db = Database(self.test_db_path)
        self.db.connect()
        self.book_model = Book(self.db)
        self.member_model = Member(self.db)
        self.borrowing_model = BorrowingRecord(self.db)
        
        # Create test data
        self.book_id = self.book_model.add_book(
            "Test Book",
            "Test Author",
            "ISBN-001",
            total_copies=5
        )
        self.member_id = self.member_model.add_member(
            "Test Member",
            "test@example.com"
        )
    
    def tearDown(self):
        """Clean up test database."""
        self.db.disconnect()
        if os.path.exists(self.test_db_path):
            os.remove(self.test_db_path)
    
    def test_borrow_book(self):
        """Test borrowing a book."""
        record_id = self.borrowing_model.borrow_book(
            self.member_id,
            self.book_id,
            14
        )
        self.assertIsNotNone(record_id)
        
        record = self.borrowing_model.get_record(record_id)
        self.assertEqual(record['member_id'], self.member_id)
        self.assertEqual(record['book_id'], self.book_id)
        self.assertEqual(record['status'], 'borrowed')
        
        # Check that available copies decreased
        book = self.book_model.get_book(self.book_id)
        self.assertEqual(book['available_copies'], 4)
    
    def test_return_book(self):
        """Test returning a book."""
        record_id = self.borrowing_model.borrow_book(
            self.member_id,
            self.book_id
        )
        
        success = self.borrowing_model.return_book(record_id)
        self.assertTrue(success)
        
        record = self.borrowing_model.get_record(record_id)
        self.assertEqual(record['status'], 'returned')
        self.assertIsNotNone(record['return_date'])
        
        # Check that available copies increased
        book = self.book_model.get_book(self.book_id)
        self.assertEqual(book['available_copies'], 5)
    
    def test_get_all_records(self):
        """Test retrieving all borrowing records."""
        self.borrowing_model.borrow_book(self.member_id, self.book_id)
        
        records = self.borrowing_model.get_all_records()
        self.assertGreater(len(records), 0)
    
    def test_get_member_borrowing_history(self):
        """Test retrieving member borrowing history."""
        self.borrowing_model.borrow_book(self.member_id, self.book_id)
        
        history = self.borrowing_model.get_member_borrowing_history(self.member_id)
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]['member_id'], self.member_id)
    
    def test_cannot_borrow_from_inactive_member(self):
        """Test that inactive members cannot borrow."""
        self.member_model.deactivate_member(self.member_id)
        
        record_id = self.borrowing_model.borrow_book(
            self.member_id,
            self.book_id
        )
        self.assertIsNone(record_id)
    
    def test_cannot_borrow_unavailable_book(self):
        """Test that unavailable books cannot be borrowed."""
        # Create a book with no copies
        book_id = self.book_model.add_book(
            "No Copies Book",
            "Author",
            "ISBN-002",
            total_copies=0
        )
        
        record_id = self.borrowing_model.borrow_book(
            self.member_id,
            book_id
        )
        self.assertIsNone(record_id)


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete system."""
    
    def setUp(self):
        """Set up test database and models."""
        self.test_db_path = "test_library.db"
        self.db = Database(self.test_db_path)
        self.db.connect()
        self.book_model = Book(self.db)
        self.member_model = Member(self.db)
        self.borrowing_model = BorrowingRecord(self.db)
    
    def tearDown(self):
        """Clean up test database."""
        self.db.disconnect()
        if os.path.exists(self.test_db_path):
            os.remove(self.test_db_path)
    
    def test_complete_borrowing_workflow(self):
        """Test complete borrowing workflow."""
        # Add book
        book_id = self.book_model.add_book(
            "Complete Workflow Book",
            "Test Author",
            "ISBN-WORKFLOW",
            total_copies=3
        )
        
        # Add member
        member_id = self.member_model.add_member(
            "Workflow Member",
            "workflow@example.com"
        )
        
        # Borrow book
        record_id = self.borrowing_model.borrow_book(member_id, book_id)
        self.assertIsNotNone(record_id)
        
        # Verify book availability decreased
        book = self.book_model.get_book(book_id)
        self.assertEqual(book['available_copies'], 2)
        
        # Return book
        success = self.borrowing_model.return_book(record_id)
        self.assertTrue(success)
        
        # Verify book availability increased
        book = self.book_model.get_book(book_id)
        self.assertEqual(book['available_copies'], 3)


def run_tests():
    """Run all tests."""
    unittest.main(argv=[''], exit=False, verbosity=2)


if __name__ == "__main__":
    run_tests()
