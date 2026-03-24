n1 = 0
n2 = 0
def main():
    global n1, n2
    n1 = int(input("Digite o primeiro número: "))
    n2 = int(input("Digite o segundo número: "))
    comparar()

def comparar():
    maior = n2
    menor = n1
    if n1 > n2:
        maior = n1
        menor = n2
    if maior % menor == 0:
        print("O maior número é múltiplo do menor número.")
    else:
        print("O maior número não é múltiplo do menor número.")
if __name__ == "__main__":
    main()