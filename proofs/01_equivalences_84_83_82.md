# Unlabeled Spectral Equivalences on 84, 83, and 82 Vertices

Deleting a vertex and its $14$ neighbors from a Conway graph leaves a 12-regular induced subgraph $T$ on $84$ vertices. None of the characterizations below requires vertex labels, neighborhood markings, codegree assumptions, or automorphisms.

---

## 1. The 84-Vertex Spectral-Interval and Rank-14 Equivalence

**Theorem.** The following statements are equivalent:
1. There exists a strongly regular graph with parameters $(99,14,1,2)$.
2. There exists a simple 12-regular graph $T$ on $84$ vertices whose second-largest eigenvalue satisfies $\lambda_2(T)\le 3$ and whose least eigenvalue satisfies $\lambda_{\min}(T)\ge -4$ (or widened by $\epsilon = 10^{-4}$).
3. There exists a simple 12-regular graph $T$ on $84$ vertices with at least $70$ eigenvalues in $\lbrace 3,-4\rbrace$, equivalently


$$
\mathrm{rank}_{\mathbb Q}((T-3I)(T+4I)) \le 14.
$$


4. There exists a simple 12-regular graph $T$ on $84$ vertices for which $R = 10I + 2J - T - T^2$ is a $0/1$ matrix whose adjacent pairs have $10$ to $12$ common neighbors in $R$ and whose nonadjacent pairs have at most $4$.

### Proof of (3) $\implies$ (2) $\implies$ (1) and (4) $\iff$ (2)

**(3) $\implies$ (2).** Remove the constant eigenvalue $12$ and $83-d$ eigenvalues in $\lbrace 3,-4\rbrace$, leaving $r_1,\dots,r_d$ ($d\le 13$). From $\mathrm{tr}\thinspace T = 0$ and $\mathrm{tr}\thinspace T^2 = 1{,}008$,

$$
\sum_{i=1}^d (2r_i+1)^2 = (4\cdot 1{,}008 + 84) - 25^2 - (83-d)\cdot 49 = 49d - 576.
$$

Each Galois orbit of degree $h$ has nonzero integer norm $\prod (2r_j+1)$, contributing $\ge h$ by AM–GM. Thus $d\ge 12$, with $r_i\in\lbrace 0,-1\rbrace$ at $d=12$. At $d=13$ the sum is $61$. If an outlier $r > 3$ (after $r\mapsto -1-r$ if needed) has degree $m$, subtracting $13-m$ for the remaining eigenvalues gives $\sum_{\text{orbit}} y_j^2 \le 48+m$ with $y_1 = 2r+1 > 7$, so $\sum_{j>1} y_j^2 < m-1$ and $|r(r+1)|\le 15$. For $m\ge 5$, AM–GM gives $\prod_{j=1}^m |r_j(r_j+1)| < \frac{15}{16} < 1$, contradicting integrality; degrees $m=1,2,3,4$ similarly violate integer trace/norm bounds ($3 < r < 3.11$ contains no integer; $m=2$ gives $0 < r(3-r) < 1$; $m=3,4$ give norm $< 1$). Hence all nonprincipal eigenvalues lie in $[-4,3]$.

**(2) $\implies$ (1).** Put $G = 12I + 2J - T - T^2$. On $\mathbf{1}^\perp$, $G = (3I-T)(4I+T)\succeq 0$ with eigenvalues in $[0, 49/4]$, constant eigenvalue $24$, and diagonal $2$. Thus $G$ is the Gram matrix of $84$ norm-2 vectors $r_i$ generating an irreducible simply laced root lattice ($A_m$ or $D_m$) of rank $m\ge 13$ since $168 = \mathrm{tr}\thinspace G \le 24 + \frac{49}{4}(m-1)$. Setting $\rho = \frac{1}{24}\sum r_i$ gives $\rho\cdot r_i = 1$ and $\Vert \rho\Vert ^2 = 7/2$:
- In $D_m$, dual coordinates are integers or odd halves; $4\Vert \rho\Vert ^2 = 14$ forces odd halves, $m\le 14$, and $m\equiv 14\pmod 8$ ($m=14$), giving $r_i = e_a + e_b$ after sign flips.
- In $A_m$, $24|\rho_i| \le S_{ii} \le \frac{49}{4} + \frac{47}{14}\rho_i^2$ forces $|\rho_i| < 3/5$, hence two levels one apart with $ab/(a+b)=7/2 \implies (7,7)$, again yielding $r_i = e_a + e_b$ on $14$ sites.

Let $P\in\lbrace 0,1\rbrace^{14\times 84}$ have columns $e_a+e_b$, so $PP^\top = 12I + B$ where $B$ has row sum $12$ and eigenvalues $\le 1/4$ on $\mathbf{1}^\perp$. Then $W = J - I - B$ is hollow, integral, row-sum $1$, with $\lambda_{\min}(W)\ge -5/4$, forcing $W$ to be a disjoint union of signed $K_2$ edges ($7K_2$) and $B = K_{14}\setminus 7K_2$. Setting $B_0 = \mathrm{diag}(0,T)$, $N_{\text{ext}} = [\mathbf{1}^\top; P^\top]$, and $F = 11I + J - PP^\top$ yields a simple 99-vertex 14-regular adjacency $`A = \begin{pmatrix} B_0 & N_{\text{ext}} \\ N_{\text{ext}}^\top & F \end{pmatrix}`$ satisfying $A^2+A = 12I+2J$.

**(4) $\iff$ (2).** Under (4), for any $u$ the complement of $R[N_R(u)]$ on $22$ vertices has minimum degree $\ge 9$ and is triangle-free (three pairwise nonadjacent neighbors in $N_R(u)$ would have closed neighborhoods of sizes $\ge 11$ with pairwise intersections $\le 3$, exceeding $22$), hence bipartite into two cliques of sizes $9..13$, making $R$ the line graph of a 14-site graph and $G = R + 2I \succeq 0$.

### Constructive Upper Bounds on $\mathrm{rank}_{\mathbb Q}((T-3I)(T+4I))$

- **Rank 32 (Petrescu complex Hadamard construction):** Let $\zeta = e^{2\pi i/12}$ and let $F$ be $4$ columns of a $7\times 7$ twelfth-root complex Hadamard matrix ($F^{\ast}F = 7I_4$), so $S = FF^{\ast} - 4I_7$ has spectrum $3^4, (-4)^3$. Choosing shift subsets $D_{ij}\subseteq \mathbb Z_{12}$ ($D_{ji}=-D_{ij}$, $0\notin D_{ii}=-D_{ii}$, $\sum_j |D_{ij}|=12$) with character sum $\sum_{s\in D_{ij}}\zeta^s = S_{ij}$ guarantees $28$ target eigenvalues across the $4$ primitive blocks $k\in\lbrace 1,5,7,11\rbrace$ and achieves $24$ more across the remaining blocks in [petrescu_rank32.edges](../data/candidates_84/petrescu_rank32.edges): $32$ copies of $3$ and $20$ of $-4$ (**rank 32**). Exhaustive modular-nullity censuses mod $97$ establish $32$ as the exact minimum across all $8{,}254{,}390$ 4-column partial-frame realizations, and all $186{,}960$ single 2-edge switches raise the rank to $35$ or $36$.
- **Rank 35 (3-layer Coxeter/Fano construction):** Three copies of the 28-vertex Coxeter graph wired by $D_4$ within layers and $D_1$ across layers give [coxeter_rank35.edges](../data/candidates_84/coxeter_rank35.edges) ($26$ copies of $3$, $23$ of $-4$, **rank 35**). By the equitable-partition bound $\mathrm{rank}((T-3I)(T+4I))\ge \lceil \mathrm{tr}(B^2+B)/12\rceil - m(B)$, $35$ is optimal over *all* wirings (symmetric or asymmetric) preserving its $28$ cell counts.
- **Circulants:** Exact minimum across all $4{,}496{,}388$ connection sets is **rank 56**.

---

## 2. The 83-Vertex Characteristic Polynomial Equivalence

**Theorem.** $\mathrm{SRG}(99,14,1,2)$ exists if and only if some simple 83-vertex graph $C$ has characteristic polynomial

$$
(x-3)^{39}x^6(x+2)^5(x+4)^{29}(x^4-9x^3-34x^2-2x+24).
$$

**Proof.** Deleting one vertex of $T$ gives this polynomial by Jacobi's complementary-minor formula. Conversely, let $h(x)$ be the quartic, $s(x)=(x-3)x(x+2)(x+4)$, $g=sh$, and $\mathbf{1}^\top(xI-C)^{-1}\mathbf{1} = w(x)/g(x)$. From $\mathrm{tr}\thinspace C^2 = 984$, the degree-deficit vector $b = 12\mathbf{1} - C\mathbf{1}$ satisfies $\sum b_i = 12$ and even squared norm $n = \Vert b\Vert ^2 \le \frac{144}{83} + 83(\rho - \frac{984}{83})(\frac{984}{83}+4) < 15$, so $n\in\lbrace 12,14\rbrace$. Walk parity forces $d(x) = w_0(x) - w(x)$ (with $w_0 = (84g - s^2)/(x-12)\thinspace$) to have even coefficients and degree $\le 5$. Because $\ker h(C)\cap \mathbb Z^{83}$ and $\ker s(C)\cap \mathbb Z^{83}$ split $\mathbb Z^{83}$ up to primes dividing $|\mathrm{Res}(h,s)| = 2^{12}3^3 5^4$, the Gram determinant $\mathrm{Res}(h,w)/\mathrm{Res}(h,s)$ on $\lbrace u,Cu,C^2u,C^3u\rbrace$ forces $\mathrm{Res}(h,w) > 0$ to be a square after stripping $2,3,5$. Exact interval enumeration in [recognize_82_83.py](../verifiers/recognize_82_83.py) tests all $522$ candidates at $n=12$ and $12$ candidates at $n=14$, leaving $d=0$ ($n=12$, $b\in\lbrace 0,1\rbrace^{83}$) as the unique survivor; bordering $C$ by $b$ yields an 84-vertex 12-regular graph of rank $14$.

---

## 3. The 82-Vertex Characteristic Polynomial Equivalence

**Theorem.** $\mathrm{SRG}(99,14,1,2)$ exists if and only if some simple 82-vertex graph $C$ has characteristic polynomial

$$
x^7(x+2)^6(x-3)^{38}(x+4)^{28}(x-1)(x^2-9x-32).
$$

**Proof.** Every Conway graph has $\ge 2{,}079$ nonadjacent opposite-label pairs in rooted 84-exteriors; deleting such a pair gives the displayed polynomial. Conversely, positivity, walk parity, and lattice-determinant square classes eliminate $8$ of the $9$ candidate spectral weight lists for $\mathbf{1}$, forcing degree deficits $d = 12\mathbf{1}-C\mathbf{1}$ to consist of two 2s, twenty 1s, and sixty 0s. Then $12I + 2J - C - C^2 - \frac{1}{2}dd^\top \succeq 0$ has rank $15$, its $62$ even-deficit columns generate a simply laced root lattice recovering $14$ site coordinates, and the $20$ odd-deficit columns of $(C-I)(C+2I)$ have a 1-dimensional sign kernel $w$ bordering $C$ by $(d\pm w)/2$ to reconstruct the 84-vertex exterior and unique 99-vertex graph. Because $|\mathrm{Aut}(G)|\in\lbrace 1,2,3\rbrace$ with $\le 18$ fixed points, any Conway graph produces at least $1{,}019$ pairwise nonisomorphic asymmetric 82-vertex realizations.

Verification: `python verifiers/recognize_84.py` and `python verifiers/recognize_82_83.py`
