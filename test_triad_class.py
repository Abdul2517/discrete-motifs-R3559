from itertools import permutations
from triad_class import *

def test_16_orbits_13_connected():
    orbits = orbit_table()
    assert len(orbits) == 16
    assert sum(len(v) for v in orbits.values()) == 64
    connected = sorted(c for c in orbits if c in CLASS_OF_CODE)
    assert connected == CLASS_CODES
    assert sorted(set(orbits) - set(CLASS_CODES)) == [0, 1, 5]

def test_each_code_maps_to_its_class():
    for k, code in enumerate(CLASS_CODES, 1):
        E = {(i, j) for bit, (i, j) in enumerate(EDGE_ORDER) if code >> bit & 1}
        assert triad_class(0, 1, 2, E) == k

def test_relabelling_invariance():
    for conf in range(64):
        E = {(i, j) for bit, (i, j) in enumerate(EDGE_ORDER) if conf >> bit & 1}
        base = triad_class(0, 1, 2, E)
        for p in permutations((0, 1, 2)):
            relabelled = {(p[i], p[j]) for i, j in E}
            assert triad_class(0, 1, 2, relabelled) == base

def test_disconnected_returns_0():
    assert triad_class(0, 1, 2, set()) == 0
    assert triad_class(0, 1, 2, {(0, 1)}) == 0
    assert triad_class(0, 1, 2, {(0, 1), (1, 0)}) == 0

def test_hand_example():
    E = {(10, 20), (20, 30), (10, 30)}
    assert triad_class(10, 20, 30, E) == 5 and canonical_code(10, 20, 30, E) == 11

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
