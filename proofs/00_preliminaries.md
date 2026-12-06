# Preliminaries, Lattice Filtrations, and the Unconditional Grid Bound

Every hypothetical Conway graph is a simple undirected strongly regular graph with parameters $(99,14,1,2)$: $99$ vertices, regular of degree $14$, every adjacent pair in a unique triangle ($\lambda=1$), and every nonadjacent pair in a unique induced 4-cycle ($\mu=2$). Its adjacency matrix $A$ satisfies

$$
A\mathbf{1}=14\mathbf{1},\qquad A^2+A=12I+2J.
$$

The eigenvalues of $A$ are $14^1, 3^{54}, (-4)^{44}$. Every vertex neighborhood is a matching $7K_2$ of seven disjoint edges, giving $99\cdot 14/2 = 693$ edges, $99\cdot 7/3 = 231$ edge-disjoint triangles, $4{,}158$ nonedges, and $4{,}158/2 = 2{,}079$ induced squares ($C_4$).

Write $N$ for the $99\times 231$ binary point–triangle incidence matrix ($N_{v,T}=1$ when $v\in T$). Then

$$
NN^\top = 7I + A,\qquad N^\top N = L + 3I,
$$

where $L$ is the 231-vertex simple graph joining triangles that share a vertex.

---

## 1. Squares, Prisms, and Nine-Vertex Density

Two vertex-disjoint triangles can have $0,1,2,$ or $3$ cross-edges (four cross-edges would force two edges from one vertex to the other triangle, violating $\lambda=1$). Let $\delta$ count unordered disjoint triangle pairs with $2$ cross-edges, and let $q$ count unordered **triangular prisms** ($K_3\square K_2$: disjoint triangle pairs joined by a 3-edge matching). Every induced square $u\text{--}v\text{--}w\text{--}x$ has unique triangle completers on opposite edges $uv$ and $wx$; those completers are distinct and non-overlapping, and an edge between them forms a prism across the square. Counting opposite-edge pairs across all $2{,}079$ squares gives the conservation law

$$
\delta + 3q = 4{,}158.
$$

No 9-vertex subset spans $17$ edges, and $18$ edges occur if and only if the induced subgraph is the $3\times 3$ rook graph $K_3\square K_3 = \mathrm{SRG}(9,4,1,2)$: in any 9-vertex subgraph obeying $\lambda\le 1$ and $\mu\le 2$, every vertex has even internal degree at most $4$ (internal neighborhoods are matchings on $\le 8$ points) or internal triangles fail to pack past $6$ triangles = $18$ edges; deleting a single edge from $K_3\square K_3$ destroys two triangles rather than leaving $17$ edges.

---

## 2. Ternary Incidence Filtration and Class Divisibility

Put $M = NN^\top = 7I + A$ and $K = \ker_{\mathbb F_3} N^\top \subseteq \mathbb F_3^{99}$ of dimension $d = 99 - \mathrm{rank}_{\mathbb F_3} N$. From $A^2+A=12I+2J$ one obtains

$$
M^2 = 13M - 30I + 2J,\qquad \overline{M}^2 = \overline{M} - J \pmod{3},\qquad \overline{M}^3 = \overline{M}^2 \pmod{3}.
$$

Over $\mathbb F_3$, $\overline{M}^2$ projects onto the 54-dimensional 1-eigenspace, while $\overline{M} = J$ has rank $1$ on its 45-dimensional kernel. Hence $\mathrm{rank}_{\mathbb F_3} M = 55$. Since $M$ has integer eigenvalues $21^1, 10^{54}, 3^{44}$, its 3-adic determinant valuation is $45$ across $44$ non-unit invariant factors, forcing

$$
\mathrm{SNF}_3(NN^\top) = 1^{55}\oplus 3^{43}\oplus 9.
$$

For any coloring $c\in K$, the three entries on every triangle sum to $0 \pmod 3$, so each triangle is either monochromatic or rainbow (one vertex of each color $0,1,2$). Write $n_0,n_1,n_2$ for the color-class sizes and $R$ for the total number of rainbow triangles, with $t_x$ rainbow triangles through $x$. Applying $A^2+A=12I+2J$ to zero-sum contrasts $f$ constant on color classes gives $Af = (14-3t)f$, $\sum_{x\in i} t_x = R$, and

$$
9\sum_{x\in i} t_x^2 = 2(n_i-n_j)(n_i-n_k) - 198n_i + 87R.
$$

Reducing modulo $9$ and modulo $3$ forces $3\mid n_0, n_1, n_2$ and $3\mid R$, whence $K \subseteq K^\perp$.

---

## 3. Septenary Eigenlattice and Fano-Complement Rank-Two Exclusion

Let $E = \frac{1}{7}(3I - A + \frac{1}{9}J)$ be the orthogonal projector onto the 44-dimensional $(-4)$-eigenspace. Set $W = \lbrace v\in\mathbb Z^{99} : 3\mid \sum v_i\rbrace$, $P = \sqrt{7}EW$, and $D = \sqrt{7}P^{\ast} = W^{\ast}\cap E\mathbb R^{99}$ where $W^{\ast} = \mathbb Z^{99} + \frac{1}{3}\mathbb Z\mathbf{1}$. For $v\in W$, $\Vert Pv\Vert ^2 = 3\Vert v\Vert ^2 - v^\top Av + (\frac{1}{3}\sum v_i)^2$ is an even integer, and $7P^{\ast}\subseteq P$. Thus $P$ and $D$ are even level-7 lattices of rank $44$ with $\det P = 7^a$, where $a = 44 - \mathrm{rank}_{\mathbb F_7}(I+2A-J)$ is an even integer.

Suppose $D$ contains a nonzero vector of squared norm $\le 14$. Non-integral cosets of $W^{\ast}$ have squared norm $\ge 99\cdot(1/3)^2 = 11$, and orthogonality to $\mathbf{1}$ forces $\sum x = -33j$ with squared norm $\ge 22$. An integral vector in $D$ of squared norm $\le 14$ has equal positive and negative masses $s\le 7$ of unit entries $\pm 1$. Each active vertex needs $\ge 4$ opposite-sign neighbors; counting 2-paths from one sign to itself through the other gives $6s \le 2\binom{s}{2}$, forcing $s=7$, independent sign supports, a 4-regular bipartite cross-graph (the $7\times 7$ complement of the Fano plane), and $15$ mutual nonneighbors forming two 22-cocliques meeting in $15$ points.

In that Fano-complement configuration, the $29$ Fano-side projected coordinate covectors satisfy a modulo-7 restriction system of exact rank $27$, while the centered 2-primary factors have Gauss phases $1, 1, e^{\pi i/4}$ ($36$ zero-residue and $28$ half-residue classes modulo $1$). By Milgram's formula in rank $27$, the primitive outside complement $\Lambda_F$ has 7-adic discriminant $A_{\Lambda_F,7} \cong (\mathbb Z/49)^5 \oplus (\mathbb Z/7)^r$ ($r = 12 - a - 2v$) with normalized phase $\gamma(A_{\Lambda_F,7}) = -1$, so $\left(\frac{\det W_r}{7}\right) = (-1)^{r/2+1}$. At $r=2$ this excludes the hyperbolic local endpoint; full-rank Bockstein capture on $\Phi = 196 P_3(H)$ together with the $\mathbb F_7$ Griesmer bounds eliminates the anisotropic $r=2$ endpoint as well, leaving $r\in\lbrace 4,6,8,10\rbrace$ and hence **$a \le 8$** whenever $\min D \le 14$.

---

## 4. Unconditional Hub-Triple Inequality and Global Grid Bound $G \le 126$

Let $S$ count **naked squares** (induced 4-cycles contained in zero triangular prisms), $U$ count double-prism squares outside any $3\times 3$ rook grid, $G$ count induced $3\times 3$ rook grids ($K_3\square K_3$), and $D_{\text{diag}}$ count edges joining opposite outside corners of a rooted 4-vertex cell (with cell multiplicity). Because consecutive edge-completers of an induced square cannot be adjacent ($\lambda=1$), a square has zero prism bridges if and only if its four edge-completers are independent ($\mathrm{Sun}_8$), and counting squares by bridge count ($0, 1, 2$) yields

$$
3q = 2{,}079 - S + U + 9G.
$$

**Theorem.** Every $\mathrm{SRG}(99,14,1,2)$ satisfies

$$
6S \ge 78G + 10U + 3D_{\text{diag}} - 4{,}158.
$$

Consequently:
1. If $S = 0$, then $78G \le 4{,}158$, so **$G \le 53$**.
2. Without any assumption on $S$, substituting $S - U = 2{,}079 - 3q + 9G$ gives $18q + 24G \le 16{,}632$ ($q \le 924 - \frac{4}{3}G$). Since each grid owns $6$ prisms and no prism lies in two grids, $6G \le q \le 924 - \frac{4}{3}G$, proving **$G \le 126$** unconditionally.

**Proof.** Range over independent hub triples $\lbrace x,y,z\rbrace$ with no common neighbor; their pairwise common-neighbor pairs $C_{xy}, C_{xz}, C_{yz}$ are disjoint 2-sets ($6$ satellites total). Let $m_x, m_y, m_z \in \lbrace 0,1,2\rbrace$ count cross-edges between the two satellite pairs at each hub. First- and second-moment counting over squares gives $\sum 1 = 70{,}686$, $\sum (m_x+m_y+m_z) - \text{base} \implies W = \sum (1 - \sum m_i + \sum m_i m_j) = 12{,}474 - 12q - 2D_{\text{diag}}$.

Replacing a repeated satellite $p\in C_{xy}$ (grade $2$ in $\lbrace p,q',z\rbrace$) with $\lbrace x,y\rbrace$ gives a bijection yielding $\sum r = 2\sum t_2$. Recording incident cell-side flips $f\in\lbrace 0,1,2\rbrace$ at retained corners gives $\sum u_0 = 4S - 2D_{\text{diag}}$ and $\sum u_2 = 4(U + 9G)$. Assigning each hub triple the weight

$$
h = w - \tfrac{1}{2}r + t_2 + \tfrac{1}{2}u_0 - \tfrac{3}{2}u_2
$$

gives global sum $\sum h = 4{,}158 + 6S - 10U - 3D_{\text{diag}} - 90G$. Locally, each of the three $2\times 2$ satellite matchings has $7$ choices ($7^3 = 343$ patterns, of which $283$ obey $\lambda\le 1, \mu\le 2$). Direct enumeration in [check_preliminaries.py](../verifiers/check_preliminaries.py) shows $2h \ge 0$ on every pattern except sorted grades $(2,2,2)$, where three perfect matchings force a 6-cycle of satellites forming $K_3\square K_3$ with the $3$ hubs ($6$ diagonal triples per grid at $h = -2$, contributing $-12G$). Hence $\sum h \ge -12G$, proving $4{,}158 + 6S - 10U - 3D_{\text{diag}} - 90G \ge -12G$.

Verification: `python verifiers/check_preliminaries.py`
