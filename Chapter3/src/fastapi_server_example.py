from typing import List, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(
    title="MCP Chapter3 FastAPI Example",
    version="0.1.0",
    description="Simple FastAPI server with in-memory CRUD endpoints for demonstration.",
)


class Item(BaseModel):
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    price: float


# In-memory storage for demo purposes only (not for production)
_items: List[Item] = []
_next_id: int = 1


@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI (Chapter3 example)"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/items", response_model=List[Item])
def list_items():
    return _items


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    for item in _items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@app.post("/items", response_model=Item, status_code=201)
def create_item(item: Item):
    global _next_id
    item.id = _next_id
    _next_id += 1
    _items.append(item)
    return item


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, updated: Item):
    for idx, item in enumerate(_items):
        if item.id == item_id:
            _items[idx] = Item(id=item_id, name=updated.name, description=updated.description, price=updated.price)
            return _items[idx]
    raise HTTPException(status_code=404, detail="Item not found")


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    for idx, item in enumerate(_items):
        if item.id == item_id:
            _items.pop(idx)
            return
    raise HTTPException(status_code=404, detail="Item not found")


if __name__ == "__main__":
    import os
    try:
        import uvicorn  # type: ignore
    except Exception as e:
        raise SystemExit(
            "uvicorn is required to run this script directly. Install it with:\n"
            "  uv pip install \"uvicorn[standard]\"\n"
            "or\n"
            "  pip install \"uvicorn[standard]\""
        ) from e

    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    reload = os.environ.get("RELOAD", "true").lower() in {"1", "true", "yes"}

    # Run server
    uvicorn.run("fastapi_server_example:app", host=host, port=port, reload=reload, factory=False)
