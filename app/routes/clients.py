from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from .. import schemas, crud
from ..database import get_db
from ..utils import valid_cpf

router = APIRouter(prefix="/clients", tags=["clients"])

@router.post("/", response_model=schemas.ClientRead)
async def create_client(payload: schemas.ClientCreate, db: AsyncSession = Depends(get_db)):
    if not valid_cpf(payload.cpf):
        raise HTTPException(status_code=422, detail="CPF inválido")
    exists = await crud.get_client_by_email(db, payload.email)
    if exists:
        raise HTTPException(status_code=409, detail="Email já cadastrado")
    client = await crud.create_client(db, payload.name, payload.cpf, payload.email)
    return client

@router.get("/{client_id}", response_model=schemas.ClientRead)
async def read_client(client_id: int, db: AsyncSession = Depends(get_db)):
    client = await crud.get_client(db, client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return client

@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_client(client_id: int, db: AsyncSession = Depends(get_db)):
    client = await crud.get_client(db, client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    await crud.delete_client(db, client)
    return None
