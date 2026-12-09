"""Write timing inputs shaped like the bounty's hidden test list: gen.py <dir>."""
import os
import random
import sys

r = random.Random(7)
R = r.randint


def case(items, W):
    return [f"{len(items)} {W}"] + [f"{w} {v}" for w, v in items]


def write(name, cases):
    d = os.path.join(sys.argv[1], name)
    os.makedirs(d, exist_ok=True)
    lines = [str(len(cases))] + [x for c in cases for x in c]
    with open(os.path.join(d, name + ".in"), "w", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


T = {}
T["small"] = [case([(R(1, 40), R(0, 100)) for _ in range(R(1, 12))], R(0, 60)) for _ in range(1500)]
fit = []
for W in (None, 10 ** 18, 9 * 10 ** 11):
    its = [(R(1, 10 ** 12), R(0, 10 ** 9)) for _ in range(15000)]
    if W == 9 * 10 ** 11:
        its = [(R(1, 9 * 10 ** 11) // 100000, v) for w, v in its[:10000]] + [(R(9 * 10 ** 11 + 1, 10 ** 12), R(0, 10 ** 9)) for _ in range(5000)]
    fit.append(case(its, W or sum(w for w, _ in its)))
T["fit"] = fit
T["sparse"] = [case([(R(1, 4000), R(0, 10 ** 9)) for _ in range(250)] + [(R(4001, 10 ** 12), R(0, 10 ** 9)) for _ in range(19750)], 4000)]
mix = []
for _ in range(10):
    mix.append(case([(R(1, 500), R(0, 10 ** 9)) for _ in range(R(40, 80))], R(200, 500)))
    mix.append(case([(R(10 ** 8, 10 ** 12), R(0, 10)) for _ in range(R(40, 80))], 10 ** 13))
    its = [(R(10 ** 11, 10 ** 12), R(10 ** 8, 10 ** 9)) for _ in range(R(12, 26))]
    mix.append(case(its, sum(w for w, _ in its) // 2))
    mix.append(case([(R(1, 10 ** 12), R(0, 10 ** 9)) for _ in range(R(50, 300))], 10 ** 18))
T["mix"] = mix
mm = []
for n in (26, 28, 30):
    its = [(R(10 ** 11, 10 ** 12), 0) for _ in range(n)]
    its = [(w, w // 1000 + R(0, 9) if n == 28 else R(10 ** 8, 10 ** 9)) for w, _ in its]
    mm.append(case(its, sum(w for w, _ in its) * R(40, 60) // 100))
T["mitm"] = mm
T["corr"] = [case([(w, w + 800 + R(-5, 5)) for w in (R(1, 4000) for _ in range(150))], 8000)]
T["many"] = [case([(R(1, 60), R(0, 10 ** 9)) for _ in range(20000)], 60)]
T["practice"] = [case([(R(1, W // 2), R(0, 10 ** 6)) for _ in range(R(80, 120))], W) for W in (R(500, 800) for _ in range(20))]
vals = []
for _ in range(2):
    its = [(R(10 ** 9, 10 ** 12), R(1, 4)) for _ in range(500)]
    vals.append(case(its, sum(w for w, _ in its) * 3 // 10))
T["vals"] = vals
for k, v in T.items():
    write(k, v)
