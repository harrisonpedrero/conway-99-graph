"""Verifier for 03_exterior60_and_sunflowers.md: noncommutativity, cyclic 18-axis shell (-12), and rank-4 switch exclusion."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import ceil
import numpy as np


def verify_noncommutative_bounds() -> dict[int, int]:
    lower_by_p = {}
    for p in range(12):
        q = 36 - 3 * p
        possibilities = []
        for threes in range(q // 3 + 1):
            for twos in range((q - 3 * threes) // 2 + 1):
                ones = q - 3 * threes - 2 * twos
                size = ones + twos + threes
                largest = 3 if threes else (2 if twos else 1)
                variance = ones + 4 * twos + 9 * threes - Fraction(q * q, 60)
                bound = max(10 * variance / largest, 2 * q * (9 - size), Fraction(size * (60 - size), 6))
                possibilities.append(2 * ceil(Fraction(bound) / 2))
        lower_by_p[p] = min(possibilities)
    assert lower_by_p == {0: 142, 1: 138, 2: 130, 3: 124, 4: 116, 5: 106, 6: 96, 7: 84, 8: 70, 9: 54, 10: 48, 11: 36}
    return lower_by_p


def verify_cyclic_ladder_obstruction() -> int:
    weights = (0, 7, 4, 5, 0, -1, 1, -3, -4, -1)

    def dist(i: int, j: int) -> int:
        d = abs(i - j)
        return min(d, 18 - d)

    def profile(subset: tuple[int, ...]) -> tuple[int, ...]:
        hist = Counter(dist(i, j) for i, j in combinations(subset, 2))
        return tuple(hist[d] for d in range(1, 10))

    presets = [list(combinations(range(c, 18, 3), 2)) for c in range(3)]
    profiles = [profile(sum(parts, ())) for parts in product(*presets)]
    scores = [1 + sum(w * x for w, x in zip(weights[1:], prof)) for prof in profiles]
    pair_totals = [0] * 10
    for i, j in combinations(range(18), 2):
        d = dist(i, j)
        pair_totals[d] += 8 - 4 * (i % 3 == j % 3) - 6 * (d == 1) - 2 * (d == 2)
    forced_sum = 60 + sum(a * b for a, b in zip(weights, pair_totals))
    assert len(profiles) == 3375 and len(set(profiles)) == 111 and min(scores) == 0
    assert forced_sum == -12
    return forced_sum


def bits(mask: int):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def check_rank4_pivot(gram: np.ndarray) -> tuple[int, bool, Counter]:
    det = round(float(np.linalg.det(gram)))
    adj = np.rint(np.linalg.inv(gram) * det).astype(int)
    assert np.array_equal(adj @ gram, det * np.eye(4, dtype=int))
    vecs = np.array([u for u in product((-1, 0, 1), repeat=4) if any(u) and np.array(u) @ adj @ u == 0])
    mat = vecs @ adj @ vecs.T
    n = len(vecs)
    pp = [sum(1 << j for j in np.flatnonzero(row == det).tolist()) for row in mat]
    nn = [sum(1 << j for j in np.flatnonzero(row == -det).tolist()) for row in mat]
    ok = [sum(1 << j for j in np.flatnonzero((row == det) | (row == 0) | (row == -det)).tolist()) for row in mat]
    seed = sum(1 << next(i for i, x in enumerate(vecs) if np.array_equal(x, row)) for row in gram)
    cap = {
        (i, j): [(pp[i] & pp[j], 2 - int(mat[i, j] == det)), (nn[i] & nn[j], 2 - int(mat[i, j] == -det))]
        for i, j in combinations(range(n), 2)
        if abs(int(mat[i, j])) in (0, det)
    }
    nodes = 0
    profiles: Counter = Counter()

    def visit(m: int, f: int) -> bool:
        nonlocal nodes
        nodes += 1
        changed = True
        while changed:
            for i in bits(m):
                f &= ok[i]
            if f & m != m:
                return False
            prev = (m, f)
            for i, j in combinations(bits(m), 2):
                for u, lim in cap[i, j]:
                    cnt = (u & m).bit_count()
                    if cnt > lim:
                        return False
                    if cnt == lim:
                        f &= ~(u & ~m)
            for i in bits(m):
                lo = max(3, (m & pp[i]).bit_count(), (m & nn[i]).bit_count())
                if lo > 8:
                    return False
                for side in (pp[i], nn[i]):
                    av = (f & side).bit_count()
                    if av < lo:
                        return False
                    if av == lo:
                        m |= f & side
                    if (m & side).bit_count() == 8:
                        f &= ~(side & ~m)
            if (m & f) != m:
                return False
            changed = prev != (m, f)

        if all((m & pp[i]).bit_count() == (m & nn[i]).bit_count() and 3 <= (m & pp[i]).bit_count() <= 8 for i in bits(m)):
            contact = {(i, j): min(b - (m & sh).bit_count() for sh, b in cap[i, j]) for i, j in combinations(bits(m), 2)}
            viable = all(
                sum(contact[min(y, z), max(y, z)] for z in bits(tgt & m)) >= 6
                for i in bits(m)
                for src, tgt in ((pp[i], nn[i]), (nn[i], pp[i]))
                for y in bits(src & m)
            )
            if viable:
                ids = list(bits(m))
                d_mat = mat[np.ix_(ids, ids)] // det
                k = len(ids)
                deg = (d_mat > 0).sum(axis=1)
                near, rem = divmod(6 * k, 36)
                cost = (36 - rem) * near * (near - 1) // 2 + rem * near * (near + 1) // 2
                allowed = (k * (k - 5) - cost - int(sum(deg * (deg - 1) // 2))) // (2 * int(min(deg)))
                s_mat = abs(d_mat) + np.eye(k, dtype=int)
                needed = int(abs(s_mat @ d_mat + d_mat @ s_mat).sum())
                profiles[k, int(min(deg)), int(max(deg)), allowed, needed] += 1
                if needed <= 16 * int(max(deg)) * allowed:
                    return True
        if m == f:
            return False
        uns = f ^ m
        for i in bits(m):
            for pos, neg in ((pp[i], nn[i]), (nn[i], pp[i])):
                if (pos & m).bit_count() < max(3, (neg & m).bit_count()) and (pos & uns):
                    uns = pos & uns
                    break
            else:
                continue
            break
        bit = uns & -uns
        return visit(m | bit, f) or visit(m, f ^ bit)

    survived = visit(seed, (1 << n) - 1)
    return nodes, survived, profiles


def verify_switch_rank_six() -> tuple[int, int]:
    pairs = list(combinations(range(4), 2))
    reps = set()
    for vals in product((-1, 0, 1), repeat=6):
        g = np.zeros((4, 4), dtype=int)
        for (i, j), x in zip(pairs, vals):
            g[i, j] = g[j, i] = x
        if round(float(np.linalg.det(g))) <= 0:
            continue
        reps.add(min(tuple(int(s * g[p[i], p[j]]) for i, j in pairs) for p in permutations(range(4)) for s in (-1, 1)))
    total_nodes = 0
    for vals in sorted(reps):
        g = np.zeros((4, 4), dtype=int)
        for (i, j), x in zip(pairs, vals):
            g[i, j] = g[j, i] = x
        nodes, survived, _ = check_rank4_pivot(g)
        assert not survived
        total_nodes += nodes
    assert len(reps) == 17 and total_nodes == 2359
    return len(reps), total_nodes


def main() -> None:
    nc = verify_noncommutative_bounds()
    forced = verify_cyclic_ladder_obstruction()
    pivots, nodes = verify_switch_rank_six()
    print(f"03_verify_exterior60 PASS: CE!=EC (>= {nc[7]} at p<=7), cyclic 18-axis sum={forced}, {pivots} rank-4 pivots ({nodes} nodes -> 0 survivors)")


if __name__ == "__main__":
    main()
