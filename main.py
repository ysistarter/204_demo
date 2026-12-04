from fastapi import FastAPI

app = FastAPI()

def add(a, b):
    return a + b


def calculate_total(calculator, a, b):
    return calculator.add(a, b)



@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
