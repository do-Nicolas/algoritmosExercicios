n1 = 0
n2 = 0
maior = 0
menor = 0
def main():
    global n1, n2
    n1 = int(input("Digite o primeiro número: "))
    n2 = int(input("Digite o segundo número: "))
    comparar()
    diff = maior - menor
    print("A diferença entre o maior e o menor número é: ", diff)

def comparar():
    global maior, menor
    maior = n2
    menor = n1
    if n1 > n2:
        maior = n1
        menor = n2
if __name__ == "__main__":
    main()