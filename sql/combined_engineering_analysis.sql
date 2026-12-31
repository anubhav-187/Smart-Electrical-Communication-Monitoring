
SELECT
    transformer_id,

    ROUND(AVG(voltage_v), 2) AS avg_voltage,
    ROUND(AVG(current_a), 2) AS avg_current,
    ROUND(AVG(temperature_c), 2) AS avg_temperature,
    ROUND(AVG(load_percent), 2) AS avg_load,

    ROUND(AVG(network_latency_ms), 2) AS avg_latency,
    ROUND(AVG(packet_loss_percent), 2) AS avg_packet_loss,
    ROUND(AVG(network_uptime_percent), 2) AS avg_uptime,

    SUM(CASE
        WHEN maintenance_priority = 'HIGH'
        THEN 1 ELSE 0
    END) AS high_priority_count

FROM transformer_monitoring

GROUP BY transformer_id

ORDER BY high_priority_count DESC;
