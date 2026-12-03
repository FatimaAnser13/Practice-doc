from fastapi import FastAPI, HTTPException

app = FastAPI()

books = [
    {"id": 1, "title": "Clean Code", "author": "Robert C. Martin"},
    {"id": 2, "title": "Fluent Python", "author": "Luciano Ramalho"},
    {"id": 3, "title": "Base Java", "author": "Matheus Almas"},
]

# POST - Add a new book
@app.post("/books", status_code=201)
def create_book(book: dict):
    books.append(book)
    return book


# PUT - Update an existing book
@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: dict):
    for book in books:
        if book["id"] == book_id:
            book["title"] = updated_book["title"]
            book["author"] = updated_book["author"]
            return book

    raise HTTPException(status_code=404, detail="Book not found")