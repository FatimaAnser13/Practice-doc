from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Clean Code", "author": "Robert C. Martin"},
    {"id": 2, "title": "Fluent Python", "author": "Luciano Ramalho"},
]

@app.get("/") #Decorator
def home():
    return {"message": "Welcome to the Books API"}

@app.get("/books")
def list_books(author: str | None = None, limit: int = 10):
    """List books. Optional query parameters: ?author=...&limit=..."""
    result = books

    if author:
        result = [b for b in books if author.lower() in b["author"].lower()]

    return result[:limit]

@app.get("/books/{book_id}")
def get_book(book_id: int):
    """Get one book by its id (a path parameter)."""
    for book in books:
        if book["id"] == book_id:
            return book

    return {"error": "Book not found"}