-- Library Management System Database Schema
-- SQLite Database

-- Books Table
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    isbn TEXT UNIQUE NOT NULL,
    publication_year INTEGER,
    total_copies INTEGER NOT NULL DEFAULT 1,
    available_copies INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Members Table
CREATE TABLE IF NOT EXISTS members (
    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT,
    membership_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active INTEGER DEFAULT 1
);

-- Borrowing Records Table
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
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_books_isbn ON books(isbn);
CREATE INDEX IF NOT EXISTS idx_books_title ON books(title);
CREATE INDEX IF NOT EXISTS idx_members_email ON members(email);
CREATE INDEX IF NOT EXISTS idx_members_name ON members(name);
CREATE INDEX IF NOT EXISTS idx_borrowing_member ON borrowing_records(member_id);
CREATE INDEX IF NOT EXISTS idx_borrowing_book ON borrowing_records(book_id);
CREATE INDEX IF NOT EXISTS idx_borrowing_status ON borrowing_records(status);

-- Sample Data (optional - can be commented out)
-- INSERT INTO books (title, author, isbn, publication_year, total_copies, available_copies)
-- VALUES 
--     ('The Great Gatsby', 'F. Scott Fitzgerald', 'ISBN-001', 1925, 3, 3),
--     ('To Kill a Mockingbird', 'Harper Lee', 'ISBN-002', 1960, 2, 2),
--     ('1984', 'George Orwell', 'ISBN-003', 1949, 4, 4),
--     ('Pride and Prejudice', 'Jane Austen', 'ISBN-004', 1813, 2, 2),
--     ('The Catcher in the Rye', 'J.D. Salinger', 'ISBN-005', 1951, 3, 3);

-- INSERT INTO members (name, email, phone, is_active)
-- VALUES 
--     ('John Smith', 'john.smith@example.com', '555-0001', 1),
--     ('Jane Doe', 'jane.doe@example.com', '555-0002', 1),
--     ('Bob Johnson', 'bob.johnson@example.com', '555-0003', 1),
--     ('Alice Williams', 'alice.williams@example.com', '555-0004', 1);
