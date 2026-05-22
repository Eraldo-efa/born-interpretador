import os
from weasyprint import HTML

# Estrutura HTML aprimorada para a nova apostila didática
html_content = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Apostila de Estudo Dirigido - Born v2.0 (Alpha)</title>
    <style>
        @page {
            size: A4;
            margin: 20mm 15mm;
            @bottom-right {
                content: counter(page);
                font-family: 'Arial', sans-serif;
                font-size: 9pt;
                color: #7f8c8d;
            }
            @bottom-left {
                content: "SISTEMA BORN v2.0 (Alpha) - GUIA DE PRÁTICA APLICADA";
                font-family: 'Arial', sans-serif;
                font-size: 8pt;
                color: #16a085;
                font-weight: bold;
            }
        }
        
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            color: #2c3e50;
            line-height: 1.6;
            font-size: 10.5pt;
        }

        .header-banner {
            background-color: #1a252f;
            color: #ffffff;
            margin: -20mm -15mm 25px -15mm;
            padding: 35px 20mm;
            border-bottom: 5px solid #16a085;
        }

        .header-banner h1 {
            font-size: 24pt;
            margin: 0 0 8px 0;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: #16a085;
        }

        .header-banner h2 {
            font-size: 13pt;
            font-weight: 300;
            margin: 0;
            color: #ecf0f1;
        }

        h2 {
            font-size: 14pt;
            color: #1a252f;
            border-left: 4px solid #16a085;
            padding-left: 10px;
            margin-top: 30px;
            margin-bottom: 15px;
            page-break-after: avoid;
        }

        p {
            text-align: justify;
            margin-bottom: 12px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            font-size: 9.5pt;
            page-break-inside: avoid;
        }

        th {
            background-color: #1a252f;
            color: #ffffff;
            font-weight: bold;
            padding: 10px;
            border: 1px solid #34495e;
            text-align: left;
        }

        td {
            padding: 8px 10px;
            border: 1px solid #dcdde1;
        }

        tr:nth-child(even) {
            background-color: #f5f6fa;
        }

        .code-block {
            background-color: #2f3640;
            color: #f5f6fa;
            font-family: 'Courier New', Courier, monospace;
            padding: 12px;
            border-radius: 5px;
            margin: 15px 0;
            font-size: 9pt;
            white-space: pre-wrap;
            border-left: 5px solid #16a085;
            page-break-inside: avoid;
        }

        .callout {
            background-color: #e8f8f5;
            border-left: 4px solid #16a085;
            padding: 12px;
            margin: 15px 0;
            border-radius: 0 4px 4px 0;
            page-break-inside: avoid;
        }

        .exercise-card {
            background-color: #ffffff;
            border: 1px solid #dcdde1;
            border-top: 3px solid #2980b9;
            padding: 15px;
            margin-bottom: 20px;
            border-radius: 4px;
            page-break-inside: avoid;
        }

        .step-box {
            background-color: #f8f9fa;
            border: 1px solid #e2e8f0;
            padding: 12px;
            margin: 10px 0;
            border-radius: 4px;
        }
    </style>
</head>
<body>

    <div class="header-banner">
        <h1>BORN v2.0 (Alpha) - MANUAL DE PRÁTICA</h1>
        <h2>Guia de Navegação de Rotas, Criação de Projetos e Desenvolvimento Ágil</h2>
        <div style="font-size: 9pt; color: #bdc3c7; margin-top: 15px; text-align: right;">
            Autor: Nelson Silva &bull; Instrumento Aplicado de TDIC
        </div>
    </div>

    <h2>1. Navegação de Rotas Lógicas (Avançar, Recuar e Proteger a Raiz)</h2>
    <p>
        Diferente dos sistemas operacionais convencionais que utilizam o comando genérico <code>CD</code>, o Born v2.0 implementa operadores de deslocamento de barramento síncronos para proteger o escopo físico da aplicação.
    </p>
    
    <div class="step-box">
        <strong>Avançar na Rota (<code>&gt;&gt;</code>):</strong> Move o ponteiro do Kernel para dentro de um subdiretório existente.<br>
        <span style="color: #7f8c8d;">Exemplo:</span> <code>&gt;&gt; "nome_da_pasta"</code>
    </div>
    
    <div class="step-box">
        <strong>Retornar para a Raiz (<code>&lt;&lt;</code>):</strong> Recua o ponteiro para o diretório-pai imediato de forma absoluta, recalculando a variável em memória RAM emulada. Caso o usuário atinja a pasta raiz de boot, uma trava de escopo impede que o sistema saia do diretório do projeto, blindando o Windows.<br>
        <span style="color: #7f8c8d;">Exemplo:</span> <code>&lt;&lt;</code>
    </div>

    <h2>2. Criação de Pastas de Projeto e Estruturação de Arquivos HTML</h2>
    <p>
        Para iniciar o desenvolvimento de um infoproduto ou aplicação, o desenvolvedor utiliza os opcodes nativos de manipulação de disco (E/S). Veja o passo a passo concreto para erguer a infraestrutura de uma Landing Page:
    </p>

    <div class="code-block">
# Passo 1: Criar a pasta do seu novo projeto digital
p: "landing_page_venda"

# Passo 2: Entrar na pasta do projeto para isolar o escopo
>> "landing_page_venda"

# Passo 3: Criar o arquivo HTML estrutural do produto
f: "index.html"

# Passo 4: Listar a unidade para confirmar a criação física do hardware emulado
*
    </div>

    <h2>3. Tabela de Referência Rápida de Comandos Operacionais</h2>
    <table>
        <thead>
            <tr>
                <th>Ação Prática</th>
                <th>Sintaxe Born v2.0</th>
                <th>Comportamento do Sistema</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>Mapear Armazenamento</td>
                <td><code>*</code></td>
                <td>Varre o disco físico e classifica itens entre &lt;DIR&gt; e [FILE].</td>
            </tr>
            <tr>
                <td>Injetar Pasta / Projeto</td>
                <td><code>p: "nome"</code></td>
                <td>Chama o driver de E/S para alocar um novo diretório físico.</td>
            </tr>
            <tr>
                <td>Indexar Arquivo Vazio</td>
                <td><code>f: "nome.ext"</code></td>
                <td>Gera um arquivo (ex: .html, .txt, .js) na rota corrente.</td>
            </tr>
            <tr>
                <td>Navegar para Frente</td>
                <td><code>&gt;&gt; "nome"</code></td>
                <td>Altera o ponteiro de execução para a subpasta indicada.</td>
            </tr>
            <tr>
                <td>Recuar Diretório</td>
                <td><code>&lt;&lt;</code></td>
                <td>Sobe um nível de diretório de forma segura.</td>
            </tr>
            <tr>
                <td>Resetar a Tela</td>
                <td><code>limpar_tela</code></td>
                <td>Executa a rotina de limpeza do buffer visual do terminal.</td>
            </tr>
        </tbody>
    </table>

    <h2>4. Laboratório Prático: Exercícios de Dificuldade Crescente</h2>

    <div class="exercise-card">
        <div style="font-weight: bold; color: #2980b9; margin-bottom: 5px;">Nível 1: Fixação de Sintaxe e Movimentação Básica</div>
        <p><strong>Cenário:</strong> Você precisa checar quais arquivos estão na pasta atual e criar um ambiente isolado.</p>
        <strong>Instruções:</strong> Dê o boot no Born e digite sequencialmente os comandos para listar a rota, criar uma pasta chamada <code>"modulo_financeiro"</code> e avançar para dentro dela. Recue em seguida.
        <div style="font-size: 9pt; color: #7f8c8d; font-style: italic; margin-top: 5px;">Gabarito: * &rarr; p: "modulo_financeiro" &rarr; >> "modulo_financeiro" &rarr; <<</div>
    </div>

    <div class="exercise-card">
        <div style="font-weight: bold; color: #2980b9; margin-bottom: 5px;">Nível 2: Estruturação Completa de Infoproduto (Landing Page)</div>
        <p><strong>Cenário:</strong> Nelson precisa iniciar a estrutura de vendas do eBook "RENDA EXTRA INTELIGENTE".</p>
        <strong>Instruções:</strong> Construa a árvore de arquivos executando comandos que criem a pasta do infoproduto, naveguem para dentro dela e criem de uma só vez os arquivos <code>"index.html"</code> (página de vendas) e <code>"estilo.css"</code> (design).
        <div style="font-size: 9pt; color: #7f8c8d; font-style: italic; margin-top: 5px;">Gabarito: p: "renda_inteligente" &rarr; >> "renda_inteligente" &rarr; f: "index.html" &rarr; f: "estilo.css"</div>
    </div>

    <div class="exercise-card">
        <div style="font-weight: bold; color: #2980b9; margin-bottom: 5px;">Nível 3: Integração Híbrida Automática (Automação + SQL + IA)</div>
        <p><strong>Cenário:</strong> Validar o ecossistema completo simulando persistência de dados em lote.</p>
        <strong>Instruções:</strong> Crie um arquivo físico na sua pasta de trabalho externa chamado <code>"automacao.brn"</code> e insira as instruções para criar uma pasta chamada <code>"app_sistema"</code>, avançar até ela, disparar uma query SQL que crie a tabela <code>usuarios</code> e, por fim, listar tudo. Execute no Born usando o opcode de lote.
        <div style="font-size: 9pt; color: #7f8c8d; font-style: italic; margin-top: 5px;">Gabarito (conteúdo do script): p: "app_sistema" \n >> "app_sistema" \n sql: CREATE TABLE usuarios (nome TEXT); \n * &mdash; Execução: executar: "automacao.brn"</div>
    </div>

</body>
</html>
"""

pdf_output_path = "Apostila_Estudo_Dirigido_Born_v2.pdf"
html_temp_path = "temp_apostila_v2.html"

with open(html_temp_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print("⚡ Renderizando nova versão da apostila via WeasyPrint...")
HTML(html_temp_path).write_pdf(pdf_output_path)

if os.path.exists(html_temp_path):
    os.remove(html_temp_path)

print(f"🏆 Sucesso! Documento gerado com precisão cirúrgica: {pdf_output_path}")