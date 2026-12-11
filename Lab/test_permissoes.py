from permissoes import PapelBanda, pode_cadastrar_musica


def test_co_lider_pode_cadastrar_musica():
    # Arrange - Preparar
    vinculos = [
        {
            "usuario_id": 7,
            "banda_id": 10,
            "papel": PapelBanda.CO_LIDER
        }
    ]

    # Act - Executar
    resultado = pode_cadastrar_musica(7, 10, vinculos)

    # Assert - Verificar
    assert resultado is True


def test_responsavel_pode_cadastrar_musica():
    # Arrange - Preparar
    vinculos = [
        {
            "usuario_id": 8,
            "banda_id": 10,
            "papel": PapelBanda.RESPONSAVEL
        }
    ]

    # Act - Executar
    resultado = pode_cadastrar_musica(8, 10, vinculos)

    # Assert - Verificar
    assert resultado is True


def test_integrante_nao_pode_cadastrar_musica():
    # Arrange - Preparar
    vinculos = [
        {
            "usuario_id": 6,
            "banda_id": 10,
            "papel": PapelBanda.INTEGRANTE
        }
    ]

    # Act - Executar
    resultado = pode_cadastrar_musica(6, 10, vinculos)

    # Assert - Verificar
    assert resultado is False


def test_usuario_sem_vinculo_nao_pode_cadastrar_musica():
    # Arrange - Preparar
    vinculos = [
        {
            "usuario_id": 5,
            "banda_id": 10,
            "papel": PapelBanda.CO_LIDER
        }
    ]

    # Act - Executar
    resultado = pode_cadastrar_musica(1, 10, vinculos)

    # Assert - Verificar
    assert resultado is False



def test_co_lider_de_outra_banda_nao_pode_cadastrar_musica():
    # Arrange - Preparar
    vinculos = [
        {
            "usuario_id": 4,
            "banda_id": 10,
            "papel": PapelBanda.CO_LIDER
        }
    ]

    # Act - Executar
    resultado = pode_cadastrar_musica(4, 20, vinculos)

    # Assert - Verificar
    assert resultado is False


def test_lista_vazia_nao_pode_cadastrar_musica():
    # Arrange - Preparar
    vinculos = [
        
    ]

    # Act - Executar
    resultado = pode_cadastrar_musica(7, 10, vinculos)

    # Assert - Verificar
    assert resultado is False


def test_convidado_nao_pode_cadastrar_musica():
    # Arrange - Preparar
    vinculos = [
        {
            "usuario_id": 10,
            "banda_id": 10,
            "papel": "CONVIDADO"
        }
    ]

    # Act - Executar
    resultado = pode_cadastrar_musica(10, 10, vinculos)

    # Assert - Verificar
    assert resultado is False


    # python -m pytest Lab -v