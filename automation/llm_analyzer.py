import os
import json
from dotenv import load_dotenv
from google import genai 
from google.genai import types 
from google.genai.errors import APIError
from extract_kpis import extract_kpis
from prompts import LOGISTICS_ANALYSIS_PROMPT

load_dotenv()

# Esquema JSON (mantido como você definiu, que está excelente)
analysis_schema = types.Schema(
    type=types.Type.OBJECT,
    properties={
        "executive_summary": types.Schema(type=types.Type.STRING),
        "critical_metrics": types.Schema(
            type=types.Type.ARRAY,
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
            items=types.Schema(type=types.Type.STRING)
        ),
        "risks": types.Schema(
            type=types.Type.ARRAY,
            items=types.Schema(type=types.Type.STRING)
        ),
    },
    required=["executive_summary", "critical_metrics", "actions_recommended", "risks"]
)

def analyze_logistics():
    # Certifique-se de que o nome no .env é exatamente este
    api_key = os.getenv("GOOGLE_API_KEY") 
    
    if not api_key:
        return "Erro de Configuração: GOOGLE_API_KEY ausente no .env."

    try:
        # Inicializa o cliente usando a nova sintaxe
        client = genai.Client(api_key=api_key)
        print("✅ Cliente GenAI inicializado com sucesso!")

        # Extração dos dados do banco
        df = extract_kpis()
        if df is None or df.empty:
            return "Erro: Nenhum dado encontrado no banco de dados para análise."
            
        metrics_text = df.to_string(index=False)
        prompt = LOGISTICS_ANALYSIS_PROMPT.format(metrics=metrics_text)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=analysis_schema
            )
        )

        
        # O SDK novo retorna o JSON já tratado se configurado corretamente
        # mas json.loads garante que trabalhamos com um dicionário puro
        return json.loads(response.text)
        
    except APIError as e:
        return f"❌ Erro de API (Verifique sua chave): {e}"
    except Exception as e:
        return f"❌ Erro inesperado: {e}"

def format_analysis_output(analysis_data):
    """Formata o dicionário de análise para o terminal."""
    if isinstance(analysis_data, str):
        return analysis_data # Se for mensagem de erro
        
    output = [
        "\n" + "="*50,
        "      📦 LOGISTICS AI EXECUTIVE ANALYSIS 🚀          ",
        "="*50,
        f"\n## 1. 📋 SUMÁRIO EXECUTIVO\n{'-'*50}\n{analysis_data['executive_summary']}",
        f"\n## 2. 📊 MÉTRICAS CRÍTICAS\n{'-'*50}"
    ]
    
    for m in analysis_data['critical_metrics']:
        output.append(f"• {m['kpi']}: {m['value']} | Status: {m['status']}")

    output.append(f"\n## 3. 🚨 AÇÕES RECOMENDADAS\n{'-'*50}")
    for a in analysis_data['actions_recommended']:
        output.append(f"• {a}")

    output.append(f"\n## 4. ⚠️ RISCOS\n{'-'*50}")
    for r in analysis_data['risks']:
        output.append(f"• {r}")

    output.append("="*50)
    return '\n'.join(output)

if __name__ == "__main__":
    result = analyze_logistics()
    print(format_analysis_output(result))