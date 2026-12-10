# Random graphs vs Bellman-Ford: python3 test_main.py
import random
from main import run


def brute(n, edges, s):
    d = [None] * n
    d[s] = 0
    for _ in range(n):
        for u, v, w in edges:
            if d[u] is not None and (d[v] is None or d[u] + w < d[v]):
                d[v] = d[u] + w
    return d


for seed in range(500):
    r = random.Random(seed)
    n = r.randint(1, 12)
    edges = [(r.randrange(n), r.randrange(n), r.choice([0, 1, 5, 10**12])) for _ in range(r.randint(0, 30))]
    qs = [(r.randrange(n), r.randrange(n)) for _ in range(r.randint(1, 20))]
    text = f"{n} {len(edges)} {len(qs)}\n" + "".join(f"{u} {v} {w}\n" for u, v, w in edges) + "".join(f"{s} {t}\n" for s, t in qs)
    want = [brute(n, edges, s)[t] for s, t in qs]
    got = run(text.encode()).split()
    assert got == [str(-1 if x is None else x) for x in want], seed
print("ok")
