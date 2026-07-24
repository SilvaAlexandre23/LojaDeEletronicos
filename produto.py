from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from desconto import (
    aplicar_desconto_estudante,
    aplicar_desconto_promocional,
    arredondar_preco,
    esta_em_promocao,
)


@dataclass
class Produto(ABC):
    codigo: str
    nome: str
    preco: Decimal
    data_entrada: date
    quantidade: int

    def __post_init__(self) -> None:
        self.preco = Decimal(str(self.preco))
        if self.preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        if self.quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa.")

    @abstractmethod
    def detalhes_tecnicos(self) -> str:
        pass

    @abstractmethod
    def calcular_garantia(self) -> int:
        pass

    def esta_em_promocao(self, hoje: date | None = None) -> bool:
        return esta_em_promocao(self.data_entrada, hoje)

    def calcular_preco_final(
        self, estudante_comprovado: bool = False, hoje: date | None = None
    ) -> Decimal:
        if estudante_comprovado:
            raise ValueError("O desconto estudantil é exclusivo para notebooks.")
        preco_final = self.preco
        if self.esta_em_promocao(hoje):
            preco_final = aplicar_desconto_promocional(preco_final)
        return arredondar_preco(preco_final)

    @property
    def disponivel(self) -> bool:
        return self.quantidade > 0

class GarantiaEstendida:
    """Classe auxiliar para demonstrar herança múltipla."""

    def possui_garantia_estendida(self) -> bool:
        return True

@dataclass
class Celular(Produto):
    sistema_operacional: str
    armazenamento_gb: int

    def detalhes_tecnicos(self) -> str:
        return (
            f"Sistema: {self.sistema_operacional}; "
            f"armazenamento: {self.armazenamento_gb} GB"
        )

    def calcular_garantia(self) -> int:
        return 12


@dataclass
class Notebook(Produto, GarantiaEstendida):
    processador: str
    memoria_ram_gb: int

    def detalhes_tecnicos(self) -> str:
        return (
            f"Processador: {self.processador}; "
            f"memória RAM: {self.memoria_ram_gb} GB"
        )

    def calcular_garantia(self) -> int:
        return 18

    def calcular_preco_final(
        self, estudante_comprovado: bool = False, hoje: date | None = None
    ) -> Decimal:
        preco_final = super().calcular_preco_final(hoje=hoje)
        if estudante_comprovado:
            preco_final = aplicar_desconto_estudante(preco_final)
        return arredondar_preco(preco_final)


@dataclass
class Acessorio(Produto):
    tipo: str
    compativel_com: str

    def detalhes_tecnicos(self) -> str:
        return f"Tipo: {self.tipo}; compatível com: {self.compativel_com}"

    def calcular_garantia(self) -> int:
        return 3
