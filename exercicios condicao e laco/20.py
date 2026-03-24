print('digite os coeficientes a, b e c, respectivamente\n')
a = float(input('a: '))
b = float(input('b: '))
c = float(input('c: '))
delta = b**2 - 4*a*c
if delta < 0:
    print('A equação não possui raízes reais')
elif delta == 0:
    x = -b / (2*a)
    print('A equação possui uma raiz real: ', x)
else:
    x1 = (-b + delta**0.5) / (2*a)
    x2 = (-b - delta**0.5) / (2*a)
    print('A equação possui duas raízes reais: ', x1, ' e ', x2)