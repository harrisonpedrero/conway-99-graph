# Naked Squares, Rook-Grid Covers, Prism Caps, and Induced Hexagons

Every edge of an $\operatorname{SRG}(99,14,1,2)$ lies in one triangle, and its $2{,}079$ induced squares have $0$, $1$, or $2$ triangular prisms containing them ($2$ iff the square belongs to one of the $G$ induced $3\times 3$ rook grids, $0$ if it is either a **naked square** with $0$ bridges, counted by $S$, or an uncompleted $2$-bridge square outside any rook grid, counted by $U$). Counting square–prism incidences gives $3q = 2{,}079 - S + U + 9G$, while counting the two opposite-edge pairs of each square gives $3q + \delta = 4{,}158$, where $\delta$ counts vertex-disjoint triangle pairs joined by $2$ cross-edges.

---

## 1. Unconditional Hub-Flip Identity, $q \le 852$, and Reversing Strip Length $\le 46$

**Theorem.** For every $\operatorname{SRG}(99,14,1,2)$,
$$4{,}158 + 6S = 78G + 10U + 3D + R_0,\qquad 78q + 8S + 4U + 3(3D + R_0) = 66{,}528,$$
where $D \ge 0$ counts cell-diagonal edges and $R_0 \ge 0$ is a nonnegative integer combination of nine-vertex induced subgraph counts. In particular, **unconditionally** (before any local shell exclusions):
1. $q \le 852$ and $\delta = 4{,}158 - 3q \ge 1{,}602$;
2. If $S = 0$, then $G \le \lfloor 4{,}158 / 78\rfloor = 53$;
3. The $693$-edge square-transport graph $\Omega$ contains an orientation-reversing closed walk of length $m \le 46$.

**Proof.** On independent hub triples $\{x,y,z\}$ with no common neighbor, weight each of the $7^3 = 343$ three-matching satellite patterns ($283$ obeying $\lambda\le 1,\mu\le 2$) by $h = w - \frac{1}{2}r + t_2 + \frac{1}{2}u_0 - \frac{3}{2}u_2$, where $u_f$ counts repeated-satellite cell marks with $f\in\{0,1,2\}$ side flips ($\sum u_0 = 4S - 2D$, $\sum u_2 = 4(U+9G)$). Direct verification across all $283$ feasible patterns in [verify_naked_squares.py](../verifiers/verify_naked_squares.py) shows $2h \ge 0$ in every pattern except the $(2,2,2)$ six-cycle rook grid ($2h = -4$ on each of $6$ diagonal triples, contributing $-12$ per grid), proving $\sum h = 4{,}158 + 6S - 10U - 3D - 90G \ge -12G$. Eliminating $G$ via $9G = 3q + S - U - 2{,}079$ yields $78q + 8S + 4U + 3(3D + R_0) = 66{,}528$, forcing $q \le 852$.

On $\Omega$, each edge $e\subset T$ has radius-$2$ ball $|B_2(e)| \ge 73 + a_e$ with $a_e = 18 - 2p_e - \lfloor h_T/2\rfloor \in [0,18]$ and $\sum_e a_e \ge 12{,}474 - 9q \ge 4{,}806$. A shortest negative cycle of length $m = 47$ would be isometric with excess $\sum_{i=0}^{46}(|B_2(c_i)| - 73) \le 5\cdot 693 - 47\cdot 73 = 34$, leaving $\ge 4{,}806 - 34\cdot 18 = 4{,}194$ score on rungs in five consecutive balls; $90$-coloring four-step midpoint classes after deleting three consecutive classes produces an independent replacement set of score $\ge \frac{44}{47}\cdot \frac{4{,}194}{90} > 43 > 34$, excluding $m = 47$ ($4 \le m \le 46$).

---

## 2. Rook-Grid Partitions and Maximum $4$ Mutually Anti-Isomorphic Grids

1. **Eleven-Grid Cover Spectrum.** In any partition of the $99$ vertices into $11$ disjoint $3\times 3$ rook grids ($H$), the $10$-regular cross-edge graph $B = A - H$ is a $9$-sheet cover of $K_{11}$ with spectrum $10^1, (-1)^{10}$ on fiber constants and a zero-symmetric spectrum confined to $[-5,-2]\cup [2,5]$ on the $88$-dimensional contrast space $W$ (since $S = (2A+I)/7$ and $T = (2H+I)/3$ are reflections on real $ST$-invariant planes). If $U_{\text{ret}}$ counts retained rook edges across all $\binom{11}{2} = 55$ grid matchings, squares split as $99$ ($1$-grid), $U_{\text{ret}}$ ($2$-grid), $1{,}980 - 2U_{\text{ret}}$ ($3$-grid), and $U_{\text{ret}}$ ($4$-grid).
2. **At Most $4$ Mutually Anti-Isomorphic Grids.** In *any* putative Conway graph, at most $s \le 4$ pairwise disjoint rook grids can have mutual matchings sending every rook edge to a nonedge. Normalizing radial $\mathbb{F}_3^2$ affine matchings to $Q_0$, nonradial linear parts interchange the two rook directions with their complement, cannot be involutions, and must give eigenvalue $1$ around all $15$ four-circuits of $5$ grids. Both the $K_4$ determinant-bipartition proof and exhaustive check of all $8^6 = 262{,}144$ normalized derivative lists in [verify_naked_squares.py](../verifiers/verify_naked_squares.py) yield **$0$ valid $5$-grid lists** (while $4$ grids are locally realizable; by $\operatorname{ex}(11, K_5) = 45$, any $11$-grid cover retains rook edges in $\ge 10$ grid pairs).

---

## 3. Nonexistence of One-Prism and $S = 0$ Graphs, and Mark-Chart Bound $18M \le 23S + U$

### Summary of Local $48$-/$49$-Point Shell Exclusions ($S > 0$ and $M \ge 24$)
- **No Every-Square-One-Prism Graph ($S = U = G = 0$).** Orienting the $7$-triangle tournament at each vertex forces a score-$3$ triangle $T$ whose $36$ near vertices form one of four cubic $9$-rung ladder shells `P0, P1, K0, K1`. The $9$-rung Gram energy (`2,988`, verified in [verify_naked_squares.py](../verifiers/verify_naked_squares.py)) forces $2n_{40} + n_{46} = 6$ among the $18$ rail completers ($6{,}912$ admissible $6$-contact words, $256$ shell orbits). In the full finite shell audit, $4$ singleton orbits fail real PSD, $212$ fail exact integer moment separators, and all $40$ remaining $8$-neighbor stars exhaust ($0$ completions).
- **Necessity of Naked Squares ($S > 0$).** Allowing rook grids under $S = 0$, excluding the $k=0, m=3$ shell forces every vertex onto a rook grid, and excluding mixed $(k,m) \in \{(1,2),(1,3),(1,5),(2,2),(2,4),(3,3)\}$ forces global grid count $G \ge 55$, contradicting $G \le 53$ from Section 1 (and also contradicting the $\le 5$ disjoint degree-$12$ grid bound vs $11$ required). Extending the local shell audit through small positive $S$ establishes $S \ge 18$ when $U = 0$, and $M \ge 24$ marked vertices whenever $U > 0$. *(Note: in-repo [verify_naked_squares.py](../verifiers/verify_naked_squares.py) verifies all algebraic/combinatorial reductions and the complete $36{,}413$-profile mark-chart theorem below directly; the multi-minute `P0/P1/K0/K1` and mixed-$(k,m)$ star searches are summarized above.)*

### Unconditional Mark-Chart Variation Theorem ($18M \le 23S + U$)
Let $M = C + P$ count vertices belonging to the corner set ($C$) or pure edge-completer set ($P$) of the $S + U$ nongrid defect squares.

**Theorem (verified in full by [verify_naked_squares.py](../verifiers/verify_naked_squares.py)).** Every $\operatorname{SRG}(99,14,1,2)$ satisfies
$$18M \le 23S + U.$$

**Proof.** On active triangles $T$ ($s$ naked and $u$ double side incidences, $H$ corners with $\ge 2$ comparison directions, $J = [\text{only }1\text{ side active}]$, quartet sign variation $v$ with $\sum_T v = 2(S-U)$ and $\Delta = 2v - (s-u)$), point costs $b_p \ge 0$ satisfy $\sum_T b + \sum_p b_p = 8S - 3(2C+P)$ for $b = 2s - 9 + H$. Exhaustive integer enumeration across all **$2{,}115$ admissible side rows and $36{,}413$ local quartet profiles** proves $r = 2b - 6J - \Delta \ge 0$, isolates the exact three $r = 0$ triangle types (`((1,1),(1,1),(1,1))` with $(H,v)=(3,0)$, `((0,0),(2,0),(2,0))` with $(1,2)$, and `((0,0),(0,0),(4,0))` with $(2,0)$), and establishes $s - u + 2H + 2\Delta \le 6r$ for every $r > 0$ profile with tight maximum ratio $6$. Charging type-$N$ middles via $N \le \sum_p b_p + D + \frac{1}{2}\sum_{r>0} H$ and $4D = \sum_{r>0}\Delta$ yields
$$4(S - U) \le 4\sum_p b_p + 6\sum_T r \le 6(16S - 12M) \implies 18M \le 23S + U.$$
When $U > 0$ and $M \ge 24$, $23S + U \ge 432$ with $U \le S$ (and $S = U = 18$ excluded by equality audit requiring $S \ge 30$) gives $S \ge 19$; combined with $S \ge 18$ at $U = 0$, every Conway graph satisfies $S \ge 18$.

---

## 4. Sharpened Prism Cap ($q \le 850$) and Induced Hexagon Lower Bound

**Corollary.**
1. Under the unconditional Section 1 identity alone ($S \ge 0$), $q \le 852$, $\delta \ge 1{,}602$, and every Conway graph contains at least **$210{,}888$ induced hexagons**.
2. Incorporating $S \ge 18$, $q = 851$ in $78q + 8S + 4U + 3R = 66{,}528$ forces $S = 18, U = 0, R = 2$, which gives $9G = 3(851) + 18 - 2{,}079 = 492 \equiv 6 \pmod 9$, impossible! Hence **$q \le 850$**, **$\delta = 4{,}158 - 3q \ge 1{,}608$**, and every Conway graph contains at least **$210{,}894$ induced hexagons**.

**Exact Hexagon Identity.** In any $\operatorname{SRG}(n, k, 1, 2)$, counting pairs of opposite vertices at distance $2$ across induced $6$-cycles proves
$$H_6 = \frac{nk(k-2)(2k^2 - 21k + 53)}{12} + \delta.$$
For $(99, 14, 1, 2)$, $H_6 = 209{,}286 + (4{,}158 - 3q) = 213{,}444 - 3q$ (improving the published `209,781` bound by $1{,}107$ unconditionally and $1{,}113$ with $S \ge 18$). In `--full` mode, [verify_naked_squares.py](../verifiers/verify_naked_squares.py) cross-checks this exact identity by enumerating all induced hexagons on [bvls243.edges](../data/controls_243/bvls243.edges) ($q = 8{,}910, \delta = 0, H_6 = 4{,}980{,}690$) and [twin243.edges](../data/controls_243/twin243.edges) ($q = 2{,}430, \delta = 19{,}440, H_6 = 5{,}000{,}130$).

Verification: `python verifiers/verify_naked_squares.py` (add `--full` to enumerate all $\sim 5\times 10^6$ induced hexagons on both $243$-vertex $\operatorname{SRG}$ controls)
