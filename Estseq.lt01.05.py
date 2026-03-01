import math
#DECLARAR
a : int
b : int
c : int 
delta : int
x1 : int
x2 : int
#INICIO
print('digite A, B e C [respectivamente]')
a = int(input())
b = int(input())
c = int(input())

delta = (b*b) - 4 * a * c
x1 = (-(b) + (math.sqrt(delta))) / (2*a)
x2 = (-(b) - (math.sqrt(delta))) / (2*a)

print(x1,x2,sep=', ')
#FIM