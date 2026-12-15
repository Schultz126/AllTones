from fastapi import FastAPI 
from app.Schemas.usuario import UsuarioCreate, UsuarioResponse


app = FastAPI(
    title="AllTones",
    description="API para gerenciamento de bandas, repertórios e ensaios.",
    version="0.1.0"
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/version")
def get_version():
    return { "application": app.title,
        "version": app.version}


@app.post("/usuarios/validar")
def criar_usuario(usuario: UsuarioCreate):
    # Aqui adicionar a lógica para salvar o usuário no banco de dados
    # Por enquanto, apenas retorna os dados recebidos como resposta
    return UsuarioResponse(
        id=1,  
        nome=usuario.nome,
        email=usuario.email,
        cidade=usuario.cidade,
        perfil=usuario.perfil
    )


# Rodar o projeto
# python -m uvicorn app.main:app --reload