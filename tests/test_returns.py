import pytest
from app.returns import return_book

# Test returning a borrowed book

def test_return_book_success():
    available = {"Book A", "Book B"}
    borrowed = "Book C"
    assert return_book(available, borrowed) is True
    assert "Book C" in available

# Test returning a book that is already available

def test_return_book_already_available():
    available = {"Book A", "Book B"}
    assert return_book(available, "Book A") is False
    assert available == {"Book A", "Book B"}
