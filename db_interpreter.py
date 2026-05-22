# db_interpreter.py - Interpretador SQL Híbrido Portátil para Born v2.0
import os
import shlex

class BornDBInterpreter:
    def __init__(self, diretorio_atual):
        self.diretorio = diretorio_atual

    def executar_query(self, instrucao_completa):
        """Analisa a sintaxe SQL e executa a operação em lote no arquivo físico."""
        # Limpa e formata a string da query
        query = instrucao_completa.strip().replace(";", "")
        tokens = shlex.split(query)
        
        if not tokens:
            return "⚠️ Erro SQL: Instrução vazia."
            
        comando_sql = tokens[0].upper()

        try:
            # --- COMANDO: CREATE TABLE ---
            if comando_sql == "CREATE" and tokens[1].upper() == "TABLE":
                tabela = tokens[2].lower()
                # Extrai os campos definidos entre parênteses
                campos_brutos = query.split("(")[1].split(")")[0]
                campos = [c.strip().split()[0] for c in campos_brutos.split(",")]
                
                caminho_arquivo = os.path.join(self.diretorio, f"{tabela}.sql")
                if os.path.exists(caminho_arquivo):
                    return f"🤖 DB: Tabela '{tabela}' já existe nesta rota de armazenamento."
                    
                cabecalho = "[" + "|".join(campos) + "]\n"
                with open(caminho_arquivo, 'w', encoding='utf-8') as f:
                    f.write(cabecalho)
                return f"🤖 DB: Tabela '{tabela}' gerada com sucesso na unidade."

            # --- COMANDO: INSERT INTO ---
            elif comando_sql == "INSERT" and tokens[1].upper() == "INTO":
                tabela = tokens[2].lower()
                caminho_arquivo = os.path.join(self.diretorio, f"{tabela}.sql")
                
                if not os.path.exists(caminho_arquivo):
                    return f"⚠️ Erro DB: Tabela '{tabela}' não existe."

                # Isolamento dos valores da query
                valores_brutos = query.split("VALUES")[1].replace("(", "").replace(")", "").strip()
                valores = [v.strip().replace("'", "").replace('"', '') for v in valores_brutos.split(",")]
                
                # Auto-incremento do ID lógico baseado nas linhas existentes
                with open(caminho_arquivo, 'r', encoding='utf-8') as f:
                    linhas = f.readlines()
                novo_id = len(linhas) # Conta linhas para gerar o ID sequencial
                
                nova_linha = f"{novo_id}|" + "|".join(valores) + "\n"
                with open(caminho_arquivo, 'a', encoding='utf-8') as f:
                    f.write(nova_linha)
                return f"🤖 DB: Registro inserido com sucesso em '{tabela}' (ID: {novo_id})."

            # --- COMANDO: SELECT * FROM ---
            elif comando_sql == "SELECT":
                if tokens[1] == "*" and tokens[2].upper() == "FROM":
                    tabela = tokens[3].lower()
                    caminho_arquivo = os.path.join(self.diretorio, f"{tabela}.sql")
                    
                    if not os.path.exists(caminho_arquivo):
                        return f"⚠️ Erro DB: Tabela '{tabela}' não mapeada."

                    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
                        conteudo = f.readlines()
                    
                    # Formatação visual da tabela no terminal humana
                    saida = [f"\n📊 Dados da Tabela: {tabela}.sql"]
                    saida.append("-" * 45)
                    for linha in conteudo:
                        elementos = linha.strip().replace("[", "").replace("]", "").split("|")
                        saida.append("\t|\t".join(elementos))
                    saida.append("-" * 45)
                    return "\n".join(saida)

            return "⚠️ Erro SQL: Sintaxe DDL/DML não suportada nesta versão portátil."

        except Exception as e:
            return f"⚠️ Falha de Processamento no Motor SQL: {e}"