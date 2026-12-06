"""Integer arithmetic and 243-vertex geometry controls for 02_equivalence_231_line_svd.md."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import numpy as np

from recognize_84 import load_edges

ROOT = Path(__file__).resolve().parents[1]


def verify_conway_identities() -> None:
    spectrum = {18: 1, 7: 54, 0: 44, -3: 132}
    assert sum(v * v * m for v, m in spectrum.items()) == 231 * 18
    assert [v**3 - 4 * v**2 - 21 * v for v in spectrum] == [18 * 231, 0, 0, 0]
    assert [-v**2 + 4 * v + 21 + (231 if v == 18 else 0) for v in spectrum] == [0, 0, 21, 0]
    assert 8 * (18 - 7) == 88 and 4 * 56 + 21 * 8 + 8**2 - 8 * 7**2 == 64
    assert [p for p in range(0, 22, 7) if p <= 10 + Fraction(p * p, 441)] == [0, 7]
    assert 21 + 54 * 10 + 44 * 3 == 693 and 14**2 + 54 * 3**2 + 44 * 4**2 == 1386
    for r in (2, 3, 4, 5, 6):
        assert r * (4 + (r - 1) * (r - 7)) < 0


def check_control_243(path: Path) -> None:
    adj = load_edges(path, 243)
    nbrs = [set(map(int, np.flatnonzero(row))) for row in adj]
    lines = sorted(
        (i, j, k) for i in range(243) for j in nbrs[i] if i < j for k in (nbrs[i] & nbrs[j]) if j < k
    )
    assert len(lines) == 891
    inc = np.zeros((243, 891), dtype=np.int32)
    for col, pts in enumerate(lines):
        inc[list(pts), col] = 1
    identity = np.eye(243, dtype=np.int32)
    signs = np.where(np.arange(243) % 2, -1, 1).astype(np.int32)
    w = signs[:, None] * inc
    p = w.sum(axis=1, dtype=np.int32)
    gram = w @ w.T
    assert int(p @ p) == 33 * 891 and np.all(w.T @ p == 33)
    assert np.array_equal(11 * (gram @ (gram - 15 * identity) @ (gram - 6 * identity)), 6 * np.outer(p, p))
    assert all(Fraction(15) + Fraction(18 * t * t, 33 * 891) < t for t in (22, 33))
    assert np.array_equal(np.sign(p)[:, None] * w, inc)

    line_adj = inc.T @ inc - 3 * np.eye(891, dtype=np.int32)
    links = [set(map(int, np.flatnonzero(row))) for row in line_adj]
    cliques = set()
    for i, link in enumerate(links):
        rem = set(link)
        sizes = []
        while rem:
            j = min(rem)
            comp = (links[j] & link) | {j}
            rem.difference_update(comp)
            sizes.append(len(comp))
            cliques.add(frozenset(comp | {i}))
        assert sizes == [10, 10, 10]
    assert cliques == {frozenset(map(int, np.flatnonzero(row))) for row in inc}
    assert sum(len(x & y) for x, y in combinations(cliques, 2)) == 2673


def main() -> None:
    verify_conway_identities()
    paths = sorted((ROOT / "data" / "controls_243").glob("*.edges"))
    for path in paths:
        check_control_243(path)
    print(f"02_verify_231_svd PASS: spectral/SVD identities and {len(paths)}x 891->243 signed-incidence & clique reconstructions")


if __name__ == "__main__":
    main()
