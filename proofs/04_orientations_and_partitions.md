# Square-Transport Irreducibility, Non-Orientability, and 33-Triple Partitions

---

## 1. No Parallel Square Orientation Exists

Call an orientation of the $693$ edges of a Conway graph **square-parallel** if on every induced 4-cycle $u\text{--}v\text{--}w\text{--}x$, $u\to v \iff x\to w$ and $v\to w \iff u\to x$. Under opposite-edge passage across squares, all $693$ undirected edges of any $\mathrm{SRG}(99,14,1,2)$ lie in a single equivalence class.

**Theorem.** No $\mathrm{SRG}(99,14,1,2)$ admits a square-parallel orientation (nor does any topological cover of its triangle–square complex). Consequently, its 1,386-vertex two-sheeted directed-edge transport graph is connected, and every edge admits a direction-reversing closed square walk.

**Proof.** Suppose $A = P + P^\top$ is square-parallel. Off any triangle $T$, its three vertices have equal outdegree by square transport; summing $d^+(w) - d^+(v) = c_T(w) - c_T(v)$ over neighbors gives $Ad^+ = 11d^+ + 21\mathbf{1}$, forcing $d^+ = 7\mathbf{1}$ (since $11\notin\lbrace 14,3,-4\rbrace$) and making every triangle cyclic. Every nonadjacent pair forms a unique square whose two 2-paths either both run forward ($F$, degree $21$), both run backward ($F^\top$, degree $21$), or oppose ($E = E^\top$, degree $42$), giving

$$
P^2 = P^\top + 2F,\qquad N_{\text{out}} = PP^\top = P^\top P = 7I + E.
$$

Fix $(x,y)\in F$. In the bipartite graph of directed 3-step paths between $x$ and $y$, any used interior first vertex $p$ cannot be adjacent to the target (else cyclic triangles would make $p$ a common out-neighbor of $x,y$, contradicting $(x,y)\in F$), so $p$ has degree $2$ into used last vertices, and symmetrically each used last vertex has degree $2$. A 4-cycle in this bipartite graph would give two vertices $3$ common neighbors, so every component has length $\ge 6$; hence $h = P^3_{xy}/2$ and $\ell = P^3_{yx}/2$ each lie in $\lbrace 0\rbrace\cup\lbrace 3,4,5,\dots\rbrace$. From $P^3 + (P^\top)^3 = A^3 - 3AN_{\text{out}} = 13A - 12I + 26J - 3AN_{\text{out}}$, at $(x,y)\in F$ we have $2(h+\ell) \equiv 26 \pmod 3$, so $h+\ell \equiv 1\pmod 3$ and therefore

$$
h + \ell \ge 4 \qquad\text{at all } 99\cdot 21 = 2{,}079\text{ ordered }F\text{-pairs}.
$$

Write $`\Delta = \mathrm{Tr}_3(N_{\text{out}} - 5I)^2`$ on the 54-dimensional 3-eigenspace of $A$. Disjoint supports of $I, A, F, F^\top, E$ give $\mathrm{Tr}\thinspace N_{\text{out}} = 693$, $`\mathrm{Tr}_3\thinspace N_{\text{out}} = 270`$, $`\mathrm{Tr}_{-4}\thinspace N_{\text{out}} = 374`$, $\mathrm{Tr}(N_{\text{out}}^2) = 9{,}009$, $4\sum \ell = \mathrm{Tr}\thinspace P^5$, and $4\sum h = \frac{1}{2}\mathrm{Tr}(AN_{\text{out}}^2)$. Substituting $A$'s eigenvalues into $P^5 + (P^\top)^5 = A^5 - 5A^3 N_{\text{out}} + 5AN_{\text{out}}^2$ yields $\sum \ell = \frac{35}{8}\Delta$ and $\sum h = 2{,}079 + \frac{7}{8}\Delta$, whence

$$
2{,}079 + \tfrac{21}{4}\Delta = \sum (h+\ell) \ge 4\cdot 2{,}079 \implies \Delta \ge 1{,}188.
$$

Conversely, placing $(1,\omega^2,\omega)^\top$ ($\omega = e^{2\pi i/3}$) on each cyclic triangle gives $7I + \omega P + \overline{\omega}P^\top \succeq 0$ and $7I + \overline{\omega}P + \omega P^\top \succeq 0$. On the 3-eigenspace, an eigenvalue $\frac{3}{2} + ib$ of $P$ corresponds to $t = \frac{9}{4} + b^2$ of $N_{\text{out}}$ with $\frac{11}{2}\pm \sqrt{3}b \ge 0$, so $\frac{9}{4} \le t \le \frac{37}{3}$ across $54$ eigenvalues of mean $5$. Summing $(t - \frac{9}{4})(\frac{37}{3} - t) \ge 0$ gives

$$
\Delta \le 54\left(5 - \tfrac{9}{4}\right)\left(\tfrac{37}{3} - 5\right) = 1{,}089,
$$

contradicting $\Delta \ge 1{,}188$.

---

## 2. No Equitable Partition into 33 Triples Exists

**Theorem.** There is no symmetric nonnegative integer $33\times 33$ matrix $Q$ with row sum $14$, diagonal entries in $\lbrace 0,2\rbrace$, and $Q^2 + Q = 12I + 6J$ that lifts—or even exists at the $t\ge 13$ quotient level—for a Conway graph. Consequently, no Conway graph admits an equitable partition into $33$ triples (even with arbitrary permutations between cells and zero group-action assumptions), and among any $14$ vertex-disjoint triangles some pair has $1$ or $2$ cross-edges.

**Proof.** Let $t$ triples induce triangles (diagonal $2$, twelve single off-diagonal edges) and $33-t$ induce independent triples (diagonal $0$, two double edges and ten single edges). Multiplicity $r$ of eigenvalue $3$ on $\mathbf{1}^\perp$ obeys $7r = 114 + 2t$, restricting $t\in\lbrace 6,13,20,27\rbrace$. Then $H = 3I + J - Q \succeq 0$ has eigenvalues $22^1, 7^{32-r}$: its $33$ Gram vectors $v_i\in\mathbb R^{33-r}$ have $\Vert v_i\Vert ^2 = 2$ on triangle cells, $\Vert v_i\Vert ^2 = 4$ elsewhere, $v_i\cdot v_j = 1 - Q_{ij}$ ($i\ne j$), and $w = \frac{1}{22}\sum v_i$ satisfies $w\cdot v_i = 1$, $\Vert w\Vert ^2 = \frac{3}{2}$, and $\sum v_i v_i^\top = 7I + 10ww^\top$.

The $t$ norm-2 vectors generate an $ADE$ root lattice whose minuscule component projections of $w$ have squared norms $\alpha_c \ge \frac{1}{2}$ summing to $\le \frac{3}{2}$ ($E_7$ uses $\Vert w\Vert ^2 = \frac{3}{2}$ and forces total trace $\ge 66 > 64$). Rational root-system enumeration in [verify_orientations_and_partitions.py](../verifiers/verify_orientations_and_partitions.py) leaves **zero** profiles for $t=20$ and $t=27$, and $16$ profiles for $t=13$. Cauchy's inequality ($\sum d_j = 156-2e, \sum d_j^2 = 1092-12e$), $E_6$ discriminant energy ($\frac{94}{3} > \frac{88}{3}$), and spin $D_6$ residual norms ($\frac{1}{2} = 1\pm \frac{d}{2}$) eliminate $15$ of the $16$ profiles at $t=13$, leaving only $A_1 \oplus D_7^{\text{vec}}$.

In $A_1\oplus D_7^{\text{vec}}$, the $6$ opposite leaf pairs partition the $20$ outside cells into balanced halves, forming one of $75$ inequivalent $20\times 6$ strength-2 binary sign arrays $S$ ([arrays20.txt](../data/partitions_33/arrays20.txt)) whose outer block $D$ must satisfy $DS = -2S$ and $D^2 + D = 12I + 3J - \frac{1}{2}SS^\top$. Exact row generation and arc-consistency search across all $75$ arrays finds $33{,}867$ distance-filtered candidate rows and **$0$ compatible 20-cell matrices**, eliminating $t=13$. At $t=6$, rank-15 lattice and spin-column enumeration across all $201$ remaining support graphs ($18{,}381{,}534$ states) yields $0$ completions.

Verification: `python verifiers/verify_orientations_and_partitions.py`
