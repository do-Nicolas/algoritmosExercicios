def main():
    code = int(input("Digite o tipo de investimento (1 para Poupança, 2 para Renda Fixa): "))
    valor = float(input("Digite o valor a ser investido: "))
    calcular_rendimento(code, valor)

def calcular_rendimento(code, valor):
    if code == 1:
        rendimento = valor * 0.03
        print(f"Rendimento da Poupança: R$ {rendimento:.2f}");
        print(f"Valor total após investimento: R$ {valor + rendimento:.2f}"); 
    elif code == 2:
        rendimento = valor * 0.05
        print(f"Rendimento da Renda Fixa: R$ {rendimento:.2f}");
        print(f"Valor total após investimento: R$ {valor + rendimento:.2f}");
    else:
        print("Código de investimento inválido.")

if __name__ == "__main__":
    main()