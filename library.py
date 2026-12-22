class Book:
    def __init__(self, bookID, title, isAvailable=True):
        self.bookID = bookID
        self.title = title
        self.isAvailable = isAvailable

    def displayBookDetails(self):
        status = "Yes" if self.isAvailable else "No"
        print(f"""Book ID : {self.bookID}
Title : {self.title}
Available : {status}
""")

    def borrowBook(self):
        if self.isAvailable:
            self.isAvailable = False
            print(f"{self.title} is borrowed\n")
        else:
            print(f"{self.title} is not available\n")

    def returnBook(self):
        if not self.isAvailable:
            self.isAvailable = True
            print(f"{self.title} is returned\n")
        else:
            print(f"{self.title} is already in the library, check the book ID\n")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        if self.search_book(book.bookID) is None:
            self.books.append(book)
            print(f"{book.title} added to the library\n")
        else:
            print(f"A book with ID {book.bookID} is already in the library\n")

    def display_books(self):
        print("All books in the library:")
        for book in self.books:
            print(f"{book.bookID} : {book.title}")
        print()

    def search_book(self, book_id):
        for book in self.books:
            if book.bookID == book_id:
                return book
        return None



if __name__ == "__main__":
    # Test
    lib = Library()
    
    b1 = Book(1, "Python Basics")
    b2 = Book(2, "Learning Git")
    
    lib.add_book(b1)
    lib.add_book(b2)
    lib.add_book(Book(1, "Another Book"))  # rejected: same ID
    
    b1.borrowBook()
    b1.borrowBook()  # not available
    b1.returnBook()
    
    lib.display_books()
    
    found = lib.search_book(2)
    if found:
        found.displayBookDetails()
    else:
        print("Not found")