from fastapi.testclient import TestClient
from app.main import app
import pytest

client = TestClient(app)


@pytest.fixture
def usuario_valido():
    return {
        "nome": "Lucas Silva",
        "email": "lucas@example.com",
        "cpf": "01234567890",
        "telefone": "42999999999",
        "cidade": "Curitiba",
        "senha": "SenhaTeste123",
        "perfil": "MUSICO"
    }


def test_validar_usuario_com_dados_validos(usuario_valido):
    # Arrange
    url = "/usuarios/validar"

    # Act
    response = client.post(url, json=usuario_valido)

    # Assert
    assert response.status_code == 200
    assert response.json() == { 
        "id": 1,  
        "nome": usuario_valido["nome"],
        "email": usuario_valido["email"],
        "cidade": usuario_valido["cidade"],
        "perfil": usuario_valido["perfil"]
    }


@pytest.mark.parametrize(
    "campo, valor",
    [
        ("cpf", "12345"),
        ("email", "email_invalido"),
        ("senha", "123"),
        ("perfil", "ADMIN"),
        ("telefone", "abc"),
        ("cidade", "A")
    ]
)
def test_validar_usuario_com_dados_invalidos(
    usuario_valido, campo, valor
):
    # Arrange
    url = "/usuarios/validar"
   
    # Act
    response = client.post(url, json={**usuario_valido, campo: valor})
    
    # Assert
    assert response.status_code == 422

    erros = response.json()["detail"]
    
    assert any(
    erro["loc"] == ["body", campo]
    for erro in erros
)

def test_health_check():
    # Arrange
    url = "/health"

    # Act
    response = client.get(url)

    # Assert
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_version():
    # Arrange
    url = "/version"
    
    # Act
    response = client.get(url)
    
    # Assert
    assert response.status_code == 200
    assert response.json() == {"application": app.title,
        "version": app.version}


    # python -m pytest tests -v