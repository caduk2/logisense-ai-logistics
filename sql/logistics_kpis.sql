CREATE OR REPLACE VIEW logistics_kpis_summary AS
SELECT
    COUNT(*) AS total_orders,

    ROUND(AVG(on_time_flag) * 100, 2)
        AS on_time_delivery_percentage,

    ROUND(
        AVG(CASE WHEN delivery_delay_days > 0 THEN delivery_delay_days END),
        2
    ) AS avg_delay_days,

    ROUND(AVG(delivery_lead_time_days), 2)
        AS avg_lead_time_days,

    ROUND(AVG(freight_value), 2)
        AS avg_freight_cost,

    ROUND(
        SUM(CASE WHEN delivery_delay_days > 0 THEN 1 ELSE 0 END)::numeric
        / COUNT(*) * 100,
        2
    ) AS delayed_orders_percentage
FROM logistics_orders_view;

SELECT * FROM logistics_kpis_summary;
