from itertools import permutations

EDGE_ORDER = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]
CLASS_CODES = [3, 6, 7, 10, 11, 15, 21, 23, 25, 27, 30, 31, 63]
CLASS_OF_CODE = {code: k for k, code in enumerate(CLASS_CODES, start=1)}

def code_for_order(edges, order):
    code = 0
    for bit, (i, j) in enumerate(EDGE_ORDER):
        if (order[i], order[j]) in edges:
            code |= 1 << bit
    return code

def canonical_code(a, b, c, edges):
    return min(code_for_order(edges, p) for p in permutations((a, b, c)))

def triad_class(a, b, c, edges):
    return CLASS_OF_CODE.get(canonical_code(a, b, c, edges), 0)

def orbit_table():
    orbits = {}
    for conf in range(64):
        edges = {(i, j) for bit, (i, j) in enumerate(EDGE_ORDER) if conf >> bit & 1}
        canon = min(code_for_order(edges, p) for p in permutations((0, 1, 2)))
        orbits.setdefault(canon, []).append(conf)
    return orbits

if __name__ == "__main__":
    E = {(10, 20), (20, 30), (10, 30)}
    print("Hand example: nodes 10,20,30 with edges 10->20, 20->30, 10->30")
    for p in permutations((10, 20, 30)):
        print(f"  order {p}: code = {code_for_order(E, p)}")
    print("  canonical code =", canonical_code(10, 20, 30, E),
          "-> Class", triad_class(10, 20, 30, E))
