# born.py - Bootloader Autônomo / Master Boot Record (MBR)
import os
import sys
from core import BornKernel
from shell import BornShell

class BornBootloader:
    def __init__(self):
        self.versao = "2.0 (Alpha)"
        self.diretorio_base = os.getcwd()

    def executar_post(self):
        """Rotina Autônoma de Verificação de Integridade de Hardware e Software (POST)"""
        print("⚡ BORN MBR: Inicializando Power-On Self-Test...")
        
        # 1. Checagem de Armazenamento e Permissões de Escrita
        if not os.access(self.diretorio_base, os.W_OK):
            print("⚠️ ERRO CRÍTICO DE HARDWARE: Sem permissão de escrita na unidade atual.")
            sys.exit(1)
            
        # 2. Varredura e Mapeamento de Arquivos de Sistema Obrigatórios
        arquivos_sistema = ["core.py", "fs_driver.py", "shell.py", "ia_pedagogica.py", "db_interpreter.py"]
        arquivos_ausentes = [arq for arq in arquivos_sistema if not os.path.exists(arq)]
        
        # Nota pedagógica: Quando compilado em .exe, o PyInstaller unifica esses arquivos internamente.
        # Esta checagem garante a integridade em modo de desenvolvimento local.
        if arquivos_ausentes and not getattr(sys, 'frozen', False):
            print(f"⚠️ AVISO DE SUBSISTEMA: Componentes ausentes no diretório: {arquivos_ausentes}")
            print(">> O Kernel tentará emular as rotinas básicas em memória temporária.")
        else:
            print("✅ Subsistemas IO.SYS, MSDOS.SYS e SGBD validados e mapeados.")
            
        # 3. Alocação de Recursos Físicos na RAM simulada
        print(f"✅ Alocando registradores de sessão. Unidade Atual: {os.path.basename(self.diretorio_base) or 'RAIZ'}")
        print("=" * 60)

    def iniciar_sistema(self):
        """Dispara a carga do Kernel e do Shell, entregando o controle ao Usuário"""
        self.executar_post()
        
        # Inicialização autônoma dos motores
        kernel = BornKernel()
        shell = BornShell()
        
        print(f"      SISTEMA OPERACIONAL PORTÁTIL BORN v{self.versao} ")
        print("   Mecanismo de Abstração e Controle de Arquivos/Drives ")
        print("=" * 60)

        while True:
            # 1. Entrada de Dados (I/O Input controlado pelo Shell)
            instrucao = shell.capturar_instrucao(kernel.atual, kernel.raiz)
            
            if instrucao.lower() == "sair":
                print("\n>> Desligando subsistemas lógicos do Born...")
                print(">> Liberação de registradores de memória concluída.")
                break
                
            # 2. Processamento e Saída de Resultados (Kernel/Driver)
            resultado = kernel.processar_comando(instrucao)
            if resultado:
                print(resultado)

if __name__ == "__main__":
    # O Bootloader detém o controle inicial absoluto da execução
    boot = BornBootloader()
    boot.iniciar_sistema()