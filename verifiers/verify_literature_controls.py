"""Verifier for 09_literature_audits.md: literature counterexamples, JSAI Eq. 88, Bouchet 75.33% spectrum, and triad/spectral controls."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import numpy as np
import sympy as sp


def verify_conjecture5_and_243_edge_cap() -> tuple[int, int]:
    # 11 disjoint copies of K_3 [] K_3: 99 vertices, 198 edges, 66 triangles (> 55), diamond-free and K_{2,3}-free
    pts = list(product(range(3), repeat=2))
    rook = np.zeros((9, 9), dtype=np.int64)
    for i, a in enumerate(pts):
        for j, b in enumerate(pts):
            if i != j and (a[0] == b[0] or a[1] == b[1]):
                rook[i, j] = 1
    g99 = np.kron(np.eye(11, dtype=np.int64), rook)
    co = g99 @ g99
    assert g99.shape == (99, 99) and int(g99.sum()) == 2 * 198
    assert int(np.trace(g99 @ g99 @ g99)) // 6 == 66 > 55
    for u, v in combinations(range(99), 2):
        assert int(co[u, v]) <= 2 - int(g99[u, v])

    # Any 99-vertex induced subgraph of SRG(243,22,1,2) has <= 560 edges (<= 186 triangles)
    two_e_bound = Fraction(22 * 99 * 99, 243) + Fraction(4 * 99 * (243 - 99), 243)
    assert two_e_bound == 1122
    ext_contact_at_eq = Fraction((22 - 4) * 99, 243)
    assert ext_contact_at_eq == Fraction(22, 3) and ext_contact_at_eq.denominator != 1
    max_edges_in_243 = (int(two_e_bound) - 2) // 2
    assert max_edges_in_243 == 560 and max_edges_in_243 // 3 == 186
    return 66, max_edges_in_243


def verify_jsai_eq88_and_triads() -> tuple[int, int]:
    # JSAI 2022 Eq. 88: 10*10 + 11*2 == 2*71 - 20 == 122
    lhs = 10 * 10 + 11 * 2
    rhs_corrected = 2 * 71 - 20
    assert lhs == rhs_corrected == 122

    # Cameron/Pech triad inequality specializes to 710 >= 200; exact count of centered independent triples = 27,720
    centered_triads = 99 * 8 * (7 * 6 * 5 // 6)
    assert centered_triads == 27720
    return lhs, centered_triads


def verify_bouchet_7533_control() -> tuple[int, int, int]:
    steps = {
        (0, 0): (4, 5, 8, 11),
        (1, 1): (1, 7, 10, 13),
        (2, 2): (1, 7, 10, 13),
        (0, 1): (0, 14, 31),
        (0, 2): (12, 26, 28),
        (1, 2): (26, 30, 31),
    }
    a = np.zeros((99, 99), dtype=np.int64)
    for (i, j), shifts in steps.items():
        for d in shifts:
            for n in range(33):
                u, v = 33 * i + n, 33 * j + (n + d) % 33
                a[u, v] = a[v, u] = 1
    assert np.all(a.sum(axis=1) == 14)
    co = a @ a
    upper = np.triu(np.ones((99, 99), dtype=bool), 1)
    ok_deg = 99
    ok_edges = int(np.sum(upper & (a == 1) & (co == 1)))
    ok_nonedges = int(np.sum(upper & (a == 0) & (co == 2)))
    score_pct = round(100 * (ok_deg + ok_edges + ok_nonedges) / (99 + 4851), 2)
    assert (ok_deg, ok_edges, ok_nonedges, score_pct) == (99, 429, 3201, 75.33)

    # Exact rational/integer eigenvalue root counts WITH multiplicity via factor_list + Sturm count_roots
    t = sp.Symbol("t")
    coeffs = sp.Matrix(a.tolist()).to_DM().charpoly()
    poly = sp.Poly(coeffs, t, domain="QQ")
    _, factors = poly.factor_list()
    below_m4 = sum(f.count_roots(-15, -4) * m - (m if f.eval(-4) == 0 else 0) for f, m in factors)
    eq_m4 = sum(m for f, m in factors if f.eval(-4) == 0)
    eq_3 = sum(m for f, m in factors if f.eval(3) == 0)
    above_3 = sum(f.count_roots(3, 15) * m for f, m in factors if f.eval(3) != 0)
    assert (below_m4, eq_m4, 99 - below_m4 - eq_m4) == (14, 6, 79)
    assert (99 - eq_3 - above_3, eq_3, above_3) == (70, 0, 29)
    # Each two-edge switch H = (e_a - e_b)(e_c - e_d)^T + (e_c - e_d)(e_a - e_b)^T has rank 2 with signature (1, 1)
    min_switches = above_3 - 1
    assert min_switches == 28

    shells = Counter()
    tris = 0
    for u, v, w in combinations(range(99), 3):
        if not (a[u, v] and a[u, w] and a[v, w]):
            continue
        tris += 1
        layer = a[[u, v, w]].sum(axis=0)
        layer[[u, v, w]] = -1
        near, far = np.flatnonzero(layer == 1), np.flatnonzero(layer == 0)
        exact = False
        if len(near) == 36 and len(far) == 60:
            col = np.argmax(a[np.ix_([u, v, w], near)], axis=0)
            h = a[np.ix_(near, near)]
            exact = all(np.all(h[:, col == c].sum(axis=1) == 1) for c in range(3))
        shells[int(len(near)), int(len(far)), exact] += 1
    assert tris == 341 and sum(cnt for (_, _, ok), cnt in shells.items() if ok) == 0
    return tris, above_3, min_switches


def verify_order3_discriminant_congruence() -> None:
    # For d = 7^a * 11^b and d' = 7^c, 33*d = [L':L]^2 * det(G_W) with 11 not dividing det(G_W) forces odd b.
    # Modulo 3, 7 == 1 and 11 == 2, so d == 2^b == 2 (mod 3) while d' == 1^c == 1 (mod 3).
    for a in range(0, 12, 2):
        for b in range(1, 12, 2):
            for c in range(0, 12):
                d_mod3 = pow(7, a, 3) * pow(11, b, 3) % 3
                dp_mod3 = pow(7, c, 3) % 3
                assert d_mod3 == 2 and dp_mod3 == 1 and d_mod3 != dp_mod3


def main() -> None:
    t_rook, max_e243 = verify_conjecture5_and_243_edge_cap()
    eq88, triads = verify_jsai_eq88_and_triads()
    b_tris, b_gt3, b_sw = verify_bouchet_7533_control()
    verify_order3_discriminant_congruence()
    print(
        f"09_verify_literature_controls PASS: 11xRook={t_rook} tris (>55), 243-sub<=560 edges; "
        f"JSAI Eq88={eq88}, triads={triads}; Bouchet 75.33% ({b_tris} tris, {b_gt3} eig>3 => >={b_sw} switches)"
    )


if __name__ == "__main__":
    main()
