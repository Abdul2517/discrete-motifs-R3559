# CS1005 Discrete Structures: Network Motifs

## Group
- Member 1: 25i-0918
- Member 2 (group leader): 21i-2517
- Member 3: 25i-0124

Section: A & B

## Parameters
- R = 918 + 2517 + 124 = 3559
- Pair number: 139 -> (9, 14)
- Department A: 11 (29 nodes, 339 edges)
- Department B: 5 (18 nodes, 147 edges)
- Random networks: 45
- Swap attempts: 6 x edges (2034 for A, 882 for B)
- Seed: 3559

## Member 2 (21i-2517)
Responsible for:
- **T3:** triad classification and tests (`triad_class.py`, `test_triad_class.py`)
- **T7:** Z-score chart (`plot_chart.py`, `make_chart.py`)
## Member 3 (25i-0124)
Responsible for:
- **T5:** degree-preserving randomization and tests (`randomize.py`, `test_randomize.py`)
- **T6:** Z-scores (`zscores.py`)
- **T8:** comparison of the two departments
## Sources and AI assistance
- The T3 and T7 code is based on the reference code in the member 2 work package.
- Claude was used to update the chart code for R = 3559, remove code comments,
  run the tests and draft this README.

## How to run
T3 example and tests:
```
python triad_class.py
python test_triad_class.py
```

T7 chart (needs matplotlib and `results/results_department.json`, which will be added later):
```
pip install matplotlib
python make_chart.py



```

