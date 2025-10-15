from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from . import models
from .utils import clean_cpf
from typing import Optional

async def get_client(db: AsyncSession, client_id: int) -> Optional[models.Client]:
    q = await db.execute(select(models.Client).where(models.Client.id == client_id))
    return q.scalars().first()

async def get_client_by_email(db: AsyncSession, email: str) -> Optional[models.Client]:
    q = await db.execute(select(models.Client).where(models.Client.email == email))
    return q.scalars().first()

async def create_client(db: AsyncSession, name: str, cpf: str, email: str) -> models.Client:
    cpf = clean_cpf(cpf)
    client = models.Client(name=name, cpf=cpf, email=email)
    db.add(client)
    await db.commit()
    await db.refresh(client)
    return client

async def delete_client(db: AsyncSession, client: models.Client):
    await db.delete(client)
    await db.commit()

async def add_favorite(db: AsyncSession, client: models.Client, isbn: str, book_info: dict) -> models.Favorite:
    fav = models.Favorite(client_id=client.id, isbn=isbn, title=book_info.get('title'), authors=book_info.get('authors'), published_year=book_info.get('published_year'))
    db.add(fav)
    await db.commit()
    await db.refresh(fav)
    return fav

async def get_favorite(db: AsyncSession, client: models.Client, isbn: str) -> Optional[models.Favorite]:
    q = await db.execute(select(models.Favorite).where(models.Favorite.client_id == client.id, models.Favorite.isbn == isbn))
    return q.scalars().first()

async def remove_favorite(db: AsyncSession, fav: models.Favorite):
    await db.delete(fav)
    await db.commit()

async def list_favorites(db: AsyncSession, client: models.Client):
    q = await db.execute(select(models.Favorite).where(models.Favorite.client_id == client.id))
    return q.scalars().all()
