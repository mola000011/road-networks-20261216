#!/usr/bin/env python3
"""32 Road Networks: Fastest Python Shortest Paths.

Multi-source Dijkstra from the nearest dispatch hub on each weighted
directed road network. Reads T maps from stdin (or, when stdin is
empty, from the single .in file in /input); for each map prints
"<reachable count> <sum of shortest distances from nearest hub>".

Input format per map: "N M S", a line of S hub indices, then M lines
"u v w" (0 <= w <= 1e6). Output: one line per map.

Speed: single C-speed integer parse of the whole input, flat adjacency
lists, one multi-source Dijkstra per map with a binary heap, local
bindings in the hot loop, no per-edge function calls.
"""
import os
import sys
from heapq import heappush, heappop

INF = 1 << 62


def read_input() -> bytes:
    data = sys.stdin.buffer.read()
    if data:
        return data
    try:
        names = sorted(os.listdir("/input"))
    except OSError:
        return data
    ins = [n for n in names if n.endswith(".in")]
    if len(ins) == 1:
        with open(os.path.join("/input", ins[0]), "rb") as f:
            return f.read()
    return data


def solve() -> None:
    nums = list(map(int, read_input().split()))
    if not nums:
        return
    p = 0
    t = nums[p]
    p += 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(t):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3
        hubs = nums[p:p + s]
        p += s
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = nums[p]
            v = nums[p + 1]
            w = nums[p + 2]
            p += 3
            adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                push(heap, (0, h))
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        cnt = 0
        total = 0
        for d in dist:
            if d != INF:
                cnt += 1
                total += d
        out.append("%d %d" % (cnt, total))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    solve()
