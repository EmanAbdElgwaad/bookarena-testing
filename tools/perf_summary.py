import csv
import glob
import os
import statistics

LEVELS = (1, 10, 30)
P95_LIMIT = {1: 800, 10: 800, 30: 1500}


def read_run(path):
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["Name"] == "Aggregated":
                return {
                    "requests": int(row["Request Count"]),
                    "failures": int(row["Failure Count"]),
                    "p95": float(row["95%"]),
                    "rps": float(row["Requests/s"]),
                }
    raise ValueError("no Aggregated row in " + path)


lines = ["# Performance Results", "",
         "Computed by tools/perf_summary.py from docs/perf/*_stats.csv "
         "(median of 3 runs per level).", "",
         "| Users | Runs | Median p95 (ms) | Median throughput (req/s) | "
         "Error rate | AC-P1 | AC-P2 | AC-P3 |",
         "|---|---|---|---|---|---|---|---|"]
all_ok = True
for users in LEVELS:
    files = sorted(glob.glob(os.path.join("docs", "perf", "u%d_run*_stats.csv" % users)))
    runs = [read_run(p) for p in files]
    p95 = statistics.median(r["p95"] for r in runs)
    rps = statistics.median(r["rps"] for r in runs)
    total = sum(r["requests"] for r in runs)
    errors = 100.0 * sum(r["failures"] for r in runs) / total
    ac1 = errors <= 1.0
    ac2 = p95 <= P95_LIMIT[users]
    ac3 = rps >= 0.7 * users
    all_ok = all_ok and ac1 and ac2 and ac3
    mark = lambda ok: "PASS" if ok else "FAIL"
    lines.append("| %d | %d | %.0f | %.2f | %.2f%% | %s | %s | %s |" % (
        users, len(runs), p95, rps, errors, mark(ac1), mark(ac2), mark(ac3)))

lines += ["", "Overall: %s" % ("PASS, all criteria met at all load levels"
                              if all_ok else "FAIL, at least one criterion not met")]
text = "\n".join(lines) + "\n"
print(text)
with open(os.path.join("docs", "performance_results.md"), "w", encoding="utf-8") as f:
    f.write(text)
