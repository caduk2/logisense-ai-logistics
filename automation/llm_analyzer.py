import os
import json # Necessário para carregar o JSON da resposta
from dotenv import load_dotenv 

# Importações do SDK
from google import genai 
from google.genai.errors import APIError
from google.genai import types 

from extract_kpis import extract_kpis
from prompts import LOGISTICS_ANALYSIS_PROMPT

load_dotenv() 

# ----------------------------------------------
# DEFINIÇÃO DO ESQUEMA JSON PARA A SAÍDA
# ----------------------------------------------
analysis_schema = types.Schema(
    type=types.Type.OBJECT,
    description="Análise logística estruturada e focada no executivo.",
    properties={
        "executive_summary": types.Schema(
            type=types.Type.STRING,
            description="Um parágrafo de 3-4 frases resumindo as 3 principais descobertas logísticas."
        ),
        "critical_metrics": types.Schema(
            type=types.Type.ARRAY,
            description="Lista de 3 a 5 KPIs mais importantes com status.",
            items=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "kpi": types.Schema(type=types.Type.STRING),
                    "value": types.Schema(type=types.Type.STRING),
                    "status": types.Schema(type=types.Type.STRING, enum=["Bom", "Ruim", "Estável", "Crítico"]),
                },
                required=["kpi", "value", "status"]
            )
        ),
        "actions_recommended": types.Schema(
            type=types.Type.ARRAY,
            items=types.Schema(type=types.Type.STRING),
            description="3 ações táticas e imediatas que o executivo deve tomar nos próximos 30 dias."
        ),
        "risks": types.Schema(
            type=types.Type.ARRAY,
            items=types.Schema(type=types.Type.STRING),
            description="Os 2 maiores riscos logísticos e seu potencial impacto operacional ou financeiro."
        ),
    },
    required=["executive_summary", "critical_metrics", "actions_recommended", "risks"]
)


def analyze_logistics():
    api_key = os.getenv("GEMINI_API_KEY") 
    client = None

    if api_key:
        try:
            # Inicializa o cliente GenAI
            client = genai.Client(api_key=api_key)
            print("✅ Cliente GenAI inicializado com sucesso!")

        except APIError as e:
            return f"Erro de API: {e}" 
        except Exception as e:
            return f"Erro inesperado: {e}"
    else:
        return "Erro de Configuração: GEMINI_API_KEY ausente."
    
    
    if client is None:
        return "Falha na inicialização do cliente."

    # --- Prepara os dados e o prompt ---
    # Assume-se que 'extract_kpis' está funcionando corretamente
    try:
        df = extract_kpis()
        metrics_text = df.to_string(index=False)
    except Exception as e:
        return f"Erro ao extrair KPIs: {e}"

    prompt = LOGISTICS_ANALYSIS_PROMPT.format(metrics=metrics_text)

    # --- Chamada da API com Configuração JSON ---
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=analysis_schema 
            )
        )
        
        # O TEXTO DE RESPOSTA AGORA É UMA STRING JSON
        analysis_data = json.loads(response.text)
        return analysis_data # Retorna o objeto Python (dicionário)
        
    except APIError as e:
        return f"❌ Erro ao gerar conteúdo com o modelo: {e}"
    except json.JSONDecodeError:
        # Se o modelo falhar em gerar JSON válido
        return f"❌ Erro de decodificação JSON. Saída bruta: {response.text}"
    except Exception as e:
        return f"❌ Erro inesperado durante a geração: {e}"

def format_analysis_output(analysis_data):
    """Formata o dicionário de análise JSON para uma saída amigável ao terminal/executivo."""
    if isinstance(analysis_data, str):
        # Retorna a string de erro se a análise falhar
        return analysis_data
        
    output = []
    
    output.append("==================================================")
    output.append("      📦 LOGISTICS AI EXECUTIVE ANALYSIS 🚀        ")
    output.append("==================================================")
    
    # 1. Sumário Executivo
    output.append("\n## 1. 📋 SUMÁRIO EXECUTIVO")
    output.append("--------------------------------------------------")
    output.append(analysis_data['executive_summary'])
    
    # 2. Métricas Críticas
    output.append("\n## 2. 📊 MÉTRICAS CRÍTICAS (SNAPSHOT)")
    output.append("--------------------------------------------------")
    for metric in analysis_data['critical_metrics']:
        output.append(f"• **{metric['kpi']}:** {metric['value']} (Status: {metric['status']})")

    # 3. Ações Imediatas
    output.append("\n## 3. 🚨 AÇÕES IMEDIATAS RECOMENDADAS (Próximos 30 dias)")
    output.append("--------------------------------------------------")
    for action in analysis_data['actions_recommended']:
        output.append(f"• {action}")
        
    # 4. Riscos e Impacto
    output.append("\n## 4. ⚠️  RISCOS E IMPACTO POTENCIAL")
    output.append("--------------------------------------------------")
    for risk in analysis_data['risks']:
        output.append(f"• {risk}")

    output.append("==================================================")
    return '\n'.join(output)

if __name__ == "__main__":
    raw_analysis = analyze_logistics()
    final_output = format_analysis_output(raw_analysis)
    print(final_output)