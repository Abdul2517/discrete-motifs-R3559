"""CS1005 Discrete Structures, Fall 2026 - Network motifs in email-Eu-core.

Group: 25i-0918, 21i-2517, 25i-0124
R = 918 + 2517 + 124 = 3559

Derived parameters (Section 5 of the project statement):
    pair number            = R mod 190            = 139 -> (i, j) = (9, 14)
    Department A           = top-20[9]            = dept 11  (29 nodes, 339 edges)
    Department B           = top-20[14]           = dept 5   (18 nodes, 147 edges)
    random networks        = 20 + (R mod 31)      = 45
    swap attempts          = (5 + R mod 6) x edges = 6 x edges (2034 for A, 882 for B)
    random seed            = R                    = 3559

Pipeline: T1 -> T2 -> T4 -> T5 -> T6 -> T7
    data_utils (T1, T2) -> triad_census (T4) -> triad_class (T3)
    randomize (T5) + triad_census -> zscores (T6) -> plot_chart (T7)

Usage:  python main.py            (uses R = 3559)
        python main.py --attempts-from full   (sensitivity run: 6 x edges of the full graph)
"""
import argparse, csv, json, os
from data_utils import (load_edges, load_departments, top20, derive_parameters,
                        department_subgraph)
from triad import triad_census
from zscores import null_counts, z_scores, label
from plot_chart import plot_zscores

R = 3559

ap = argparse.ArgumentParser()
ap.add_argument("--R", type=int, default=R)
ap.add_argument("--attempts-from", choices=["department", "full"], default="department",
                help="swap attempts = multiplier x edges of the department graph (default) "
                     "or of the full cleaned graph")
ap.add_argument("--out", default="results")
args = ap.parse_args()
os.makedirs(args.out, exist_ok=True)
R = args.R

# ---------------- T1: load, clean, top-20, parameters ----------------
edges, stats = load_edges("data/email-Eu-core.txt")
dept = load_departments("data/email-Eu-core-department-labels.txt")
top, counts = top20(edges, dept)
P = derive_parameters(R, top, len(edges))

print("=== T1: preprocessing ===")
print(f"raw lines {stats['raw']}, self-loops removed {stats['self_loops']}, "
      f"duplicates removed {stats['duplicates']} -> {stats['clean']} edges, "
      f"{len(dept)} nodes, {len(set(dept.values()))} departments")
print("Top-20 departments by internal edges (index: dept [edges]):")
print("  " + ", ".join(f"{i}: {d} [{counts[d]}]" for i, d in enumerate(top)))
print("\n=== T1: parameters ===")
print(f"R                 = {R}")
print(f"pair number       = R mod 190 = {P['pair_number']} -> (i, j) = {P['pair_indices']}")
print(f"Department A      = top-20[{P['pair_indices'][0]}] = dept {P['dept_A']}")
print(f"Department B      = top-20[{P['pair_indices'][1]}] = dept {P['dept_B']}")
print(f"random networks   = 20 + (R mod 31) = {P['num_random']}")
print(f"swap attempts     = {P['swap_multiplier']} x edges  (attempts-from = {args.attempts_from})")
print(f"seed              = {P['seed']}")

results = {}
for label_, d in (("A", P["dept_A"]), ("B", P["dept_B"])):
    # ---------------- T2: induced subgraph ----------------
    nodes, sub = department_subgraph(edges, dept, d)
    base = len(sub) if args.attempts_from == "department" else len(edges)
    attempts = P["swap_multiplier"] * base
    # ---------------- T4: real census ----------------
    real = triad_census(nodes, sub)
    # ---------------- T5 + T6: null model and Z-scores ----------------
    rnd = null_counts(nodes, sub, P["num_random"], attempts, P["seed"])
    mu, sd, z = z_scores(real, rnd)
    results[label_] = dict(dept=d, nodes=len(nodes), edges=len(sub), attempts=attempts,
                           real=real, mu=mu, sigma=sd, z=z)
    print(f"\n=== Dept {d} ({label_}): {len(nodes)} nodes, {len(sub)} edges (T2); "
          f"{attempts} swap attempts x {P['num_random']} networks ===")
    print(f"{'Class':>5} {'N(G)':>6} {'mu':>8} {'sigma':>7} {'Z':>7}  result")
    for k in range(13):
        print(f"{k+1:>5} {real[k]:>6} {mu[k]:>8.2f} {sd[k]:>7.2f} {z[k]:>7.2f}  {label(z[k])}")

tag = args.attempts_from
with open(f"{args.out}/zscores_{tag}.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["class", "N_A", "mu_A", "sigma_A", "Z_A", "label_A",
                "N_B", "mu_B", "sigma_B", "Z_B", "label_B"])
    for k in range(13):
        a, b = results["A"], results["B"]
        w.writerow([k + 1, a["real"][k], round(a["mu"][k], 3), round(a["sigma"][k], 3),
                    round(a["z"][k], 3), label(a["z"][k]),
                    b["real"][k], round(b["mu"][k], 3), round(b["sigma"][k], 3),
                    round(b["z"][k], 3), label(b["z"][k])])
with open(f"{args.out}/results_{tag}.json", "w") as f:
    json.dump({"parameters": {k: (list(v) if isinstance(v, tuple) else v) for k, v in P.items()},
               "results": results}, f, indent=1)
# ---------------- T7: chart ----------------
plot_zscores(results["A"]["z"], results["B"]["z"], R, P["dept_A"], P["dept_B"],
             f"{args.out}/zscore_chart_R{R}_{tag}.png")
print(f"\nSaved to {args.out}/")
