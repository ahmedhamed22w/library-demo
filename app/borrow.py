def borrow(available, book):
    if book in available:
        available.remove(book)
        return True
    return False
