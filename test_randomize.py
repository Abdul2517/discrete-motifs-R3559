from randomize import randomize, degree_sequences
from data_utils import load_edges, load_departments, department_subgraph

edges, _ = load_edges("data/email-Eu-core.txt")
dept = load_departments("data/email-Eu-core-department-labels.txt")
_, sub = department_subgraph(edges, dept, 5)

def test_degrees_preserved_and_graph_changes():
    new = randomize(sub, 6 * len(sub), 3559)          # asserts degrees inside randomize()
    assert degree_sequences(new) == degree_sequences(sub)
    assert set(new) != set(sub)                       # graph actually changed
    assert len(set(new)) == len(sub)                  # still simple, same number of edges

def test_same_seed_same_graph_diff_seed_diff_graph():
    assert randomize(sub, 882, 7) == randomize(sub, 882, 7)
    assert randomize(sub, 882, 7) != randomize(sub, 882, 8)

def test_input_not_modified():
    before = list(sub)
    randomize(sub, 882, 1)
    assert sub == before

def test_zero_attempts_returns_same_graph():
    assert randomize(sub, 0, 1) == sub

def test_one_swap_by_hand():
    # edges (1,2) and (3,4): swap gives (1,4) and (3,2); degrees unchanged
    new = randomize([(1, 2), (3, 4)], 200, 5)
    assert set(new) in ({(1, 2), (3, 4)}, {(1, 4), (3, 2)})

def test_full_graph_degrees():
    new = randomize(edges, 20000, 3)
    assert degree_sequences(new) == degree_sequences(edges)

if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"): f(); print("PASS", n)
