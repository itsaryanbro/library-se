# src/library.py

class Library:
    def __init__(self):
        # Store books as a dictionary {book_id: {title, author, status}}
        self.books = {}

    def add_book(self, book_id: str, title: str, author: str):
        if book_id in self.books:
            raise ValueError(f"Book ID '{book_id}' already exists.")
        self.books[book_id] = {
            "title": title,
            "author": author,
            "status": "Available"
        }

    def get_book(self, book_id: str):
        return self.books.get(book_id, None)
