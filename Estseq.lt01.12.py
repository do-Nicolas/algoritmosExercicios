#DECLARAR
anoAt : int
anoNas : int
idade : int
idadeFutura : int
#INICIO
anoAt = int(input('Digite o ano atual '))
anoNas = int(input('Digite seu ano de nascimento '))
idade = anoAt - anoNas
idadeFutura = idade + 7
print('Nesse ano voce vai completar(ou completou)',idade,'anos')
print('e daqui 7 anos voce tera',idadeFutura)
#FIM