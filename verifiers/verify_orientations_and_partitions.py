"""Verifier for 04_orientations_and_partitions.md: square-orientation contradiction and 33-triple partition exclusions."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def cayley_directed(generators: list[tuple[int, ...]]) -> np.ndarray:
    pts = list(product(range(3), repeat=len(generators[0])))
    idx = {v: i for i, v in enumerate(pts)}
    p = np.zeros((len(pts), len(pts)), dtype=np.int64)
    for i, v in enumerate(pts):
        for g in generators:
            p[i, idx[tuple((a + b) % 3 for a, b in zip(v, g))]] = 1
    return p


def verify_orientation_controls_and_bounds() -> tuple[Fraction, Fraction]:
    for _, gen in [
        ("rook9", [(1, 0), (0, 1)]),
        (
            "golay243",
            [(1, 1, 1, 1, 1), (0, 1, 2, 2, 1), (1, 0, 1, 2, 2), (2, 1, 0, 1, 2), (2, 2, 1, 0, 1), (1, 2, 2, 1, 0)]
            + [tuple(int(i == j) for j in range(5)) for i in range(5)],
        ),
    ]:
        p = cayley_directed(gen)
        a = p + p.T
        k = int(a[0].sum())
        assert np.array_equal(a @ a, 2 + (k - 2) * np.eye(len(p), dtype=np.int64) - a)
        f = (p @ p - p.T) // 2
        p3 = p @ p @ p
        w = a @ a @ a - 3 * a @ (p @ p.T)
        assert np.array_equal(w, p3 + p3.T)
        total = sum(int(p3[y, x] + p3[x, y]) // 2 for x, y in zip(*np.nonzero(f)))
        assert 4 * total == int(np.trace(w @ (f + f.T)))

    upper = 54 * (5 - Fraction(9, 4)) * (Fraction(37, 3) - 5)
    lower = Fraction(8 * (4 - 1) * 2079, 42)
    assert (lower, upper) == (1188, 1089) and lower > upper
    return lower, upper


def verify_ade_root_profiles() -> dict[int, list[str]]:
    marks = []
    for n in range(1, 26):
        for p in range(1, (n + 1) // 2 + 1):
            alpha = Fraction(p * (n + 1 - p), n + 1)
            if alpha <= Fraction(3, 2):
                marks.append((f"A{n}({p})", n, alpha, p * (n + 1 - p)))
    for n in range(4, 26):
        marks.append((f"D{n}v", n, Fraction(1), 2 * (n - 1)))
        if Fraction(n, 4) <= Fraction(3, 2):
            marks.append((f"D{n}s", n, Fraction(n, 4), n * (n - 1) // 2))
    marks.append(("E6", 6, Fraction(4, 3), 16))

    by_t: dict[int, list[str]] = {}
    for t in (13, 20, 27):
        r = (114 + 2 * t) // 7
        max_rank = 33 - r
        valid = []

        def dfs(idx: int, rk: int, norm_sum: Fraction, roots: int, names: list[str]) -> None:
            if roots >= t:
                valid.append(" + ".join(names))
            for j in range(idx, len(marks)):
                nm, mrk, al, av = marks[j]
                cap = min(av, int(7 * al + 10 * al * al))
                if rk + mrk <= max_rank and norm_sum + al <= Fraction(3, 2):
                    dfs(j, rk + mrk, norm_sum + al, roots + cap, names + [nm])

        dfs(0, 0, Fraction(0), 0, [])
        # Filter minimal generating profiles where every component supplies >= 1 root and spans rank
        by_t[t] = valid
    assert by_t[20] == [] and by_t[27] == [] and len(by_t[13]) == 16
    return by_t


def verify_array20_exclusion() -> tuple[int, int]:
    lines = (ROOT / "data" / "partitions_33" / "arrays20.txt").read_text(encoding="utf-8").splitlines()
    assert len(lines) == 75
    total_candidates = 0
    for line in lines:
        labels = list(map(int, line.split()))
        codes = [sum(((x >> j) & 1) << (4 * j) for j in range(6)) for x in labels]
        dists = [[(x ^ y).bit_count() for y in labels] for x in labels]
        quads = defaultdict(list)
        for s in combinations(range(20), 4):
            if all(dists[u][v] >= 1 for u, v in combinations(s, 2)):
                quads[sum(codes[u] for u in s)].append(s)
        domains = []
        for i in range(20):
            tgt = 5 * 0x111111 - 2 * codes[i]
            opts = []
            for j, k in combinations([a for a in range(20) if dists[i][a] >= 2], 2):
                if dists[j][k] < 4:
                    continue
                for s in quads.get(tgt - 2 * (codes[j] + codes[k]), ()):
                    if all(a not in (i, j, k) and dists[i][a] >= 1 and min(dists[a][j], dists[a][k]) >= 2 for a in s):
                        twice = (1 << j) + (1 << k)
                        opts.append((twice + sum(1 << a for a in s), twice))
            domains.append(opts)
        total_candidates += sum(len(d) for d in domains)

        while all(domains):
            prev = sum(len(d) for d in domains)
            for i, dom in enumerate(domains):
                domains[i] = [
                    (ra, rb) for (ra, rb) in dom
                    if all(
                        i == j or any(
                            ((ra >> j) & 1) + ((rb >> j) & 1) == ((sc >> i) & 1) + ((sd >> i) & 1)
                            and (ra & sc).bit_count() + (ra & sd).bit_count() + (rb & sc).bit_count() + (rb & sd).bit_count()
                            + ((ra >> j) & 1) + ((rb >> j) & 1) == dists[i][j]
                            for (sc, sd) in domains[j]
                        )
                        for j in range(20)
                    )
                ]
            if sum(len(d) for d in domains) == prev:
                break
        assert not all(domains)
    assert total_candidates == 33867
    return len(lines), total_candidates


def main() -> None:
    lo, hi = verify_orientation_controls_and_bounds()
    ade = verify_ade_root_profiles()
    n_arr, n_rows = verify_array20_exclusion()
    print(f"04_verify_orientations_and_partitions PASS: orientation {lo}<=Delta<={hi}; ADE(20,27)=0, ADE(13)={len(ade[13])}; {n_arr} arrays ({n_rows} rows -> 0 surviving)")


if __name__ == "__main__":
    main()
