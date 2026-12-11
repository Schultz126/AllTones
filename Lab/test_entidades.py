from entidades import VinculoBanda
from permissoes import PapelBanda
from excecoes import BandasDiferentesError, PermissaoNegadaError, PromocaoInvalidaError
import pytest


@pytest.fixture
def responsavel():
    return VinculoBanda(1, 10, PapelBanda.RESPONSAVEL)


@pytest.fixture
def co_lider():
    return VinculoBanda(2, 10, PapelBanda.CO_LIDER)


@pytest.fixture
def integrante():
    return VinculoBanda(3, 10, PapelBanda.INTEGRANTE)



def test_responsavel_pode_promover_integrante(responsavel, integrante):

    # Act
    integrante.promover_integrante(responsavel)
    

    # Assert
    assert integrante.papel == PapelBanda.CO_LIDER



def test_co_lider_nao_pode_promover_integrante(co_lider, integrante):
   
    # Act & Assert
    with pytest.raises(PermissaoNegadaError):
        integrante.promover_integrante(co_lider)

    assert integrante.papel == PapelBanda.INTEGRANTE 


def test_responsavel_nao_pode_promover_integrante_de_outra_banda(responsavel):
    # Arrange
    outro_integrante = VinculoBanda(4, 20, PapelBanda.INTEGRANTE)

    # Act & Assert
    with pytest.raises(BandasDiferentesError):
        outro_integrante.promover_integrante(responsavel)

    assert outro_integrante.papel == PapelBanda.INTEGRANTE


def test_responsavel_nao_pode_promover_co_lider(responsavel, co_lider):
    # Act & Assert
    with pytest.raises(PromocaoInvalidaError):
        co_lider.promover_integrante(responsavel)

    assert co_lider.papel == PapelBanda.CO_LIDER


@pytest.mark.parametrize(
    "papel, esperado",
    [
        (PapelBanda.RESPONSAVEL, True),
        (PapelBanda.CO_LIDER, True),
        (PapelBanda.INTEGRANTE, False),
    ]
)
def test_pode_cadastrar_musica(papel, esperado):
    # Arrange
    vinculo = VinculoBanda(1, 10, papel)

    # Act
    resultado = vinculo.pode_cadastrar_musica()

    # Assert
    assert resultado == esperado

 # python -m pytest Lab/test_entidades.py -v