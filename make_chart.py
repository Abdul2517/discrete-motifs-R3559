import json, sys
from plot_chart import plot_zscores

src = sys.argv[1] if len(sys.argv) > 1 else "results/results_department.json"
d = json.load(open(src))
P, r = d["parameters"], d["results"]
plot_zscores(r["A"]["z"], r["B"]["z"], P["R"], P["dept_A"], P["dept_B"],
             f"results/zscore_chart_R{P['R']}_department.png")
print("chart written to results/")
