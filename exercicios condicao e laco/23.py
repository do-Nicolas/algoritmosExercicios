print('Digite os 3 valores inteiros em ordem crescente e o valor a ser inserido')  
a = int(input())
b = int(input())
c = int(input())
d = int(input())

if d < a:
    print(d)
    print(a)
    print(b)
    print(c)
elif d < b:
    print(a)
    print(d)
    print(b)
    print(c)
elif d < c:
    print(a)
    print(b)
    print(d)
    print(c)
else:
    print(a)
    print(b)
    print(c)
    print(d)