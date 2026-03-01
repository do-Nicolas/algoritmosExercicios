#DECLARAR
an1 : int
an2 : int
an3 : int
#INICIO
print('Digite o primeiro e o segundo angulo do triangulo ')
an1 = int(input())
an2 = int(input())
an3 = 180 - (an1 + an2)
print('O terceiro angulo vale',an3)
#FIM