salarioPorHora = float(input("Quanto você ganha por hora? " ))
horasTrabalhadas = int(input("Quantas horas voce trabalha por mês? "))
salarioBruto = salarioPorHora * horasTrabalhadas
impRenda = (salarioBruto/100) * 11
inss = (salarioBruto/100) * 8
sindicato = (salarioBruto/100) * 5

desconto = [impRenda, inss, sindicato]

salarioLiquido = salarioBruto - sum(desconto)

print(f"+ Salário Bruto : R$ {salarioBruto:.2f}")
print(f"- IR (11%) : R$ {impRenda:.2f}")
print(f"- INSS (8%) : R$ {inss:.2f}")
print(f"- Sindicato (5%) : R$ {sindicato:.2f}")
print(f"= Salário Liquido : R$ {salarioLiquido:.2f}")