#DECLARAR
x : int
y : int
temp : int
#INICIO
x = int(input('Digite o primeiro valor '))
y = int(input('Digite o segundo valor '))
temp = x
x = y
y = temp
print(x,y,sep=', ')
#FIM