# 📦 LogiSense — AI-Assisted Logistics Analytics

## 💡 Visão Geral do Projeto

**LogiSense** é uma solução de **análise logística automatizada** que utiliza o poder do **PostgreSQL**, **Python** e **LLMs (Gemini API)** para transformar dados operacionais brutos em **insights de negócio acionáveis**.

O objetivo principal é **simular um analista sênior de logística**, analisando KPIs logísticos, identificando gargalos operacionais e gerando **diagnósticos e recomendações estratégicas** de forma autônoma.

---

## 🎯 Problema de Negócio Abordado

Empresas de e-commerce e varejo enfrentam desafios críticos em suas cadeias de suprimentos, como:

- Atrasos recorrentes na entrega de pedidos  
- Aumento do custo logístico sem visibilidade clara das causas  
- Dificuldade em identificar gargalos específicos (por região, operador ou produto)  
- Relatórios manuais demorados e pouco acionáveis  

📌 **Atraso na Decisão:**  
A falta de insights rápidos e precisos resulta em **custos operacionais elevados** e perda de **satisfação e confiança do cliente**.

---

## ✅ Solução Proposta

O **LogiSense** estabelece um pipeline de dados eficiente para resolver esses problemas:

- **Centralização de Dados:** Consolida dados logísticos em um modelo analítico robusto no PostgreSQL  
- **Cálculo Automático de KPIs:** Gera métricas estratégicas automaticamente por meio de views e scripts SQL  
- **Análise Cognitiva com IA:** Utiliza IA Generativa (Gemini API) para:
  - Interpretar os KPIs consolidados  
  - Gerar diagnósticos detalhados dos problemas  
  - Sugerir ações práticas de melhoria  

👉 O resultado é um **pipeline dados → decisão**, entregando **relatórios inteligentes**, e não apenas dashboards estáticos.

---

## 🧠 Arquitetura da Solução

O projeto segue uma arquitetura baseada em etapas, garantindo **segurança** e **escalabilidade**:

```text
CSV (Olist Dataset - Exemplo)
        ↓
PostgreSQL (Modelagem + Views e Funções)
        ↓
KPIs Logísticos (Camada Semântica)
        ↓
Python (ETL + Automação)
        ↓
Gemini API (Análise Cognitiva)
        ↓
Relatório Inteligente (Output)



📁 Estrutura do Projeto

logisense-ai-logistics/
├── data/
│   ├── raw/                  # Dados brutos de entrada (e.g., CSV)
│   └── processed/            # Dados após o processamento (ETL)
├── sql/
│   ├── logistics_views.sql   # Scripts SQL para criação de views
│   └── logistics_kpis.sql    # Scripts SQL para cálculo de KPIs
├── automation/
│   ├── extract_kpis.py       # Extração dos KPIs do banco de dados
│   ├── llm_analyzer.py       # Análise cognitiva com Gemini
│   ├── prompts.py            # Definição dos prompts da IA
│   └── config.py             # Configurações de ambiente (DB/API)
├── dashboard/                # (Futuro) Dashboards (Power BI / Streamlit)
└── requirements.txt          # Dependências Python

📊 KPIs Logísticos Chave

Os indicadores calculados refletem SLAs reais de operações logísticas:

Taxa de entrega no prazo (%)

Percentual de pedidos com atraso

Atraso médio (dias)

Lead time médio

Custo médio de frete

Diagnóstico por estado

Diagnóstico por vendedor / operador

🤖 Uso de IA (Diferencial)

O LLM (Gemini API) atua como um analista logístico virtual, sendo responsável por:

Interpretar os resultados dos KPIs

Identificar riscos e gargalos operacionais

Sugerir melhorias práticas e priorizadas

Gerar um resumo executivo pronto para tomada de decisão

📌 Segurança e Escala:
A IA trabalha exclusivamente com métricas consolidadas, nunca acessando dados transacionais brutos, garantindo uma abordagem segura e profissional.

🛠️ Tecnologias Utilizadas
Tecnologia	Função
PostgreSQL	Modelagem analítica, armazenamento e views de negócio

SQL	Camada semântica e cálculo de KPIs logísticos
Python	ETL, automação do pipeline e orquestração

Pandas	Manipulação e preparação de dados
Gemini API	Análise cognitiva e geração de insights

Git / GitHub	Versionamento e colaboração


🚀 Configuração e Instalação
1️⃣ Pré-requisitos

Python 3.x

PostgreSQL

Chave de API válida do Google Gemini

2️⃣ Clonagem do Repositório
git clone https://github.com/caduk2/logisense-ai-logistics.git
cd logisense-ai-logistics

3️⃣ Configuração do Ambiente Python
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

pip install -r requirements.txt

4️⃣ Configuração do PostgreSQL

Crie um banco de dados vazio (ex: logisense_db)

Importe os dados brutos (ex: CSV do Olist)

Execute os scripts SQL:

psql -d logisense_db -f sql/logistics_views.sql
psql -d logisense_db -f sql/logistics_kpis.sql

5️⃣ Configuração das Variáveis de Ambiente

Edite o arquivo automation/config.py (ou utilize variáveis de ambiente):

DB_CONFIG = {
    "host": "localhost",
    "database": "logisense_db",
    "user": "seu_usuario",
    "password": "sua_senha"
}

GEMINI_API_KEY = "SUA_CHAVE_AQUI"

6️⃣ Execução do Pipeline
# Extração dos KPIs
python automation/extract_kpis.py

# Análise cognitiva e geração do relatório
python automation/llm_analyzer.py


📄 O output será um diagnóstico logístico completo, com insights e recomendações geradas pela IA.

🔮 Próximos Passos (Roadmap)

Dashboard interativo (Power BI ou Streamlit)

Monitoramento contínuo de SLAs

Alertas automáticos baseados em desvios

Integração com APIs de rastreio ou TMS

👤 Sobre o Autor

Carlos Tavares
Estudante de Análise e Desenvolvimento de Sistemas

Foco em:

Análise de Dados

Automação com IA

LLMs aplicados a negócios

Suporte à tomada de decisão

📧 Aberto a oportunidades:
Vagas de estágio em Dados / BI / Analytics (remoto ou híbrido)