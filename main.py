from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.repository.zapatillas_repo import ZapatillaRepository
from app.controllers.zapatillas_controller import router as zapatillas_router  # ← LÍNEA NUEVA

app = FastAPI(title="Mi API de Zapatillas")

# Montar archivos estáticos y plantillas
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# Incluir las rutas del API REST
app.include_router(zapatillas_router)  # ← LÍNEA NUEVA

@app.get("/")
async def home(request: Request):
    # Usamos el repositorio para traer los datos
    datos = ZapatillaRepository.get_all()
    return templates.TemplateResponse("pages/index.html", {"request": request, "zapatillas": datos})