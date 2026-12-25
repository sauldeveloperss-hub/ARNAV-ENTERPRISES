from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent
INDEX_HTML = BASE_DIR / "templates" / "index.html"
GOOGLE_VERIFICATION_HTML = BASE_DIR / "static" / "google5cabef8323ec5d82.html"

app = FastAPI(
    title="ARNAV ENTERPRISES API",
    description="FastAPI application serving the ARNAV ENTERPRISES main page and API endpoints",
    version="0.1.0",
)


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


@app.get("/", response_class=FileResponse)
def read_root() -> FileResponse:
    return FileResponse(INDEX_HTML, media_type="text/html")


@app.get("/google5cabef8323ec5d82.html", response_class=FileResponse, include_in_schema=False)
def google_site_verification() -> FileResponse:
    return FileResponse(GOOGLE_VERIFICATION_HTML, media_type="text/html")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/items/")
def create_item(item: Item) -> Item:
    return item
