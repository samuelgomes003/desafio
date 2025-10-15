from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from .. import crud, config
import httpx

router = APIRouter(prefix="/clients/{client_id}/favorites", tags=["favorites"])

async def fetch_book(isbn: str) -> dict:
    url = f"{config.settings.BRASILAPI_URL}/{isbn}"
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url)
        if resp.status_code == 200:
            data = resp.json()
            return {
                'isbn': data.get('isbn'),
                'title': data.get('title'),
                'authors': ', '.join(data.get('authors') or []) if isinstance(data.get('authors'), list) else data.get('authors'),
                'published_year': data.get('publicationDate') or data.get('published') or None
            }
        raise HTTPException(status_code=422, detail='Livro não encontrado')

@router.post("/{isbn}")
async def add_fav(client_id: int, isbn: str, db: AsyncSession = Depends(get_db)):
    client = await crud.get_client(db, client_id)
    if not client:
        raise HTTPException(status_code=404, detail='Cliente não encontrado')
    existing = await crud.get_favorite(db, client, isbn)
    if existing:
        raise HTTPException(status_code=409, detail='ISBN já nos favoritos')
    book = await fetch_book(isbn)
    fav = await crud.add_favorite(db, client, isbn, book)
    return fav

@router.get("/")
async def list_favs(client_id: int, db: AsyncSession = Depends(get_db)):
    client = await crud.get_client(db, client_id)
    if not client:
        raise HTTPException(status_code=404, detail='Cliente não encontrado')
    return await crud.list_favorites(db, client)
