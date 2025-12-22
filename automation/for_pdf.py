import webbrowser
import os
import time
# Biblioteca para gerar o PDF
from fpdf import FPDF 

### 1. FUNÇÃO PARA GERAR O ARQUIVO PDF ###
def gerar_pdf(nome_arquivo, titulo, conteudo):
    """Cria um arquivo PDF com o título e conteúdo especificados."""
    
    pdf = FPDF()
    pdf.add_page()

    # Configuração para o Título
    pdf.set_font("Arial", "B", 16) # Fonte Arial, Negrito (Bold), tamanho 16
    pdf.set_text_color(24, 100, 171) # Cor azul escura para o título
    pdf.cell(0, 10, titulo, 0, 1, 'C') # Cria a célula do título (alinhado ao Centro)
    
    pdf.ln(5) # Pula linha para espaçamento
    
    # Configuração para o Conteúdo
    pdf.set_font("Arial", size=12) # Fonte Arial, tamanho 12
    pdf.set_text_color(0, 0, 0) # Cor preta padrão
    
    # Adiciona o conteúdo do texto ao PDF. O multi_cell suporta múltiplas linhas.
    pdf.multi_cell(0, 8, conteudo) 
    
    # Salva o arquivo no sistema de arquivos
    pdf.output(nome_arquivo)
    
    # Retorna o caminho absoluto do arquivo para que o webbrowser o encontre corretamente
    return os.path.abspath(nome_arquivo)

### 2. FUNÇÃO PARA ABRIR NO NAVEGADOR ###
def abrir_no_navegador(caminho_arquivo_pdf):
    """Abre o arquivo PDF local no navegador padrão do sistema."""
    
    # O 'file:///' é essencial para indicar que é um arquivo local
    url = f'file:///{caminho_arquivo_pdf}'
    
    # Abre o caminho do arquivo PDF. O navegador fará o display dele.
    webbrowser.open(url) 

### 3. BLOCO PRINCIPAL DE EXECUÇÃO ###
if __name__ == "__main__":
    
    # --- DADOS QUE SERÃO COLOCADOS NO PDF ---
    titulo_relatorio = "Comentários de Bloco em Python"
    
    conteudo_texto = """
    Para comentar um BLOCO de código (várias linhas) em Python, você pode usar aspas triplas ou a cerquilha (#) por linha.

    1. ASPAS TRIPLAS (Docstrings):
    Embora seja para documentação, se não for atribuída a uma variável ou usada como docstring, o interpretador a ignora, servindo como comentário de bloco:

    Exemplo:
    \"\"\"
    Este é um bloco
    de comentário
    usando aspas triplas.
    \"\"\"

    2. CERQUILHA (#) EM CADA LINHA:
    Mais tradicionalmente, você usa o atalho da IDE (Ctrl + / ou Cmd + /) para adicionar a cerquilha em cada linha do bloco selecionado.

    Exemplo:
    # Este é um bloco
    # de comentário
    # linha por linha.
    """
    
    nome_do_arquivo = "Relatorio_Python.pdf"
    
    print(f"Iniciando a geração do PDF: {nome_do_arquivo}...")
    
    # 1. Gera o PDF e obtém o caminho completo
    try:
        caminho_completo_pdf = gerar_pdf(nome_do_arquivo, titulo_relatorio, conteudo_texto)
        print("PDF gerado com sucesso.")

        # 2. Abre no Navegador
        # Uma pequena pausa (1 segundo) para garantir que o sistema de arquivos finalizou o salvamento antes de abrir.
        time.sleep(1) 
        print(f"Abrindo o arquivo no navegador: {caminho_completo_pdf}")
        abrir_no_navegador(caminho_completo_pdf)
        
    except Exception as e:
        print(f"Ocorreu um erro durante a execução: {e}")
        print("Certifique-se de ter instalado a biblioteca fpdf2: 'pip install fpdf2'")