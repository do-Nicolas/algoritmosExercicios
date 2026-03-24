n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
maior = n2
menor = n1
if n1 > n2:
    maior = n1
    menor = n2
i = menor + 1
soma = 0
while i < maior:
    if(i % 2 != 0):
        soma += i
    i = i + 1
print("Soma dos números ímpares:", soma)