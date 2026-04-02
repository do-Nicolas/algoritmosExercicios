import os

nome: str = ''
nota = [0.0, 0.0, 0.0, 0.0]
valor_media: float = 0.0
dir: str = ''
arq: str = ''

def main():
    global dir, arq

    dir = '/tmp/exercicios'
    arq = 'ex21.txt'

    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)

    for i in range(5):
        entrada()

def entrada():
    global nome, nota, valor_media

    nome = input('Digite o nome do aluno: ')

    for i in range(4):
        nota[i] = float(input(f"Digite a nota {i + 1}: "))

    valor_media = med(nota[0], nota[1], nota[2], nota[3])

    print(f"Media: {valor_media}")
    cadastro(nome, nota[0], nota[1], nota[2], nota[3], valor_media)

def med(n1, n2, n3, n4):
    return (n1 + n2 + n3 + n4) / 4

def cadastro(nm, nt1, nt2, nt3, nt4, vlr_md):
    global dir, arq

    linha = (
        nm + ';' +
        str(nt1) + ';' +
        str(nt2) + ';' +
        str(nt3) + ';' +
        str(nt4) + ';' +
        str(vlr_md) + '\n'
    )

    escreveArq(dir, arq, linha)

def escreveArq(caminho_dir, arquivo, linha):
    if not os.path.exists(caminho_dir) or not os.path.isdir(caminho_dir):
        print('Diretorio invalido')
        return

    caminho = os.path.join(caminho_dir, arquivo)

    tipo = 'w'
    if os.path.exists(caminho):
        tipo = 'a'

    with open(caminho, tipo, encoding='utf-8') as file:
        file.write(linha)

if __name__ == '__main__':
    main()
