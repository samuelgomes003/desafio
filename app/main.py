from fastapi import FastAPI
from .routes import clients, favorites
from .database import init_db

app = FastAPI(title="Favorite Books API")

app.include_router(clients.router)
app.include_router(favorites.router)

@app.on_event("startup")
async def startup():
    await init_db()

@app.get("/health")
async def health():
    return {"status": "ok"}
