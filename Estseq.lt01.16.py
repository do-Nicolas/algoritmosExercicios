#DECLARAR
qntHr : int
vHr : int
desc : int
nDep : int
sal : int
salLiq : int
#INICIO
print('Digite: a quantidade de horas trabalhadas;\no valor da hora;\no desconto;\no numero de dependentes.')
qntHr  = int(input())
vHr = int(input())
desc = int(input())
nDep = int(input())
sal = (qntHr * vHr)
salLiq = sal - (sal * (desc / 100))
salLiq = salLiq + (nDep * 100)
print('Seu salario liquido sera',salLiq,'reais')
#FIM