"""Ponto de entrada e fachada pública do sistema TechPonto."""

from desconto import DINHEIRO, adicionar_meses
from estoque import Estoque
from navegacao import SistemaTechPonto, menu_principal
from produto import Acessorio, Celular, Notebook, Produto

__all__ = [
    "DINHEIRO",
    "adicionar_meses",
    "Produto",
    "Celular",
    "Notebook",
    "Acessorio",
    "Estoque",
    "SistemaTechPonto",
]


def iniciar() -> None:
    menu_principal()


if __name__ == "__main__":
    iniciar()
