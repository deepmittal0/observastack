# ObservaStack

**Portfolio project #16**  
**Target roles:** Cloud & DevOps  
**Suggested stack:** Prometheus, Grafana, CloudWatch, Python

## Status
The runnable example below demonstrates one part of the proposed stack using Python and SQLite.

## Data and security
Use synthetic or authorized data only. Keep API keys in environment variables and do not commit credentials or personal/confidential data.

## Worked example

Compare service latency with an illustrative objective. Run the example from the repository root using Python 3. It uses the standard library and opens an in-memory database.

```sh
python example/run.py
```

### Expected output

```text
service | p95_ms | target_ms | over_budget_ms
api | 320 | 250 | 70
worker | 85 | 100 | 0
```

Change the synthetic observations in [fixture.sql](example/fixture.sql), then rerun to see how the result changes. The calculation and ordering are in [report.sql](example/report.sql).

[Watch the illustrated example (MP4)](example/walkthrough.mp4)
