"""Exact 0/1 knapsack, batch. Reads /input/<id>.in, writes /output/<id>.out.

Per case it picks the cheapest exact method the case allows:
all-fit sum, DP over capacities, DP over values, or meet in the middle.
"""
import os
import sys
from bisect import bisect_right


def cap_dp(items, W):
    # Keep only the W//w most valuable items of each weight w: no more can fit.
    items.sort(key=lambda t: -t[1])
    cnt = {}
    kept = []
    for w, v in items:
        c = cnt.get(w, 0)
        if c * w + w <= W:
            cnt[w] = c + 1
            kept.append((w, v))
    kept.sort()
    dp = [0] * (W + 1)
    # Only cells up to the weight seen so far can change; cells past it are not
    # carried forward, so dp[x] is a lower bound and max(dp) is the answer.
    top = 0
    for w, v in kept:
        top += w
        if top > W:
            top = W
        dp[w:top + 1] = map(max, dp[w:top + 1], map(v.__add__, dp[:top + 1 - w]))
    return max(dp)


def val_dp(items, W, S):
    INF = W + 1
    dp = [INF] * (S + 1)
    dp[0] = 0
    top = 0
    for w, v in items:
        if not v:
            continue
        top += v
        dp[v:top + 1] = map(min, dp[v:top + 1], map(w.__add__, dp[:top + 1 - v]))
    for i in range(top, -1, -1):
        if dp[i] <= W:
            return i
    return 0


def halves(items):
    ws = [0]
    vs = [0]
    for w, v in items:
        ws += [x + w for x in ws]
        vs += [x + v for x in vs]
    return ws, vs


def mitm(items, W):
    h = len(items) // 2
    aw, av = halves(items[:h])
    bw, bv = halves(items[h:])
    # Pareto front of half A: weights ascending, values strictly rising.
    fw = []
    fv = []
    best = -1
    for w, v in sorted(zip(aw, av)):
        if w > W:
            break
        if v > best:
            best = v
            fw.append(w)
            fv.append(v)
    res = 0
    for w, v in zip(bw, bv):
        if w <= W:
            t = v + fv[bisect_right(fw, W - w) - 1]
            if t > res:
                res = t
    return res


def solve(items, W):
    items = [t for t in items if t[0] <= W and t[1]]
    n = len(items)
    if not n:
        return 0
    sw = 0
    sv = 0
    for w, v in items:
        sw += w
        sv += v
    if sw <= W:
        return sv
    costs = [(n * W, 0), (n * sv, 1)]
    if n <= 34:
        costs.append((12 << (n // 2 + 1), 2))
    m = min(costs)[1]
    if m == 0:
        return cap_dp(items, W)
    if m == 1:
        return val_dp(items, W, sv)
    return mitm(items, W)


def main():
    ind = sys.argv[1] if len(sys.argv) > 1 else "/input"
    outd = sys.argv[2] if len(sys.argv) > 2 else "/output"
    name = os.listdir(ind)[0]
    with open(os.path.join(ind, name), "rb") as f:
        a = list(map(int, f.read().split()))
    out = []
    p = 1
    for _ in range(a[0] if a else 0):
        n = a[p]
        W = a[p + 1]
        q = p + 2 + 2 * n
        items = list(zip(a[p + 2:q:2], a[p + 3:q:2]))
        p = q
        out.append(str(solve(items, W)))
    os.makedirs(outd, exist_ok=True)
    with open(os.path.join(outd, name[:-3] + ".out"), "w", newline="\n") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
