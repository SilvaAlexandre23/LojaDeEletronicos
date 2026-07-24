from calendar import monthrange
from datetime import date
from decimal import Decimal, ROUND_HALF_UP


DINHEIRO = Decimal("0.01")


def adicionar_meses(data: date, meses: int) -> date:
    """Soma meses de calendário, ajustando o último dia quando necessário."""
    indice = data.month - 1 + meses
    ano = data.year + indice // 12
    mes = indice % 12 + 1
    dia = min(data.day, monthrange(ano, mes)[1])
    return date(ano, mes, dia)


def esta_em_promocao(data_entrada: date, hoje: date | None = None) -> bool:
    """Ativa a promoção depois de seis meses completos no estoque."""
    hoje = hoje or date.today()
    return hoje > adicionar_meses(data_entrada, 6)


def aplicar_desconto_promocional(preco: Decimal) -> Decimal:
    return preco * Decimal("0.80")


def aplicar_desconto_estudante(preco: Decimal) -> Decimal:
    return preco * Decimal("0.95")


def arredondar_preco(preco: Decimal) -> Decimal:
    return preco.quantize(DINHEIRO, rounding=ROUND_HALF_UP)
