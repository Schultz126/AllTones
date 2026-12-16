from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.repositories.usuario import UsuarioRepository

class UsuarioService:
    def __init__(self, repository: UsuarioRepository) -> None:
        self._repository = repository

    def cpf_ja_cadastrado(self, cpf: str) -> bool:
        return self._repository.cpf_existe(cpf)


    def validar_usuario(self, usuario: UsuarioCreate) -> UsuarioResponse:
        # Aqui você pode adicionar a lógica de validação do usuário
        # Por enquanto, apenas retorna os dados recebidos como resposta
        return UsuarioResponse(
            id=1,  # Simulando um ID gerado pelo banco de dados
            nome=usuario.nome,
            email=usuario.email,
            cidade=usuario.cidade,
            perfil=usuario.perfil
        )

    






