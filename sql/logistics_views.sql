CREATE OR REPLACE VIEW logistics_orders_view AS
SELECT
    o.order_id,

    o.order_purchase_timestamp::date AS purchase_date,
    o.order_estimated_delivery_date::date AS estimated_delivery_date,
    o.order_delivered_customer_date::date AS delivered_date,

    -- Lead time total (dias)
    (o.order_delivered_customer_date::date - o.order_purchase_timestamp::date)
        AS delivery_lead_time_days,

    -- Atraso em dias (0 se entregou no prazo)
    GREATEST(
        (o.order_delivered_customer_date::date - o.order_estimated_delivery_date::date),
        0
    ) AS delivery_delay_days,

    -- Flag de entrega no prazo
    CASE
        WHEN o.order_delivered_customer_date <= o.order_estimated_delivery_date
        THEN 1
        ELSE 0
    END AS on_time_flag,

    oi.freight_value,
    oi.seller_id,
    c.customer_state

FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN customers c
    ON o.customer_id = c.customer_id

WHERE
    o.order_status = 'delivered';
