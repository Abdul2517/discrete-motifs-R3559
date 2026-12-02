"""T5 (Member 3): degree-preserving randomization by double-edge swaps."""
import random
from collections import Counter


def degree_sequences(edges):
    out_deg = Counter(u for u, v in edges)
    in_deg = Counter(v for u, v in edges)
    return out_deg, in_deg


def randomize(edges, attempts, seed):
    """Return a randomized copy of `edges` after `attempts` double-edge-swap attempts.

    One attempt: pick two edges (a,b), (c,d) uniformly from the current edge list and replace
    them with (a,d), (c,b). Reject (leave graph unchanged) if a==d, c==b, (a,d) in E or
    (c,b) in E. Rejected attempts still count. The input list is never modified, so every
    random graph can start from the original G.
    """
    rng = random.Random(seed)
    cur = list(edges)
    present = set(cur)
    m = len(cur)
    for _ in range(attempts):
        i = rng.randrange(m)
        j = rng.randrange(m)
        a, b = cur[i]
        c, d = cur[j]
        # (i == j gives a==c, b==d, so (a,d)=(a,b) is in E and the attempt is rejected)
        if a == d or c == b or (a, d) in present or (c, b) in present:
            continue
        present.remove((a, b)); present.remove((c, d))
        present.add((a, d)); present.add((c, b))
        cur[i] = (a, d)
        cur[j] = (c, b)

    # ---- check: every node's in- and out-degree is unchanged, graph still simple ----
    assert degree_sequences(cur) == degree_sequences(edges), "degree sequence changed!"
    assert len(set(cur)) == len(cur) == len(edges), "parallel edges or edge count changed!"
    assert all(u != v for u, v in cur), "self-loop created!"
    return cur
