#DECLARAR
tempo : int
vMedia : int
litros : int
#INICIO
tempo = int(input('Digite o tempo que levou '))
vMedia = int(input('Digite a velocidade media '))
litros = (tempo * vMedia) / 12
print('O combustivel gasto foi de ',litros,'litros')
#FIM