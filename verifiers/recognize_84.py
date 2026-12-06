"""Verifier and label-free reconstructor for 84-vertex Conway exteriors and rank-32/35 candidates."""
from itertools import combinations
from pathlib import Path
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def load_edges(path: Path, n: int) -> np.ndarray:
    adj = np.zeros((n, n), dtype=int)
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            u, v = map(int, line.split())
            adj[u, v] = adj[v, u] = 1
    return adj


def reconstruct_from_exterior(t: np.ndarray, k: int) -> tuple[np.ndarray, list[frozenset[int]]]:
    n = len(t)
    defect = (k - 2) * np.eye(n, dtype=int) + 2 - t - t @ t
    assert np.all(t.sum(axis=1) == k - 2) and np.all(np.diag(defect) == 2)
    off = defect - 2 * np.eye(n, dtype=int)
    assert np.all((off == 0) | (off == 1))
    closed = [{int(j) for j in np.flatnonzero(row)} | {i} for i, row in enumerate(off)]
    stars = {
        frozenset(v for v in (closed[i] & closed[j]) if len(closed[v] & closed[i] & closed[j]) > 3)
        for i, j in combinations(range(n), 2)
        if off[i, j]
    }
    labels = sorted(stars, key=sorted)
    assert len(labels) == k and all(len(s) == k - 2 for s in labels)
    p = np.array([[int(i in s) for i in range(n)] for s in labels], dtype=int)
    assert np.all(p.sum(axis=0) == 2) and np.array_equal(p.T @ p, defect)
    matching = (k - 3) * np.eye(k, dtype=int) + 1 - p @ p.T
    assert np.all((matching == 0) | (matching == 1)) and not np.diag(matching).any()
    assert np.all(matching.sum(axis=1) == 1)
    b0 = np.zeros((1 + n, 1 + n), dtype=int)
    b0[1:, 1:] = t
    hidden = np.vstack((np.ones(k, dtype=int), p.T))
    full = np.block([[b0, hidden], [hidden.T, matching]])
    assert np.array_equal(full @ full + full, (k - 2) * np.eye(len(full), dtype=int) + 2)
    return full, labels


def verify_candidates_84() -> tuple[int, int, int]:
    t_sym = sp.Symbol("t")
    pet = load_edges(ROOT / "data" / "candidates_84" / "petrescu_rank32.edges", 84)
    assert pet.sum() == 84 * 12
    pet_coeffs = [int(c) for c in sp.Matrix(pet.tolist()).to_DM().charpoly()]
    expected_pet = (
        t_sym**10 * (t_sym - 12) * (t_sym - 3)**32 * (t_sym - 1)**4 * (t_sym + 1)**3
        * (t_sym + 2)**2 * (t_sym + 3)**8 * (t_sym + 4)**20 * (t_sym + 6)
        * (t_sym**3 - 5 * t_sym**2 - 54 * t_sym + 24)
    )
    assert pet_coeffs == [int(c) for c in sp.Poly(expected_pet, t_sym).all_coeffs()]

    cox = load_edges(ROOT / "data" / "candidates_84" / "coxeter_rank35.edges", 84)
    assert cox.sum() == 84 * 12
    q_cox = (cox - 3 * np.eye(84, dtype=int)) @ (cox + 4 * np.eye(84, dtype=int))
    rank_cox = sp.Matrix(q_cox.tolist()).to_DM().rank()
    assert rank_cox == 35

    tri140 = load_edges(ROOT / "data" / "candidates_84" / "triangles140_rank83.edges", 84)
    assert tri140.sum() == 84 * 12 and int(np.trace(tri140 @ tri140 @ tri140) // 6) == 140
    q_tri = (tri140 - 3 * np.eye(84, dtype=int)) @ (tri140 + 4 * np.eye(84, dtype=int))
    rank_tri = sp.Matrix(q_tri.tolist()).to_DM().rank()
    assert rank_tri == 83
    return 32, rank_cox, rank_tri


def main() -> None:
    for path in sorted((ROOT / "data" / "controls_243").glob("*.edges")):
        a = load_edges(path, 243)
        far = np.flatnonzero((a[0] == 0) & (np.arange(243) != 0))
        reconstructed, labels = reconstruct_from_exterior(a[np.ix_(far, far)], 22)
        hidden = {frozenset(np.flatnonzero(a[v, far])): v for v in np.flatnonzero(a[0])}
        order = np.r_[0, far, [hidden[s] for s in labels]]
        assert np.array_equal(a[np.ix_(order, order)], reconstructed)
    r_pet, r_cox, r_tri = verify_candidates_84()
    print(f"01_recognize_84 PASS: 4x 220->243 unlabeled reconstructions (5313 pairs each); 84-ranks Petrescu={r_pet}, Coxeter={r_cox}, 140-tri={r_tri}")


if __name__ == "__main__":
    main()
