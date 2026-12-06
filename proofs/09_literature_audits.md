# Literature Audits, Counterexamples, and Quantitative Controls

This chapter consolidates direct audits and quantitative controls on published and preprinted claims concerning $\operatorname{SRG}(99,14,1,2)$. None of the inspected manuscripts supplies either an unrestricted nonexistence proof or a valid $99$-vertex adjacency matrix.

---

## 1. Extremal Forbidden-Subgraph Conjectures and $\operatorname{SRG}(243,22,1,2)$ Subgraphs

1. **Refutation of the $55$-Triangle Conjecture (`arXiv:2610.16266v1`, Conjecture 5).** The October 12, 2026 version of Natal and Al-saadi conjectured that any $99$-vertex graph avoiding the diamond ($K_4 - e$) and $K_{2,3}$ as subgraphs contains at most $55$ triangles (replaced in `v2` by a conditional $84$-vertex spectrum; compare Chapter 01 for the unconditional unlabeled $84$-vertex equivalence). Eleven vertex-disjoint copies of $K_3\square K_3$ immediately give **$66$ triangles** ($198$ edges) with $\lambda(e)\le 1$ and $\mu(u,v)\le 2$, while [trade202.json](../data/packing_99/trade202.json) realizes **$202$ triangles** ($606$ edges).
2. **Upper Bound on $99$-Vertex Subgraphs of $\operatorname{SRG}(243,22,1,2)$.** A published note reported a $169$-triangle induced subgraph of the $243$-vertex Berlekamp–van Lint–Seidel graph. By spectral interlacing with the top nonprincipal eigenvalue $4$ of $\operatorname{SRG}(243,22,1,2)$, any $99$-vertex induced subgraph satisfies
   $$2e \le \frac{22\cdot 99^2}{243} + 4\cdot 99\left(1 - \frac{99}{243}\right) = 1{,}122,$$
   with equality requiring every exterior vertex to have $(22 - 4)\frac{99}{243} = \frac{22}{3} \notin \mathbb{Z}$ neighbors inside. Hence $e \le 560$, capping any $99$-vertex induced subgraph of *any* $\operatorname{SRG}(243,22,1,2)$ at **$\le 186$ triangles** (strictly below both `trade202` and the $229$-triangle threshold; compare also the $\le 72$-vertex exact induced-overlap theorem in [06_extremal_packings_and_rigidity.md](06_extremal_packings_and_rigidity.md)).
3. **Gap Above $228$ Triangles.** By the private-neighbor commutator proof, any $99$-vertex graph avoiding the diamond and $K_{2,3}$ with $t \in \{229, 230\}$ triangles (or $t = 228$ with $\le 7$ deficient core vertices) extends uniquely on its existing vertex set to an $\operatorname{SRG}(99,14,1,2)$; thus the maximum triangle count in the forbidden-subgraph class is either $231$ or at most $228$.

---

## 2. Second-Layer Incidence Count in JSAI 2022 (`AGI-021`, Theorem 28)

Theorem 28 of the 2022 JSAI technical report claims unconditional nonexistence of $\operatorname{SRG}(99,14,1,2)$ from Equation (88) at a distance-$2$ vertex $x$ relative to root $o$. Let $\{a, b\} = N(o)\cap N(x)$ be their two common neighbors in the $14$-vertex first layer. Inside the $84$-vertex second layer:
- $x$ has $12$ neighbors ($2$ completing triangles on $ax$ and $bx$, and $10$ disjoint from $\{a,b\}$) and $71$ non-neighbors;
- Each of $a$ and $b$ has $11$ second-layer neighbors besides $x$: $1$ is adjacent to $x$ and the remaining **$10$ are nonadjacent to $x$**.

Those $10 + 10 = 20$ disjoint second-layer non-neighbors of $x$ already share $a$ or $b$ with $x$ in the first layer, leaving them **one** second-layer common neighbor with $x$ rather than two. Including that subtraction turns Equation (88) into the exact identity
$$10\cdot 10 + 11\cdot 2 = 2\cdot 71 - 20 = 122,$$
removing the claimed contradiction.

---

## 3. Spectral Switch Distance of Published Heuristic Candidates (`arXiv:2608.11211v3`)

Section 3 of Thakkar and Severini (`arXiv:2608.11211v3`) exhibits an explicit $14$-regular $3\times 33$ block-circulant $99$-vertex graph (attributed to Bouchet) satisfying $75.33\%$ of the $\operatorname{SRG}(99,14,1,2)$ degree and pair constraints ($99/99$ degrees, plus $3{,}630/4{,}851$ unordered pairs; their $76.67\%$ table entry counts a further heuristic candidate, leaving existence open). Direct audit in [verify_literature_controls.py](../verifiers/verify_literature_controls.py) establishes:
- The graph contains **$341$ triangles** (vs. $231$ in Conway's graph), of which **zero** induce a valid $36$-near / $60$-far three-matching triangle shell;
- Its adjacency matrix has **$29$ eigenvalues strictly above $3$** (counted with multiplicity via exact Sturm sequences on its integer characteristic polynomial), whereas $\operatorname{SRG}(99,14,1,2)$ has only $1$ eigenvalue above $3$ ($\lambda_1 = 14$).

Because a two-edge degree-preserving switch $A' - A = (e_a - e_b)(e_c - e_d)^\top + (e_c - e_d)(e_a - e_b)^\top$ has rank $2$ with one positive and one negative eigenvalue ($\pm 2$), Weyl interlacing lowers at most one eigenvalue across $3$ per switch. Thus Bouchet's graph lies **at least $28$ two-edge switches** away from any Conway graph.

---

## 4. Partial-Quadrangle Triad Bounds, Automorphisms, and Hexagon Counts

1. **Cameron–Pech Triad Bound.** Viewing $\operatorname{SRG}(99,14,1,2)$ as a partial quadrangle $\operatorname{PQ}(2,6,2)$, Cameron's inequality (Pech, Theorem 5.10) specializes to $710 \ge 200$ (strict), allowing variable triad center counts: exactly $99 \cdot 8 \cdot \binom{7}{3} = 27{,}720$ independent triples have $1$ common neighbor ($\mu = 2$ forbids $\ge 2$) while the remaining independent triples have $0$, so constant-triad-center classifications do not apply.
2. **Automorphism Group Restrictions.** Classic prime-order fixed-point bounds restrict $|\operatorname{Aut}(G)| \mid 6$ (Cesarz–Woldar further restrict $|\operatorname{Aut}(G)| \in \{1,2,3\}$). For a free order-$3$ automorphism, Djematene's $\mathbb{Z}[\omega]$ Gram-determinant decomposition equates $d = 7^a 11^b$ on the $33$-orbit quotient ($33d = [L':L]^2\det G_W$ with $11\nmid\det G_W$, forcing odd $b$) with $d' = 7^c$ modulo $(1-\omega)$ up to squares in $\mathbb{F}_3^\times$, contradicting $d \equiv 2^b \equiv 2 \not\equiv 1 \equiv d' \pmod 3$ (leaving $|\operatorname{Aut}(G)| \in \{1,2\}$; Djematene's November 19 repository note explicitly leaves validation of the $4{,}163{,}099$ order-$2$ transfer records open, and central-involution $42\times 42$ orbit reductions presuppose that involution).
3. **Induced Hexagons.** Chapter 07 proves $H_6 = 213{,}444 - 3q \ge 210{,}888$ unconditionally and $H_6 \ge 210{,}894$ via $S \ge 18$, sharpening the November 25 bound of $209{,}781$.

Verification: `python verifiers/verify_literature_controls.py`
