#DECLARAR
sal : int
salNovo : int
reajuste : float
#INICIO
reajuste = 0.15
sal = int(input('Digite seu salario atual: '))
salNovo = sal + (sal * reajuste)
print('Parabens! seu salario novo e ' + str(salNovo))
#FIM