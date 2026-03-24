inicio = int(input("Digite o primeiro número: "))
fim = int(input("Digite o segundo número: "))

for num in range(inicio, fim + 1):
    if num < 2:
        continue

    primo = True

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            primo = False

    if primo:
        print(num)