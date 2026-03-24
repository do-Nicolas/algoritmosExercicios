n1 = 0
n2 = 0
maior = 0
menor = 0
def main():
    global n1, n2
    print('Digite 2 valores inteiros e diferentes')
    n1 = int(input('Valor 1: '))
    n2 = int(input('Valor 2: '))
    comparar()
    print(menor, maior)

def comparar():
    global maior, menor
    maior = n2
    menor = n1
    if n1 > n2:
        maior = n1
        menor = n2

if __name__ == "__main__":
    main()