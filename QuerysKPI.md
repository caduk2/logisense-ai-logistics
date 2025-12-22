🧠 CONJUNTO DE KPIs (NÚCLEO DO PROJETO)

Vamos criar 5 KPIs principais (suficiente para impressionar).

1️⃣ KPI — Taxa de Entrega no Prazo (%)

Pergunta de negócio:

Estamos cumprindo o SLA?

SELECT
    ROUND(AVG(on_time_flag) * 100, 2) AS on_time_delivery_percentage
FROM logistics_orders_view;


📌 Interpretação:

95% → excelente

90–95% → atenção

< 90% → problema operacional

2️⃣ KPI — Atraso Médio (dias)

Pergunta:

Quando atrasa, atrasa quanto?

SELECT
    ROUND(AVG(delivery_delay_days), 2) AS avg_delivery_delay_days
FROM logistics_orders_view
WHERE delivery_delay_days > 0;

3️⃣ KPI — Lead Time Médio (dias)

Pergunta:

Quanto tempo leva do pedido à entrega?

SELECT
    ROUND(AVG(delivery_lead_time_days), 2) AS avg_lead_time_days
FROM logistics_orders_view;

4️⃣ KPI — Custo Médio de Frete

Pergunta:

Quanto custa entregar um pedido?

SELECT
    ROUND(AVG(freight_value), 2) AS avg_freight_cost
FROM logistics_orders_view;

5️⃣ KPI — % de Pedidos com Atraso

Pergunta:

Qual proporção falha no SLA?

SELECT
    ROUND(
        SUM(CASE WHEN delivery_delay_days > 0 THEN 1 ELSE 0 END)::numeric
        / COUNT(*) * 100,
        2
    ) AS delayed_orders_percentage
FROM logistics_orders_view;

🧱 KPIs DE DIAGNÓSTICO (ONDE VOCÊ SE DIFERENCIA)

Agora vamos além do óbvio.

🔍 Atrasos por Estado (TOP 10)
SELECT
    customer_state,
    ROUND(AVG(delivery_delay_days), 2) AS avg_delay_days,
    COUNT(*) AS total_orders
FROM logistics_orders_view
WHERE delivery_delay_days > 0
GROUP BY customer_state
ORDER BY avg_delay_days DESC
LIMIT 10;


👉 Linguagem de gestor:

“Estados com maior risco logístico.”

🔍 Atrasos por Vendedor (TOP 10)
SELECT
    seller_id,
    ROUND(AVG(delivery_delay_days), 2) AS avg_delay_days,
    COUNT(*) AS total_orders
FROM logistics_orders_view
WHERE delivery_delay_days > 0
GROUP BY seller_id
HAVING COUNT(*) > 50
ORDER BY avg_delay_days DESC
LIMIT 10;


👉 Aqui você demonstra pensamento operacional real.

🧠 DICA SÊNIOR (OURO)

👉 Não mostre todas as queries no LinkedIn.
Mostre:

O problema

Os KPIs

O impacto

O raciocínio

As queries ficam no GitHub.