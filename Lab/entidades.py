from permissoes import PapelBanda
from excecoes import PapelInvalidoError, BandasDiferentesError, PermissaoNegadaError, PromocaoInvalidaError

class VinculoBanda:
    def __init__(self, usuario_id: int, banda_id: int, papel: PapelBanda):
        
        if type(usuario_id) is not int:
            raise TypeError("O ID do usuário deve ser inteiro")

        if usuario_id <= 0:
            raise ValueError("O ID do usuário deve ser positivo")

        if type(banda_id) is not int:
            raise TypeError("O ID da banda deve ser inteiro")

        if banda_id <= 0:
            raise ValueError("O ID da banda deve ser positivo")

        if not isinstance(papel, PapelBanda):
            raise PapelInvalidoError("O papel deve ser uma instância de PapelBanda")
        
        self._usuario_id = usuario_id 
        self._banda_id = banda_id
        self._papel = papel


    @property
    def usuario_id(self) -> int:
        return self._usuario_id

    @property
    def banda_id(self) -> int:
        return self._banda_id

    @property
    def papel(self) -> PapelBanda:
        return self._papel


    def pode_cadastrar_musica(self) -> bool:
        return self.papel in [PapelBanda.RESPONSAVEL, PapelBanda.CO_LIDER]


    def promover_integrante(self, solicitante: "VinculoBanda") -> None:

        if self.banda_id != solicitante.banda_id:
            raise BandasDiferentesError(
                "Os músicos devem pertencer à mesma banda"
            )

        if solicitante.papel != PapelBanda.RESPONSAVEL:
            raise PermissaoNegadaError(
                "O solicitante não tem permissão para promover integrantes"
            )

        if self.papel != PapelBanda.INTEGRANTE:
            raise PromocaoInvalidaError(
                "A promoção só é possível para integrantes"
            )

        self._papel = PapelBanda.CO_LIDER