# core.py - Atualização do Canal de Redirecionamento SQL
import os
import shlex
from fs_driver import FileSystemDriver
from ia_pedagogica import BornIAPedagogica
from db_interpreter import BornDBInterpreter  # INJEÇÃO DO NOVO MOTOR SQL

class BornKernel:
    def __init__(self):
        self.raiz = os.getcwd()
        self.atual = self.raiz
        self.memoria = {}
        self.pilha_reversao = []
        self.ia = BornIAPedagogica()

    def processar_comando(self, linha):
        linha_limpa = linha.strip()
        if not linha_limpa or linha_limpa.startswith("#"): 
            return None
        
        # 1. CANAL OCULTO: SQL INTERPRETER
        if linha_limpa.lower().startswith("sql:"):
            query_interna = linha_limpa[4:].strip()
            interpretador_db = BornDBInterpreter(self.atual)
            return interpretador_db.executar_query(query_interna)

        # 2. INTERCEPTAÇÃO INCONDICIONAL DE ROTAS (Correção de Erro Sintático)
        if linha_limpa == "<<":
            diretorio_pai = os.path.abspath(os.path.join(self.atual, ".."))
            # Trava de segurança: impede saída da raiz definida no boot
            if len(self.atual) <= len(self.raiz) or self.atual == diretorio_pai:
                self.atual = self.raiz
                return f"Aviso Born: Limite da unidade atingido. Rota corrente: {self.atual}"
            self.atual = diretorio_pai
            return f"Retorno para: {self.atual}"

        if linha_limpa.startswith(">>"):
            alvo_bruto = linha_limpa[2:].strip().strip('"').strip("'")
            if not alvo_bruto:
                raise IndexError("Alvo de navegação não especificado após '>>'.")
            
            driver = FileSystemDriver()
            alvo = driver.resolver_caminho(self.atual, alvo_bruto, self.memoria)
            if os.path.isdir(alvo):
                self.atual = alvo
                return f"Nova Rota: {self.atual}"
            raise FileNotFoundError(f"A rota '{alvo_bruto}' não existe no disco físico.")

        # 3. PROCESSAMENTO DOS DEMAIS OPCODES
        tokens = shlex.split(linha_limpa)
        comando = tokens[0].lower()
        driver = FileSystemDriver()

        try:
            # --- MANUTENÇÃO DOS COMANDOS INTERNOS EXISTENTES ---
            if len(tokens) >= 3 and tokens[1] == "=":
                self.memoria[tokens[0]] = tokens[2]
                return f"Registrador [{tokens[0]}] alocado."

            if comando == "*":
                return self.listar_subdiretórios()

            elif comando == "limpar_tela":
                os.system('cls' if os.name == 'nt' else 'clear')
                return None

	    elif comando == "<<":
                # Altera para o diretório pai de forma absoluta
                diretorio_pai = os.path.abspath(os.path.join(self.atual, ".."))
                
                # Impede o usuário de escapar da raiz do projeto (Segurança de Escopo)
                if len(self.atual) <= len(self.raiz) or self.atual == diretorio_pai:
                    self.atual = self.raiz
                    return f"Aviso Born: Limite da unidade atingido. Rota: {self.atual}"
                
                self.atual = diretorio_pai
                return f"Retorno para: {self.atual}"

if comando == "<<":
    # Tratamento absoluto sem depender do analisador de tokens complexos
    diretorio_pai = os.path.abspath(os.path.join(self.atual, ".."))
    if len(self.atual) <= len(self.raiz) or self.atual == diretorio_pai:
        self.atual = self.raiz
        return f"Aviso Born: Limite atingido. Rota: {self.atual}"
    self.atual = diretorio_pai
    return f"Retorno para: {self.atual}"

elif comando == ">>":
    if len(tokens) < 2:
        raise IndexError("Alvo de navegação não especificado.")
    alvo = driver.resolver_caminho(self.atual, tokens[1], self.memoria)
    if os.path.isdir(alvo):
        self.atual = alvo
        return f"Nova Rota: {self.atual}"
    raise FileNotFoundError(f"A rota '{tokens[1]}' não existe.")

            elif comando == ">>":
                alvo = driver.resolver_caminho(self.atual, tokens[1], self.memoria)
                if os.path.isdir(alvo):
                    self.atual = alvo
                    return f"Nova Rota: {self.atual}"
                raise FileNotFoundError(f"A rota '{tokens[1]}' não existe no disco físico.")

            # Se a instrução falhar, cai nas interrupções tratadas pela IA
            if comando not in self.ia.comandos_validos:
                raise NameError("Comando inexistente na tabela de opcodes do Born.")

        except Exception as erro:
            self.ia.analisar_erro(linha, erro)
            return None

    def listar_subdiretórios(self):
        itens = os.listdir(self.atual)
        saida = [f"\n📂 Unidade: {self.atual}"]
        for item in itens:
            caminho = os.path.join(self.atual, item)
            tipo = "<DIR>" if os.path.isdir(caminho) else "[FILE]"
            saida.append(f"  {tipo}\t{item}")
        return "\n".join(saida)