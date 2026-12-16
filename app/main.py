from fastapi import FastAPI 
from app.api.routes.usuarios import router


app = FastAPI(
    title="AllTones",
    description="API para gerenciamento de bandas, repertórios e ensaios.",
    version="0.1.0"
)

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/version")
def get_version():
    return { "application": app.title,
        "version": app.version}





# Rodar o projeto
# cd .\AllTones
# python -m uvicorn app.main:app --reload