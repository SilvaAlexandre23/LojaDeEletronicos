from desconto import DINHEIRO
from estoque import Estoque
from produto import Notebook, Produto


def criar_estoque_inicial() -> Estoque:
    return Estoque()


def ler_inteiro(mensagem: str) -> int:
    return int(input(mensagem).strip())


def mostrar_produto(produto: Produto) -> None:
    promocao = "SIM (20%)" if produto.esta_em_promocao() else "não"
    situacao = "disponível" if produto.disponivel else "sem estoque"
    print(
        f"\n[{produto.codigo}] {produto.nome} - {type(produto).__name__}\n"
        f"{produto.detalhes_tecnicos()}\n"
        f"Preço: R$ {produto.preco:.2f} | Quantidade: {produto.quantidade} "
        f"({situacao})\nGarantia: {produto.calcular_garantia()} meses | "
        f"Promoção: {promocao}"
    )


def listar_estoque(estoque: Estoque) -> None:
    print("\n--- ESTOQUE ---")
    produtos = estoque.listar_todos()
    if not produtos:
        print("O estoque está vazio.")
    for produto in produtos:
        mostrar_produto(produto)


def consultar_preco(estoque: Estoque) -> None:
    print("\n--- CONSULTA ---")
    print("Produtos: 1 - TechPhone | 2 - StudyBook | 3 - Carregador USB-C")
    produto = estoque.buscar(input("ID do produto: ").strip())
    estudante = (
        isinstance(produto, Notebook)
        and input("Estudante com comprovação? (s/n): ").strip().lower() == "s"
    )
    mostrar_produto(produto)
    print(
        f"Preço final: R$ "
        f"{produto.calcular_preco_final(estudante_comprovado=estudante):.2f}"
    )


def realizar_venda(estoque: Estoque) -> None:
    print("\n--- VENDA ---")
    disponiveis = estoque.listar_disponiveis()
    if not disponiveis:
        print("Não há produtos disponíveis para venda.")
        return
    print("Produtos disponíveis:")
    for item in disponiveis:
        print(
            f"ID {item.codigo} - {item.nome} | "
            f"R$ {item.calcular_preco_final():.2f} | "
            f"{item.quantidade} unidade(s)"
        )
    codigo = input("Digite o ID do produto: ").strip()
    quantidade = ler_inteiro("Quantidade: ")
    produto = estoque.buscar(codigo)
    estudante = (
        isinstance(produto, Notebook)
        and input("Estudante com comprovação? (s/n): ").strip().lower() == "s"
    )
    preco = produto.calcular_preco_final(estudante_comprovado=estudante)
    estoque.vender(codigo, quantidade)
    print(f"Venda concluída! Total: R$ {(preco * quantidade).quantize(DINHEIRO):.2f}")


class PaginaEstoqueMixin:
    def abrir_estoque(self) -> None:
        listar_estoque(self.estoque)


class PaginaConsultaMixin:
    def abrir_consulta(self) -> None:
        consultar_preco(self.estoque)


class PaginaVendaMixin:
    def abrir_venda(self) -> None:
        realizar_venda(self.estoque)


class SistemaTechPonto(
    PaginaEstoqueMixin,
    PaginaConsultaMixin,
    PaginaVendaMixin,
):
    """Sistema formado por herança múltipla das diferentes páginas."""

    def __init__(self, estoque: Estoque | None = None) -> None:
        self.estoque = estoque or criar_estoque_inicial()

    def executar(self) -> None:
        paginas = {
            "1": self.abrir_estoque,
            "2": self.abrir_consulta,
            "3": self.abrir_venda,
        }
        while True:
            print(
                "\n========== MENU TECHPONTO ==========\n"
                "1 - Página do estoque\n"
                "2 - Página de consulta e descontos\n"
                "3 - Página de vendas\n"
                "0 - Sair"
            )
            opcao = input("Opção: ").strip()
            if opcao == "0":
                print("Sistema encerrado. Até logo!")
                return
            pagina = paginas.get(opcao)
            if pagina is None:
                print("Opção inválida.")
                continue
            try:
                pagina()
            except (ValueError, KeyError) as erro:
                print(f"Não foi possível concluir: {erro}")


def menu_principal(estoque: Estoque | None = None) -> None:
    SistemaTechPonto(estoque).executar()
