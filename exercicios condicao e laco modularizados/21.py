n1 = 0
n2 = 0
n3 = 0
n4 = 0

def main():
    global n1, n2, n3, n4
    print("Digite suas quatro notas:    ")
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))
    n4 = float(input("Nota 4: "))
    calcular_media()

def calcular_media():
    media = (n1 + n2 + n3 + n4) / 4

    if media >= 6:
        print("Aprovado com média: ", media)
    elif media >= 3:
        print("Em exame com média: ", media)
    else:
        print("Retido com média: ", media)
if __name__ == "__main__":    
    main()