"""Random cross-check of every method in main.py against brute force."""
import random
import sys
from itertools import combinations

sys.path.insert(0, __file__.rsplit("tests", 1)[0])
import main  # noqa: E402


def brute(items, W):
    best = 0
    for r in range(len(items) + 1):
        for c in combinations(items, r):
            if sum(w for w, _ in c) <= W:
                best = max(best, sum(v for _, v in c))
    return best


rng = random.Random(1)
for i in range(3000):
    n = rng.randint(0, 11)
    big = rng.random() < 0.3
    hi = 10 ** 12 if big else 40
    items = [(rng.randint(1, hi), rng.randint(0, 10 if big else 100)) for _ in range(n)]
    W = rng.randint(0, hi * n // 2 + 1)
    want = brute(items, W)
    usable = [t for t in items if t[0] <= W and t[1]]
    got = {"solve": main.solve(list(items), W)}
    if usable and sum(w for w, _ in usable) > W:
        if W <= 10 ** 5:
            got["cap"] = main.cap_dp(list(usable), W)
        got["val"] = main.val_dp(list(usable), W, sum(v for _, v in usable))
        got["mitm"] = main.mitm(list(usable), W)
    for k, g in got.items():
        assert g == want, (k, items, W, g, want)
print("ok")
