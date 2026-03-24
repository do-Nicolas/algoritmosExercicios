menor = 0
maior = 0
for i in range(1, 101):
    num = int(input(f"Digite o {i}º número: "))
    if i == 1:
        menor = num
        maior = num
        continue
    if num < menor:
        menor = num
    if num > maior:
        maior = num

print(f"O menor número digitado foi: {menor}")
print(f"O maior número digitado foi: {maior}")
