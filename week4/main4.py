from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Books API")


class BookCreate(BaseModel):
    """What the client must send to create or replace a book."""

    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=100)
    pages: int = Field(default=0, ge=0)


class BookOut(BookCreate):
    """What the API sends back: the same fields plus the id."""

    id: int


books: list[BookOut] = []
next_id = 1


def find_book(book_id: int) -> BookOut:
    for book in books:
        if book.id == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail=f"Book {book_id} not found"
    )


@app.get("/books", response_model=list[BookOut])
def list_books():
    return books


@app.get("/books/{book_id}", response_model=BookOut)
def get_book(book_id: int):
    return find_book(book_id)


@app.post(
    "/books",
    response_model=BookOut,
    status_code=status.HTTP_201_CREATED
)
def create_book(data: BookCreate):
    global next_id

    book = BookOut(id=next_id, **data.model_dump())
    books.append(book)
    next_id += 1

    return book


@app.put("/books/{book_id}", response_model=BookOut)
def replace_book(book_id: int, data: BookCreate):
    book = find_book(book_id)

    updated = BookOut(id=book.id, **data.model_dump())
    books[books.index(book)] = updated

    return updated


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int):
    books.remove(find_book(book_id))