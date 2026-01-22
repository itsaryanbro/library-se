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
