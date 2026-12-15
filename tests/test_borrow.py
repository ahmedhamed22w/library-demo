import pytest
from app.borrow import borrow

def test_borrow():
    books = {"1984", "Brave New World"}
    assert borrow(books, "1984") is True
    assert borrow(books, "1984") is False
    assert borrow(books, "Unknown") is False
