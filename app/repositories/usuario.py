class UsuarioRepository:

    def __init__(self) -> None:
        self._cpfs: list[str] = []

    def salvar(self, cpf: str) -> None:
        self._cpfs.append(cpf)

    def cpf_existe(self, cpf: str) -> bool:
        return cpf in self._cpfs

    def listar(self) -> list[str]:
        return self._cpfs.copy()


repository = UsuarioRepository()

print(repository.cpf_existe("01234567890"))

repository.salvar("01234567890")

print(repository.cpf_existe("01234567890"))

print(repository.listar())