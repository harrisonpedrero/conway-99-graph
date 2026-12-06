# Line-Spectrum, Complete Positivity, and Integer Singular-Value Equivalences on 231 Columns

Let the target spectrum on $231$ vertices be $18^1, 7^{54}, 0^{44}, (-3)^{132}$. Each of the following existence statements is unconditionally equivalent to $\mathrm{SRG}(99,14,1,2)$:

1. **Star-free line spectrum:** There exists a simple 231-vertex graph $L$ with spectrum $18^1, 7^{54}, 0^{44}, (-3)^{132}$ and no induced four-leaf star $K_{1,4}$.
2. **Completely positive shift:** There exists a simple 231-vertex graph $L$ with that spectrum such that $L + 3I = W^\top W$ for some entrywise nonnegative real matrix $W$.
3. **Unconstrained integer singular values:** There exists an integer matrix $W$ with $231$ columns (arbitrary row count, arbitrary signs, no prescribed row/column sums or entry bounds) whose nonzero squared singular values are $21^1, 10^{54}, 3^{44}$ and whose all-ones image satisfies $\Vert W\mathbf{1}\Vert ^2 = 4{,}851$.

---

## 1. Forward Direction

For any Conway graph with $99\times 231$ point–triangle incidence matrix $N$, $NN^\top = 7I + A$ has spectrum $21^1, 10^{54}, 3^{44}$ with $\Vert N\mathbf{1}\Vert ^2 = 99\cdot 49 = 4{,}851$, and $L = N^\top N - 3I$ is the 231-vertex triangle-intersection graph. Each neighborhood in $L$ consists of three disjoint 6-cliques (the six other triangles through each of the three vertices of the chosen triangle), so $L$ is $K_{1,4}$-free.

---

## 2.Clique Bound, $K_{1,4}$-Freeness, and Complete Positivity

For any simple graph $L$ with spectrum $18^1, 7^{54}, 0^{44}, (-3)^{132}$, $\mathrm{tr}(L^2)/231 = 18$ makes $L$ connected and 18-regular, with $L^3 = 4L^2 + 21L + 18J$ ($45$ edges per 18-vertex neighborhood) and orthogonal 0-eigenspace projector multiple

$$
21E_0 = -L^2 + 4L + 21I + J \succeq 0.
$$

**Maximal cliques have size $\le 7$.** An 8-clique would emit $\sum_{i=1}^8 d_i = 8(18-7) = 88$ external edges, whereas $\mathbf 1_C^\top (-L^2+4L+21I+J)\mathbf 1_C \ge 0$ forces $\sum_{i=1}^8 d_i^2 \le 64$, impossible for integers summing to $88$. Similarly, two distinct 7-cliques meet in at most $1$ vertex because an intersection of size $r\in\lbrace 2,3,4,5,6\rbrace$ gives quadratic form $\le r(4 + (r-1)(r-7)) < 0$. At least $98$ 7-cliques in $L$ automatically force the 99th by deficit counting ($\sum t_x = 7$, uncovered degree $6t_x$).

- **Under (1):** Absence of $K_{1,4}$ gives neighborhood independence $\le 3$; by Turán's equality on $18$ vertices with $153-45 = 108$ complement edges, every neighborhood is $3K_6$, partitioning $L$ into $99$ maximal 7-cliques ($3$ per vertex) whose $99\times 231$ incidence $N$ satisfies $NN^\top - 7I = \mathrm{SRG}(99,14,1,2)$.
- **Under (2):** For $W^\top W = L + 3I$ ($W\ge 0$), every row support is a clique of size $\le 7$, so row norm $d_i$ and row sum $p_i$ obey $p_i^2 \le 7d_i$. Since $\sum p_i^2 = \Vert W\mathbf{1}\Vert ^2 = \mathbf{1}^\top(L+3I)\mathbf{1} = 4{,}851 = 7\mathrm{tr}(L+3I) = 7\sum d_i$, equality holds in every nonzero row: each has $7$ equal positive entries covering $15$ neighborhood edges per incident vertex, forcing $99$ unit-weight 7-cliques.

---

## 3. Recovering Points and Lines from Arbitrary Signed Integers

**Under (3):** Put $M = WW^\top$ and $p = W\mathbf{1}$. Because $\Vert p\Vert ^2 = 4{,}851 = 21\Vert \mathbf{1}_{231}\Vert ^2$ attains the operator-norm maximum, $W^\top p = 21\mathbf{1}$ and $p$ spans the simple 21-eigenspace of $M$. Spectral interpolation gives

$$
M(M - 10I)(M - 3I) = \tfrac{6}{7}pp^\top.
$$

Integrality of the left-hand diagonal forces $7\mid p_i$ at every row $i$. Writing $d_i = \sum_j W_{ij}^2 \ge |p_i|$, projection of $e_i$ onto $p$ yields

$$
|p_i| \le d_i \le 10 + \frac{11p_i^2}{4{,}851} = 10 + \frac{p_i^2}{441}, \qquad d_i \le 21.
$$

Both $|p_i|=14$ ($14 \le 10 + \frac{4}{9}$) and $|p_i|=21$ ($21 \le 11$) fail, so $|p_i|\in\lbrace 0,7\rbrace$. Since $\sum d_i = \mathrm{tr}\thinspace M = 21 + 54\cdot 10 + 44\cdot 3 = 693$ and $\sum p_i^2 = 4{,}851$, exactly $99$ active rows have $|p_i| = d_i = 7$ (seven entries of a common sign $\pm 1$, all other entries and inactive rows $0$). Orienting active rows positively gives $N\in\lbrace 0,1\rbrace^{99\times 231}$ with row sums $7$, column sums $3$ ($N^\top\mathbf{1} = \frac{1}{7}W^\top p = 3\mathbf{1}$), and $A = NN^\top - 7I$ satisfying $\sum_{i,j} A_{ij}(A_{ij}-1) = 1{,}386 - 1{,}386 = 0$ and $A^2+A = 12I+2J$.

Verification: `python verifiers/verify_231_svd.py`
