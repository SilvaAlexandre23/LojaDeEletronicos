# Sistema de estoque TechPonto

Projeto em Python que representa celulares, notebooks e acessórios usando
abstração, herança e polimorfismo.

## Executar

```powershell
python techponto.py
python -m unittest -v
```

Ao executar `python techponto.py`, o usuário entra diretamente no menu.

1. listar estoque;
2. consultar produto, garantia e preço;
3. realizar venda;
0. sair.

## Organização dos arquivos

- `techponto.py`: ponto de entrada do programa;
- `produto.py`: classe abstrata e categorias de produtos;
- `estoque.py`: registro automático, busca, listagem e baixa de quantidade;
- `desconto.py`: promoção, desconto estudantil e cálculos monetários;
- `navegacao.py`: páginas, menu e herança múltipla;
- `test_techponto.py`: testes automatizados.

`SistemaTechPonto` usa herança múltipla para reunir os comportamentos de
`PaginaEstoqueMixin`, `PaginaConsultaMixin` e `PaginaVendaMixin`. Assim, cada
setor permanece separado, mas todos podem ser acessados pelo mesmo objeto.

## Registro do estoque

Ao iniciar, `estoque.py` registra automaticamente os produtos definidos no
método `_registrar_produtos_iniciais()`. Quando uma venda é realizada, a
quantidade é atualizada na memória durante a execução. Ao reiniciar o programa,
as quantidades voltam aos valores definidos no código.

Os produtos usam IDs numéricos simples: `1` para TechPhone, `2` para StudyBook
e `3` para Carregador USB-C.

## Regras implementadas

- `calcular_garantia()` retorna 12 meses para celular, 18 para notebook e 3
  para acessório.
- `esta_em_promocao()` compara a data atual com a data de entrada acrescida de
  seis meses. A promoção de 20% começa automaticamente depois dessa data.
- `Notebook.calcular_preco_final()` acrescenta 5% de desconto quando há
  comprovação estudantil. Celulares e acessórios rejeitam essa opção.
- Quando os dois descontos se aplicam, eles são sucessivos: um notebook de
  R$ 5.000,00 passa a R$ 4.000,00 e depois a R$ 3.800,00.
- `Estoque` cadastra, busca, vende e lista apenas itens com quantidade positiva.

## Respostas aos clientes

**Como a garantia do notebook é calculada automaticamente?**

Ao chamar `calcular_garantia()` no produto, o próprio objeto `Notebook`
retorna 18. O vendedor não informa esse número.

**O que acontece quando o produto completa seis meses no estoque?**

Não há marcação manual. Sempre que preço ou situação promocional são
consultados, o sistema compara as datas. Como a regra diz “mais de seis
meses”, a promoção começa no dia seguinte ao marco de seis meses.

**Como o desconto estudantil ficou exclusivo para notebooks?**

Somente `Notebook` sobrescreve o cálculo para aplicar os 5%. A implementação
base rejeita a tentativa de aplicar esse benefício às demais categorias.

**Por que usar polimorfismo em `calcular_garantia()`?**

Porque o estoque pode tratar todos os itens como `Produto` e chamar o mesmo
método, enquanto cada classe fornece sua própria regra. Isso evita condicionais
espalhadas (`if categoria == ...`) e facilita incluir novas categorias.
