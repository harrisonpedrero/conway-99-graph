"""Pure standard-library verifier for 05_modular_ranks_f3_f7.md: rank_F3(N) >= 90 and rank_F7(I+2A-J) >= 36."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

DUALS_F3 = {
    "21,36,42,147": "empty",
    "24,27,48,141": [[5, -4108689360], [7, -43626852720], [8, 21855134880], [12, -210826800], [14, 632480400], [35, 33204718800], [36, -1910070720], [38, -7033061520], [40, -7860478740], [42, 1558329120], [44, 13151736900], [45, 2738784960], [46, -5508576720], [47, -1855327680], [48, 1128751200], [50, 4379825520], [51, -5501422800], [52, -3598506000], [53, -5878008000], [54, 1175601600], [56, 2422904400], [58, -1043325360], [59, -33369278400], [60, 6448105440], [62, -5404780080], [63, 3431043360], [64, -621671760], [68, -7994181600], [70, 5668522590], [73, 2048379199], [74, -2048379199], [75, 777042720], [76, 3000246480], [78, 693625680], [79, 7387744320], [80, -3693872160], [81, 311059440], [82, 1043325360], [84, 2650546800], [85, 11081616480], [86, -3693872160], [90, 5885058240], [91, 14775488640], [92, -3693872160]],
    "24,33,42,144": [[1, 237510], [2, -72054], [5, 8424], [7, -440181], [8, 171063], [9, 235620], [10, -5490], [12, -712530], [14, 1112904], [15, 409590], [16, -61650], [17, -392742], [20, 61650], [21, 56520], [22, 5550], [23, -149976], [24, -6030], [28, 6850], [30, -35100], [33, -753300], [34, 162990], [35, 378756], [36, 3510], [38, -166500], [40, 2196], [41, 795042], [44, -275310], [46, -45630], [50, 114894], [51, 33696], [58, 17550], [62, -17550], [63, 2704104], [64, 21060], [68, -694980], [69, 140400], [70, -33696], [72, 33696], [75, 215640], [76, 18954], [78, -18954]],
    "24,36,39,144": [[1, 540540], [2, -24881220], [4, -385230300], [7, -1959179040], [8, 656767020], [12, -12170340], [14, 12170340], [17, -49221900], [23, -60194160], [24, -5215860], [29, -74643660], [30, -9736272], [35, -90163080], [36, -14042700], [41, -124406100], [42, -73022040], [44, 73022040], [47, 2495230920], [48, -211121820], [50, -418525380], [52, -133714945], [53, 16093350], [54, -8046675], [56, 319643870], [57, 1552660200], [58, -582440040], [59, 32186700], [60, -10728900], [62, 593168940], [64, -171258360], [65, 42915600], [66, -10728900], [68, 181987260], [69, -376849200], [70, -33158580], [71, 53644500], [72, -10728900], [74, 43887480], [75, -395959200], [77, 32186700], [82, 132863640], [84, 51962820], [85, 346315788], [86, -173157894], [88, -148255380], [90, 392137200], [91, 731645460], [92, -243881820], [93, -691940340], [94, 70210140], [96, 173671680], [97, 975527280], [98, -243881820], [99, -229527480], [100, 26322660], [102, 217559160], [103, 1219409100], [104, -243881820]],
}


@cache
def possible_moments(size: int, least: int, greatest: int) -> list[int]:
    work = [1]
    for _ in range(size):
        nxt = [0] * (len(work) + greatest)
        for r, choices in enumerate(work):
            if choices:
                for t in range(least, greatest + 1):
                    nxt[r + t] |= choices << (t * t)
        work = nxt
    return work


def enumerate_f3_profiles():
    for n in combinations_with_replacement(range(3, 96, 3), 3):
        if sum(n) != 99:
            continue
        for r_cnt in range(3, 7 * min(n) + 1, 3):
            secs = []
            for i, ni in enumerate(n):
                a, b = (n[j] for j in range(3) if j != i)
                tot = 2 * (ni - a) * (ni - b) - 198 * ni + 87 * r_cnt
                if tot % 9 or tot < 0:
                    break
                sec = tot // 9
                if r_cnt * r_cnt > ni * sec or sec > 7 * r_cnt or not (11 * ni * (99 - ni) <= 198 * r_cnt <= 18 * ni * (99 - ni)):
                    break
                moms = possible_moments(ni, max(0, (16 - ni) // 2), min(7, a, b))
                if r_cnt >= len(moms) or not ((moms[r_cnt] >> sec) & 1):
                    break
                secs.append(sec)
            if len(secs) == 3:
                yield n, r_cnt, tuple(secs)


def build_f3_type_system(n: tuple[int, int, int], r_cnt: int, secs: tuple[int, int, int]):
    sets = []
    for i, ni in enumerate(n):
        moms = possible_moments(ni - 1, max(0, (16 - ni) // 2), 7)
        sets.append([t for t in range(8) if r_cnt >= t and secs[i] >= t * t and r_cnt - t < len(moms) and ((moms[r_cnt - t] >> (secs[i] - t * t)) & 1)])
    while True:
        opts = {}
        for i, ts in enumerate(sets):
            for t in ts:
                sums = []
                for j, us in enumerate(sets):
                    if not us:
                        return None
                    reach = {0}
                    for _ in range(14 - 2 * t if i == j else t):
                        reach = {s + a for s in reach for a in us}
                    shift = ((66 - 15 * t) if i == j else 0) - 2 * n[j] // 3
                    sums.append({s - shift for s in reach})
                opts[i, t] = sorted(set.intersection(*sums))
        pruned = [[t for t in ts if opts.get((i, t))] for i, ts in enumerate(sets)]
        if not all(pruned):
            return None
        if pruned == sets:
            break
        sets = pruned

    rowid, b, cols = {}, [], []

    def add_eq(key, rhs=0):
        rowid[key] = len(b)
        b.append(rhs)

    for i in range(3):
        for j, rhs in enumerate((n[i], r_cnt, secs[i])):
            add_eq(("m", i, j), rhs)
    for i, ts in enumerate(sets):
        for t in ts:
            for j in range(3):
                for k in (0, 1):
                    add_eq(("nb", i, t, j, k), 0)
    for i, ts in enumerate(sets):
        for t in ts:
            for z in opts[i, t]:
                col = [(rowid["m", i, 0], 1), (rowid["m", i, 1], t), (rowid["m", i, 2], t * t)]
                for j in range(3):
                    col.append((rowid["nb", i, t, j, 0], -(14 - 2 * t if i == j else t)))
                    col.append((rowid["nb", i, t, j, 1], -(z + (66 - 15 * t if i == j else 0) - 2 * n[j] // 3)))
                cols.append([ item for item in col if item[1] ])
    for labels in [([(i, t) for t in ts3]) for i, ts in enumerate(sets) for ts3 in combinations_with_replacement(ts, 3)] + [list(enumerate(ts3)) for ts3 in product(*sets)]:
        d = Counter()
        for pos, (i, t) in enumerate(labels):
            for idx, (j, u) in enumerate(labels):
                if pos != idx:
                    d["nb", i, t, j, 0] += 1
                    d["nb", i, t, j, 1] += u
        cols.append([(rowid[k], v) for k, v in d.items() if v])
    return cols, b


def char_coeffs_f3(n: tuple[int, int, int]) -> dict[tuple[int, int], int]:
    f = {(0, 0): (1, 0)}
    for j, cnt in enumerate(n):
        for _ in range(cnt):
            g = f.copy()
            for (a, b), (u, v) in f.items():
                if a + b == 6:
                    continue
                rot = ((u, v), (-v, u - v), (v - u, -u))
                for key, (du, dv) in (((a + 1, b), rot[j]), ((a, b + 1), rot[-j])):
                    p, q = g.get(key, (0, 0))
                    g[key] = (p + du, q + dv)
            f = g
    return {k: 3 * (2 * p - q) for k, (p, q) in f.items() if (k[0] - k[1]) % 3 == 0}


def verify_f3_rank_90() -> int:
    profs = list(enumerate_f3_profiles())
    assert len(profs) == 108
    for n, r_cnt, secs in profs:
        key = f"{n[0]},{n[1]},{n[2]},{r_cnt}"
        if key not in DUALS_F3:
            continue
        inst = build_f3_type_system(n, r_cnt, secs)
        if DUALS_F3[key] == "empty":
            assert inst is None
        else:
            assert inst is not None
            cols, b = inst
            y = [0] * len(b)
            for idx, val in DUALS_F3[key]:
                y[idx] = val
            assert all(sum(v * y[r] for r, v in col) >= 0 for col in cols)
            assert sum(bi * yi for bi, yi in zip(b, y)) < 0

    # Use G <= 126 proved without SAT in 00_preliminaries.md
    bounds = {}
    for ab, raw, g_loss, c_loss in [((2, 2), 8316, 18, 6), ((4, 1), 27027, 9, 0), ((3, 3), 1188264, 1008, 216)]:
        bounds[ab] = raw - max(g_loss * g + c_loss * ((2079 - 9 * g) // 6) for g in range(127))
    assert bounds == {(2, 2): 5106, (4, 1): 25893, (3, 3): 1027344}
    weights = {(2, 2): 102, (4, 1): 7, (3, 3): 3}
    rem_triples = sorted({n for n, _, _ in profs} - {(21, 36, 42), (24, 24, 51)})
    assert len(rem_triples) == 11
    h_max = max(sum(w * char_coeffs_f3(n)[k] for k, w in weights.items()) for n in rem_triples)
    z_const = sum(w * char_coeffs_f3((0, 0, 99))[k] for k, w in weights.items())
    req = 6 * sum(bounds[k] * w for k, w in weights.items())
    deficit = z_const + (3**9 - 1) * h_max - 3**9 * req
    assert deficit == -2254478994 < 0
    return deficit


def verify_theta_a12() -> int:
    deg = 14

    def poly_mul(x: list[int], y: list[int]) -> list[int]:
        return [sum(x[j] * y[i - j] for j in range(i + 1)) for i in range(deg + 1)]

    def euler_factor(exp: int, step: int) -> list[int]:
        out = [0] * (deg + 1)
        for k in range(deg // step + 1):
            out[k * step] = ((-1) ** k * comb(exp, k) if k <= exp else 0) if exp >= 0 else comb(k - exp - 1, k)
        return out

    theta = [0] * (deg + 1)
    for m in range(-10, 11):
        for n in range(-10, 11):
            e = m * m + m * n + 2 * n * n
            if e <= deg:
                theta[e] += 1
    forms = []
    for t in range(15):
        s, r = 49 - 4 * t, 4 * t - 7
        f = theta[:]
        for d in range(1, deg + 1):
            f = poly_mul(f, euler_factor(s, d))
            if 7 * d <= deg:
                f = poly_mul(f, euler_factor(r, 7 * d))
        forms.append([0] * t + f[: deg + 1 - t])
    assert all(forms[t][t] == 1 and not any(forms[t][:t]) for t in range(15))

    def coeff(vec: list[Fraction], n: int) -> Fraction:
        return sum(x * f[n] for x, f in zip(vec, forms))

    weights = [193442, 109208, 10223, 638]
    bounds = [462, 24948, 1296603, 14674968]
    shell_lb = sum(w * b for w, b in zip(weights, bounds))
    assert shell_lb == 25431693441
    for a in range(2, 19, 2):
        fac = Fraction(7) ** (a // 2 - 6)
        fixed = [Fraction(0)] * 15
        fixed[0], fixed[1] = Fraction(1), Fraction(-forms[0][1])
        dual = [Fraction(1)] + [Fraction(0)] * 14
        for j in range(1, 8):
            dual[j] = -coeff(dual, j)
        for t in range(7, 15):
            fixed[t] = dual[14 - t] * Fraction(7) ** (2 * t - 3 - a // 2)
        for j in (-1, 2, 3, 4, 5, 6):
            x = fixed if j == -1 else [Fraction(int(k == j)) for k in range(15)]
            y = [x[t] * Fraction(7) ** (a // 2 + 3 - 2 * t) for t in range(15)][::-1]
            val = fac * sum(w * coeff(x, k) for k, w in enumerate(weights, 2)) + 994 * coeff(y, 9) + 105 * coeff(y, 12)
            assert val == ((21159118442 + 1024188242 * fac) if j == -1 else 0)
        assert ((fac * (shell_lb - 1024188242) - 21159118442) > 0) == (a >= 12)
    excess_a12 = (shell_lb - 1024188242) - 21159118442
    assert excess_a12 == 3248386757
    return excess_a12


def graphlet_norm_hits(adj: list[int], support: tuple[int, int], half_norm: int) -> int:
    if len(adj) != sum(support):
        return 0
    pos, neg = support
    edges = [(i, j) for i, j in combinations(range(len(adj)), 2) if (adj[i] >> j) & 1]
    hits = 0
    for active in combinations(range(len(adj)), pos):
        w = [1 if i in active else -1 for i in range(len(adj))]
        sq = 3 * len(adj) + ((pos - neg) // 3) ** 2 - 2 * sum(w[i] * w[j] for i, j in edges)
        hits += sq == 2 * half_norm
    return hits


def verify_f7_rank_36() -> Fraction:
    data = json.loads((ROOT / "data" / "quartet_counts" / "graphlets_through8.json").read_text(encoding="utf-8"))
    den = int(data["denominator"])
    records = data["records"]
    forms = []
    for rec in records:
        row = [Fraction(0)] * 10
        for j, val in rec["terms"]:
            if j < 10:
                row[j] = Fraction(val, den)
        forms.append(row)

    total = Counter({0: Fraction(193442 * 462 + 109208 * 24948)})
    for j, (e, k, price) in enumerate([(4, 4, 10223), (5, 2, 638)]):
        zero, nonzero, pairs = Counter(), Counter(), Counter()

        def add(acc: Counter, wt: Fraction, idx: int | None = None) -> None:
            if idx is None:
                acc[0] += wt
            else:
                for b, coeff in enumerate(forms[idx]):
                    if coeff:
                        acc[b] += coeff * wt

        for i, rec in enumerate(records):
            g = rec["adjacency"]
            n = len(g)
            if n in (2, 4, 6, 8):
                add(zero, Fraction(graphlet_norm_hits(g, (n // 2, n // 2), e)), i)
            if n in (3, 5, 7, 6):
                add(nonzero, Fraction(2 * graphlet_norm_hits(g, {3: (3, 0), 5: (4, 1), 7: (5, 2), 6: (6, 0)}[n], e)), i)

        add(pairs, Fraction(5, 2) * ((2178 + 48, 40236 + 168)[j]), 47)
        add(pairs, Fraction((272, 5522)[j]), 110)
        for idx, c in {429: (48, 424), 432: (32, 432), 476: (64, 448)}.items():
            add(pairs, Fraction(c[j]), idx)
        for idx, c in {366: (60, 444), 379: (48, 512), 396: (72, 472)}.items():
            add(pairs, Fraction(3, 2) * c[j], idx)
        add(pairs, Fraction(3465 * (288, 1536)[j]))
        add(pairs, Fraction(15, 2) * (64, 512)[j], 349)
        add(nonzero, Fraction(-5 * (216, 3852)[j]), 47)
        add(nonzero, Fraction(-2 * (49, 184)[j]), 110)
        gp = -2 * (6786, 52566)[j]
        add(nonzero, Fraction(gp, 15), 349)
        add(nonzero, Fraction(1386 * gp, 5))
        add(nonzero, Fraction(-3 * gp, 10), 47)
        for b in range(10):
            total[b] += price * (nonzero[b] + Fraction(k * zero[b] - pairs[b], k * (k + 1) // 2))

    row = [total[b] for b in range(10)]
    dual_weights = {
        327: Fraction(37520782, 5),
        369: Fraction(4012763, 18),
        379: Fraction(4598793, 20),
        430: Fraction(544987, 45),
        501: Fraction(1826661, 4),
        513: Fraction(602857, 5),
        543: Fraction(2532304, 15),
        637: Fraction(80403, 5),
    }
    for key, w in dual_weights.items():
        row = [a - w * b for a, b in zip(row, forms[key])]
    # Unconditional bound q <= 924 from 18q + 24G <= 16632 in 00_preliminaries.md
    w_prism = Fraction(36917727, 5)
    row = [a - w_prism * b for a, b in zip(row, [Fraction(924), Fraction(-1)] + [Fraction(0)] * 8)]
    assert all(x == 0 for x in row[1:])
    cutoff = 7 * 21159118442 + 1024188242
    excess = row[0] - cutoff
    assert excess == Fraction(12015896893, 5) > 0
    return excess


def main() -> None:
    def_f3 = verify_f3_rank_90()
    ex_a12 = verify_theta_a12()
    ex_a10 = verify_f7_rank_36()
    print(f"05_verify_ranks_f3_f7 PASS: F3 dim-10 deficit={def_f3} (rank>=90); F7 a>=12 excess={ex_a12}, a=10 excess={ex_a10} (rank>=36)")


if __name__ == "__main__":
    main()
