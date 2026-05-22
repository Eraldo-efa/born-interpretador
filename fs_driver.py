# fs_driver.py - Gerenciador I/O de Baixo Nível (Equivalente ao IO.SYS)
import os
import shutil

class FileSystemDriver:
    @staticmethod
    def resolver_caminho(atual, token, memoria):
        if token in memoria:
            token = memoria[token]
        limpo = token.replace('"', "").replace("'", "")
        return os.path.abspath(os.path.join(atual, limpo))

    @staticmethod
    def gravar_arquivo(caminho, conteudo=""):
        with open(caminho, 'w', encoding='utf-8') as f:
            f.write(conteudo)

    @staticmethod
    def criar_pasta(caminho, cascata=False):
        if cascata:
            os.makedirs(caminho, exist_ok=True)
        else:
            os.mkdir(caminho)

    @staticmethod
    def deletar_elemento(caminho, recursivo=False):
        if os.path.isdir(caminho):
            if recursivo:
                shutil.rmtree(caminho)
            else:
                os.rmdir(caminho)
        else:
            os.remove(caminho)

    @staticmethod
    def renomear_elemento(origem, destino):
        shutil.move(origem, destino)
