from app.services.usuario import UsuarioService
from app.schemas.usuario import (
    UsuarioCreate,
    UsuarioResponse,
    PerfilUsuario
)
from app.repositories.usuario import UsuarioRepository

def test_validar_usuario_retorna_dados_corretos():
    # Arrange
    repository = UsuarioRepository()
    usuario_service = UsuarioService(repository)
    usuario = UsuarioCreate(
        nome="João da Silva",
        cpf="12345678901",
        email="joao.silva@example.com",
        telefone="41999999999",
        cidade="Curitiba",
        senha="SenhaSegura123",
        perfil=PerfilUsuario.MUSICO
    )
    # Act
    response = usuario_service.validar_usuario(usuario)

    # Assert
    assert isinstance(response, UsuarioResponse)
    assert response.id == 1
    assert response.nome == usuario.nome
    assert response.email == usuario.email
    assert response.cidade == usuario.cidade
    assert response.perfil == usuario.perfil
    
    dados = response.model_dump()

    assert "senha" not in dados
    assert "cpf" not in dados
    assert "telefone" not in dados


def test_cpf_ja_cadastrado():
    # Arrange
    repository = UsuarioRepository()
    cpf = "01234567890"
    repository.salvar(cpf)

    service = UsuarioService(repository)

    # Act
    resultado = service.cpf_ja_cadastrado(cpf)

    # Assert
    assert resultado is True


def test_cpf_nao_cadastrado():
    # Arrange
    repository = UsuarioRepository()
    cpf = "01234567890"

    service = UsuarioService(repository)

    # Act
    resultado = service.cpf_ja_cadastrado(cpf)
    # Assert
    assert resultado is False


    
     # python -m pytest -v