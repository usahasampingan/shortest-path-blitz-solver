"""Shortest-path solver for the Shortest Path Blitz bounty.

Reads one case from /input/<id>.in and writes the answers to
/output/<id>.out.  Pure standard library, exact integer arithmetic.

Algorithm: Dijkstra (binary heap) once per distinct query source,
grouping all queries that share a source, and stopping as soon as
every target asked from that source is settled.  Queries with
s == t are answered 0 without any search; unreachable targets
are answered -1.

Speed notes: the input is parsed with one C-level split + int
conversion; distances use a generation-stamped array so a run
never allocates an O(N) distance list per source (matters when
hundreds of sources share one case); a case with no edges at all
is answered without building the graph or running any search.
"""

import os
from heapq import heappop, heappush

INF = 10 ** 18


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Fast path: no edges at all.  Only s == t is reachable.
    if m == 0:
        ans = [-1] * q
        i = 3
        for qi in range(q):
            if nums[i] == nums[i + 1]:
                ans[qi] = 0
            i += 2
        return ans

    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))

    # Group query indices by source; within a source, group by target.
    by_source = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        d = by_source.get(s)
        if d is None:
            by_source[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    mark = 0
    push = heappush
    pop = heappop

    for s, targets in by_source.items():
        # s == t queries are 0; drop them from the search.
        own = targets.pop(s, None)
        if own is not None:
            for qi in own:
                ans[qi] = 0
        if not targets:
            continue

        mark += 1
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        tget = targets.get
        pending = len(targets)
        while heap:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            hit = tget(u)
            if hit is not None:
                for qi in hit:
                    ans[qi] = du
                pending -= 1
                if pending == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))

    return ans


def main():
    in_dir = "/input"
    out_dir = "/output"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        raise SystemExit("no .in file in /input")
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    text = "\n".join(map(str, ans)) + "\n"
    with open(os.path.join(out_dir, out_name), "wb") as fh:
        fh.write(text.encode("ascii"))


if __name__ == "__main__":
    main()
