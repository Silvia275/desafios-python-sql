"""
Desafio 01: Padronização e Limpeza de Strings 
Contexto do  Negócio : Em bancos de dados reais, é muito comum recebemos cadastros de clientes com nomes
desformados (letras misturadas, espaços extras no início ou fim). Isso prejudica a busca por registros e a qualidade
dos dados. O que esse script faz : Este programa simula a primeira etapa de um pipeline de dados (tratamento de texto)
ao receber um nome completo e:
1. Converter para **Maiúsculas** (padrão muito usado para salvar nomes em bancos relacionais).
2. C onverter para **Minúsculas** (ideal para indexação ou criação de e-mails corporativos padronizados).
3. Contar o total de caracteres válidos (ignorando espaços vazios) para fins de validação de tamanho de campo(ex: 'VARCHAR(255)').
4. Isolar o primeiro nome (útil para mensagens personalizadas de marketing: "Olá, [Primeiro Nome]").
"""

nome_completo = input("Digite seu Nome Completo: ").strip()
nome_maiusculas = nome_completo.upper()
nome_minusculas = nome_completo.lower()
total_letras = len(nome_completo.replace(' ', ''))
primeiro_nome = nome_completo.split() [ 0 ]

print(" \n " + " = " * 50)
print(f" Nome em Letras Maiúsculas: {nome_maiusculas} ")
print(f" Nome em Letras Minúsculas: {nome_minusculas} ")
print(f" Quantidade de Letras Digitadas : {total_letras} ")
print(f" O Primeiro Nome é: {primeiro_nome} ")
print(" = " *50 )

