base = int(input("Digite a base: "))
expoente = int(input("Digite o expoente: "))
resultado = 1
for i in range(expoente):
    resultado *= base
print(f"O resultado de {base} elevado a {expoente} é: {resultado}")