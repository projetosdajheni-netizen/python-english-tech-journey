# Prática orientada — código funcional entregue
saldo_inicial = float(input("Digite o saldo inicial: "))
primeira_compra = float(input("Qual foi o valor da primeira compra? "))
segunda_compra = float(input("Qual foi o valor da segunda compra? "))

total = primeira_compra + segunda_compra
print("O total das compras é:", total)
saldo_restante = saldo_inicial - primeira_compra - segunda_compra
print("O saldo restante é:", saldo_restante)

# Melhoria identificada: reutilizar total no cálculo do saldo restante.
# Teste: 2000.00, 350.50, 780.25 -> 1130.75 e 869.25.
