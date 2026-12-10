import os
from heapq import heappush, heappop


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))
    # Group query indices by source; dedupe targets per source.
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)
    ans = [-1] * q
    # Version-stamped arrays: no fresh N-sized list per source.
    dist = [0] * n
    ver = [0] * n
    need = [0] * n
    stamp = 0
    push = heappush
    pop = heappop
    for s, targets in by_src.items():
        stamp += 1
        # s == t answers 0 without any search.
        if s in targets:
            for qi in targets.pop(s):
                ans[qi] = 0
        if not targets:
            continue
        for t in targets:
            need[t] = stamp
        dist[s] = 0
        ver[s] = stamp
        heap = [(0, s)]
        remaining = len(targets)
        while heap:
            du, u = pop(heap)
            if ver[u] != stamp or du != dist[u]:
                continue
            if need[u] == stamp:
                for qi in targets[u]:
                    ans[qi] = du
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = du + w
                if ver[v] != stamp:
                    ver[v] = stamp
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
