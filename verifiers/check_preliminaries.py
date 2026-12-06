"""Exact arithmetic checks for 00_preliminaries.md: SRG controls, F3/F7 filtrations, Fano rank-2, and G <= 126."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path
import json
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def load_edges(path: Path, n: int) -> np.ndarray:
    adj = np.zeros((n, n), dtype=np.int32)
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            u, v = map(int, line.split())
            adj[u, v] = adj[v, u] = 1
    return adj


def check_controls_and_packing() -> None:
    identity_243 = np.eye(243, dtype=np.int32)
    for path in sorted((ROOT / "data" / "controls_243").glob("*.edges")):
        adj = load_edges(path, 243)
        assert adj.sum() == 243 * 22 and not adj.diagonal().any()
        assert np.array_equal(adj @ adj + adj, 20 * identity_243 + 2)
    packing = json.loads((ROOT / "data" / "packing_99" / "trade202.json").read_text(encoding="utf-8"))
    assert packing["n"] == 99 and len(packing["blocks"]) == 202
    adj99 = np.zeros((99, 99), dtype=np.int32)
    for tri in packing["blocks"]:
        for u, v in combinations(tri, 2):
            adj99[u, v] = adj99[v, u] = 1
    codeg = adj99 @ adj99
    assert int(adj99.sum() // 2) == 606 and int(adj99.sum(axis=1).max()) == 14
    for i, j in combinations(range(99), 2):
        assert codeg[i, j] <= (1 if adj99[i, j] else 2)


def rank_mod(matrix: list[list[int]], p: int) -> int:
    a = [[x % p for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(inv * x) % p for x in a[rank]]
        for i in range(m):
            if i != rank and a[i][col]:
                c = a[i][col]
                a[i] = [(x - c * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def check_fano_rank_two() -> None:
    vecs = [tuple((n >> k) & 1 for k in range(3)) for n in range(1, 8)]
    af = [[sum(x * y for x, y in zip(u, v)) % 2 for v in vecs] for u in vecs]
    rows = []
    for i in range(7):
        r = [0] * 29
        r[i] = 4
        for j in range(7):
            r[7 + j] += af[i][j]
        rows.append([(x - 4) % 7 for x in r])
    for j in range(7):
        r = [0] * 29
        for i in range(7):
            r[i] += af[i][j]
        r[7 + j] = 4
        rows.append([(x - 4) % 7 for x in r])
    for k in range(15):
        r = [0] * 29
        r[14 + k] = 4
        rows.append([(x - 4) % 7 for x in r])
    for i, j in product(range(7), repeat=2):
        r = [0] * 29
        r[i] = r[7 + j] = 1
        rows.append([(x - 1) % 7 for x in r])
    assert rank_mod(rows, 7) == 27

    code = [(0,) * 7] + [tuple(row) for row in af]
    phases = Counter()
    for aa, bb in product(code, repeat=2):
        a = list(aa[:-1]) + [aa[-1] - sum(aa)]
        b = list(bb[:-1]) + [bb[-1] - sum(bb)]
        num = 4 * sum(x * x for x in a) + 4 * sum(x * x for x in b)
        num += 2 * sum(a[i] * af[i][j] * b[j] for i in range(7) for j in range(7))
        phases[(7 * num) % 8] += 1
    assert phases == Counter({0: 36, 4: 28})

    for r_dim, target in [(4, 6), (6, 8), (8, 9), (10, 11)]:
        k_dim = 21 - r_dim
        g_need = sum((target + 7**i - 1) // 7**i for i in range(k_dim))
        g_prev = sum((target - 1 + 7**i - 1) // 7**i for i in range(k_dim))
        assert g_need > 21 and g_prev <= 21


def hub_triple_weight(adjacency: list[int]) -> tuple[tuple[int, int, int], int]:
    hubs = (0, 1, 2)
    pairs = {(0, 1): {3, 4}, (0, 2): {5, 6}, (1, 2): {7, 8}}
    grades = []
    for h in hubs:
        a, b = [s for p, s in pairs.items() if h in p]
        grades.append(sum((adjacency[i] >> j) & 1 for i in a for j in b))
    flips: Counter[int] = Counter()
    for (x, y), common in pairs.items():
        (z,) = set(hubs) - {x, y}
        a = pairs[(min(x, z), max(x, z))]
        b = pairs[(min(y, z), max(y, z))]
        for p in common:
            s = [i for i in a if (adjacency[p] >> i) & 1]
            t = [i for i in b if (adjacency[p] >> i) & 1]
            if not (s and t):
                continue
            (s0,), (t0,) = s, t
            (os0,), (ot0,) = a - {s0}, b - {t0}
            assert not ((adjacency[s0] >> t0) & 1)
            flips[((adjacency[s0] >> ot0) & 1) + ((adjacency[t0] >> os0) & 1)] += 1
    i, j, k = sorted(grades)
    w = 1 - i - j - k + i * j + i * k + j * k
    h2 = 2 * w - sum(flips.values()) + 2 * grades.count(2) + flips[0] - 3 * flips[2]
    return (i, j, k), h2


def check_hub_grid_bound() -> int:
    sats = {(0, 1): (3, 4), (0, 2): (5, 6), (1, 2): (7, 8)}
    fixed = [(h, v) for pair, pts in sats.items() for h in pair for v in pts]
    options = []
    for h in (0, 1, 2):
        a, b = [pts for pair, pts in sats.items() if h in pair]
        opts = [()] + [((x, y),) for x in a for y in b] + [tuple(zip(a, p)) for p in permutations(b)]
        options.append(opts)
    valid = 0
    for matchings in product(*options):
        adj = [0] * 9
        for x, y in fixed + [e for m in matchings for e in m]:
            adj[x] |= 1 << y
            adj[y] |= 1 << x
        if any((adj[i] & adj[j]).bit_count() > 2 - ((adj[i] >> j) & 1) for i, j in combinations(range(9), 2)):
            continue
        valid += 1
        grades, h2 = hub_triple_weight(adj)
        assert (h2 == -4) if grades == (2, 2, 2) else (h2 >= 0)
    assert valid == 283
    max_g = max(g for g in range(200) if 6 * g <= 924 - Fraction(4, 3) * g)
    assert max_g == 126
    return valid


def main() -> None:
    check_controls_and_packing()
    check_fano_rank_two()
    valid = check_hub_grid_bound()
    print(f"00_preliminaries PASS: 4 SRG(243) controls, trade202 (606 edges), Fano rank-2, {valid}/343 hub patterns (G <= 126)")


if __name__ == "__main__":
    main()
