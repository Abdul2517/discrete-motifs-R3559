"""Verification of T4. networkx is used ONLY for this check (allowed by the project spec).
Note: nx.triadic_census uses a different class order, so we map our 13 classes to nx names."""
import itertools, networkx as nx
from data_utils import *
from triad import triad_census
from triad_class import triad_class, CLASS_CODES as CONNECTED_CODES, EDGE_ORDER

# map our class k -> networkx triad name by building the representative triad of each code
def nx_name_of_code(code):
    G = nx.DiGraph(); G.add_nodes_from([0, 1, 2])
    for b, (i, j) in enumerate(EDGE_ORDER):
        if code >> b & 1: G.add_edge(i, j)
    return nx.triad_type(G)
NAME = [nx_name_of_code(c) for c in CONNECTED_CODES]
print("Our class -> nx triad name:", dict(enumerate(NAME, 1)))
assert len(set(NAME)) == 13

edges, _ = load_edges("data/email-Eu-core.txt")
dept = load_departments("data/email-Eu-core-department-labels.txt")

def check(nodes, es, label):
    ours = triad_census(nodes, es)
    G = nx.DiGraph(); G.add_nodes_from(nodes); G.add_edges_from(es)
    census = nx.triadic_census(G)
    theirs = [census[n] for n in NAME]
    es_set = set(es)
    brute = [0] * 13
    if len(nodes) <= 120:  # brute force C(n,3) as a 3rd independent check, small graphs only
        for a, b, c in itertools.combinations(nodes, 3):
            k = triad_class(a, b, c, es_set)
            if k: brute[k - 1] += 1
        assert brute == ours, (label, "brute-force mismatch")
    assert ours == theirs, (label, ours, theirs)
    print(f"{label}: OK  total connected triads = {sum(ours)}")

for d in range(42):
    nodes, sub = department_subgraph(edges, dept, d)
    if len(nodes) >= 3: check(nodes, sub, f"dept {d} ({len(nodes)} nodes)")
check(sorted(dept), edges, "FULL graph")
print("ALL CHECKS PASSED")
