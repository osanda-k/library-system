from fastapi import FastAPI
from library import Library, Book

app = FastAPI()
lib = Library()
lib.add_book(Book(1, "Python Basics"))

@app.get("/books")
def get_books():
    return lib.books