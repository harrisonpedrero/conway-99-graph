# Compulsory Rooted 15-Cocliques and the Rank-29 Negative Eigenlattice

---

## 1. Rooted Diagonal Parity ($D - S \le 20$) and Seven-Sign Selector Overlap

At any root $r$, its $14$ neighbors form $7$ matched edges; choosing one endpoint per edge ($2^7 = 128$ sign choices $s$) selects $7$ pairwise nonadjacent neighbors and leaves $21$ distance-2 vertices $F(s)$ avoiding all $7$ chosen neighbors (indexed by $\binom{7}{2}$ pairs of the $7$ unchosen ends). An 8-coclique inside $F(s)$ combines with the $7$ chosen neighbors to form a **15-coclique**. Write $Q(s) = e(F(s)) + 2t(F(s))$, and let $D_r, S_r$ count exterior edges joining opposite vs. adjacent corners of the $21$ four-vertex fibers at $r$.

### Step 1: Existence of a Root with $D_r - S_r \le 20$
Orienting cross-part matchings around all $231$ triangles classifies traversal steps into $F$ (3-cycles, total $\sum S_u$), $A$ (mate after $3$ steps, total $2\sum D_u$), and $B$ (total $\sum(84 - S_u - 2D_u)\thinspace$), with no two $A$'s consecutive, giving $4\sum_u D_u + \sum_u S_u \le 8{,}316$. If $D_u - S_u \ge 21$ held everywhere, then $D_u = 21, S_u = 0$ at all $99$ vertices, forcing alternating $A/B$ cycles that propagate square-corner marks to all $4$ corners of each marked square—contradicting $99 \cdot 42 = 4{,}158 \equiv 2 \pmod 4$.

### Step 2: Disjoint Overlap Certificate Excluding $Q \ge 36$ Everywhere
At a root with $j = D_r - S_r \le 20$, if every selector had $\alpha(F(s)) \le 7$, Ramsey's bound gives $Q(s) \ge 35$. Suppose $Q(s) \ge 36$ for all $128$ signs. Since $\mathbb Ee = (504 + j)/16$ and $3b \ge 84 + j$ ($b$ sign-incompatible outer triangles), $\sum_s (Q(s) - 36) = 4(2j - b - 4) \in \lbrace 0, 4\rbrace$ forces $j = 20, b \in \lbrace 35, 36\rbrace$. Because $e(F(s)) \bmod 2$ has Boolean degree $\le 4$ on $\lbrace 0,1\rbrace^7$ (nonzero minimum weight $8$) and $Q(s)$ has multilinear degree $\le 6$, every $e(F(s))$ is even, at least $126$ selectors have $Q(s) = 36$ (at most two have $Q = 38$, one per parity), and total triangle incidences equal $2(140 - b) \in \lbrace 208, 210\rbrace$.

Across the complete $Q = 36$ catalog ([data/selector_catalogs/q36t*.g6](../data/selector_catalogs/)), exact rational Schur complement screening ($84I - 28A_F + J \succeq 0$ and $28I + 7A_F - 2J \succeq 0$ in [verify_15_cocliques.py](../verifiers/verify_15_cocliques.py)) eliminates all $5$ three-triangle graphs and $6$ of $8$ two-triangle graphs, leaving $11$ ($t=0$), $7$ ($t=1$), and $2$ ($t=2$) ordinary classes ($t=7$ is $7K_3 + e$, which immediately augments to $\alpha \ge 8$ on flipping an endpoint of $e$). Since $208, 210 \in (140, 252)$, both $t \le 1$ and $t = 2$ ordinary $Q=36$ selectors must occur.

Adjacent selectors on $\lbrace 0,1\rbrace^7$ share $15$ vertices obtained by deleting an admissible 6-vertex label row. Four rounds of Weisfeiler–Leman vertex-color refinement across all **$75{,}282$ deletions** of the $18$ surviving $t\in\lbrace 0,1\rbrace$ classes ($15{,}074$ invariants) and all **$9{,}368$ deletions** of the $2$ surviving $t=2$ classes ($746$ invariants) find **zero common 15-vertex invariants**—contradicting connectivity of $\lbrace 0,1\rbrace^7$ minus $\le 2$ vertices.

### Step 3: Compulsory Rooted 15-Cocliques ($97$ Shapes, $\ge 46$ Roots)
Thus some selector has $Q = 35$, where scalar Schur screening on `q35t*.g6` leaves $7K_3$ (immediate flip augmentation), $BC_5 + 2K_3$ (excluded by the labeled root Schur complement $24I - 8A + 2J - 3U^\top U \succeq 0$ at $y = (9,12,-5)$: $\Vert Uy\Vert ^2 \ge 8{,}320 = 24{,}960/3$ forces $Ny = 0$, whereas $(24I-8A+2J)y$ has entry $200 \not\equiv 0\pmod 3$ on $2K_3$), $BC_6 + K_3$, and $BC_7$. Exhaustive row-label and opposite-selector census on both remaining bicycles shows a single-sign flip always yields $\alpha(F) \ge 8$ (equivalently, $\mathbb E(6Q - t) \le \frac{833}{4} + \frac{61}{192}j \le \frac{13{,}755}{64} < 215$ at every root with $j \le 21$).

**Theorem.** Every $\mathrm{SRG}(99,14,1,2)$ contains a **rooted 15-coclique** consisting of $7$ neighbors of a root and $8$ distance-2 vertices (realized at $\ge 46$ roots, and falling into one of **$97$ unlabeled 8-edge subgraphs of $K_7$**).

---

## 2. Unconditional Rank-29 $(-4)$-Eigenlattice and Rank-32 Unimodular Gluing

Fix a rooted 15-coclique $S$ ($15\times 84$ cross-incidence $B$ with $BB^\top = 12I + 2J$, exterior adjacency $C$ with $BC = 2J - B$, contact counts $b = B^\top\mathbf{1}$ containing a 7-contact root, and $g = 3\mathbf{1} + b$ with $\mathbf{1}^\top g = 462, \Vert g\Vert ^2 = 2{,}646$).

1. **Exterior Spectrum and Sublattice $L$.** $C$ has characteristic polynomial $(z-3)^{39}(z+4)^{29}(z+1)^{14}(z^2 - 13z + 16)$. The rank-29 projector $F$ onto exterior $(-4)$-eigenvectors satisfies $21F = R + \frac{1}{42}gg^\top$ for $R = 9I - 3C - B^\top B$. Setting $V = \lbrace v\in\mathbb Z^{84} : 42\mid g^\top v\rbrace$, $L = \sqrt{21}FV$ is an even positive definite rank-29 lattice with $42L^{\ast}\subset L$ and


$$
\det L = 2 \cdot 3^{16 + 2d} \cdot 7^{1 + a}, \qquad d = \dim\ker_{\mathbb F_3} B^\top,\quad a = 44 - \mathrm{rank}_{\mathbb F_7}(I+2A-J).
$$


2. **Determinant-126 Isotropic Extension and Determinant-6,174 Point-Retaining Extension.**
   - Maximal isotropic extension of $L$ leaves an even rank-29 lattice of determinant $2\cdot 9\cdot 7 = 126$ (nonsplit ternary plane, 2-adic Brown invariant $-1$, 7-line invariant $+2$), which glues with $`A_1 \perp 3\begin{pmatrix}2&1\\1&4\end{pmatrix}`$ into an **even unimodular rank-32 lattice**.
   - Keeping all $84$ projected vertices $x_i = \sqrt{21}Fe_i \equiv g_i\gamma \pmod L$ ($\gamma^2 \equiv \frac{43}{42}\pmod 2$, order $42$) inside the dual requires isotropic glue in $\gamma^\perp$, yielding an even rank-29 extension $H$ of determinant $2\cdot 3^2\cdot 7^3 = 6{,}174$. Gluing $H$ with the rank-3 complement $Q = A_2(7) \perp \langle 42\rangle$ ($A_2$ scaled by $7$, determinant $7^2\cdot 3 \cdot 42 = 6{,}174$) along $\gamma \leftrightarrow \eta \in Q^{\ast}$ embeds $H$ primitively into an **even unimodular rank-32 lattice**, lifting the $84$ exterior vertices ($b_i = 0,\dots,7$) to explicit integral lattice vectors of squared norms $[12,10,10,8,12,10,8,8]$ (for $\eta = (-6,1,-1)\thinspace$) or $[18,22,18,14,12,8,6,6]$ (for $\eta = (2,0,5)\thinspace$).
3. **Hoffman 22-Coclique Dual Criterion.** Dual vectors $y = z + \frac{m}{42}g \in \sqrt{21}L^{\ast}$ satisfy $\sum_{i=1}^{84} z_i(z_i + 1) = \Vert y\Vert ^2 + \frac{3}{2}m^2 - 11m \ge 0$; equality at $(m, \Vert y\Vert ^2) = (2, 16)$ corresponds to a Hoffman 22-coclique disjoint from $S$, and equality at $(m, \Vert y\Vert ^2) = (7, \frac{7}{2})$ corresponds to extending $S$ itself to a Hoffman 22-coclique.

Verification: `python verifiers/verify_15_cocliques.py`
