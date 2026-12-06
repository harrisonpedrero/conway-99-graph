# Extremal Triangle Packings, Near-Full Completion, 243-Point Restriction, and Local Rigidity

---

## 1. Extremal 202-Triangle Packing and 5-Trade Local Optimality

In $\mathrm{SRG}(99,14,1,2)$, the $693$ edges partition into $231$ edge-disjoint triangles while every adjacent pair has $\le 1$ common neighbor (no diamond $K_4 - e$) and every nonadjacent pair has $\le 2$ common neighbors (no $K_{2,3}$).

The explicit 99-vertex certificate [trade202.json](../data/packing_99/trade202.json) realizes **$202$ edge-disjoint triangles ($606$ edges)** satisfying $\lambda(e)\le 1$ and $\mu(u,v)\le 2$ across all $4{,}851$ vertex pairs, with degree distribution $8^3\thinspace 12^{78}\thinspace 14^{18}$ (exceeding the published 169-triangle Berlekamp–van Lint–Seidel induced subgraph by $33$ triangles and refuting the 55-triangle conjecture of `arXiv:2610.16266v1`).

**5-Trade Local Optimality ([trade5_exhaustion.cpp](../verifiers/trade5_exhaustion.cpp)).** Enumerating minimal old-triangle hitting sets for all $\binom{99}{3} - 202 = 156{,}647$ non-packing triples shows:
- Zero 1-triangle or 2-triangle deletions make even a single new triangle legal, and zero 3-triangle deletions make $\ge 4$ triangles individually legal (excluding all $k$-triangle for $(k+1)$-triangle trades with $k \le 3$).
- Across all $3{,}324{,}126$ candidate 5-triangle deletion sets built from minimal $3$-, $4$-, and 5-blockers, $42{,}729$ domains admit $\ge 6$ individually legal replacement triangles, and **zero** admit $6$ simultaneously compatible triangles (excluding all 4-for-5 and 5-for-6 trades).

---

## 2. Core Degree Stability ($t \ge 227$) and Unique Completion from $689$ Edges

### Core Maximum Degree $\le 14$ Down to $227$ Triangles
Let $G$ be a 99-vertex graph avoiding the diamond and $K_{2,3}$, and let its **core** retain only edges belonging to triangles ($t$ triangles, even core degrees $d_x = 14 + 2a_x$, deficit $L = 3(231 - t) = -\sum_x a_x$).

**Theorem.** Whenever $t \ge 227$, every core vertex has degree $\le 14$. At $t = 226$, any core exceeding degree $14$ has a single vertex of degree $16$ and $98$ vertices of degree $\le 14$.

**Proof.** Suppose $P = \sum_{a_x > 0} a_x > 0$. The two-walk bound $\sum_{y\sim x} d_y \le 2d_x + 2(98 - d_x) = 196$ gives $\sum_{y\sim x} a_y \le -14a_x$. At each negative vertex $y$ ($b_y = -a_y \in \lbrace 1,\dots,7\rbrace$) with $h_y$ positive neighbors, the $(7-b_y)$-edge neighborhood matching contains at least $q_y = \max(0, h_y + b_y - 7)$ positive-positive edges, giving

$$
14P \le \sum_{a_y < 0} (b_y h_y - 2q_y),\qquad \sum_{a_y < 0} \bigl(h_y(h_y - 1) + 2q_y\bigr) \le 2P(P-1).
$$

Since $bh - 2q \le 6b$, $P \le \frac{3}{4}L \le 11$ for $t \ge 226$. Applying nonnegative multipliers $(u,v) = (1,0)$ at $P=1$, $(1, \frac{5}{2})$ at $P=2$, $(\frac{11}{18}, \frac{5}{9})$ at $P\in\lbrace 3,4\rbrace$, $(\frac{5}{12}, \frac{1}{6})$ at $P\in\lbrace 5,6,7\rbrace$, and $(\frac{3}{10}, \frac{1}{20})$ at $P\in\lbrace 8,\dots,11\rbrace$ yields $b \ge u(bh-2q) - v(h(h-1)+2q)$ on all permissible $(b,h)$, so $L \ge 14Pu - 2P(P-1)v - P \ge 13$ at $P=1$ and $\ge 16$ for $2 \le P \le 11$. For $t \ge 227$, $L \le 12$ excludes $P \ge 1$; for $t = 226$, $L = 15$ allows only $P = 1$.

### Unique Labeled Completion from $\ge 689$ Edges
**Theorem.** Every simple 99-vertex graph with at least $689$ edges satisfying $\lambda(e)\le 1$ and $\mu(u,v)\le 2$ has a **unique** labeled extension to $\mathrm{SRG}(99,14,1,2)$.

**Proof.** Maximum degree $\le 14$ bounds total degree deficit $\sum(14 - d_x) \le 8$ across $h \le 8$ deficient vertices. Every missing edge joins two deficient vertices, and each deficient vertex $u$ possesses a private degree-14 neighbor $p_u$ adjacent to no other deficient vertex (by $5 + h > 2(h-1)$ for $h\le 6$, and local deficiency matching for $h\in\lbrace 7,8\rbrace$). The defect matrix $B = 12I + 2J - A^2 - A$ vanishes on regular pairs and satisfies $B_{p_u, v} = (\Delta A)_{u,v}$ for deficient $u,v$, recovering $\Delta A$ uniquely.

---

## 3. At Most $72$ Common Induced Vertices with Any $\mathrm{SRG}(243,22,1,2)$

**Theorem.** Any common induced subgraph $C$ of an $\mathrm{SRG}(99,14,1,2)$ $Y$ and an arbitrary $\mathrm{SRG}(243,22,1,2)$ $X$ (known or unclassified) satisfies $|C| \le 72$. Moreover, every 27-vertex subset of $Y$ spans at least $14$ edges.

**Proof.** Suppose $|C| = 73$ with $b = 2|E(C)|$ and indicator $q$. Integrality of $g = (A_Y + 4I)q - 13\mathbf{1}$ and $h = (A_X - 4I)q - 5\mathbf{1}$ yields

$$
\sum_i g_i(g_i - 1) = 7b - 4{,}758 \ge 0,\qquad \sum_i h_i(h_i - 1) = 6{,}122 - 9b \ge 0,
$$

forcing even $b = 680$ and $\sum g_i(g_i - 1) = 2$. On the 26-vertex, 11-edge complement $B = Y \setminus C$, $g_i = 1 - \deg_B(i)$ forces $B \cong 11K_2 \sqcup 4K_1$ or $P_3 \sqcup 9K_2 \sqcup 5K_1$. Because $A_X$ has eigenvalues $4, -5$ on $\mathbf{1}^\perp$, $4I - A_C + \frac{2}{27}J \succeq 0$. In $Y$, $M = 4I - A_Y + \frac{2}{27}J$ has inertia $(98, 1, 0)$ and inverse $\frac{1}{8}(5I + A_Y) - \frac{1}{36}J$, whose $B$-block is positive definite iff $\mathbf{1}^\top(5I + A_B)^{-1}\mathbf{1} < \frac{9}{2}$. Summing component coronals ($\frac{1}{5}$ on $K_1$, $\frac{1}{3}$ on $K_2$, $\frac{11}{23}$ on $P_3$) gives $\frac{67}{15}$ and $\frac{103}{23}$, both $< \frac{9}{2}$; Schur complementation forces a negative eigenvalue on $M_C$, contradiction.

---

## 4. Local Switch Rigidity ($\ge 88$ Wrong Pairs) and $H(3,3)$ Exclusion

### Minimum Defect Distance Outside Ten Vertices
Call $\lbrace u,v\rbrace$ **wrong** in a 14-regular 99-vertex graph $A$ if $(A^2 + A)_{uv} \ne 2$.

**Theorem.** Any 14-regular graph $A \ne G$ agreeing with a Conway graph $G$ on all pairs outside a set $S$ of $|S| \le 10$ vertices has **at least $88$ wrong pairs**, with equality attained by a two-edge switch on any of the $91{,}476$ induced $P_4$ paths of $G$.

**Proof.** Let $H = A - G$ have $s = |S| \in \lbrace 4,\dots,10\rbrace$ nonzero rows. Any column $v$ of $H$ has $r \in \lbrace 1,2,3,4\rbrace$ entries $+1$ and $r$ entries $-1$; inclusion–exclusion with $\lambda=1,\mu=2$ gives $\ge 30r - 6r^2 \ge 24$ nonzero entries in $Gv$, of which at most $s$ lie in $S$, producing $\ge s(24 - s) \ge 95$ crossing wrong pairs for $5 \le s \le 10$. At $s = 4$, $H$ switches between opposite matchings on $\lbrace a,b,c,d\rbrace$, producing $88$ crossing wrong pairs plus $4|1 - G_{ab} - G_{cd}| \in \lbrace 0, 4\rbrace$ internal wrong pairs ($88$ iff $\lbrace a,b,c,d\rbrace$ induces $P_4$; for general $(\lambda,\mu)=(1,2)$ valency $k$, a $P_4$-switch creates $4(2k-6)$ wrong pairs). Together with unique integral completion of any $89$ canonical rows of $I+2A$, any 14-regular graph whose wrong pairs have a $\le 10$-vertex cover and count $< 88$ is already a Conway graph.

### Exclusion of Induced $H(3,3)$
**Proposition.** No $\mathrm{SRG}(99,14,1,2)$ contains an induced ternary Hamming graph $H(3,3)$ ($27$ vertices).

**Proof.** Pairs at Hamming distance $1$ or $2$ inside $H(3,3)$ already saturate $\lambda=1$ and $\mu=2$, so any of the $72$ outside vertices meets $H(3,3)$ in pairwise distance-3 triples ($\le 3$ contacts); $27(14 - 6) = 216 = 72 \cdot 3$ forces every outside vertex to have $3$ pairwise-antipodal contacts. Two distance-3 vertices $a,b\in H(3,3)$ have $0$ common neighbors inside $H(3,3)$, so both common neighbors lie outside, and each must also join the unique third antipodal triple $c$ (where $c_i \notin \lbrace a_i,b_i\rbrace$), giving those two outside vertices $\ge 3$ common neighbors $\lbrace a,b,c\rbrace$, contradiction.

Verification: `python verifiers/verify_packing_and_rigidity.py` (add `--full` to run the C++20 5-trade exhaustion across all $3{,}324{,}126$ candidate 5-sets)
