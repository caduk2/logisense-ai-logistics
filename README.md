# 📦 LogiSense — AI-Assisted Logistics Analytics

## 🎯 Visão Geral

**LogiSense** é um projeto de **análise logística automatizada** que integra **PostgreSQL, Python e LLMs (Gemini API)** para transformar dados operacionais em **insights acionáveis de negócio**.

O sistema analisa **KPIs logísticos**, identifica gargalos operacionais e gera **diagnósticos e recomendações automaticamente**, simulando o trabalho de um **analista sênior de logística**.

---

## ❓ Problema de Negócio

Empresas de e-commerce enfrentam desafios recorrentes como:

- atrasos na entrega  
- aumento do custo logístico  
- dificuldade em identificar gargalos regionais ou por operador  
- relatórios manuais e pouco acionáveis  

📌 **Decisões atrasadas geram custo operacional e perda de confiança do cliente.**

---

## 💡 Solução Proposta

O **LogiSense** resolve esse problema ao:

- Centralizar dados logísticos em um **modelo analítico**
- Calcular **KPIs estratégicos automaticamente**
- Utilizar **IA Generativa (Gemini API)** para:
  - interpretar métricas  
  - gerar diagnósticos  
  - sugerir ações práticas  

👉 O resultado é um **pipeline de dados → decisão**, e não apenas dashboards estáticos.

---

## 🧠 Arquitetura da Solução

```text
CSV (Olist Dataset)
        ↓
PostgreSQL (Modelagem + Views)
        ↓
KPIs Logísticos (Camada Semântica)
        ↓
Python (ETL + Automação)
        ↓
Gemini API (Análise Cognitiva)
        ↓
Relatório Inteligente



📁 Estrutura do Projeto

logisense-ai-logistics/
├── data/
│   ├── raw/
│   └── processed/
├── sql/
│   ├── logistics_views.sql
│   └── logistics_kpis.sql
├── automation/
│   ├── extract_kpis.py
│   ├── llm_analyzer.py
│   ├── prompts.py
│   └── config.py
├── dashboard/
└── README.md


📊 KPIs Logísticos Calculados

Taxa de entrega no prazo (%)

Percentual de pedidos com atraso

Atraso médio (dias)

Lead time médio

Custo médio de frete

Diagnóstico por estado e vendedor

Esses indicadores refletem SLAs reais de operações logísticas.



🤖 Uso de IA (Diferencial do Projeto)

O LLM atua como um analista logístico virtual, responsável por:

interpretar KPIs consolidados

identificar riscos operacionais

sugerir melhorias práticas

gerar resumo executivo para tomada de decisão

📌 A IA não acessa dados brutos, apenas métricas consolidadas — uma abordagem segura, escalável e profissional.


🛠️ Tecnologias Utilizadas

PostgreSQL — modelagem analítica e views de negócio

SQL — KPIs logísticos e camada semântica

Python — ETL, automação e integração

Pandas — manipulação de dados

Gemini API — análise cognitiva e geração de insights

Git/GitHub — versionamento



🚀 Resultados Obtidos

KPIs logísticos automatizados

Identificação clara de atrasos operacionais

Diagnósticos gerados por IA em segundos

Base pronta para dashboards e expansão



🔮 Próximos Passos

Dashboard interativo (Power BI ou Streamlit)

Monitoramento contínuo de SLAs

Alertas automáticos baseados em IA

Integração com APIs externas



👤 Sobre o Autor

Estudante de Análise e Desenvolvimento de Sistemas, com foco em:

Análise de Dados

Automação com IA

LLMs aplicados a negócio

Suporte à tomada de decisão

📩 Aberto a oportunidades de estágio em Dados / BI / Analytics (remoto ou híbrido).