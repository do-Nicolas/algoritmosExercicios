voltas = int(input("Digite o número de voltas: "))
extensao = float(input("Digite a extensão do circuito: "))
tempo = float(input("Digite o tempo de duração: "))

distancia = voltas * extensao
distancia_km = distancia / 1000
tempo_horas = tempo / 60
velocidade_media = distancia_km / tempo_horas

print("Velocidade média:", velocidade_media, "km/h")