casa = float(input("Qual o valor da casa? "))
salario = float(input("Qual sua renda mensal? "))
anos = int(input("Em quantos anos voce deseja pagar a casa? "))

valor_mensal = casa / (anos * 12)
limite_salario = salario * 0.30

print ("-----------------------")
print(f"Para comprar uma casa de R$ {casa:.2f} em {anos} anos:")
print ("-----------------------")
print(f"A prestação mensal será de R$ {valor_mensal:.2f}.")
print ("-----------------------")
print(f"O seu limite de 30% do salário é de R$ {limite_salario:.2f}.")
print ("-----------------------")
if valor_mensal <= limite_salario:

    print ("Financiamento Aprovado!")
else:
    print ("Financiamento Negado!")
    