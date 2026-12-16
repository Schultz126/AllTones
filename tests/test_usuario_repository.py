import pytest

from app.repositories.usuario import UsuarioRepository


@pytest.fixture
def repository()-> UsuarioRepository:
    return UsuarioRepository()


def test_repository_inicia_vazio(repository):
    # Arrange
    # Act
    resultado = repository.listar()

    # Assert
    assert resultado == []


def test_salvar_cpf(repository):
    # Arrange
    cpf = "01234567890"

    # Act
    repository.salvar(cpf)

    # Assert
    assert repository.listar() == [cpf]


def test_cpf_inexistente(repository):
    # Arrange
    repository.salvar("01234567890")

    # Act
    resultado = repository.cpf_existe("09876543210")

    # Assert
    assert resultado is False


def test_instancias_independentes():
    # Arrange
    repo1 = UsuarioRepository()
    repo2 = UsuarioRepository()
    cpf = "01234567890"

    # Act
    repo1.salvar(cpf)

    # Assert
    assert repo1.listar() == [cpf]
    assert repo2.listar() == []



def test_listar_retorna_copia(repository):
    # Arrange
    repository.salvar("01234567890")

    # Act
    resultado = repository.listar()
    resultado.append("09876543210")  # Modificando a lista retornada

    # Assert
    assert repository.listar() == ["01234567890"]  # A lista interna não deve ser afetada


# python -m pytest -v