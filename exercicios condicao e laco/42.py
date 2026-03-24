soma = 0
denominador = 3
for num in range(2, 51):
    soma += num/denominador
    denominador += 2
print("Resultado da série:", soma)