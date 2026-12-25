from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="FastAPI App",
    description="Starter FastAPI application",
    version="0.1.0",
)


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Welcome to FastAPI"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/items/")
def create_item(item: Item) -> Item:
    return item
