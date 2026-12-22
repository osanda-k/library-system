from fastapi import FastAPI, HTTPException
from library import Library, Book
from pydantic import BaseModel

app = FastAPI()
lib = Library()
lib.add_book(Book(1, "Python Basics"))

@app.get("/books")
def get_books():
    return lib.books

@app.get("/books/{book_id}")
def get_book(book_id: int):
    book = lib.search_book(book_id)
    if book is None:
        raise HTTPException(404, "Book not found")
    return book

class NewBook(BaseModel):
    bookID: int
    title: str

@app.post("/books", status_code=201)
def add_book(data: NewBook):
    if lib.search_book(data.bookID) is not None:
        raise HTTPException(409, "Book ID already exists")
    book = Book(data.bookID, data.title)
    lib.add_book(book)
    return book

@app.post("/books/{book_id}/borrow")
def borrow_book(book_id: int):
    book = lib.search_book(book_id)         # find the book
    if book is None:                        # no such book
        raise HTTPException(404, "Book not found")
    if not book.isAvailable:                # someone has it
        raise HTTPException(409, "Book is already borrowed")
    book.borrowBook()                       # mark it borrowed
    return book                             # send it back