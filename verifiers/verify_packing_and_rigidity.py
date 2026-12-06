"""Verifier for 06_extremal_packings_and_rigidity.md: trade202, 689-edge completion, 72-vertex cap, and local rigidity."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from random import Random
import json
import shutil
import subprocess
import tempfile
import numpy as np
from sympy import Matrix, Rational, eye, ones

ROOT = Path(__file__).resolve().parents[1]


def load_edges(path: Path, n: int) -> np.ndarray:
    adj = np.zeros((n, n), dtype=np.int64)
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            u, v = map(int, line.split())
            adj[u, v] = adj[v, u] = 1
    return adj


def verify_trade202_and_cpp(full: bool) -> str:
    payload = json.loads((ROOT / "data" / "packing_99" / "trade202.json").read_text(encoding="utf-8"))
    blocks = [tuple(sorted(b)) for b in payload["blocks"]]
    assert payload["n"] == 99 and len(blocks) == 202 and len(set(blocks)) == 202
    g = [set() for _ in range(99)]
    for x, y, z in blocks:
        assert 0 <= x < y < z < 99
        for u, v in ((x, y), (x, z), (y, z)):
            assert v not in g[u]
            g[u].add(v)
            g[v].add(u)
    actual = {(x, y, z) for x, y, z in combinations(range(99), 3) if y in g[x] and z in g[x] and z in g[y]}
    assert actual == set(blocks)
    deg_hist = dict(sorted(Counter(map(len, g)).items()))
    assert deg_hist == {8: 3, 12: 78, 14: 18}
    pairs = Counter((int(y in g[x]), len(g[x] & g[y])) for x, y in combinations(range(99), 2))
    assert sum(pairs.values()) == 4851 and all(c <= 2 - e for e, c in pairs)

    cxx = shutil.which("g++") or shutil.which("clang++")
    if cxx is None:
        assert not full, "C++ compiler required for --full 5-trade exhaustion"
        return "202 tris (C++ skipped)"
    rank = "5" if full else "3"
    stdin_txt = f"{len(blocks)}\n" + "\n".join(f"{a} {b} {c}" for a, b, c in blocks) + "\n"
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / ("trade5.exe" if Path(cxx).suffix.lower() == ".exe" else "trade5")
        subprocess.run([cxx, "-std=c++20", "-O3", str(ROOT / "verifiers" / "trade5_exhaustion.cpp"), "-o", str(exe)], check=True)
        proc = subprocess.run([str(exe), rank], input=stdin_txt, text=True, capture_output=True, check=True)
        out = proc.stdout.strip()
        if full:
            assert "cand5=3324126 dom5=42729 trades=0" in out
        else:
            assert "trades=0" in out
        return out


def verify_degree_stability_227() -> None:
    multipliers = {
        1: (Fraction(1), Fraction(0)),
        2: (Fraction(1), Fraction(5, 2)),
        3: (Fraction(11, 18), Fraction(5, 9)),
        4: (Fraction(11, 18), Fraction(5, 9)),
        5: (Fraction(5, 12), Fraction(1, 6)),
        6: (Fraction(5, 12), Fraction(1, 6)),
        7: (Fraction(5, 12), Fraction(1, 6)),
    }
    for p in range(1, 12):
        u, v = multipliers.get(p, (Fraction(3, 10), Fraction(1, 20)))
        for b in range(1, 8):
            for h in range(15 - 2 * b):
                q = max(0, h + b - 7)
                assert b * h - 2 * q <= 6 * b
                if h <= p:
                    assert b >= u * (b * h - 2 * q) - v * (h * (h - 1) + 2 * q)
        bound = 14 * p * u - 2 * p * (p - 1) * v - p
        assert bound >= (13 if p == 1 else 16)


def recover_from_deletions(graph: np.ndarray, k: int) -> np.ndarray:
    size = len(graph)
    deficit = k - graph.sum(axis=1)
    low, regular = np.where(deficit)[0], np.where(deficit == 0)[0]
    b = (k - 2) * np.eye(size, dtype=np.int64) + 2 - graph @ graph - graph
    assert b.min() >= 0 and np.array_equal(b.sum(axis=1), (k + 1) * deficit + graph @ deficit)
    if not len(low):
        return graph.copy()
    hits = graph[np.ix_(regular, low)]
    private = [regular[np.where((hits[:, i] == 1) & (hits.sum(axis=1) == 1))[0][0]] for i in range(len(low))]
    corr = b[np.ix_(private, low)]
    assert np.array_equal(corr, corr.T) and np.array_equal(hits @ corr, b[np.ix_(regular, low)])
    ans = graph.copy()
    ans[np.ix_(low, low)] += corr
    assert np.array_equal(ans @ ans + ans, (k - 2) * np.eye(size, dtype=np.int64) + 2)
    return ans


def verify_689_completion() -> int:
    viable = [n for n in range(1, 8500) if n + 6 >= 14 and 196 * n * n <= 84 * (2 * n * n + 13 * n) and 196 * n <= 1008 + 2 * (n + 6) ** 2]
    assert not viable
    bvls = load_edges(ROOT / "data" / "controls_243" / "bvls243.edges", 243)
    edges = [(int(i), int(j)) for i, j in zip(*np.where(np.triu(bvls, 1)))]
    rim = list(map(int, np.where(bvls[0])[0]))
    mate = next(w for w in rim[1:] if bvls[rim[0], w])
    disjoint, used = [], set()
    for i, j in edges:
        if i not in used and j not in used:
            disjoint.append((i, j))
            used.update((i, j))
        if len(disjoint) == 4:
            break
    rng = Random(99)
    cases = [[], [(0, rim[0])], [(0, rim[0]), (0, rim[1])], [(0, rim[0]), (0, mate), (rim[0], mate)], disjoint[:3], disjoint]
    cases += [rng.sample(edges, 4) for _ in range(10)]
    for removed in cases:
        corrupted = bvls.copy()
        for i, j in removed:
            corrupted[i, j] = corrupted[j, i] = 0
        assert np.array_equal(recover_from_deletions(corrupted, 22), bvls)
    return len(cases)


def verify_72_common_bound() -> tuple[Fraction, Fraction]:
    def sq_budget(n: int, k: int, shift: int, offset: int, sz: int, b: int) -> int:
        tot = (k + shift) * sz - n * offset
        norm = (k - 2 + shift * shift) * sz + 2 * sz * sz + (2 * shift - 1) * b + n * offset * offset - 2 * offset * (k + shift) * sz
        return norm - tot

    for sz, exp in [(72, list(range(656, 667, 2))), (73, [680])]:
        cands = [b for b in range(0, 14 * sz + 1, 2) if sq_budget(99, 14, 4, 13, sz, b) >= 0 and sq_budget(243, 22, -4, 5, sz, b) >= 0]
        assert cands == exp

    cor = lambda m: sum((5 * eye(m.rows) + m).inv())
    s1, s2, s3 = cor(Matrix([[0]])), cor(Matrix([[0, 1], [1, 0]])), cor(Matrix([[0, 1, 0], [1, 0, 1], [0, 1, 0]]))
    ext = (4 * s1 + 11 * s2, 5 * s1 + 9 * s2 + s3)
    assert ext == (Rational(67, 15), Rational(103, 23)) and max(ext) < Rational(9, 2)

    # Positive control: L(K_5) and K_4 [] K_4 share a 6-vertex 2x3 rook grid
    v10 = list(combinations(range(5), 2))
    v16 = list(product(range(4), repeat=2))
    y = Matrix([[int(i != j and bool(set(a) & set(b))) for j, b in enumerate(v10)] for i, a in enumerate(v10)])
    x = Matrix([[int(i != j and (a[0] == b[0] or a[1] == b[1])) for j, b in enumerate(v16)] for i, a in enumerate(v16)])
    c = [v10.index((i, j)) for i in (0, 1) for j in (2, 3, 4)]
    d = [v16.index((i, j)) for i in (0, 1) for j in range(3)]
    assert y.extract(c, c) == x.extract(d, d)
    ctrl = 2 * eye(10) - y + ones(10) / 4
    assert (2 * eye(16) - x + ones(16) / 4).is_positive_semidefinite
    out6 = [i for i in range(10) if i not in c]
    assert ctrl.extract(c, c).is_positive_definite and not ctrl.inv().extract(out6, out6).is_positive_definite
    return Fraction(int(ext[0].p), int(ext[0].q)), Fraction(int(ext[1].p), int(ext[1].q))


def verify_switch_rigidity_and_hamming() -> int:
    # Check 4(2k - 6) wrong pairs for an induced P4 switch on K3[]K3 (k=4 -> 8) and all four SRG(243,22,1,2) controls (k=22 -> 152)
    rook = np.zeros((9, 9), dtype=np.int64)
    pts = list(product(range(3), repeat=2))
    for i, a in enumerate(pts):
        for j, b in enumerate(pts):
            if i != j and (a[0] == b[0] or a[1] == b[1]):
                rook[i, j] = 1
    graphs = [(rook, 4, 8)] + [
        (load_edges(ROOT / "data" / "controls_243" / name, 243), 22, 152)
        for name in ("bvls243.edges", "twin243.edges", "gamma3_aut864.edges", "gamma4_aut3888.edges")
    ]
    for adj, k, expected_wrong in graphs:
        n = len(adj)
        a, b = 0, int(np.where(adj[0])[0][0])
        c = next(int(u) for u in np.where(adj[a])[0] if u != b and not adj[u, b])
        d = next(int(v) for v in np.where(adj[b])[0] if v != a and not adj[v, a] and not adj[c, v])
        alt = adj.copy()
        alt[c, a] = alt[a, c] = alt[b, d] = alt[d, b] = 0
        alt[c, b] = alt[b, c] = alt[a, d] = alt[d, a] = 1
        defect = alt @ alt + alt - ((k - 2) * np.eye(n, dtype=np.int64) + 2)
        wrong = int(np.count_nonzero(np.triu(defect, 1)))
        assert wrong == 4 * (2 * k - 6) == expected_wrong

    # Verify H(3,3) common-neighbor saturation and antipodal 3rd-contact collision
    h_pts = list(product(range(3), repeat=3))
    assert len(h_pts) == 27
    for a, b in combinations(h_pts, 2):
        dist = sum(x != y for x, y in zip(a, b))
        cn = sum(sum(x != z for x, z in zip(a, c)) == 1 and sum(y != z for y, z in zip(b, c)) == 1 for c in h_pts)
        assert (dist == 1 and cn == 1) or (dist == 2 and cn == 2) or (dist == 3 and cn == 0)
    a, b = (0, 0, 0), (1, 1, 1)
    antipodal = [c for c in h_pts if all(x != z and y != z for x, y, z in zip(a, b, c))]
    assert antipodal == [(2, 2, 2)]
    return 4 * (2 * 14 - 6)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()

    trade_msg = verify_trade202_and_cpp(args.full)
    verify_degree_stability_227()
    n_rec = verify_689_completion()
    c1, c2 = verify_72_common_bound()
    min_wrong = verify_switch_rigidity_and_hamming()
    print(f"06_verify_packing_and_rigidity PASS: {trade_msg}; deg<=14 at t>=227; {n_rec} completions; coronals ({c1},{c2})<9/2; switch={min_wrong} wrong pairs")


if __name__ == "__main__":
    main()
