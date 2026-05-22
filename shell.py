# shell.py - Subsistema de Interface Humano-Máquina (HMI)
import os

class BornShell:
    def __init__(self):
        self.historico = []

    def capturar_instrucao(self, rota_atual, raiz):
        # Exibe o prompt clássico mimetizando o DOS
        nome_diretorio = os.path.basename(rota_atual) if rota_atual != raiz else "RAIZ"
        try:
            entrada = input(f"BORN:\\{nome_diretorio}> ").strip()
            if entrada:
                self.historico.append(entrada)
            return entrada
        except (KeyboardInterrupt, EOFError):
            return "sair"