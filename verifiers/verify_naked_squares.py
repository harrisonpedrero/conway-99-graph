"""Verifier for 07_naked_squares_and_hexagons.md: hub-flip identity, affine 5-grid cap, mark-chart variation, and hexagons."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify_hub_flips_and_prism_bounds() -> tuple[int, int, int]:
    hubs = (0, 1, 2)
    sats = {(0, 1): (3, 4), (0, 2): (5, 6), (1, 2): (7, 8)}
    fixed = [(h, v) for pair, pts in sats.items() for h in pair for v in pts]
    options = []
    for h in hubs:
        a, b = [pts for pair, pts in sats.items() if h in pair]
        options.append([()] + [((x, y),) for x in a for y in b] + [tuple(zip(a, p)) for p in permutations(b)])

    feasible = 0
    for matchings in product(*options):
        adj = [0] * 9
        for x, y in fixed + list(sum(matchings, ())):
            adj[x] |= 1 << y
            adj[y] |= 1 << x
        if any((adj[i] & adj[j]).bit_count() > 2 - ((adj[i] >> j) & 1) for i, j in combinations(range(9), 2)):
            continue
        feasible += 1
        pairs = {(x, y): {i for i in range(9) if adj[x] & adj[y] & (1 << i)} for x, y in combinations(hubs, 2)}
        grades = [sum((adj[i] >> j) & 1 for i in a for j in b) for h in hubs for a, b in [[s for p, s in pairs.items() if h in p]]]
        flips = Counter()
        for (x, y), common in pairs.items():
            (z,) = set(hubs) - {x, y}
            a, b = pairs[tuple(sorted((x, z)))], pairs[tuple(sorted((y, z)))]
            for p in common:
                s = [i for i in a if (adj[p] >> i) & 1]
                t = [i for i in b if (adj[p] >> i) & 1]
                if s and t:
                    (s0,), (t0,) = s, t
                    (os0,), (ot0,) = a - {s0}, b - {t0}
                    flips[((adj[s0] >> ot0) & 1) + ((adj[t0] >> os0) & 1)] += 1
        i, j, k = sorted(grades)
        w = 1 - i - j - k + i * j + i * k + j * k
        h2 = 2 * w - sum(flips.values()) + 2 * grades.count(2) + flips[0] - 3 * flips[2]
        if (i, j, k) == (2, 2, 2):
            assert h2 == -4
        else:
            assert h2 >= 0
    assert feasible == 283

    # Unconditional bound from 78q + 8S + 4U + 3R = 66528 and 3q + S - U - 9G = 2079
    def q_feasible(q: int, min_s: int) -> bool:
        rem = 66528 - 78 * q
        if rem < 8 * min_s:
            return False
        for s in range(min_s, rem // 8 + 1):
            for u in range((rem - 8 * s) // 4 + 1):
                if (rem - 8 * s - 4 * u) % 3 == 0 and 3 * q + s - u >= 2079 and (3 * q + s - u - 2079) % 9 == 0:
                    return True
        return False

    max_q_uncond = next(q for q in range(860, 840, -1) if q_feasible(q, 0))
    assert max_q_uncond == 852
    assert Fraction(44, 47) * (12474 - 9 * max_q_uncond - 34 * 18) / 90 > 34  # Reversing walk length <= 46

    # With S >= 18, q = 851 forces S=18, U=0, R=2 => 9G = 492 (mod 9 != 0), so q <= 850
    max_q_s18 = next(q for q in range(860, 840, -1) if q_feasible(q, 18))
    assert max_q_s18 == 850
    return feasible, max_q_uncond, max_q_s18


def verify_nine_rung_and_five_grids() -> int:
    patterns = Counter()
    for z in combinations(range(9), 3):
        if len({i % 3 for i in z}) < 2:
            continue
        gaps = [j - i for i, j in combinations(z, 2)]
        patterns[len({i % 3 for i in z}), sum(d * (9 - d) for d in gaps), sum(d in {1, 8} for d in gaps)] += 1
    assert patterns == {(3, 30, 2): 9, (2, 40, 1): 18, (2, 46, 1): 18, (2, 52, 0): 18, (3, 48, 0): 9, (3, 48, 1): 9}
    gram = 9 * sum(g * d * (9 - d) for d, g in enumerate((0, 2, 6, 4, 8)))
    assert gram == 2988

    def affine(a: int, b: int, c: int, d: int, s: int = 0, t: int = 0) -> tuple[int, ...]:
        return tuple(3 * ((a * x + b * y + s) % 3) + (c * x + d * y + t) % 3 for x, y in product(range(3), repeat=2))

    ident = tuple(range(9))
    linear = [affine(a, b, c, d) for a, b, c, d in product((1, 2), repeat=4) if (a * d - b * c) % 3]
    inv_map = {p: tuple(p.index(x) for x in range(9)) for p in linear}

    def all_four_circuits_fix_nonzero(labels: tuple[tuple[int, ...], ...], sz: int) -> bool:
        maps = {(i, j): ident for i in range(sz) for j in range(sz) if i * j == 0}
        for (i, j), p in zip(combinations(range(1, sz), 2), labels):
            maps[i, j], maps[j, i] = p, inv_map[p]
        for v in combinations(range(sz), 4):
            i = v[0]
            for j, k, l in permutations(v[1:]):
                if j < l:
                    m1, m2, m3, m4 = maps[i, j], maps[j, k], maps[k, l], maps[l, i]
                    if not any(m4[m3[m2[m1[x]]]] == x for x in range(1, 9)):
                        return False
        return True

    tested = list(product(linear, repeat=6))
    assert len(tested) == 262144
    assert sum(all_four_circuits_fix_nonzero(lbl, 5) for lbl in tested) == 0
    assert any(all_four_circuits_fix_nonzero(lbl, 4) for lbl in product(linear, repeat=3))
    return len(tested)


@cache
def local_comparisons(left: int, right: int, mixed: int) -> set[tuple[int, int]]:
    out = set()
    for full in range(min(left, right) // 2 + 1):
        for vary in range(min(left, right) - 2 * full + 1):
            ul, ur = left - 2 * full - vary, right - 2 * full - vary
            if not ((ul | ur) & 1):
                dirs = mixed + full + vary + (ul + ur) // 2
                if dirs <= 6:
                    out.add((dirs, full + vary))
    return out


def verify_markchart_variation() -> tuple[int, int]:
    rows = profiles = 0
    max_ratio = Fraction(0)
    zero = set()
    for u in combinations_with_replacement(range(7), 3):
        if u[1] + u[2] > 6:
            continue
        spans = [range(max(u[t] for t in range(3) if t != i), 13 - u[i]) for i in range(3)]
        for s in product(*spans):
            d = [s[i] + u[i] for i in range(3)]
            if sum(d) < 4 + bool(sum(u)) or len({q % 2 for q in d}) != 1:
                continue
            if any(u[i] and sum(d) - d[i] < 4 for i in range(3)):
                continue
            if max(u[j] + u[k] + (max(s[j] - u[k], s[k] - u[j]) + 1) // 2 for j, k in ((1, 2), (0, 2), (0, 1))) > 6:
                continue
            u_tot, s_tot = sum(u), sum(s)
            use_one = sum(x > 0 for x in d) == 1
            various = [local_comparisons(s[j] - u[k], s[k] - u[j], u[j] + u[k]) for j, k in ((1, 2), (0, 2), (0, 1))]
            seen = False
            for flags in product(*various):
                h, v = zip(*flags)
                h_cnt, v_tot = sum(k >= 2 for k in h), sum(v)
                if u_tot == 0 and sorted(s) == [0, 2, 2] and v_tot != 2:
                    continue
                seen = True
                profiles += 1
                b = 2 * s_tot - 9 + h_cnt
                delta = 2 * v_tot - (s_tot - u_tot)
                r = 2 * b - 6 * use_one - delta
                assert r >= 0
                rec = (tuple(sorted(zip(s, u))), h_cnt, v_tot)
                if r:
                    ratio = Fraction(s_tot - u_tot + 2 * h_cnt + 2 * delta, r)
                    assert ratio <= 6
                    if ratio > max_ratio:
                        max_ratio = ratio
                else:
                    zero.add(rec)
            rows += seen
    assert (rows, profiles, max_ratio) == (2115, 36413, Fraction(6))
    assert zero == {(((1, 1), (1, 1), (1, 1)), 3, 0), (((0, 0), (2, 0), (2, 0)), 1, 2), (((0, 0), (0, 0), (4, 0)), 2, 0)}
    return rows, profiles


def bits(mask: int):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def count_induced_hexagons(rows: list[int]) -> tuple[int, int, int]:
    n = len(rows)
    (k,) = {r.bit_count() for r in rows}
    tris = []
    for u, v in combinations(range(n), 2):
        common = rows[u] & rows[v]
        if (rows[u] >> v) & 1:
            assert common.bit_count() == 1
            w = common.bit_length() - 1
            if v < w:
                tris.append((u, v, w))
        else:
            assert common.bit_count() == 2
    t_masks = [sum(1 << i for i in t) for t in tris]
    pairs = [0] * 4
    for i, t in enumerate(tris):
        for m in t_masks[i + 1 :]:
            if not (m & t_masks[i]):
                pairs[sum((rows[x] & m).bit_count() for x in t)] += 1
    opp = 0
    for u, v in combinations(range(n), 2):
        if (rows[u] >> v) & 1:
            continue
        first, last = rows[u] & ~rows[v], rows[v] & ~rows[u]
        for x in bits(first):
            others = first & ~rows[x] & ~((1 << (x + 1)) - 1)
            for w in bits(others):
                ys, zs = last & rows[x] & ~rows[w], last & rows[w] & ~rows[x]
                for y in bits(ys):
                    opp += (zs & ~rows[y]).bit_count()
    assert opp % 3 == 0
    cycles = opp // 3
    baseline = n * k * (k - 2) * (2 * k * k - 21 * k + 53) // 12
    assert cycles == baseline + pairs[2]
    assert 3 * pairs[3] + pairs[2] == n * (n - 1 - k) // 2
    return pairs[3], pairs[2], cycles


def verify_hexagons(full: bool) -> tuple[int, int]:
    # Fast check on K3[]K3 (n=9, k=4) and algebraic check on (99, 14)
    pts = list(product(range(3), repeat=2))
    rook_rows = [sum(1 << j for j, b in enumerate(pts) if i != j and (a[0] == b[0] or a[1] == b[1])) for i, a in enumerate(pts)]
    assert count_induced_hexagons(rook_rows) == (6, 0, 6)

    base_99 = 99 * 14 * 12 * (2 * 196 - 21 * 14 + 53) // 12
    assert base_99 == 209286 and base_99 + 4158 == 213444
    hex_lb_uncond = 213444 - 3 * 852
    hex_lb_s18 = 213444 - 3 * 850
    assert (hex_lb_uncond, hex_lb_s18) == (210888, 210894)

    if full:
        expected = {"bvls243.edges": (8910, 0, 4980690), "twin243.edges": (2430, 19440, 5000130)}
        for name, exp in expected.items():
            r243 = [0] * 243
            for line in (ROOT / "data" / "controls_243" / name).read_text(encoding="utf-8").splitlines():
                if line.strip():
                    u, v = map(int, line.split())
                    r243[u] |= 1 << v
                    r243[v] |= 1 << u
            assert count_induced_hexagons(r243) == exp
    return hex_lb_uncond, hex_lb_s18


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()

    feas, q_uncond, q_s18 = verify_hub_flips_and_prism_bounds()
    n_grid5 = verify_nine_rung_and_five_grids()
    n_rows, n_profs = verify_markchart_variation()
    h_uncond, h_s18 = verify_hexagons(args.full)
    mode = "full+243hex" if args.full else "fast"
    print(
        f"07_verify_naked_squares PASS ({mode}): {feas}/343 hub-flips -> q<={q_uncond} (S>=18 => q<={q_s18}); "
        f"{n_grid5} 5-grid lists=0; {n_rows}/{n_profs} mark-chart rows; hexagons>={h_uncond} (S>=18 => >={h_s18})"
    )


if __name__ == "__main__":
    main()
