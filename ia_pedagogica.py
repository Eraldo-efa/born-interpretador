# ia_pedagogica.py - Assistente Técnico e Supervisor de Sintaxe
import difflib

class BornIAPedagogica:
    def __init__(self):
        # Tabela de instruções válidas no ecossistema Born v2.0
        self.comandos_validos = ["*", "ver:", "copiar:", "limpar:", "renomear:", "hora:", "p:", "f:", ">>", "<<", "executar:", "sair", "limpar_tela"]
        
        # Base de conhecimento para tradução didática (Humana)
        self.dicas_contextuais = {
            "p:": "Dica Born: O comando 'p:' injeta pastas. Use aspas se houver espaços. Ex: p: \"meu projeto\"",
            "f:": "Dica Born: O comando 'f:' indexa arquivos vazios. Lembre-se da extensão. Ex: f: \"index.html\"",
            ">>": "Dica Born: Para avançar na rota de uma pasta, use '>>' seguido do nome dela.",
            "limpar:": "⚠️ ALERTA: Esse comando remove dados das unidades. Para subdiretórios, use o modificador '-r'."
        }

    def analisar_erro(self, comando_digitado, erro_original):
        """Intercepta o erro da máquina e traduz pedagogicamente para o desenvolvedor."""
        print("\n" + "=" * 55)
        print("🤖 ASSISTENTE TÉCNICO BORN (IA PEDAGÓGICA)")
        print("=" * 55)
        
        partes = comando_digitado.strip().split()
        if not partes:
            print("Entrada vazia detectada. Digite '*' para mapear o diretório.")
            return

        palavra_chave = partes[0].lower()

        # Tenta adivinhar se foi um erro de digitação por aproximação léxica
        sugestoes = difflib.get_close_matches(palavra_chave, self.comandos_validos, n=1, cutoff=0.6)
        
        if sugestoes:
            cmd_sugerido = sugestoes[0]
            print(f"Humano, você quis dizer '{cmd_sugerido}' em vez de '{palavra_chave}'?")
            if cmd_sugerido in self.dicas_contextuais:
                print(f"\n{self.dicas_contextuais[cmd_sugerido]}")
        else:
            # Identifica comandos clássicos de outros SOs (DOS/Linux) mal adaptados
            if palavra_chave in ["dir", "ls"]:
                print("Análise: Você executou uma instrução clássica de outro ecossistema.")
                print("Correção: No Born, usamos o símbolo '*' para listar o armazenamento.")
            elif palavra_chave in ["cd", "chdir"]:
                print("Análise: Tentativa de navegação de rota via 'CD'.")
                print("Correção: No Born, use '>>' para avançar ou '<<' para retornar.")
            elif palavra_chave in ["clear", "cls"]:
                print("Correção: Para resetar a interface do terminal, use 'limpar_tela'.")
            else:
                print(f"Instrução desconhecida: '{palavra_chave}' não consta na tabela de opcodes.")
                print("Dica: Digite 'ajuda' (ou envie um comando incorreto) para acionar a assistência.")
        
        print(f"Detalhe de baixo nível (Máquina): {erro_original}")
        print("=" * 55 + "\n")