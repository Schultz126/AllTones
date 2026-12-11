from enum import Enum
from typing import TypedDict


class PapelBanda(str, Enum):
    RESPONSAVEL = "RESPONSAVEL"
    CO_LIDER = "CO_LIDER"
    INTEGRANTE = "INTEGRANTE"


class VinculoBanda(TypedDict):
    usuario_id: int
    banda_id: int
    papel: PapelBanda


def pode_cadastrar_musica(
    usuario_id: int,
    banda_id: int,
    vinculos: list[VinculoBanda]
) -> bool:
    for vinculo in vinculos:
        if vinculo["usuario_id"] == usuario_id and vinculo["banda_id"] == banda_id:
            return vinculo["papel"] in [PapelBanda.RESPONSAVEL, PapelBanda.CO_LIDER]
    return False


if __name__ == "__main__":
    vinculos: list[VinculoBanda] = [
        {
            "usuario_id": 7,
            "banda_id": 10,
            "papel": PapelBanda.CO_LIDER
        },
        {
            "usuario_id": 7,
            "banda_id": 20,
            "papel": PapelBanda.INTEGRANTE
        },
        {
            "usuario_id": 8,
            "banda_id": 20,
            "papel": PapelBanda.RESPONSAVEL
        },
        {
            "usuario_id": 9,
            "banda_id": 10,
            "papel": PapelBanda.INTEGRANTE
        }
    ]

    print(pode_cadastrar_musica(7, 10, vinculos))
    print(pode_cadastrar_musica(7, 20, vinculos))
    print(pode_cadastrar_musica(8, 20, vinculos))
    print(pode_cadastrar_musica(9, 10, vinculos))
    print(pode_cadastrar_musica(7, 30, vinculos))
    print(pode_cadastrar_musica(99, 10, vinculos))