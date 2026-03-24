num = int(input("Digite um número: "))
soma = 0
i = 1
while i <= num:
    soma = soma + (1 / i)
    i = i + 1
print("Resultado da série:", soma)