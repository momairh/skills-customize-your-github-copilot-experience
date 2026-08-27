"""Starter code for the FastAPI REST API assignment."""
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    # TODO: return a welcome message
    pass


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    # TODO: return item_id and q (if provided)
    pass


# TODO: define an Item Pydantic model with name (str) and price (float)


@app.post("/items", status_code=201)
def create_item():
    # TODO: accept an Item in the request body and return it
    pass


@app.get("/items/{item_id}/details")
def get_item_details(item_id: int):
    # TODO: return item details, or raise HTTPException(404) if not found
    pass
