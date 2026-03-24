n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
maior = n2
menor = n1
if n1 > n2:
    maior = n1
    menor = n2
diff = maior - menor
print("A diferença entre o maior e o menor número é: ", diff)