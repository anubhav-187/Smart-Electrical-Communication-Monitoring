
SELECT
    transformer_id,
    COUNT(*) AS high_priority_records,
    ROUND(AVG(temperature_c), 2) AS avg_temperature,
    ROUND(AVG(load_percent), 2) AS avg_load
FROM transformer_monitoring
WHERE maintenance_priority = 'HIGH'
GROUP BY transformer_id
ORDER BY high_priority_records DESC;
