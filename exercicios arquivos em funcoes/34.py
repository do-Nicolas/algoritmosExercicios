import os

valor: int = 0
dir: str = ''
arq: str = ''

def main():
    global valor, dir, arq
    dir = '/tmp/exercicios'
    arq = 'ex34.txt'

    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)

    valor = int(input('Digite um valor de um a dez: '))
    
    for i in range(1, 11):
        result = mult(valor, i)
        grava(i, result)

def mult(valor, contador):
    return valor * contador

def grava(contador, result):
    global dir, arq

    if not os.path.exists(dir) or not os.path.isdir(dir):
        print('Diretorio invalido')
        return

    caminho = os.path.join(dir, arq)

    tipo = 'w'
    if contador > 1:
        tipo = 'a'

    linha = f"{valor} x {contador} = {result}\n"

    with open(caminho, tipo, encoding='utf-8') as file:
        file.write(linha)

if __name__ == '__main__':
    main()