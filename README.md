# Library Management System

A comprehensive command-line application for managing library operations including books, members, and borrowing records. Built with Python and SQLite, this system provides full CRUD operations and complete borrowing workflow management.

## Features

### Book Management
- **Add Books**: Register new books with title, author, ISBN, publication year, and copy count
- **View All Books**: Display complete inventory with availability status
- **Search Books**: Find books by title, author, or ISBN
- **Update Books**: Modify book information and copy counts
- **Delete Books**: Remove books from the system
- **Track Availability**: Monitor available and total copies for each book

### Member Management
- **Add Members**: Register new library members with contact information
- **View All Members**: Display all registered members
- **Search Members**: Find members by name or email
- **Update Members**: Modify member information
- **Delete Members**: Remove members from the system
- **Deactivate Members**: Temporarily disable member accounts while keeping records

### Borrowing Management
- **Borrow Books**: Record book borrowing transactions with automatic due dates
- **Return Books**: Process book returns and update availability
- **Track Borrowing History**: View complete borrowing history for each member
- **Identify Overdue Books**: Generate reports of books past their due dates
- **Automatic Copy Management**: System automatically adjusts available copies

### Reports
- **Library Statistics**: View total books, active members, borrowed books, and overdue items
- **Available Books**: List all books currently available for borrowing
- **Active Members**: Display all active library members

## System Architecture

### Database Schema

#### Books Table
- `book_id`: Unique identifier (Primary Key)
- `title`: Book title
- `author`: Author name
- `isbn`: ISBN (Unique)
- `publication_year`: Year of publication
- `total_copies`: Total copies in library
- `available_copies`: Currently available copies
- `created_at`: Timestamp of record creation

#### Members Table
- `member_id`: Unique identifier (Primary Key)
- `name`: Member name
- `email`: Email address (Unique)
- `phone`: Phone number
- `membership_date`: Date member joined
- `is_active`: Active status (1 = active, 0 = inactive)

#### Borrowing Records Table
- `record_id`: Unique identifier (Primary Key)
- `member_id`: Reference to member (Foreign Key)
- `book_id`: Reference to book (Foreign Key)
- `borrow_date`: Date book was borrowed
- `due_date`: Date book is due
- `return_date`: Date book was returned (NULL if not returned)
- `status`: 'borrowed' or 'returned'

## Installation

### Prerequisites
- Python 3.7 or higher
- SQLite3 (included with Python)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/library-management-system-2.git
cd library-management-system-2
```

2. No additional dependencies required - all modules use Python standard library

3. Run the application:
```bash
python3 cli.py
```

## Usage

### Starting the Application

```bash
python3 cli.py
```

The application will display an interactive menu with the following options:

```
==================================================
📚 LIBRARY MANAGEMENT SYSTEM
==================================================
1. Book Management
2. Member Management
3. Borrowing Management
4. Reports
5. Exit
==================================================
```

### Book Management Menu

```
--- Book Management ---
1. Add Book
2. View All Books
3. Search Books
4. Update Book
5. Delete Book
6. Back to Main Menu
```

**Example: Adding a Book**
```
Enter book title: The Great Gatsby
Enter author name: F. Scott Fitzgerald
Enter ISBN: 978-0743273565
Enter publication year (optional): 1925
Enter number of copies (default: 1): 3
✓ Book added successfully (ID: 1)
```

### Member Management Menu

```
--- Member Management ---
1. Add Member
2. View All Members
3. Search Members
4. Update Member
5. Delete Member
6. Deactivate Member
7. Back to Main Menu
```

**Example: Adding a Member**
```
Enter member name: John Smith
Enter email address: john.smith@example.com
Enter phone number (optional): 555-0001
✓ Member added successfully (ID: 1)
```

### Borrowing Management Menu

```
--- Borrowing Management ---
1. Borrow Book
2. Return Book
3. View All Borrowing Records
4. View Member Borrowing History
5. View Overdue Books
6. Back to Main Menu
```

**Example: Borrowing a Book**
```
Enter member ID: 1
Enter book ID: 1
Number of days to borrow (default: 14): 14
✓ Book borrowed successfully (Record ID: 1)
```

**Example: Returning a Book**
```
Enter borrowing record ID: 1
✓ Book returned successfully (Record ID: 1)
```

### Reports Menu

```
--- Reports ---
1. Library Statistics
2. Available Books
3. Active Members
4. Back to Main Menu
```

## Testing

The system includes comprehensive unit tests covering all CRUD operations.

### Run All Tests

```bash
python3 test_library.py
```

### Test Coverage

- **Database Tests**: Connection and schema initialization
- **Book Model Tests**: Add, retrieve, search, update, delete operations
- **Member Model Tests**: Add, retrieve, search, update, delete, deactivate operations
- **Borrowing Model Tests**: Borrow, return, history, overdue tracking
- **Integration Tests**: Complete workflows and data consistency

### Sample Test Output

```
test_add_book (test_library.TestBookModel) ... ok
test_add_member (test_library.TestMemberModel) ... ok
test_borrow_book (test_library.TestBorrowingModel) ... ok
test_complete_borrowing_workflow (test_library.TestIntegration) ... ok
...
Ran 25 tests in 0.234s
OK
```

## Database Initialization

The system automatically creates the database schema on first run. To manually initialize the database using the SQL script:

```bash
sqlite3 library.db < schema.sql
```

## File Structure

```
library-management-system-2/
├── cli.py                 # Command-line interface
├── database.py            # Database connection and operations
├── models.py              # Data models (Book, Member, BorrowingRecord)
├── test_library.py        # Unit tests
├── schema.sql             # Database schema
├── README.md              # This file
├── library.db             # SQLite database (created on first run)
└── .gitignore             # Git ignore file
```

## Key Functions

### Database Module (`database.py`)
- `Database.connect()`: Establish database connection
- `Database.disconnect()`: Close database connection
- `Database.execute()`: Execute INSERT/UPDATE/DELETE queries
- `Database.fetch_one()`: Retrieve single record
- `Database.fetch_all()`: Retrieve multiple records

### Book Model (`models.py`)
- `Book.add_book()`: Add new book
- `Book.get_book()`: Retrieve book by ID
- `Book.get_all_books()`: Get all books
- `Book.search_books()`: Search by title/author/ISBN
- `Book.update_book()`: Update book information
- `Book.delete_book()`: Delete book
- `Book.get_available_books()`: Get books with available copies

### Member Model (`models.py`)
- `Member.add_member()`: Add new member
- `Member.get_member()`: Retrieve member by ID
- `Member.get_all_members()`: Get all members
- `Member.search_members()`: Search by name/email
- `Member.update_member()`: Update member information
- `Member.delete_member()`: Delete member
- `Member.deactivate_member()`: Deactivate member

### Borrowing Record Model (`models.py`)
- `BorrowingRecord.borrow_book()`: Record book borrowing
- `BorrowingRecord.return_book()`: Record book return
- `BorrowingRecord.get_record()`: Retrieve record by ID
- `BorrowingRecord.get_all_records()`: Get all records
- `BorrowingRecord.get_member_borrowing_history()`: Get member's history
- `BorrowingRecord.get_overdue_books()`: Get overdue books

## Error Handling

The system includes comprehensive error handling:
- **Database Errors**: Caught and reported with descriptive messages
- **Validation Errors**: Input validation for all user entries
- **Foreign Key Constraints**: Ensures referential integrity
- **Duplicate Prevention**: ISBN and email uniqueness enforced
- **User Feedback**: Clear success/error messages with visual indicators (✓/✗)

## Data Validation

- **Required Fields**: Title, author, ISBN for books; name, email for members
- **Unique Constraints**: ISBN and email must be unique
- **Active Status**: Only active members can borrow books
- **Availability Check**: Books must have available copies to be borrowed
- **Status Tracking**: Borrowing records track status (borrowed/returned)

## Performance Considerations

- **Indexes**: Database includes indexes on frequently searched fields
- **Query Optimization**: Efficient SQL queries with proper joins
- **Connection Management**: Single persistent connection per session
- **Transaction Support**: Automatic commit after each operation

## Future Enhancements

- **Fine Calculation**: Automatic fine calculation for overdue books
- **Reservation System**: Allow members to reserve books
- **Email Notifications**: Send reminders for due dates
- **Advanced Reporting**: Generate PDF reports
- **User Authentication**: Add login system for librarians
- **Web Interface**: Build web-based GUI
- **Export Functionality**: Export data to CSV/Excel

## Troubleshooting

### Database Lock Error
If you encounter "database is locked" error, ensure only one instance of the application is running.

### Duplicate ISBN Error
Each book must have a unique ISBN. Use a different ISBN or update the existing book.

### Member Not Found
Verify the member ID exists and is active. Use the search function to find member IDs.

### Cannot Borrow Book
Ensure:
- Member exists and is active
- Book exists and has available copies
- Member is not already borrowing the maximum allowed books

## License

This project is provided as-is for educational purposes.

## Author

Library Management System - Workplace Practice Project

## Contact

For issues or questions, please refer to the project documentation or contact the development team.

---

**Last Updated**: June 2026
**Version**: 1.0
**Status**: Production Ready
