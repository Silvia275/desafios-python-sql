"""
Desafio 03:  Automação de Regras de Negócio e Cálculo Percentual
Contexto de Negócio: Em sistemas de vendas e bancos de dados de ERPs,as regras de preço mudam constantemente
(campanhas de Black Friday, cupons de descontos, taxas de juros). Analista de dados precisam simular e aplicar essas
fórmulas matemáticas em grandes volumes de dados para garantir que as tabelas de preços e os relatórios de faturamento
reflitam as regras de negócio corretamente.
O que este script faz:
1. Coleta o preço bruto do produto em formato decimal ('float').
2. Aplica um cálculo de redução percentual direto($5\%$).
3. Exibe os valores formatados dentro do padão monetário (':.2f'), simulandoa saída de um relatório financeiro.
"""

preco_produto = float(input("Qual o Valor do Produto? "))
novo_preco_produto = preco_produto - (preco_produto * 5 / 100)
print("\n $$$$$ RESULTADO $$$$$")
print(f"O Produto Custava R$ {preco_produto:.2f} na Promoção com Desconto de 5% ele Custará R$ {novo_preco_produto :.2f}")
print("$$$$$$$$$$ FIM $$$$$$$$$$$")