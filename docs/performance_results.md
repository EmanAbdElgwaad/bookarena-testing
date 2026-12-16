# Performance Results

Computed by tools/perf_summary.py from docs/perf/*_stats.csv (median of 3 runs per level).

| Users | Runs | Median p95 (ms) | Median throughput (req/s) | Error rate | AC-P1 | AC-P2 | AC-P3 |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 48 | 1.21 | 0.00% | PASS | PASS | PASS |
| 10 | 3 | 86 | 11.50 | 0.00% | PASS | PASS | PASS |
| 30 | 3 | 470 | 31.21 | 0.00% | PASS | PASS | PASS |

Overall: PASS, all criteria met at all load levels

## Chart and interpretation

Chart: docs/perf_chart.png (median of 3 runs per load level, red marks show the acceptance limits defined before the experiment).

- All three criteria were met at 1, 10 and 30 users: 0% errors, median p95 of 48, 86 and 470 ms (limits 800, 800 and 1500 ms), throughput 1.21, 11.50 and 31.21 req/s (minimum 0.7 x users).
- Users grew 30 times (1 to 30) while p95 grew about 10 times, and throughput grew almost linearly (about 1 request per second per user), so the system kept up with the offered load.
- At 30 users the slowest operations were return book and list transactions (average roughly 300 ms), while search stayed around 12 to 15 ms. Possible cause: database writes and listing all transactions on SQLite. This is a hypothesis, not proven.
- Limits: one machine, Locust and server together, 60 seconds per run, small database (200 books, 100 members).
