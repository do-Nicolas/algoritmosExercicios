horaInicio = int(input("Digite a hora de início do jogo: "))
minutoInicio = int(input("Digite o minuto de início do jogo: "))
horaFim = int(input("Digite a hora de término do jogo: "))
minutoFim = int(input("Digite o minuto de término do jogo: "))
duracaoHoras = horaFim - horaInicio
duracaoMinutos = minutoFim - minutoInicio
if duracaoMinutos < 0:
    duracaoMinutos += 60
    duracaoHoras -= 1
if duracaoHoras < 0:
    duracaoHoras += 24
print(f"A duração do jogo foi de {duracaoHoras} hora(s) e {duracaoMinutos} minuto(s).")