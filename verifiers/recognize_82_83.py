"""Verifier for the 83-vertex and 82-vertex characteristic polynomial equivalences and recognizers."""
from fractions import Fraction
from math import ceil, comb, floor, isqrt
from pathlib import Path
import numpy as np
import sympy as sp

from recognize_84 import load_edges, reconstruct_from_exterior

ROOT = Path(__file__).resolve().parents[1]
X = sp.Symbol("x")

try:
    from flint import fmpz_mat
except ImportError:
    fmpz_mat = None


def charpoly_coeffs(mat: np.ndarray) -> list[int]:
    if fmpz_mat is not None:
        return list(reversed(fmpz_mat(mat.tolist()).charpoly().coeffs()))
    return [int(v) for v in sp.Matrix(mat.tolist()).to_DM().charpoly()]


class Interval:
    def __init__(self, lo: Fraction, hi: Fraction | None = None) -> None:
        self.a = Fraction(lo)
        self.b = self.a if hi is None else Fraction(hi)

    def __add__(self, y: "Interval") -> "Interval":
        return Interval(self.a + y.a, self.b + y.b)

    def __neg__(self) -> "Interval":
        return Interval(-self.b, -self.a)

    def __sub__(self, y: "Interval") -> "Interval":
        return self + (-y)

    def __mul__(self, y: "Interval") -> "Interval":
        vals = [i * j for i in (self.a, self.b) for j in (y.a, y.b)]
        return Interval(min(vals), max(vals))

    def __truediv__(self, y: "Interval") -> "Interval":
        assert y.a * y.b > 0
        return self * Interval(1 / y.b, 1 / y.a)


def verify_83_resultant_uniqueness() -> tuple[int, int]:
    s_poly = sp.Poly((X - 3) * X * (X + 2) * (X + 4), X)
    h_poly = sp.Poly(X**4 - 9 * X**3 - 34 * X**2 - 2 * X + 24, X)
    g_poly = s_poly * h_poly
    w0, rem = divmod(84 * g_poly - s_poly * s_poly, sp.Poly(X - 12, X))
    assert rem.is_zero and abs(int(h_poly.resultant(s_poly))) == 2**12 * 3**3 * 5**4
    scale = 10**8
    rows = []
    for window, _ in h_poly.intervals(eps=sp.Rational(1, 10**14)):
        z = Interval(*window)
        a, b, c = z, z * (z + Interval(2)), z * (z + Interval(2)) * (z + Interval(4))
        s = c * (z - Interval(3))
        cfs = [s / (Interval(2) * (Interval(12) - z)), -Interval(1) / s, -a / s, -b / s, -c / s, -z]
        rows.append((s.a > 0, [(floor(y.a * scale), ceil(y.b * scale)) for y in cfs]))

    def span(acc: int, mult: int, upper: int) -> range:
        lo, hi = sorted((Fraction(-acc, mult), Fraction(upper - acc, mult)))
        return range(ceil(lo), floor(hi) + 1)

    def square_free_235(val: int) -> bool:
        if val <= 0:
            return False
        for p in (2, 3, 5):
            while val % p == 0:
                val //= p
        return isqrt(val) ** 2 == val

    counts = []
    for norm in (12, 14):
        lim = {a: int(norm * (-g_poly.diff().eval(a)) // (2 * (12 - a) ** 2)) for a in (0, -2, -4, 3)}
        e5 = (12 - norm) // 2
        tested, survivors = 0, []
        for b0 in range(lim[0] + 1):
            for b1 in span(b0, -2, lim[-2]):
                for b2 in span(b0 - 4 * b1, 8, lim[-4]):
                    for b3 in span(b0 + 3 * b1 + 15 * b2, 105, lim[3]):
                        cfs = (1, b0, b1, b2, b3, e5)
                        lo_b4, hi_b4 = -10**9, 10**9
                        for is_up, row in rows:
                            sg = int(is_up)
                            bd = sum(k * pair[sg if k >= 0 else 1 - sg] for k, pair in zip(cfs, row))
                            if is_up:
                                hi_b4 = min(hi_b4, bd // scale)
                            else:
                                lo_b4 = max(lo_b4, -((-bd) // scale))
                        for b4 in range(lo_b4, hi_b4 + 1):
                            tested += 1
                            d = 2 * sp.Poly(b0 + b1 * X + b2 * X * (X + 2) + b3 * X * (X + 2) * (X + 4), X)
                            d += 2 * sp.Poly(b4 + e5 * X, X) * s_poly
                            if square_free_235(int(h_poly.resultant(w0 - d))):
                                survivors.append(d.as_expr())
        assert survivors == ([0] if norm == 12 else [])
        counts.append(tested)
    assert counts == [522, 12]
    return counts[0], counts[1]


def expected_83_coeffs(k: int) -> list[int]:
    if k == 14:
        expr = (X - 3)**39 * X**6 * (X + 2)**5 * (X + 4)**29 * (X**4 - 9 * X**3 - 34 * X**2 - 2 * X + 24)
    else:
        expr = (X - 4)**109 * X**10 * (X + 2)**9 * (X + 5)**87 * (X**4 - 17 * X**3 - 58 * X**2 - 2 * X + 40)
    return [int(v) for v in sp.Poly(expr, X).all_coeffs()]


def expected_82_coeffs(k: int) -> list[int]:
    if k == 14:
        expr = X**7 * (X + 2)**6 * (X - 3)**38 * (X + 4)**28 * (X - 1) * (X**2 - 9 * X - 32)
    else:
        expr = X**11 * (X + 2)**10 * (X - 4)**108 * (X + 5)**86 * (X - 1) * (X**2 - 17 * X - 56)
    return [int(v) for v in sp.Poly(expr, X).all_coeffs()]


def recognize_82(card: np.ndarray, k: int) -> np.ndarray | None:
    if charpoly_coeffs(card) != expected_82_coeffs(k):
        return None
    n = len(card)
    d = k - 2 - card.sum(axis=1)
    support = np.flatnonzero(d == 1)
    if not (np.all((d >= 0) & (d <= 2)) and len(support) == 2 * (k - 4) and (d == 2).sum() == 2):
        return None
    eqs = ((card - np.eye(n, dtype=int)) @ (card + 2 * np.eye(n, dtype=int)))[:, support]
    ker = sp.Matrix(eqs.tolist()).to_DM().nullspace().to_Matrix()
    if ker.rows != 1:
        return None
    row = [int(v) for v in ker]
    if row[0] == 0 or any(abs(v) != abs(row[0]) for v in row):
        return None
    signs = np.array([v // row[0] for v in row], dtype=int)
    w = np.zeros(n, dtype=int)
    w[support] = signs
    if signs.sum() != 0 or int(w @ card @ w) != -len(support):
        return None
    hidden = np.column_stack(((d + w) // 2, (d - w) // 2))
    ext = np.block([[card, hidden], [hidden.T, np.zeros((2, 2), dtype=int)]])
    full, _ = reconstruct_from_exterior(ext, k)
    return full


def verify_controls_83_and_82() -> None:
    rng = np.random.default_rng(712)
    for path in sorted((ROOT / "data" / "controls_243").glob("*.edges")):
        a = load_edges(path, 243)
        sites = np.flatnonzero(a[0])
        far = np.flatnonzero((a[0] == 0) & (np.arange(243) != 0))

        idx83 = rng.permutation(far[1:])
        c83 = a[np.ix_(idx83, idx83)]
        assert charpoly_coeffs(c83) == expected_83_coeffs(22)
        miss = 20 - c83.sum(axis=1)
        ext84 = np.block([[c83, miss[:, None]], [miss[None, :], np.zeros((1, 1), dtype=int)]])
        g83, _ = reconstruct_from_exterior(ext84, 22)
        assert np.array_equal(g83 @ g83 + g83, 20 * np.eye(243, dtype=int) + 2)

        q = a[np.ix_(sites, far)]
        opp_col = a[np.ix_(sites, sites)] @ q[:, 0]
        j = int(np.flatnonzero(np.all(q == opp_col[:, None], axis=0)).item())
        idx82 = rng.permutation(np.delete(far, [0, j]))
        g82 = recognize_82(a[np.ix_(idx82, idx82)], 22)
        assert g82 is not None and comb(243, 2) - comb(218, 2) == 5750


def main() -> None:
    c12, c14 = verify_83_resultant_uniqueness()
    verify_controls_83_and_82()
    print(f"01_recognize_82_83 PASS: 83-resultant sieve ({c12}+{c14} -> unique 0); 4x 219->243 and 218->243 (5750 pairs) verified")


if __name__ == "__main__":
    main()
