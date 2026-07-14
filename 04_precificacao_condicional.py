"""
Desafio 04:  Precificação Condicional e Automação de  Regras de Logística
Contexto do Negócio : Empresas de logística e transporte utilizam tabelas de frete dinâmicas. Em sistemas de bancos de dados,
regras condicionais (como a cláusula'CASE WHEN' no SQL) são usadas para calcular custos automaticamente com base
em faixas de distâncias, peso ou região. Este script reproduz essa lógica essencial de tomada de decisão .
O que este script faz:
1. Recebe a distância da viagem como um valor numérico
2. Aplica uma estrutura condicional ('if / else') para determinar a tarifa correta por quilômetro.
3. Calcula o custo total e exibe o valor formatado como moeda.
"""
distancia = float(input("Digite a distância da viagem em km : "))
if distancia <= 200:
    preco =  distancia * 0.50
    print(f"O preço da sua passagem será R$ {preco:.2f}.")
else:
    preco = distancia * 0.45
    print(f"O preço da sua passagem será R$ {preco:.2f}.")
    
    