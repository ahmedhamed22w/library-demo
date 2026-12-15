import pytest
from app.borrow import borrow, return_book

def test_borrow():
    books = {"1984", "Brave New World"}
    assert borrow(books, "1984") is True
    assert borrow(books, "1984") is False
    assert borrow(books, "Unknown") is False

def test_return():
    books = {"1984", "Brave New World"}
    assert borrow(books, "1984") is True
    assert return_book(books, "1984") is True
    assert return_book(books, "1984") is False
    assert borrow(books, "1984") is True
    assert borrow(books, "1984") is False

def test_return_unknown():
    books = {"1984", "Brave New World"}
    assert return_book(books, "Unknown") is True
    assert "Unknown" in books
