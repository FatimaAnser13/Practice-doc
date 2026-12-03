from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Welcome to the Books API"}


@app.get("/home")
def home():
    return FileResponse("book.jpg")


@app.get("/book")
def home():
    return FileResponse("book.jpg")