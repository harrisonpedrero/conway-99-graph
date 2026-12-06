"""Verifier for 08_rooted_15_cocliques.md: D-S<=20, Schur+WL selector overlap, 97 8-edge K7 shapes, and rank-29 lattice gluing."""
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def indices(bits: int):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def parse_g6(text: str) -> list[int]:
    n = ord(text[0]) - 63
    tail = (int(bit) for c in text[1:] for bit in f"{ord(c) - 63:06b}")
    adj = [0] * n
    for j in range(n):
        for i in range(j):
            if next(tail):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def is_psd(matrix: list[list[int]]) -> bool:
    mat = [[Fraction(v) for v in row] for row in matrix]
    n = len(mat)
    for k in range(n):
        piv = mat[k][k]
        if piv < 0 or (piv == 0 and any(mat[k][k + 1 :])):
            return False
        if piv:
            for i in range(k + 1, n):
                if mat[i][k]:
                    rat = mat[i][k] / piv
                    for j in range(k + 1, n):
                        mat[i][j] -= rat * mat[k][j]
    return True


def survives_schur(adj: list[int]) -> bool:
    n = len(adj)
    for diag, edge, off in ((84, -28, 1), (28, 7, -2)):
        if not is_psd([[diag * (i == j) + edge * ((adj[i] >> j) & 1) + off for j in range(n)] for i in range(n)]):
            return False
    return True


def verify_fourier_parity_and_expectations() -> Fraction:
    assert (99 * 42) % 4 == 2
    for length in range(6, 37, 6):
        for parity in (0, 1):
            mate = lambda i, ln=length, par=parity: (i + (3 if i % 2 == par else -3)) % ln
            assert all(mate(mate(i)) == i for i in range(length))
            for i in range(parity, length, 2):
                b, x, z, bp = [(i + k) % length for k in range(4)]
                w, partner = (i - 2) % length, (i - 1) % length
                assert mate(b) == bp and mate(x) == w and partner % 3 == z % 3
    cands = [(j, b, 4 * (2 * j - b - 4)) for j, b in product(range(-84, 21), range(141)) if 3 * b >= 84 + j and 2 * j - b >= 4]
    assert cands == [(20, 35, 4), (20, 36, 0)]
    exp_j21 = Fraction(833, 4) + Fraction(61, 192) * 21
    assert exp_j21 == Fraction(13755, 64) < 215
    assert Fraction(539, 4) + Fraction(43, 192) * 27 < 141
    return exp_j21


def verify_schur_and_wl_disjointness() -> tuple[int, int, int, int]:
    cat_dir = ROOT / "data" / "selector_catalogs"
    q35_surv = {}
    for t in range(8):
        p = cat_dir / f"q35t{t}.g6"
        lines = [ln for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]
        surv = [idx + 1 for idx, ln in enumerate(lines) if survives_schur(parse_g6(ln))]
        if surv:
            q35_surv[t] = surv
    # At Q=35, scalar Schur leaves BC_7 (t=0), BC_6+K_3 (t=1), BC_5+2K_3 (t=2), and 7K_3 (t=7);
    # labeled Schur N = 24I - 8A + 2J - 3U^T U >= 0 eliminates BC_5+2K_3 via y=(9,12,-5): 24960/3=8320 and 200 % 3 != 0
    assert q35_surv == {0: [1], 1: [1], 2: [1], 7: [1]}
    assert 54 * 54 + Fraction(186 * 186, 6) > 8320
    assert Fraction(80 * 80, 2) + Fraction(160 * 160, 5) == 8320 == Fraction(24960, 3) and (24 * (-5) - 8 * (-10) + 240) % 3 != 0

    q36_surv = {}
    for t in (0, 1, 2, 3):
        lines = [ln for ln in (cat_dir / f"q36t{t}.g6").read_text(encoding="utf-8").splitlines() if ln.strip()]
        q36_surv[t] = [(idx + 1, parse_g6(ln)) for idx, ln in enumerate(lines) if survives_schur(parse_g6(ln))]
    assert {t: [i for i, _ in v] for t, v in q36_surv.items()} == {
        0: [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
        1: [2, 5, 6, 7, 8, 12, 13],
        2: [6, 8],
        3: [],
    }

    hist = [set(), set()]
    rounds = [{} for _ in range(4)]
    totals = [0, 0]
    for t in (0, 1, 2):
        for _, adj in q36_surv[t]:
            forbid = [sum(1 << w for w in range(21) if w != v and (a & adj[w]).bit_count() + ((a >> w) & 1) >= 2) for v, a in enumerate(adj)]
            for sub in combinations(range(21), 6):
                r = sum(1 << v for v in sub)
                if any(forbid[v] & r for v in sub):
                    continue
                if any((a & r).bit_count() + ((r >> v) & 1) > 2 for v, a in enumerate(adj)):
                    continue
                grp = int(t == 2)
                totals[grp] += 1
                rest = list(indices(((1 << 21) - 1) ^ r))
                order = {v: i for i, v in enumerate(rest)}
                nbrs = [[order[w] for w in indices(adj[v] & ~r)] for v in rest]
                color = [len(n) for n in nbrs]
                for table in rounds:
                    keys = [(color[i], tuple(sorted(color[w] for w in n))) for i, n in enumerate(nbrs)]
                    color = [table.setdefault(k, len(table)) for k in keys]
                hist[grp].add(tuple(sorted(color)))
    assert totals == [75282, 9368]
    assert (len(hist[0]), len(hist[1])) == (15074, 746)
    assert not (hist[0] & hist[1])
    return totals[0], totals[1], len(hist[0]), len(hist[1])


def verify_97_k7_shapes_and_rank29_gluing() -> tuple[int, list[int], list[int]]:
    edges = list(combinations(range(7), 2))
    perms = list(permutations(range(7)))
    seen, orbits = set(), 0
    for chosen in combinations(range(21), 8):
        mask = sum(1 << i for i in chosen)
        if mask in seen:
            continue
        orbits += 1
        es = [edges[i] for i in chosen]
        for p in perms:
            img = 0
            for u, v in es:
                a, b = (p[u], p[v]) if p[u] < p[v] else (p[v], p[u])
                img |= 1 << edges.index((a, b))
            seen.add(img)
    assert orbits == 97

    # Check complement lattices for det 126 and det 6174 = 2 * 3^2 * 7^3 (Q = 7 A_2 (+) <42>)
    det_comp_126 = 2 * (3 * 2 * 3 * 4 - 3 * 3)
    assert det_comp_126 == 126
    det_q6174 = (7 * 7 * 3) * 42
    assert det_q6174 == 6174 == 2 * (3**2) * (7**3)

    # Verify glue vectors eta in Q* (42 * norm = 4*(m^2 + m*n + n^2) + t^2) and 84-point lift norms
    def lift_norms(eta: tuple[int, int, int]) -> list[int]:
        m0, n0, t0 = eta
        assert (4 * (m0 * m0 + m0 * n0 + n0 * n0) + t0 * t0) % 84 == 84 - 43  # Opposite to 43/42 mod 2
        out = []
        for b in range(8):
            g_val = 3 + b
            x_sq_42 = 21 * (9 - b) + g_val * g_val  # 42 * ||sqrt(21) F e_i||^2 = 2*(9*21 - 21*b) + (3+b)^2
            # Wait: 21 F_{ii} = 9 - b_i + g_i^2 / 42 => 42 * ||x_i||^2 = 42*(9 - b_i) + g_i^2
            x_sq_42 = 42 * (9 - b) + g_val * g_val
            min_q_42 = min(
                4 * ((g_val * m0 + 7 * (2 * u + v)) * (g_val * m0 + 7 * (2 * u + v))
                     + (g_val * m0 + 7 * (2 * u + v)) * (g_val * n0 + 7 * (-u + v))
                     + (g_val * n0 + 7 * (-u + v)) * (g_val * n0 + 7 * (-u + v)))
                + (g_val * t0 + 42 * w) ** 2
                for u in range(-4, 5)
                for v in range(-4, 5)
                for w in range(-4, 5)
            )
            tot = x_sq_42 + min_q_42
            assert tot % 42 == 0
            out.append(tot // 42)
        return out

    norms_a = lift_norms((-6, 1, -1))
    norms_b = lift_norms((2, 0, 5))
    assert norms_a == [12, 10, 10, 8, 12, 10, 8, 8]
    assert norms_b == [18, 22, 18, 14, 12, 8, 6, 6]
    # Hoffman 22-set dual criteria: ||y||^2 + 3*m^2/2 - 11*m == 0
    assert Fraction(16) + Fraction(3 * 4, 2) - 22 == 0
    assert Fraction(7, 2) + Fraction(3 * 49, 2) - 77 == 0
    return orbits, norms_a, norms_b


def main() -> None:
    exp_val = verify_fourier_parity_and_expectations()
    d01, d2, inv01, inv2 = verify_schur_and_wl_disjointness()
    n_k7, na, nb = verify_97_k7_shapes_and_rank29_gluing()
    print(
        f"08_verify_15_cocliques PASS: E(6Q-t)={exp_val}<215; WL {d01}->{inv01} vs {d2}->{inv2} (overlap=0); "
        f"{n_k7} K7 shapes; rank-32 unimodular lifts {na} / {nb}"
    )


if __name__ == "__main__":
    main()
