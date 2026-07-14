"""
Desafio 02: Conversor Financeiro / Conversão de Tipos.
Contexto do Negócio: Sistemas Internacionais de e-commerce e relatórios financeiros precisam lidar constantemente
com a conversão de moedas. Na área de dados, garantir a precisão de cálculos com números decimais ('float' / 'decimal')
e tratar a formatação de moedas é crucial para evitar faturamento incorreto ou relatórios de BI( Business Intelligence) distocidos.
O que este script faz:
1. Recebe um valor monetário em formato decimal('float').
2. Realiza o cálculo de conversão com base em uma taxa de câmbio pré-definida.
3. Formata a saída de dados limitando o resultado a duas casas decimais (':.2f"), simulando o padrão de armazenamento
de valores monetários em bancos de dados.
"""
real = float(input("Qual Valor em Dinheiro Você Tem na Carteira? R$ "))
dolar = real/5.60
print("\n " + "~"  *50)
print(f" Com R$ {real:.2f} , Você pode comprar U$ {dolar:.2f}.")
print( "~"  *50)