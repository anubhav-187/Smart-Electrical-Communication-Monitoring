
SELECT
    transformer_id,
    ROUND(AVG(network_latency_ms), 2) AS avg_latency,
    ROUND(AVG(packet_loss_percent), 2) AS avg_packet_loss,
    ROUND(AVG(network_uptime_percent), 2) AS avg_uptime,
    MAX(network_latency_ms) AS max_latency
FROM transformer_monitoring
GROUP BY transformer_id
ORDER BY avg_latency DESC;
