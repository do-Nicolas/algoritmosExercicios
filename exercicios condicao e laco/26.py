n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
maior = n2
menor = n1
if n1 > n2:
    maior = n1
    menor = n2
if maior % menor == 0:
    print("O maior número é múltiplo do menor número.")
else:
    print("O maior número não é múltiplo do menor número.")