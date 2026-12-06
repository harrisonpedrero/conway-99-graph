# Modular Rank Bounds over $\mathbb F_3$ and $\mathbb F_7$

Both rank bounds below hold for every hypothetical $\mathrm{SRG}(99,14,1,2)$ without symmetry or SAT-ladder assumptions, relying only on the preliminaries in [00_preliminaries.md](00_preliminaries.md) (specifically $3\mid n_i, R$ on ternary triangle colorings, $a\le 8$ in the Fano-complement branch, and the unconditional hub-triple inequalities $6G \le q \le 924 - \frac{4}{3}G$, $G\le 126$, and $9G\le N_{349}$).

---

## 1. Ternary Point–Triangle Incidence Rank $\mathrm{rank}_{\mathbb F_3}(N) \ge 90$

Let $N$ be the $99\times 231$ point–triangle incidence matrix and $K = \ker_{\mathbb F_3} N^\top$ of dimension $d = 99 - \mathrm{rank}_{\mathbb F_3} N$.

**Theorem.** $\mathrm{rank}_{\mathbb F_3}(N) \ge 90$ ($d \le 9$). Every nonconstant coloring in $K$ uses each of its three colors between $24$ and $48$ times.

### Step 1: Admissible Color-Class Histograms
By Section 2 of [00_preliminaries.md](00_preliminaries.md), any $f\in K$ has $3\mid n_0,n_1,n_2$ and $3\mid R$, with $\sum_{x\in i} t_x = R$ and $9\sum_{x\in i} t_x^2 = 2(n_i-n_j)(n_i-n_k)-198n_i+87R$. Exact subset-moment enumeration yields $108$ $(n_0,n_1,n_2; R)$ profiles across $13$ size triples. Applying $A(tf) = (66-15t)f - \frac{2}{3}(\mathbf{1}^\top f)\mathbf{1}$ forces equal shifted neighbor-type sums $s_j - (66-15t)[i=j] + \frac{2}{3}n_j$ across colors $j=0,1,2$:
- $(21,36,42; 147)$ has empty local vertex types;
- $(24,27,48; 141)$, $(24,33,42; 144)$, and $(24,36,39; 144)$ are excluded by exact integer Farkas duals on the vertex/triangle type incidence equations;
- $(24,24,51; 141)$ forces a 7-vertex 3-eigenvector support with two monochromatic triangles violating $\lambda=1$, and $(24,24,51; 144)$ forces a norm-27 integer vector whose $33$ histograms violate local triangle/square counts.

Thus only $11$ nonconstant size triples remain, all with $24 \le n_i \le 48$.

### Step 2: Dual Signed-Line Counts and Split MacWilliams Sum
In $`K^\perp \supseteq \mathrm{im}_{\mathbb F_3} N`$, let $B_{a,b}$ count dual words with $a$ entries $+1$ and $b$ entries $-1$. Through ten lines, every $\mathbb F_3$-dependency among triangle indicators arises from cubic bipartite line configurations: rook grids ($G$ copies, $9$ disjoint squares each) and cube configurations ($H$ copies, $6$ disjoint squares each), obeying $9G + 6H \le 2{,}079$. Four- and five-line signed sums satisfy

$$
B_{2,2} \ge 8{,}316 - 18G - 6H,\qquad B_{4,1} \ge 27{,}027 - 9G,\qquad B_{3,3} \ge 1{,}188{,}264 - 1{,}008G - 216H.
$$

Minimizing over $0 \le G \le 126$ (from [00_preliminaries.md](00_preliminaries.md)) and $H \le \lfloor(2{,}079-9G)/6\rfloor$ gives universal lower bounds

$$
B_{2,2} \ge 5{,}106,\qquad B_{4,1} \ge 25{,}893,\qquad B_{3,3} \ge 1{,}027{,}344.
$$

If $d \ge 10$, choose a 10-dimensional subcode $K_{10}\subseteq K$ containing $\mathbf{1}$. Weighting $(a,b)\in\lbrace (2,2),(4,1),(3,3)\rbrace$ by $(102, 7, 3)$ in the bivariate MacWilliams generating function $\prod_{i=0}^2 (1 + \omega^i y + \omega^{-i} z)^{n_i}$, $6$ times the coset character mean is $432{,}233{,}181{,}072$ on the constant coset and at most $630{,}342$ across all $11$ nonconstant histograms, whereas the dual lower bounds require mean $\ge 22{,}704{,}570$. Across the $3^9 = 19{,}683$ cosets of $\langle\mathbf{1}\rangle$ in $K_{10}$,

$$
432{,}233{,}181{,}072 + (3^9 - 1)\cdot 630{,}342 - 3^9 \cdot 22{,}704{,}570 = -2{,}254{,}478{,}994 < 0,
$$

a contradiction proving $d \le 9$.

---

## 2. Septenary Rank $\mathrm{rank}_{\mathbb F_7}(I+2A-J) \in \lbrace 36, 38, 40, 42\rbrace$

Recall from [00_preliminaries.md](00_preliminaries.md) the rank-44 even level-7 lattices $P = \sqrt{7}EW$ ($\det P = 7^a$, $a = 44 - \mathrm{rank}_{\mathbb F_7}(I+2A-J)$ even) and $D = \sqrt{7}P^{\ast}$. When $\min D \le 14$ (the Fano-complement branch), $a\le 8$ already holds. Assume $\min D \ge 16$, so $\min P \ge 4$ and $d_1 = \dots = d_7 = 0$.

### Step 1: Weight-22 $\Gamma_0(7)$ Theta Identity ($a \le 10$)
Because $\Theta_P, \Theta_D \in M_{22}(\Gamma_0(7))$ are spanned by the 15-dimensional Ligozat basis $F_t(z) = B(z)\eta(z)^{49-4t}\eta(7z)^{4t-7}$ ($0\le t\le 14$, where $B(z) = \sum_{m,n} q^{m^2+mn+2n^2}$) related under Fricke involution by $7^{a/2+3-2t}$, eliminating the $5$ free cusp parameters $x_2,\dots,x_6$ yields the exact identity ($l = 7^{a/2-6}$):

$$
l(193{,}442\thinspace p_2 + 109{,}208\thinspace p_3 + 10{,}223\thinspace p_4 + 638\thinspace p_5 - 1{,}024{,}188{,}242) + 994\thinspace d_9 + 105\thinspace d_{12} = 21{,}159{,}118{,}442.
$$

Short vectors of support $\le 5$ have no same-sum collisions (no nonzero integral 3-eigenvector has positive mass $\le 5$), giving $(p_2,p_3,p_4,p_5) \ge (462, 24{,}948, 1{,}296{,}603, 14{,}674{,}968)$ and weighted shell sum $\ge 25{,}431{,}693{,}441$. At $a=12$ ($l=1$), subtracting $1{,}024{,}188{,}242$ already exceeds the right-hand side by **$3{,}248{,}386{,}757$**, ruling out all even $a \ge 12$.

### Step 2: Eight-Point Signed Shell Certificate ($a \ne 10$, so $a \in \lbrace 2,4,6,8\rbrace$)
At $a = 10$ ($l = 1/7$), the theta identity requires

$$
W_{\text{shell}} = 193{,}442\thinspace p_2 + 109{,}208\thinspace p_3 + 10{,}223\thinspace p_4 + 638\thinspace p_5 \le 7\cdot 21{,}159{,}118{,}442 + 1{,}024{,}188{,}242 = 149{,}138{,}017{,}336.
$$

Including zero-sum $(3,3)$ and $(4,4)$ words (bounding multi-representations via $(kN - B)/\binom{k+1}{2}$ at $k_4=4, k_5=2$ across the $7$ minimum-degree $\ge 3$ 8-vertex graphlet types `{349, 366, 379, 396, 429, 432, 476}` and $3{,}465$ doubled-center 7-supports) together with nonzero-sum $(5,2)$ and $(6,0)$ words and the unconditional grid inequality $G \le \frac{1}{15}N_{349} + \frac{1{,}386}{5} - \frac{3}{10}q$ (from $9G\le N_{349}$ and $18q+24G\le 16{,}632$) expresses $W_{\text{shell}}$ in the 10-coordinate through-8 induced subgraph basis ([graphlets_through8.json](../data/quartet_counts/graphlets_through8.json)).

Applying nonnegative dual weights on $8$ induced 8-vertex graphlets plus $\frac{36{,}917{,}727}{5}(924 - q) \ge 0$ (since $q\le 924$ unconditionally by $18q+24G\le 16{,}632$) proves

$$
W_{\text{shell}} \ge \frac{757{,}705{,}983{,}573}{5} = 151{,}541{,}196{,}714.6 > 149{,}138{,}017{,}336
$$

with exact positive excess **$12{,}015{,}896{,}893 / 5$**, eliminating $a = 10$ and leaving $a\in\lbrace 2,4,6,8\rbrace$, i.e., $\mathrm{rank}_{\mathbb F_7}(I+2A-J)\in\lbrace 36,38,40,42\rbrace$.

Verification: `python verifiers/verify_ranks_f3_f7.py`
