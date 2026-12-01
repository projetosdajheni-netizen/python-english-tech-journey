# Entrada de dados
salario_base = float(input("Digite seu salário: "))
comissao = float(input("Digite sua comissão: "))
bonus = float(input("Digite seu bônus: "))
desconto = float(input("Digite seu desconto: "))

# Processamento
total = salario_base + comissao + bonus
salario_final = total - desconto

# Saída de dados
print("O total é:", total)
print("Seu salário final é:", salario_final)
