import csv, glob, os, statistics
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LEVELS = (1, 10, 30)
LIMIT = (800, 800, 1500)
p95, rps = [], []
for u in LEVELS:
    runs = []
    for p in sorted(glob.glob(os.path.join("docs", "perf", "u%d_run*_stats.csv" % u))):
        with open(p, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["Name"] == "Aggregated":
                    runs.append((float(row["95%"]), float(row["Requests/s"])))
    p95.append(statistics.median(r[0] for r in runs))
    rps.append(statistics.median(r[1] for r in runs))

labels = [str(u) for u in LEVELS]
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].bar(labels, p95, color="#4c78a8")
ax[0].plot(labels, LIMIT, "r_--", markersize=30, label="acceptance limit")
ax[0].set_title("Median p95 response time (ms)")
ax[0].set_xlabel("Virtual users")
ax[0].legend()
ax[1].bar(labels, rps, color="#59a14f")
ax[1].plot(labels, [0.7 * u for u in LEVELS], "r_--", markersize=30, label="acceptance minimum")
ax[1].set_title("Median throughput (req/s)")
ax[1].set_xlabel("Virtual users")
ax[1].legend()
plt.tight_layout()
plt.savefig(os.path.join("docs", "perf_chart.png"), dpi=150)
print("saved docs/perf_chart.png", p95, rps)
