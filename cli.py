"""
Command Line Interface for Library Management System.
Provides interactive menu-driven interface for all operations.
"""

import sys
from database import Database
from models import Book, Member, BorrowingRecord


class LibraryManagementCLI:
    """CLI for Library Management System."""
    
    def __init__(self, db_path: str = "library.db"):
        """Initialize the CLI with database connection."""
        self.db = Database(db_path)
        self.db.connect()
        self.book_model = Book(self.db)
        self.member_model = Member(self.db)
        self.borrowing_model = BorrowingRecord(self.db)
    
    def display_menu(self):
        """Display main menu."""
        print("\n" + "="*50)
        print("📚 LIBRARY MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Book Management")
        print("2. Member Management")
        print("3. Borrowing Management")
        print("4. Reports")
        print("5. Exit")
        print("="*50)
    
    def book_menu(self):
        """Display book management menu."""
        while True:
            print("\n--- Book Management ---")
            print("1. Add Book")
            print("2. View All Books")
            print("3. Search Books")
            print("4. Update Book")
            print("5. Delete Book")
            print("6. Back to Main Menu")
            
            choice = input("Enter your choice: ").strip()
            
            if choice == "1":
                self.add_book()
            elif choice == "2":
                self.view_all_books()
            elif choice == "3":
                self.search_books()
            elif choice == "4":
                self.update_book()
            elif choice == "5":
                self.delete_book()
            elif choice == "6":
                break
            else:
                print("✗ Invalid choice. Please try again.")
    
    def add_book(self):
        """Add a new book."""
        print("\n--- Add New Book ---")
        try:
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()
            isbn = input("Enter ISBN: ").strip()
            year_input = input("Enter publication year (optional): ").strip()
            publication_year = int(year_input) if year_input else None
            copies_input = input("Enter number of copies (default: 1): ").strip()
            total_copies = int(copies_input) if copies_input else 1
            
            if not title or not author or not isbn:
                print("✗ Title, author, and ISBN are required.")
                return
            
            self.book_model.add_book(title, author, isbn, publication_year, total_copies)
        except ValueError:
            print("✗ Invalid input. Please check your entries.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def view_all_books(self):
        """View all books in the library."""
        print("\n--- All Books ---")
        books = self.book_model.get_all_books()
        if not books:
            print("No books found.")
            return
        
        self._display_books_table(books)
    
    def search_books(self):
        """Search for books."""
        print("\n--- Search Books ---")
        search_term = input("Enter search term (title, author, or ISBN): ").strip()
        if not search_term:
            print("✗ Search term cannot be empty.")
            return
        
        books = self.book_model.search_books(search_term)
        if not books:
            print("No books found matching your search.")
            return
        
        self._display_books_table(books)
    
    def update_book(self):
        """Update book information."""
        print("\n--- Update Book ---")
        try:
            book_id = int(input("Enter book ID: ").strip())
            book = self.book_model.get_book(book_id)
            if not book:
                print(f"✗ Book with ID {book_id} not found.")
                return
            
            print(f"Current: {book['title']} by {book['author']}")
            title = input("New title (press Enter to skip): ").strip()
            author = input("New author (press Enter to skip): ").strip()
            year_input = input("New publication year (press Enter to skip): ").strip()
            publication_year = int(year_input) if year_input else None
            copies_input = input("New total copies (press Enter to skip): ").strip()
            total_copies = int(copies_input) if copies_input else None
            
            self.book_model.update_book(book_id, 
                                       title if title else None,
                                       author if author else None,
                                       publication_year,
                                       total_copies)
        except ValueError:
            print("✗ Invalid input. Please check your entries.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def delete_book(self):
        """Delete a book."""
        print("\n--- Delete Book ---")
        try:
            book_id = int(input("Enter book ID: ").strip())
            confirm = input(f"Are you sure you want to delete book ID {book_id}? (yes/no): ").strip().lower()
            if confirm == "yes":
                self.book_model.delete_book(book_id)
            else:
                print("Deletion cancelled.")
        except ValueError:
            print("✗ Invalid book ID.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def member_menu(self):
        """Display member management menu."""
        while True:
            print("\n--- Member Management ---")
            print("1. Add Member")
            print("2. View All Members")
            print("3. Search Members")
            print("4. Update Member")
            print("5. Delete Member")
            print("6. Deactivate Member")
            print("7. Back to Main Menu")
            
            choice = input("Enter your choice: ").strip()
            
            if choice == "1":
                self.add_member()
            elif choice == "2":
                self.view_all_members()
            elif choice == "3":
                self.search_members()
            elif choice == "4":
                self.update_member()
            elif choice == "5":
                self.delete_member()
            elif choice == "6":
                self.deactivate_member()
            elif choice == "7":
                break
            else:
                print("✗ Invalid choice. Please try again.")
    
    def add_member(self):
        """Add a new member."""
        print("\n--- Add New Member ---")
        try:
            name = input("Enter member name: ").strip()
            email = input("Enter email address: ").strip()
            phone = input("Enter phone number (optional): ").strip()
            
            if not name or not email:
                print("✗ Name and email are required.")
                return
            
            self.member_model.add_member(name, email, phone if phone else None)
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def view_all_members(self):
        """View all members."""
        print("\n--- All Members ---")
        members = self.member_model.get_all_members()
        if not members:
            print("No members found.")
            return
        
        self._display_members_table(members)
    
    def search_members(self):
        """Search for members."""
        print("\n--- Search Members ---")
        search_term = input("Enter search term (name or email): ").strip()
        if not search_term:
            print("✗ Search term cannot be empty.")
            return
        
        members = self.member_model.search_members(search_term)
        if not members:
            print("No members found matching your search.")
            return
        
        self._display_members_table(members)
    
    def update_member(self):
        """Update member information."""
        print("\n--- Update Member ---")
        try:
            member_id = int(input("Enter member ID: ").strip())
            member = self.member_model.get_member(member_id)
            if not member:
                print(f"✗ Member with ID {member_id} not found.")
                return
            
            print(f"Current: {member['name']} ({member['email']})")
            name = input("New name (press Enter to skip): ").strip()
            email = input("New email (press Enter to skip): ").strip()
            phone = input("New phone (press Enter to skip): ").strip()
            
            self.member_model.update_member(member_id,
                                           name if name else None,
                                           email if email else None,
                                           phone if phone else None)
        except ValueError:
            print("✗ Invalid input. Please check your entries.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def delete_member(self):
        """Delete a member."""
        print("\n--- Delete Member ---")
        try:
            member_id = int(input("Enter member ID: ").strip())
            confirm = input(f"Are you sure you want to delete member ID {member_id}? (yes/no): ").strip().lower()
            if confirm == "yes":
                self.member_model.delete_member(member_id)
            else:
                print("Deletion cancelled.")
        except ValueError:
            print("✗ Invalid member ID.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def deactivate_member(self):
        """Deactivate a member."""
        print("\n--- Deactivate Member ---")
        try:
            member_id = int(input("Enter member ID: ").strip())
            self.member_model.deactivate_member(member_id)
        except ValueError:
            print("✗ Invalid member ID.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def borrowing_menu(self):
        """Display borrowing management menu."""
        while True:
            print("\n--- Borrowing Management ---")
            print("1. Borrow Book")
            print("2. Return Book")
            print("3. View All Borrowing Records")
            print("4. View Member Borrowing History")
            print("5. View Overdue Books")
            print("6. Back to Main Menu")
            
            choice = input("Enter your choice: ").strip()
            
            if choice == "1":
                self.borrow_book()
            elif choice == "2":
                self.return_book()
            elif choice == "3":
                self.view_all_records()
            elif choice == "4":
                self.view_member_history()
            elif choice == "5":
                self.view_overdue_books()
            elif choice == "6":
                break
            else:
                print("✗ Invalid choice. Please try again.")
    
    def borrow_book(self):
        """Borrow a book."""
        print("\n--- Borrow Book ---")
        try:
            member_id = int(input("Enter member ID: ").strip())
            book_id = int(input("Enter book ID: ").strip())
            days_input = input("Number of days to borrow (default: 14): ").strip()
            days = int(days_input) if days_input else 14
            
            self.borrowing_model.borrow_book(member_id, book_id, days)
        except ValueError:
            print("✗ Invalid input. Please check your entries.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def return_book(self):
        """Return a book."""
        print("\n--- Return Book ---")
        try:
            record_id = int(input("Enter borrowing record ID: ").strip())
            self.borrowing_model.return_book(record_id)
        except ValueError:
            print("✗ Invalid record ID.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def view_all_records(self):
        """View all borrowing records."""
        print("\n--- All Borrowing Records ---")
        records = self.borrowing_model.get_all_records()
        if not records:
            print("No borrowing records found.")
            return
        
        self._display_records_table(records)
    
    def view_member_history(self):
        """View borrowing history for a member."""
        print("\n--- Member Borrowing History ---")
        try:
            member_id = int(input("Enter member ID: ").strip())
            records = self.borrowing_model.get_member_borrowing_history(member_id)
            if not records:
                print(f"No borrowing history found for member ID {member_id}.")
                return
            
            self._display_records_table(records)
        except ValueError:
            print("✗ Invalid member ID.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def view_overdue_books(self):
        """View overdue books."""
        print("\n--- Overdue Books ---")
        records = self.borrowing_model.get_overdue_books()
        if not records:
            print("No overdue books found.")
            return
        
        self._display_records_table(records)
    
    def reports_menu(self):
        """Display reports menu."""
        while True:
            print("\n--- Reports ---")
            print("1. Library Statistics")
            print("2. Available Books")
            print("3. Active Members")
            print("4. Back to Main Menu")
            
            choice = input("Enter your choice: ").strip()
            
            if choice == "1":
                self.library_statistics()
            elif choice == "2":
                self.available_books()
            elif choice == "3":
                self.active_members()
            elif choice == "4":
                break
            else:
                print("✗ Invalid choice. Please try again.")
    
    def library_statistics(self):
        """Display library statistics."""
        print("\n--- Library Statistics ---")
        try:
            total_books = self.db.fetch_one("SELECT COUNT(*) as count FROM books")
            total_members = self.db.fetch_one("SELECT COUNT(*) as count FROM members WHERE is_active = 1")
            borrowed_books = self.db.fetch_one("SELECT COUNT(*) as count FROM borrowing_records WHERE status = 'borrowed'")
            overdue = self.db.fetch_one("SELECT COUNT(*) as count FROM borrowing_records WHERE status = 'borrowed' AND due_date < CURRENT_TIMESTAMP")
            
            print(f"Total Books in Library: {total_books['count']}")
            print(f"Active Members: {total_members['count']}")
            print(f"Currently Borrowed Books: {borrowed_books['count']}")
            print(f"Overdue Books: {overdue['count']}")
        except Exception as e:
            print(f"✗ Error retrieving statistics: {e}")
    
    def available_books(self):
        """Display available books."""
        print("\n--- Available Books ---")
        books = self.book_model.get_available_books()
        if not books:
            print("No available books found.")
            return
        
        self._display_books_table(books)
    
    def active_members(self):
        """Display active members."""
        print("\n--- Active Members ---")
        members = self.db.fetch_all("SELECT * FROM members WHERE is_active = 1 ORDER BY name")
        if not members:
            print("No active members found.")
            return
        
        self._display_members_table(members)
    
    def _display_books_table(self, books):
        """Display books in table format."""
        print(f"\n{'ID':<5} {'Title':<30} {'Author':<20} {'ISBN':<15} {'Year':<6} {'Available':<10}")
        print("-" * 90)
        for book in books:
            print(f"{book['book_id']:<5} {book['title'][:29]:<30} {book['author'][:19]:<20} {book['isbn']:<15} {book['publication_year'] or 'N/A':<6} {book['available_copies']:<10}")
    
    def _display_members_table(self, members):
        """Display members in table format."""
        print(f"\n{'ID':<5} {'Name':<25} {'Email':<30} {'Phone':<15} {'Active':<8}")
        print("-" * 85)
        for member in members:
            active = "Yes" if member['is_active'] else "No"
            print(f"{member['member_id']:<5} {member['name'][:24]:<25} {member['email'][:29]:<30} {member['phone'] or 'N/A':<15} {active:<8}")
    
    def _display_records_table(self, records):
        """Display borrowing records in table format."""
        print(f"\n{'ID':<5} {'Member':<20} {'Book':<25} {'Borrow Date':<12} {'Due Date':<12} {'Status':<10}")
        print("-" * 90)
        for record in records:
            borrow_date = record['borrow_date'][:10] if record['borrow_date'] else 'N/A'
            due_date = record['due_date'][:10] if record['due_date'] else 'N/A'
            print(f"{record['record_id']:<5} {record['name'][:19]:<20} {record['title'][:24]:<25} {borrow_date:<12} {due_date:<12} {record['status']:<10}")
    
    def run(self):
        """Run the CLI application."""
        try:
            while True:
                self.display_menu()
                choice = input("Enter your choice: ").strip()
                
                if choice == "1":
                    self.book_menu()
                elif choice == "2":
                    self.member_menu()
                elif choice == "3":
                    self.borrowing_menu()
                elif choice == "4":
                    self.reports_menu()
                elif choice == "5":
                    print("Thank you for using Library Management System. Goodbye!")
                    break
                else:
                    print("✗ Invalid choice. Please try again.")
        except KeyboardInterrupt:
            print("\n\nApplication interrupted by user.")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
        finally:
            self.db.disconnect()


def main():
    """Main entry point."""
    cli = LibraryManagementCLI()
    cli.run()


if __name__ == "__main__":
    main()
