num = int(input("Digite um número para calcular o fatorial: "))
fatorial = 1
soma = 1
for i in range(1, num + 1):
    fatorial *= i 
    soma += soma/fatorial
print(f"A soma das frações é: {soma}")