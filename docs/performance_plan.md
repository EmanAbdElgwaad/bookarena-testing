# Performance Test Plan (Locust)

Defined BEFORE running the experiment.

## Objective
Check that the BookArena search, issue and return flows stay fast and error-free under growing concurrent load, on an authorized local system.

## System and environment
- BookArena, Flask development server (debug off), SQLite database, one local machine.
- Performance database `instance/perf_project.db`, rebuilt before every run: 200 books, 100 members, no loans.
- The server is restarted before every run. No other heavy program is running.

## Workload (one virtual user)
Each user waits 0.5 to 1.5 seconds between tasks and picks a task by weight:
| Task | Weight | Requests |
|---|---|---|
| Search a book by title | 5 | POST /books/search/ |
| List books | 3 | GET /books/ |
| Borrow then return a book | 2 | POST /transaction/add, POST /transactions/return |
| List transactions | 1 | GET /transactions |

Each virtual user uses its own member, so the 5-loan limit is never reached.

## Load levels and justification
| Users | Reason |
|---|---|
| 1 | Baseline without concurrency |
| 10 | Realistic peak for a small university library |
| 30 | About 3 times the peak, to look for the breaking point |

## Method
- Duration: 60 seconds per run. Ramp-up: 10 users per second.
- Each level is repeated 3 times under the same conditions (fresh database and server each time).
- The decision uses the median of the 3 runs for each metric. All raw runs are kept in `docs/perf/`.
- Metrics: p95 response time, throughput (requests per second), error rate, request count.

## Acceptance criteria
| ID | Criterion |
|---|---|
| AC-P1 | Error rate is at most 1% at every load level |
| AC-P2 | p95 response time is at most 800 ms at 1 and 10 users, and at most 1500 ms at 30 users |
| AC-P3 | Throughput is at least 0.7 x number of users requests per second (each user issues about 1 task per second) |

The experiment passes only if all three criteria are met at all three load levels.
