# tests/test_library.py
import unittest
from src.library import Library

class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library()

    # Sprint-1 Tests
    def test_add_book_success(self):
        self.library.add_book("B001", "Python Basics", "Alice")
        book = self.library.get_book("B001")
        self.assertIsNotNone(book)
        self.assertEqual(book["title"], "Python Basics")
        self.assertEqual(book["author"], "Alice")

    def test_add_book_duplicate_id(self):
        self.library.add_book("B001", "Python Basics", "Alice")
        with self.assertRaises(ValueError):
            self.library.add_book("B001", "Advanced Python", "Bob")

if __name__ == "__main__":
    unittest.main()
# tests/test_library.py (add Sprint-2 tests)
    def test_borrow_available_book(self):
        self.library.add_book("B002", "Data Science", "Bob")
        self.library.borrow_book("B002")
        self.assertEqual(self.library.get_book("B002")["status"], "Borrowed")

    def test_borrow_unavailable_book(self):
        self.library.add_book("B003", "AI Basics", "Carol")
        self.library.borrow_book("B003")
        with self.assertRaises(ValueError):
            self.library.borrow_book("B003")

    def test_return_book(self):
        self.library.add_book("B004", "ML Intro", "Dave")
        self.library.borrow_book("B004")
        self.library.return_book("B004")
        self.assertEqual(self.library.get_book("B004")["status"], "Available")
