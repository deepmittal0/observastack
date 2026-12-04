-- Compare service latency with an illustrative objective.
SELECT service,p95_ms,target_ms,MAX(0,p95_ms-target_ms) AS over_budget_ms
FROM observations
ORDER BY over_budget_ms DESC;
