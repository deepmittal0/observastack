# ObservaStack — SLO Latency Lab

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Calculates nearest-rank p95 latency and evaluates it against a configurable service-level objective. Designed as a local monitoring exercise with synthetic samples.

```mermaid
flowchart LR
 A[Input] --> B[Validation]
 B --> C[Decision logic]
 C --> D[Result]
```

## Quick start
Python 3.11+; no third-party dependencies.

```bash
python slo_monitor.py 100 210 320 --target 250
python -m unittest discover -s tests
```

## Limitations and next steps
A Prometheus/Grafana stack, instrumented service, and live incident alerting are not included in this baseline.
