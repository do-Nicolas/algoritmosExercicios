import math
#DECLARAR
c1 : int
c2 : int
h : int
#INICIO
print('Digite o valor do cateto oposto e do adjascente')
c1 = int(input())
c2 = int(input())
h = (c1*c1)+(c2*c2)
h = math.sqrt(h)
print('A hipotenusa vale',h)
#FIM