n1 = 0
def main():
    global n1
    n1 = int(input('Digite um número inteiro: '))
    verificar_divisibilidade()

def verificar_divisibilidade():
    if(n1 % 2 == 0):
        print('O número é divisível por 2')
    if(n1 % 3 == 0):
        print('O número é divisível por 3')
if __name__ == "__main__":
    main()