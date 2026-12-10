import os
import sys
from heapq import heappop, heappush


def dijkstra(s, adj, n, targets):
    # lazy-deletion heap; stops once every target asked from s is settled
    dist = [-1] * n
    done = bytearray(n)
    dist[s] = 0
    left = len(targets)
    heap = [(0, s)]
    while heap:
        d, u = heappop(heap)
        if done[u]:
            continue
        done[u] = 1
        if u in targets:
            left -= 1
            if not left:
                break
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
    e = 3 + 3 * m
    for u, v, w in zip(nums[3:e:3], nums[4:e:3], nums[5:e:3]):
        adj[u].append((v, w))
    ss, ts = nums[e::2], nums[e + 1::2]
    want = {}
    for s, t in zip(ss, ts):
        if s in want:
            want[s].add(t)
        else:
            want[s] = {t}
    # dist[t] is exact or -1: search ends with every target settled or heap empty
    res = {s: dijkstra(s, adj, n, tg) for s, tg in want.items()}
    return "\n".join([str(res[s][t]) for s, t in zip(ss, ts)]) + "\n"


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
