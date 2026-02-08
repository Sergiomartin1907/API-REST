from fastapi import APIRouter, HTTPException
from app.repository.zapatillas_repo import ZapatillaRepository
from pydantic import BaseModel

router = APIRouter(prefix="/api/zapatillas")

class ZapatillaSchema(BaseModel):
    marca: str
    modelo: str
    talla: str
    color: str
    precio: float
    stock: int

@router.get("/{zapatilla_id}")
async def obtener(zapatilla_id: int):
    zapatilla = ZapatillaRepository.find_by_id(zapatilla_id)
    if not zapatilla:
        raise HTTPException(status_code=404, detail="No encontrada")
    return zapatilla

@router.post("/")
async def crear(zapatilla: ZapatillaSchema):
    ZapatillaRepository.insert(zapatilla)
    return {"mensaje": "Creada con éxito"}

@router.put("/{zapatilla_id}")
async def actualizar(zapatilla_id: int, zapatilla: ZapatillaSchema):
    filas = ZapatillaRepository.update(zapatilla_id, zapatilla)
    if filas == 0:
        raise HTTPException(status_code=404, detail="No encontrada")
    return {"mensaje": "Actualizada con éxito"}

@router.delete("/{zapatilla_id}")
async def eliminar(zapatilla_id: int):
    filas = ZapatillaRepository.delete(zapatilla_id)
    if filas == 0:
        raise HTTPException(status_code=404, detail="No encontrada")
    return {"mensaje": "Eliminada"}