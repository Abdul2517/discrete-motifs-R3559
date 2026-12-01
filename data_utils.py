"""T1 + T2: load/clean data, rank departments, derive parameters, build department subgraphs."""
from collections import defaultdict
from itertools import combinations


def load_edges(path):
    """Read 'u v' lines. Returns (cleaned_edge_list, stats). Removes self-loops and duplicates."""
    raw = []
    with open(path) as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2:
                raw.append((int(parts[0]), int(parts[1])))
    no_loops = [(u, v) for u, v in raw if u != v]
    seen = set()
    clean = []
    for e in no_loops:
        if e not in seen:
            seen.add(e)
            clean.append(e)
    stats = {"raw": len(raw), "self_loops": len(raw) - len(no_loops),
             "duplicates": len(no_loops) - len(clean), "clean": len(clean)}
    return clean, stats


def load_departments(path):
    """Returns dict node -> department id."""
    dept = {}
    with open(path) as f:
        for line in f:
            parts = line.split()
            if len(parts) == 2:
                dept[int(parts[0])] = int(parts[1])
    return dept


def internal_edge_counts(edges, dept):
    """Number of edges with both endpoints in the same department."""
    counts = defaultdict(int)
    for u, v in edges:
        if dept[u] == dept[v]:
            counts[dept[u]] += 1
    return counts


def top20(edges, dept):
    """Departments ranked by internal edges (largest first, ties -> smaller dept ID). Top 20."""
    counts = internal_edge_counts(edges, dept)
    ranked = sorted(set(dept.values()), key=lambda d: (-counts.get(d, 0), d))
    return ranked[:20], counts


def derive_parameters(R, top20_list, num_edges):
    """All group parameters from R (Section 5 of the project statement)."""
    pairs = [(i, j) for i in range(20) for j in range(i + 1, 20)]  # lexicographic, 190 pairs
    pair_no = R % 190
    i, j = pairs[pair_no]
    return {
        "R": R,
        "pair_number": pair_no,
        "pair_indices": (i, j),
        "dept_A": top20_list[i],
        "dept_B": top20_list[j],
        "num_random": 20 + (R % 31),
        "swap_multiplier": 5 + (R % 6),
        "swap_attempts_full_graph": (5 + (R % 6)) * num_edges,
        "seed": R,
    }


def department_subgraph(edges, dept, d):
    """T2: induced subgraph G[V_D] -> (sorted node list, edge list with both endpoints in D)."""
    nodes = sorted(n for n, dd in dept.items() if dd == d)
    members = set(nodes)
    sub_edges = [(u, v) for u, v in edges if u in members and v in members]
    return nodes, sub_edges
