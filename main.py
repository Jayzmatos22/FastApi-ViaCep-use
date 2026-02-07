from fastapi import FastAPI

from api.adressApi import router as address_router

app = FastAPI()


app.include_router(address_router)

@app.get("/")
async def root():
    return {"status": "Servidor Online e Pronto!"}