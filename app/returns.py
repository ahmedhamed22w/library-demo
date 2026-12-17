def return_book(available, book):
    """Return a borrowed book.

    Parameters
    ----------
    available : set
        Set of books that are currently available.
    book : any
        The book to return.

    Returns
    -------
    bool
        ``True`` if the book was successfully returned (it was previously
        borrowed), ``False`` if the book was already available.
    """
    if book in available:
        return False
    available.add(book)
    return True
