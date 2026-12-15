def borrow(available, book):
    if book in available:
        available.remove(book)
        return True
    return False

def return_book(available, book):
    if book in available:
        return False
    available.add(book)
    return True
