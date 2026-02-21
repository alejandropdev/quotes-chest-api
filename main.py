# Punto de entrada de la aplicacion
from fastapi import FastAPI, Depends
from database import SessionLocal
from auth import verify_api_key
from routers import quotes, books, users, analytics

app = FastAPI()

# Registrar los routers / secciones de la API
app.include_router(quotes.router, dependencies=[Depends(verify_api_key)])
app.include_router(books.router, dependencies=[Depends(verify_api_key)])
app.include_router(users.router, dependencies=[Depends(verify_api_key)])
app.include_router(analytics.router, dependencies=[Depends(verify_api_key)])
