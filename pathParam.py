from fastapi import FastAPI

app = FastAPI()
@app.get("/number/{square}")
def pathparm(square: int):
    result = square ** 2
    return {f"Answer: {result}"}

@app.get("/query")
def queryparm(name: str = None, course: str=None):
    return {"Name": name, "Course":course}