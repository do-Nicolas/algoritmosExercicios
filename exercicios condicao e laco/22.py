print('Digite 2 valores inteiros e diferentes')
n1 = int(input('Valor 1: '))
n2 = int(input('Valor 2: '))
maior = n2
menor = n1
if n1 > n2:
    maior = n1
    menor = n2
print(menor, maior)
