# The 60-Vertex Triangle Exterior, Compulsory Sunflowers, and 9-Row Uniqueness

Fix any triangle $T = \{u_0, u_1, u_2\}$ of a Conway graph. Its $36$ neighbors outside $T$ partition into three $12$-vertex color classes $N_0, N_1, N_2$ ($N_i = N(u_i)\setminus T$) inducing a $3$-regular shell graph $H$: each vertex has $1$ mate in its own color and $1$ neighbor in each other color. Every one of the $60$ remaining exterior vertices has $8$ exterior neighbors (inducing an $8$-regular graph $C$ on $60$ vertices) and $6$ shell contacts ($2$ per color), forming a $36\times 60$ binary contact matrix $Q$ that satisfies
$$Q^\top Q = 12I + 2J - C - C^2,\qquad QC = 2J - (I+H)Q.$$

---

## 1. Unlabeled Inversion, Non-Commutativity, and Non-Transitivity

- **Unlabeled $60$-to-$99$ inversion:** From the unlabeled $8$-regular adjacency $C$ alone, the positive semidefinite matrix $G_{\text{far}} = 12I + 2J - C - C^2$ (diagonal $6$, off-diagonal in $\{0,1,2\}$, rank $29..34$) determines all candidate binary contact rows $y\in\{0,1\}^{60}$ of weight $10$ via dual-lattice short vectors or support cliques, and $H$ and the $3$-coloring follow algebraically from $Q$. On the $180$-vertex triangle exterior of $\operatorname{SRG}(243,22,1,2)$, this unlabeled inversion recovers both the Berlekamp–van Lint–Seidel graph and its nonisomorphic cospectral mate.
- **Noncommutative coherent algebra:** Let $E = C \circ C^2$ mark the edges of $C$ lying in exterior triangles, so $E\mathbf{1} = 2t$ where $t_x$ counts exterior triangles through $x$. Always **$CE \ne EC$** (on at least $36$ ordered pairs, and at least $84$ when $T$ has $\le 7$ prism partners): if $CE = EC$, then $Ct = 8t$ forces constant $t_x = 1$, partitioning $C$ into $20$ triangles ($p=12$ shell prisms) whose quotient $2I + B$ ($6$-regular on $20$ vertices, $\lambda_2(B)\le 1$, $\sum\lambda = -6, \sum\lambda^2 = 84$) violates $\sum (\lambda-1)(\lambda+4)^2 \le 0$. Thus $C$ never belongs to a commutative association scheme.
- **No vertex-transitive exterior:** Every transitive action on $60$ vertices with $20$ imprimitivity blocks of size $3$ (across all $1{,}117$ transitive groups of degree $20$ and $320$ marked lifts) fails the joint spectral/modular-rank conditions; the two isomorphism classes meeting $\lambda_2(C)\le 3$ have least eigenvalues $-5$ and $(-3-\sqrt{41})/2 < -4$. Every $60$-exterior has diameter $3$ with $\ge 6$ shortest paths between distance-$3$ pairs.

---

## 2. Compulsory Three-Petal Sunflowers and Exterior Hexagons

Let $p$ be the number of prism partners of $T$ (disjoint triangles inside $H$). Because average prism degree is $2q/231 < 8$, some triangle has $p \le 7$, leaving $36 - 3p \ge 15$ shell vertices $h$ lying on no shell triangle. Let $X$ ($|X|=10$) be the far neighborhood of $h$, and form $J$ on $X$ by joining $x,y\in X$ when $Q(x)\cap Q(y)$ contains a shell vertex besides $h$.

For $g\ne h$ in $H$, common far neighbors count $2 - H_{hg} - [c(h)=c(g)] - (H^2)_{hg}$. Same-color $g$ contribute $0$; in each other color the $12$ deficits $H_{hg} + (H^2)_{hg} \ge 0$ sum to $4$ with $\le 9$ zeros, giving $e(J) \le 18$ and $\Delta(J)\le 4$. Its $10$-vertex complement $\overline{J}$ has $e \ge 27$ edges and at least $\frac{1}{3}(\sum d_i^2 - 10e) \ge \frac{1}{3}(294 - 270) = 8$ triangles—each a **three-petal sunflower** of exterior vertices whose $6$-contact sets intersect pairwise in $\{h\}$ alone. Across $p\le 7$, $T$ carries $\ge 120$ sunflowers ($\ge 25{,}728$ globally).

Adding the $4$-edge far matching at $h$ to $J$ shows that either $h$ carries an **independent** $3$-petal sunflower (whose $3$ pairwise second common neighbors are far and distinct, inducing a $6$-vertex exterior hexagon with $0,1,$ or $2$ alternating chords), or $\overline{J\cup M_h}$ is bipartite $K_{6,4}$ with $h$ on a unique shell $4$-cycle. Comparing both endpoints of shell-to-center edges rules out universal $6+4$ exceptions and forces **$\ge 1{,}156$ flags $(T,h)$** carrying an independent sunflower—and by $q \le 850$ (Section 07), at least one such triangle simultaneously has exterior residual rank $\operatorname{rank}(12I+2J-C-C^2 - \text{shell}) \le 11$.

---

## 3. Uniqueness from Nine Exterior Rows and Cyclic Ladder Exclusion

- **Difference-rank uniqueness:** Fix $H$ and $Q$. Any two valid exterior completions $C_1 \ne C_2$ satisfy $(C_1-C_2)^2 + (C_1-C_2) = (C_2^2+C_2) - (C_1^2+C_1) = 0$ modulo shared shell contacts; exhaustive backtracking over all $17$ positive-definite $4\times 4$ ternary pivot types in [verify_exterior60.py](../verifiers/verify_exterior60.py) ($2{,}359$ search nodes) proves $\operatorname{rank}_{\mathbb{R}}(C_1 - C_2) \ge 6$ ($20$ surviving pre-anticommutation profiles all fail $288 \le 128$). Agreeing on $r - 2$ independent residual rows bounds the Schur-complement difference rank by $4$, forcing $C_1 = C_2$. At the compulsory rank-$\le 11$ triangle, **at most $9$ exterior rows** uniquely determine the entire $99$-vertex graph.
- **Connected cyclic ladder shells are impossible:** Collapse the $18$ same-color matched pairs of $H$ to axes. When cross-color edges form a connected $18$-cycle of axes (or its twisted lift), every admissible $6$-axis word ($2$ per color; $3{,}375$ words across $111$ distance profiles) satisfies
  $$1 + 7n_1 + 4n_2 + 5n_3 - n_5 + n_6 - 3n_7 - 4n_8 - n_9 \ge 0,$$
  whereas the graph's common-neighbor equations fix the global pair-distance totals over all $60$ exterior words to $(36, 108, 72, 144, 144, 72, 144, 144, 36)$, yielding a required sum of **$-12$**—an exact contradiction for all contact assignments.

Verification: `python verifiers/verify_exterior60.py`
