from fastapi import FastAPI

app = FastAPI()
@app.get("/movie")
def movie(genre:str, limit:int=5):
    return {"Genre": genre, "Limit": limit}