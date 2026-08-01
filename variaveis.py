faturamento = 1100
imposto = 0.15
custo = 600
print("Faturamento", faturamento)
novas_vendas = 1000

faturamento = faturamento + novas_vendas

imposto = 0.15 * faturamento #float
print(imposto)
lucro = faturamento - custo - imposto

print("Faturamento", faturamento)
print("imposto" ,imposto)
print("custo", custo)
print("lucro", lucro)

mensagem = "O faturamento da loja foi de 2100" #string
teve_lucro = True #boolean

margem_lucro = lucro / faturamento
print("Margen", margem_lucro)

# OPERADORES ESPECIAIS

#MOD ---> % resto da divisao de um numero pelo outro?
# Ex: 10 % 3 = 1

anos = int(310 / 12)
print("anos", anos)

meses = 310 % 12
print(meses, "meses")

#Floor Division --> //
print(310 // 12)


# VARIAVEIS

# int = numeros inteiros
# float = numeros casa decimal
# string = textos 
# boolean = booleanos (True False)




