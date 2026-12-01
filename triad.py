"""T4 (Member 1): triad census. Depends on Member 2's triad_class (T3)."""
from triad_class import triad_class


def triad_census(nodes, edges):
    """Counts N[1..13] of connected 3-subsets by class. Returns a list of 13 ints.

    Every connected triple has a node adjacent to the other two, so for each node v we take
    every pair {a, b} of its (undirected) neighbours. Triples are de-duplicated with a set,
    so each connected 3-subset is counted exactly once. No C(|V|,3) enumeration.
    """
    edge_set = set(edges)
    nbr = {n: set() for n in nodes}
    for u, v in edges:
        nbr[u].add(v)
        nbr[v].add(u)
    triples = set()
    for v in nodes:
        ns = sorted(nbr[v])
        for i in range(len(ns)):
            for j in range(i + 1, len(ns)):
                triples.add(tuple(sorted((v, ns[i], ns[j]))))
    counts = [0] * 13
    for a, b, c in triples:
        k = triad_class(a, b, c, edge_set)
        assert k != 0, "enumerated triple must be connected"
        counts[k - 1] += 1
    return counts
