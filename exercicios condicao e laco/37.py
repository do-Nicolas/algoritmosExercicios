n = int(input("Digite o número de termos: "))
anterior = 0
fibonnaci = 1
while n > 0:
    print(fibonnaci, end=' ')
    proximo = anterior + fibonnaci
    anterior = fibonnaci
    fibonnaci = proximo
    n -= 1