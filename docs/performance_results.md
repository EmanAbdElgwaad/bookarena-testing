# Performance Results

Computed by tools/perf_summary.py from docs/perf/*_stats.csv (median of 3 runs per level).

| Users | Runs | Median p95 (ms) | Median throughput (req/s) | Error rate | AC-P1 | AC-P2 | AC-P3 |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 48 | 1.21 | 0.00% | PASS | PASS | PASS |
| 10 | 3 | 86 | 11.50 | 0.00% | PASS | PASS | PASS |
| 30 | 3 | 470 | 31.21 | 0.00% | PASS | PASS | PASS |

Overall: PASS, all criteria met at all load levels
