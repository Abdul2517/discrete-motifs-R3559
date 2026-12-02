# CS1005 Discrete Structures, Fall 2026: Network Motifs in the email-Eu-core Network

## Group
| Member | Roll no. | GitHub | Responsible for |
|---|---|---|---|
| Member 1 | 25i-0918 | fatimaijaz008 | T1, T2, T4, main pipeline |
| Member 2 (group leader) | 21i-2517 | Abdul2517 | T3, T7, repository |
| Member 3 | 25i-0124 | shawaizt05 | T5, T6, T8 |

Section: A & B

## R and derived parameters
R = 918 + 2517 + 124 = **3559**

| Parameter | Value |
|---|---|
| Pair number = R mod 190 | 139 -> (i, j) = (9, 14) |
| Department A = top-20[9] | dept 11 (29 nodes, 339 edges) |
| Department B = top-20[14] | dept 5 (18 nodes, 147 edges) |
| Random networks = 20 + (R mod 31) | 45 |
| Swap attempts = (5 + R mod 6) x edges | 6 x edges (2034 for A, 882 for B) |
| Random seed | 3559 |

Top-20 departments by internal edges (index 0 to 19):
14, 4, 7, 21, 1, 10, 17, 0, 15, **11**, 19, 13, 16, 36, **5**, 9, 8, 22, 37, 20

## How to run
Run all commands from this folder. Python 3 is required.
```
pip install -r requirements.txt
python main.py                  # T1-T7 for R = 3559: parameters, counts, Z-scores, chart
python triad_class.py           # T3 hand example
python test_triad_class.py      # T3 tests
python test_randomize.py        # T5 tests (degrees unchanged)
python check_t4.py              # checks the T4 counts
python make_chart.py            # redraws the T7 chart from results/results_department.json
```
`main.py` writes its output to `results/`. `results/main_output.txt` holds its printed output.

## Files
| File | Task | Contents |
|---|---|---|
| `data/` | T1 | SNAP email-Eu-core edges and department labels |
| `data_utils.py` | T1, T2 | load and clean edges, top-20, parameters, department subgraphs |
| `triad_class.py` | T3 | 6-bit canonical code and `triad_class` |
| `triad.py` | T4 | triad census using neighbour pairs |
| `randomize.py` | T5 | `randomize(edges, attempts, seed)` with degree asserts |
| `zscores.py` | T6 | random-network counts, mean, population std, Z-scores |
| `plot_chart.py`, `make_chart.py` | T7 | grouped bar chart of Z-scores |
| `main.py` | all | runs T1 to T7 for R = 3559 |
| `test_triad_class.py`, `test_randomize.py`, `check_t4.py` | checks | tests for T3 and T5, check for T4 |

No graph library is used in the core code. `networkx` is used only in `check_t4.py`.

## T1: preprocessing
Raw file: 25,571 lines. 642 self-loops removed, 0 duplicates, leaving **24,929 edges**, 1,005 nodes and
42 departments. Departments are ranked by internal edges (both endpoints in the department), with ties
broken by the smaller ID.

## T3: triad classification
`triad_class(a, b, c, edges)` computes the 6-bit code of the triad for each of the 6 orderings of the
nodes (bit 0 = 0->1, 1 = 0->2, 2 = 1->0, 3 = 1->2, 4 = 2->0, 5 = 2->1) and takes the minimum. The 13
connected canonical codes (3, 6, 7, 10, 11, 15, 21, 23, 25, 27, 30, 31, 63) are Classes 1 to 13. Any other
code means the triad is not connected. The function takes the edge set as a fourth argument because it
needs the edges.

Hand example: nodes 10, 20, 30 with edges 10->20, 20->30, 10->30.

| Order (x0, x1, x2) | Edges as bits | Code |
|---|---|---|
| (10, 20, 30) | 0->1, 0->2, 1->2 | 1 + 2 + 8 = **11** |
| (10, 30, 20) | 0->1, 0->2, 2->1 | 35 |
| (20, 10, 30) | 1->0, 1->2, 0->2 | 14 |
| (20, 30, 10) | 2->0, 2->1, 0->1 | 49 |
| (30, 10, 20) | 1->2, 2->0, 1->0 | 28 |
| (30, 20, 10) | 2->1, 2->0, 1->0 | 52 |

The minimum is 11, which is **Class 5**.

## T4: triad census
| Class | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A (dept 11) | 125 | 24 | 403 | 11 | 29 | 95 | 54 | 194 | 2 | 28 | 27 | 339 | 387 |
| B (dept 5) | 8 | 20 | 61 | 12 | 11 | 22 | 39 | 62 | 0 | 28 | 29 | 105 | 78 |

Every connected triple has a node joined to the other two. For each node we take every pair of its
neighbours, sort the triple and store it in a set, so each connected triple is counted once. We do not
enumerate all C(n, 3) triples.

`nx.triadic_census` was used **only to check** these counts (it orders the classes differently, so
`check_t4.py` maps our classes to its names). The counts also match a brute-force C(n, 3) count on every
department with up to 120 nodes, and networkx on the full graph (972,294 connected triads).

## T5: randomize
`randomize(edges, attempts, seed)` performs double-edge swaps: pick (a, b) and (c, d) at random and replace
them with (a, d) and (c, b). The attempt is rejected if a = d, c = b, (a, d) is in E or (c, b) is in E.
Rejected attempts still count. Each random graph starts from the original department graph. Every call
asserts that every node's in- and out-degree, the number of edges and simplicity are unchanged.

## T6: Z-scores (45 random networks, seed 3559)
Z = (N(G) - mu) / sigma with the population standard deviation, and Z = 0 if sigma = 0. A class is a motif
if Z > 2 and an anti-motif if Z < -2.

| Class | N A | mu A | sigma A | **Z A** | N B | mu B | sigma B | **Z B** |
|---|---|---|---|---|---|---|---|---|
| 1 | 125 | 141.04 | 9.17 | -1.75 | 8 | 16.44 | 3.23 | **-2.62** |
| 2 | 24 | 62.09 | 9.23 | **-4.12** | 20 | 25.84 | 5.31 | -1.10 |
| 3 | 403 | 388.96 | 17.81 | 0.79 | 61 | 54.42 | 6.67 | 0.99 |
| 4 | 11 | 19.71 | 5.61 | -1.55 | 12 | 17.20 | 3.70 | -1.41 |
| 5 | 29 | 56.27 | 10.63 | **-2.57** | 11 | 21.78 | 5.61 | -1.92 |
| 6 | 95 | 123.73 | 10.32 | **-2.78** | 22 | 23.82 | 4.50 | -0.41 |
| 7 | 54 | 71.49 | 9.86 | -1.77 | 39 | 46.33 | 6.25 | -1.17 |
| 8 | 194 | 138.58 | 19.10 | **2.90** | 62 | 44.07 | 9.37 | 1.91 |
| 9 | 2 | 6.87 | 3.17 | -1.53 | 0 | 3.44 | 2.33 | -1.48 |
| 10 | 28 | 79.84 | 13.37 | **-3.88** | 28 | 36.07 | 7.57 | -1.07 |
| 11 | 27 | 31.53 | 6.33 | -0.72 | 29 | 20.16 | 3.58 | **2.47** |
| 12 | 339 | 382.62 | 14.20 | **-3.07** | 105 | 118.24 | 9.25 | -1.43 |
| 13 | 387 | 328.69 | 10.93 | **5.33** | 78 | 69.98 | 7.09 | 1.13 |

- Dept 11 (A): motifs 8 and 13; anti-motifs 2, 5, 6, 10 and 12.
- Dept 5 (B): motif 11; anti-motif 1.

**Sensitivity check.** We base the swap attempts on the department's edges. Using the full graph's edges
(6 x 24,929 = 149,574 attempts, `python main.py --attempts-from full`) gives the same motifs and
anti-motifs for dept 11 and keeps class 1 as an anti-motif in dept 5 (Z = -3.40), but dept 5's class 11
drops to Z = 1.82, just under the threshold.

## T7: chart
![Z-score chart](results/zscore_chart_R3559_department.png)

Grouped bars for classes 1 to 13 (blue = dept 11, orange = dept 5), dashed lines at Z = +2 and -2, and
R = 3559 in the title.

## T8: how the two departments communicate differently
Dept 11 is built on two-way communication. Its motifs are the fully reciprocated triangle (class 13,
Z = 5.3) and a person with two-way links to two colleagues (class 8, Z = 2.9). Patterns that mix one-way
edges into a closed or nearly closed triangle are anti-motifs: the chain (class 2), the feed-forward loop
(class 5) and the partly reciprocated triangles (classes 6, 10 and 12). So when three people in dept 11
are in contact, they tend to reply to each other fully, and one-way relays are rarer than the degree
sequence predicts. Dept 5 has fewer significant patterns. Its only motif is class 11 (Z = 2.5), where one
person writes to two colleagues who email each other but don't write back, and its only anti-motif is the
one-way out-star (class 1, Z = -2.6). Dept 5 avoids pure broadcasting, but its triangles are not pushed
towards full reciprocity (class 13 has Z = 1.1 there). Dept 5 has only 18 people, so its Z-scores sit
closer to the threshold and are less certain.

## Contributions
Commit history: https://github.com/Abdul2517/discrete-motifs-R3559/commits/main

- **Member 1 (25i-0918, fatimaijaz008):** responsible for T1, T2 and T4. Committed the data,
  `data_utils.py`, `triad.py`, `check_t4.py`, `main.py` and the results.
- **Member 2 (21i-2517, Abdul2517):** responsible for T3 and T7. Created the repository and committed
  `triad_class.py`, `test_triad_class.py`, `plot_chart.py`, `make_chart.py`, `requirements.txt`,
  `.gitignore` and the README.
- **Member 3 (25i-0124, shawaizt05):** responsible for T5, T6 and T8. Committed `randomize.py`,
  `test_randomize.py` and `zscores.py`.

## Sources and AI assistance
- The code comes from reference work packages (one per member). We checked it, updated it for R = 3559
  and ran it.
- Claude (an AI assistant) was used to update the code for R = 3559, write `main.py`, remove comments,
  run the tests and checks, and draft this README, including the T8 paragraph.
- Data: SNAP email-Eu-core (https://snap.stanford.edu/data/email-Eu-core.html).
- Method: Milo et al. (2002), "Network Motifs: Simple Building Blocks of Complex Networks", Science 298.
