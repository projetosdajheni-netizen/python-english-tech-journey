# Aula 5 — Condicionais
# Exemplos corrigidos e orientados; não são entregas independentes.

# 1. Comparação e análise manual de transações (dados fictícios)
valor_compra = 2500
limite = 2000

if valor_compra > limite:
    print("Encaminhar para análise manual")
else:
    print("Compra aprovada automaticamente")

# 2. Validação de estoque antes do cálculo
estoque = 120
pedido = 45
preco = 25

if pedido <= estoque:
    total = pedido * preco
    print("Compra autorizada")
    print("Valor total da compra:", total)
else:
    print("Estoque insuficiente")

# Para praticar: alterar pedido para 120 e depois 150.
# Resultados esperados: total 3000 e estoque insuficiente, respectivamente.
