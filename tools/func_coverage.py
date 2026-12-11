import json
import sys

src, dst = sys.argv[1], sys.argv[2]
with open(src, encoding="utf-8") as f:
    data = json.load(f)

utils = next(
    v for k, v in data["files"].items()
    if k.replace("\\", "/").endswith("app/utils.py")
)

rows = ["Function | Statements | Statement % | Branches | Branch % | Missing lines | Missing branches"]
for name in ("calculate_total_fine", "check_borrow_eligibility"):
    fn = utils["functions"][name]
    s = fn["summary"]
    rows.append(
        f"{name} | {s['covered_lines']}/{s['num_statements']} | "
        f"{s['percent_statements_covered']:.0f}% | "
        f"{s['covered_branches']}/{s['num_branches']} | "
        f"{s['percent_branches_covered']:.0f}% | "
        f"{fn['missing_lines']} | {fn['missing_branches']}"
    )

text = "\n".join(rows)
print(text)
with open(dst, "w", encoding="utf-8") as f:
    f.write(text + "\n")
