from fastapi import FastAPI, HTTPException
from library import Library, Book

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