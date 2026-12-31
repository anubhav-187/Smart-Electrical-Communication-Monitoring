
-- Query 1: Transformer-wise performance summary

SELECT
    transformer_id,
    ROUND(AVG(voltage_v), 2) AS avg_voltage,
    ROUND(AVG(current_a), 2) AS avg_current,
    ROUND(AVG(temperature_c), 2) AS avg_temperature,
    ROUND(AVG(load_percent), 2) AS avg_load
FROM transformer_monitoring
GROUP BY transformer_id
ORDER BY avg_temperature DESC;
