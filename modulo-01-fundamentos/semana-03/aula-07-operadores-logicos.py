# Aula 7 — Operadores lógicos
# Dados fictícios; exercícios corrigidos durante a aula.

# Atividade 2 - and
valor_compra = 1800
tempo_de_cadastro = 15
if valor_compra > 1500 and tempo_de_cadastro < 30:
    print("Análise Manual")
else:
    print("Compra Aprovada")

# Atividade 3 - or
valor_compra = 1200
tentativas_compras = 7
if valor_compra > 3000 or tentativas_compras > 5:
    print("Análise Manual")
else:
    print("Compra Aprovada")

# Atividade 4 - not
cartao_ativo = False
if not cartao_ativo:
    print("Compra bloqueada")
else:
    print("Compra aprovada")

# Atividade 5 - Desafio independente (versão corrigida)
valor_compra = 3500
tempo_cadastro = 10
tentativas_compra = 2
cartao_ativo = True

if (valor_compra > 3000 and tempo_cadastro < 30) or tentativas_compra > 5 or not cartao_ativo:
    print("Análise Manual")
else:
    print("Compra Aprovada")
