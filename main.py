import os
import sys
from heapq import heappop, heappush


def dijkstra(s, adj, n):
    # -1 = unreached; lazy-deletion heap, stale entries skipped by distance check
    dist = [-1] * n
    dist[s] = 0
    heap = [(0, s)]
    while heap:
        d, u = heappop(heap)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            dv = dist[v]
            if dv < 0 or nd < dv:
                dist[v] = nd
                heappush(heap, (nd, v))
    return dist


def run(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        u, v, w = nums[p], nums[p + 1], nums[p + 2]
        p += 3
        adj[u].append((v, w))
    # keep only the lightest of parallel edges; drop self-loops (never help)
    for u in range(n):
        e = adj[u]
        if len(e) > 1:
            best = {}
            for v, w in e:
                if v != u and w < best.get(v, w + 1):
                    best[v] = w
            adj[u] = list(best.items())
        elif e and e[0][0] == u:
            adj[u] = []
    cache = {}
    out = []
    for _ in range(q):
        s, t = nums[p], nums[p + 1]
        p += 2
        d = cache.get(s)
        if d is None:
            d = cache[s] = dijkstra(s, adj, n)
        out.append(str(d[t]))
    return "\n".join(out) + "\n"


def main():
    src = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(src):
        for name in os.listdir(src):
            if name.endswith(".in"):
                with open(os.path.join(src, name), "rb") as f:
                    ans = run(f.read())
                with open(os.path.join(dst, name[:-3] + ".out"), "w") as f:
                    f.write(ans)
    else:
        sys.stdout.write(run(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
