from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from fastapi import APIRouter
from app.services.usuario import UsuarioService
from app.repositories.usuario import UsuarioRepository

usuario_repository = UsuarioRepository()
usuario_service = UsuarioService(usuario_repository)

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

@router.post("/validar", response_model=UsuarioResponse)
def validar_usuario(usuario: UsuarioCreate)-> UsuarioResponse:
    return usuario_service.validar_usuario(usuario)