# importação do que vamos precisar para acessar arquivos da máquina
import os
import shutil

def organizar_pasta(caminho_pasta):
    # lista o que ta dentro da pasta
    arquivos = os.listdir(caminho_pasta)
    print('\nArquivos e pastas encontrados:')

    # percorre cada arquivo da lista de arquivos
    for arquivo in arquivos:
        caminho_arquivo = os.path.join(caminho_pasta, arquivo)

        # ignora se for uma pasta
        if os.path.isdir(caminho_arquivo):
            continue

        # separa nome e extensão
        nome, extensao = os.path.splitext(arquivo)
        print(f'{arquivo} -> {extensao}')

        categorias = {
            "imagens": [".jpg", ".jpeg", ".png", ".gif"],
            "documentos": [".pdf", ".docx", ".txt", ".xlsx"],
            "musicas": [".mp3", ".wav"],
            "videos": [".mp4", ".mov"],
            "compactados": [".zip", ".rar"],
            "executaveis": [".exe"]
        }

        # verificar em qual categoria a extensão se encaixa
        for categoria, extensoes in categorias.items():
            if  extensao.lower() in extensoes:
                pasta_destino = os.path.join(caminho_pasta, categoria)
                os.makedirs(pasta_destino, exist_ok=True) # cria se não existir
                shutil.move(caminho_arquivo, pasta_destino)
                print(f'Movido: {arquivo} -> {categoria}/')
                break

if __name__ == '__main__':
    pasta = input('Digite o caminho da pasta que você quer organizar: ')
    organizar_pasta(pasta)

