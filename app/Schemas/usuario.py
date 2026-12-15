from enum import Enum
from pydantic import BaseModel, EmailStr, Field


class PerfilUsuario(str, Enum):
    MUSICO = "MUSICO"
    CONTRATANTE = "CONTRATANTE"


class UsuarioCreate(BaseModel):
    nome: str = Field(min_length=3, max_length=100)
    email: EmailStr
    cpf: str = Field(pattern=r"^[0-9]{11}$")
    telefone: str = Field(pattern=r"^[0-9]{10,11}$")
    cidade: str = Field(min_length=2, max_length=100)
    senha: str = Field(min_length=8)
    perfil: PerfilUsuario


class UsuarioResponse(BaseModel):
    id: int = Field(ge=1)
    nome: str = Field(min_length=3, max_length=100)
    email: EmailStr
    cidade: str = Field(min_length=2, max_length=100)
    perfil: PerfilUsuario

