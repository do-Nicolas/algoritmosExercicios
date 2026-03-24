def main():
    preco_atual = float(input("Digite o preço atual: "))
    venda_mensal = int(input("Digite a média mensal de vendas: "))
    calcular_preco_novo(preco_atual, venda_mensal)

def calcular_preco_novo(preco_atual, venda_mensal):

    if venda_mensal < 500 and preco_atual < 30:
        preco_novo = preco_atual * 1.10

    elif 500 <= venda_mensal < 1000 and 30 <= preco_atual < 80:
        preco_novo = preco_atual * 1.15

    elif venda_mensal >= 1000 and preco_atual >= 80:
        preco_novo = preco_atual * 0.95

    else:
        preco_novo = preco_atual

    print(f"Preço novo: R$ {preco_novo:.2f}")

if __name__ == "__main__":
    main()