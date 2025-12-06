from fastapi import FastAPI, Path, HTTPException
import json

app = FastAPI()

def load_data():
    with open("books.json","r") as f:
        data = json.load(f)
    return data

# data = load_data()
# print(data)
@app.get("/books")
def get_books():
    data = load_data()
    return {"Books": data}

@app.get("/view/{book_id}")
def get_id(book_id: str=Path(description="Enter the Books ID", example=[1,2,3])):
    data = load_data()
    if book_id in data:
        return {"Book": data[book_id]}
    raise HTTPException(status_code=400,detail="Error: Enter a valid Book ID")