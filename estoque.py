from datetime import date

from desconto import adicionar_meses
from produto import Acessorio, Celular, Notebook, Produto


class Estoque:
    def __init__(self, carregar_produtos_iniciais: bool = True) -> None:
        self._produtos: dict[str, Produto] = {}
        if carregar_produtos_iniciais:
            self._registrar_produtos_iniciais()

    def _registrar_produtos_iniciais(self) -> None:
        """Registra automaticamente os produtos definidos no próprio Python."""
        produtos = [
            Celular(
                "1",
                "TechPhone",
                2000,
                date.today(),
                4,
                "Android",
                256,
            ),
            Notebook(
                "2",
                "StudyBook",
                5000,
                adicionar_meses(date.today(), -7),
                2,
                "Core i5",
                16,
            ),
            Acessorio(
                "3",
                "Carregador USB-C",
                100,
                date.today(),
                10,
                "Carregador",
                "USB-C",
            ),
        ]
        for produto in produtos:
            self.adicionar(produto)

    def adicionar(self, produto: Produto) -> None:
        if produto.codigo in self._produtos:
            raise ValueError(f"Já existe um produto com o código {produto.codigo}.")
        self._produtos[produto.codigo] = produto

    def buscar(self, codigo: str) -> Produto:
        try:
            return self._produtos[codigo]
        except KeyError:
            raise KeyError(f"Produto {codigo} não encontrado.") from None

    def listar_disponiveis(self) -> list[Produto]:
        return [produto for produto in self._produtos.values() if produto.disponivel]

    def listar_todos(self) -> list[Produto]:
        return list(self._produtos.values())

    def vender(self, codigo: str, quantidade: int = 1) -> None:
        if quantidade <= 0:
            raise ValueError("A quantidade vendida deve ser positiva.")
        produto = self.buscar(codigo)
        if produto.quantidade < quantidade:
            raise ValueError("Estoque insuficiente.")
        produto.quantidade -= quantidade
