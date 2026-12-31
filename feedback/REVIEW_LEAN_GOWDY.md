# Referee report: LEAN_GOWDY.md and `no_big_bang_point_generic_polarized_gowdy` (2026-12-31)

One referee (AI), one session. No Lean build was run; the .lean files were read. Script: `review_lean_gowdy/check.py`, output `check.log`.
**CITED** = text opened and quoted. **PROVED** = argument written here, one reader. **SEARCH** = search result, not priority.

**Link to WCC/SCC.** Strong cosmic censorship asserts that the maximal development of generic vacuum data is inextendible. This report checks whether one Lean theorem, together with published theorems and one paper step, gives that statement for continuous extensions and generic *polarized T³ Gowdy* data. This is one symmetry class. Weak censorship and data without symmetry are not touched.

Sources opened: [R] Ringström, Living Rev. Relativity 13 (2010) 2 (XML). [Ann] Ringström, Ann. Math. 170 (2009) 1181. [CIM] Chruściel–Isenberg–Moncrief, Class. Quantum Grav. 7 (1990) 1671 (author copy on the first author's page at univie.ac.at). [J] Jurke, arXiv:gr-qc/0210022. [CL] Chruściel–Lake, arXiv:gr-qc/0307088. [Is] Isenberg, arXiv:1505.06390. [GLS] arXiv:1704.00353. [Hex] hexagon:2612.08052v1. [CU3] arXiv:2308.00080v4. [CUS] arXiv:2612.31023.
**LEAN_GOWDY says that [CIM] and [J] are closed access. Both have open copies.** [IM] (Ann. Phys. 199, 84) was not opened.

## 0. Result

| item | verdict |
|---|---|
| 1. Lean metric and sign of λ | **holds.** The Lean metric with (30), (31) is vacuum |
| 1. "Ringström (2), (4) have a sign error" | **fails** (LEAN_GOWDY 0 item 4, 1.5; ledger entry (6)). (2), (4) agree with their own field equations (13), (14). [R] uses two conventions. The error in [Is] (4.1) is real |
| 1. Kasner exponents | **holds**, for every v |
| 2. Expansion against `PolExpansion` | **holds.** All smooth solutions, uniform in θ. No field is missing |
| 3. Genericity | **holds.** The proof that the set is dense needs one line that [CIM] omits (3.2) |
| 4. Meaning of the conclusion | **holds** |
| 4. `TorusChart` | **holds** for rectangular lattices. Constants g^a ≠ 0 are **not covered** |
| 5. Manifold-to-chart step | **holds**; written out in Section 5 |
| 6. Final theorem | **holds after stated repair**: name the metric form, cite [Hex] and [CU3] |

**May the project state the theorem?** Yes, in the words of Section 6.1, and only with "of the form (G)" in the hypothesis.

**Implication:** the Lean statement is the intended one, and no convention error makes the claim false. **Verdict: good for this class, neutral for the conjecture without symmetry.**

---

## 1. The metric

### 1.1 The sources, verbatim
| source | metric (Q = 0) | equations for λ | vacuum? |
|---|---|---|---|
| [R] (2), (4) with (13), (14) | t^{−1/2}e^{**+λ/2**}(−dt²+dθ²)+t(…) | "λ_t = t[P_t²+P_θ²+…]", "λ_θ = 2t(P_θP_t+…)" | **yes** |
| [R] (15) with (18), (19), and (29) to (31) | e^{(τ**−λ**)/2}(−e^{−2τ}dτ²+dθ²)+e^{−τ}(…) | "λ_τ = P_τ²+e^{−2τ}P_θ²", "λ_θ = 2P_θP_τ" | **yes** |
| [Ann] (1) with (4), (5) | the same as [R] (15) | the same | **yes** |
| [CL], t < 0 | e^{**−γ/2**}\|t\|^{−1/2}(−dt²+dθ²)+\|t\|(…) | "∂_tγ = −t(\|X_t\|²+\|X_θ\|²)" | **yes**; the Lean convention |
| [J] | e^{2a}(−dt²+dx²)+t(…) | a_t = −1/(4t)+(t/4)(W_t²+W_x²) | **yes**; a = λ/4−(ln t)/4 with λ of (2) |
| [Is] (4.1) | e^{(τ**+λ**)/2}(…) | "∂_τλ = (∂_τP)²+e^{−2τ}(∂_θP)²", "∂_θλ = 2∂_τP∂_θP" | **no** |

[R], before (11): "The starting point is the metric (2). For metrics of this form, Einstein's vacuum equations are equivalent to" (11) to (14).

### 1.2 Symbolic computation (`check.py`)
P_tt+P_t/t−P_θθ = 0 is imposed. F = t^{−1/2}e^{sλ/2}, λ_t = σt(P_t²+P_θ²), λ_θ = 2σtP_tP_θ.

| s (metric) | σ (equations) | Ricci tensor |
|---|---|---|
| + | + | 0 |
| + | − | R_tt = −P_t², R_tθ = −P_tP_θ, R_θθ = −P_θ² |
| − | + | the same three components, not 0 |
| − | − | 0 |

Since λ_τ = −tλ_t and P_τ = −tP_t, equations (30), (31) are the case σ = −. So they need s = −. This is the Lean metric.

### 1.3 Decision
1. **Lean: correct.** `gowdy` has the squares of t^{−1/4}e^{−λ/4}, so t^{−1/2}e^{−λ/2}(−dt²+dθ²). The fields `lam_τ`, `lam_θ` are (30), (31).
2. **[R] (2), (4): not a misprint.** It is the opposite convention for λ, and (13), (14) have the corresponding sign. The defect in [R] is different: it writes "The metric then becomes (15)" after t = e^{−τ} only, and does not say that λ also becomes −λ. A reader who combines (2) with (30) gets a metric that is not vacuum.
3. **[Is] (4.1): a sign error in the source.** Its metric does not solve its own equations.
4. **Error in the project, in the text only:** LEAN_GOWDY 0 item 4 and the title of 1.5 ("two sign errors in the sources"), and the ledger sentence "A sign of λ printed in two published sources does not fit the field equations". Correct sentence: *"[R] uses λ with opposite signs in (2) to (14) and in (15) to (31), without saying so; [Is] (4.1) has a sign error."* The table in 1.5 already says "a different convention", so the file contradicts itself.

### 1.4 Asymptotics and Kasner exponents
P = vτ+O(1), so P+v ln t = O(1). λ_τ → v², so λ = v²τ+O(1), so λ+v² ln t = O(1). `GowdyAsym` has these two signs. The coefficients (square roots of |g_jj|) are

| direction | power of t | Lean (`kasnerNear_gowdy`) |
|---|---|---|
| lapse and θ | (v²−1)/4 | `cN`: (v²−1)/4 |
| x | (1−v)/2 | `cx` |
| y | (1+v)/2 | `cy`: (1−(−v))/2 |

Proper time is T ~ t^{(v²+3)/4}. Division by (v²+3)/4 gives ((v²−1), 2(1−v), 2(1+v))/(v²+3). The sum and the sum of squares are 1 (checked for symbolic v). Negative exponent: θ if |v| < 1, x if v > 1, y if v < −1. The Lean proof chooses these three directions (`hneg`). The condition "speed integrable" is 1−(p_x−p_0) = (v+1)²/4 > 0 and (v−1)²/4 > 0; so v = ±1 are exactly the excluded values.

With e^{+λ/2} and (30) the exponent of θ would be −(v²+1)/4. The corresponding exact metric is not Ricci flat. **The Lean file does not have this error. Item 1 holds.**

---

## 2. The expansion

### 2.1 The published statements
- [R] (35): "Inserting this information into Equation (29) and integrating yields two smooth functions v and ϕ such that P(τ,θ) = v(θ)τ+ϕ(θ)+u(τ,θ), P_τ(τ,θ) = v(θ)+w(τ,θ), where u and w are functions such that they and all their spatial derivatives are O(τe^{−2τ})." It is not a numbered theorem in [R]. [R] compares it with [IM] Theorem III.5.
- [CIM] (4a), Step 1: "we can control the behaviour of U and its derivatives in the neighbourhood of the t = 0 and t = π singularities of **any** polarised Gowdy spacetime". For N = 0 the remainder satisfies |∂_t^m∂_θ^n R_0| ≤ C t^{2−m}(1+|ln t|) for all n. Here 2U = ln t+P up to a constant, so π = (1−v)/2.
- [Is]: |P−P̃| < Ce^{−2τ}. **This is false in general; the factor τ is necessary** (if v″ ≠ 0, then u ~ (v″/4)τe^{−2τ}). No effect here.

So: all smooth solutions, not only generic ones. The bounds are uniform in θ, and C depends on the solution.

### 2.2 A proof, so that the reader does not depend on the quotation (PROVED)
Let e_k(τ) = ½∫[(∂_θ^kP_τ)²+e^{−2τ}(∂_θ^{k+1}P)²]dθ. By (29), e_k′ = −e^{−2τ}∫(∂_θ^{k+1}P)² ≤ 0. By the Sobolev inequality on S¹, ∂_θ^kP_τ is bounded for τ ≥ 0, so |∂_θ^kP| ≤ C_k(1+τ), for all k. So |∂_θ^kP_ττ| ≤ C_k(1+τ)e^{−2τ}. Integrate from τ to ∞ once: P_τ = v+w, with |∂_θ^kw| ≤ C_kτe^{−2τ} for τ ≥ 1. Integrate again: P = vτ+φ+u with the same bound for u. The convergence holds in each C^k, so v and φ are smooth and periodic. ∎

### 2.3 Field by field
| field of `PolExpansion` | implied? |
|---|---|
| `per_pos`, `P_per`, `v_per`, `φ_per` | yes, functions on S¹ |
| `lam_per` | yes: ∫P_θP_τdθ = 0 is the constraint, and it is preserved |
| `τ₀_ge` | yes, a choice |
| `v_smooth`, `φ_smooth` (C¹) | yes; C^∞ in the source |
| `P_θ`, `lam_τ`, `lam_θ`, for **all** τ ∈ ℝ | yes: the areal time covers (0,∞) (Moncrief 1981; [R], "Areal foliation"); (30), (31) |
| `exp_P`, `exp_Pθ`, `exp_Pt` for τ ≥ τ₀, one C for all θ | yes, 2.2 with k = 0, 1 |

**Remark.** No field says that `Pt` is the τ-derivative of P. The docstring says it. So the Lean hypothesis is weaker than the source, and the theorem is stronger. This is not a defect.

**The hypotheses are not contradictory.** P = τ/2+cos θ·(J₀(t)/3−Y₀(t)), t = e^{−τ}, satisfies (29) and the constraint. Its velocity v = ½+(2/π)cos θ takes the value 1 with v′ ≠ 0. Numerically (no error bounds) sup|u|, sup|u_θ|, sup|w| divided by τe^{−2τ} stay below 0.5, and sup|λ−v²τ| stays at 1.98, for 2 ≤ τ ≤ 15 (`check.log`). So `hgen` with exceptional angles has instances.
**Control.** P = λ = τ (flat, v = 1) satisfies `PolExpansion` and not `hgen`. It must be excluded, since it has extensions.

**Item 2 holds.** The derivation `gowdyAsym_of_expansion` was read line by line in its statement and in its bounds; the estimates are of the correct type (K e^{−τ} for λ_τ−v²; 2P_θw+2(φ′+u_θ)v for λ_θ−2vv′τ).

---

## 3. Genericity

### 3.1 The published condition
- [R], "Curvature blow up, polarized T³-case": curvature blow-up if "v²(θ₀) ≠ 1, v²(θ₀) = 1 but ∂_θv(θ₀) ≠ 0, or v²(θ₀) = 1, ∂_θv(θ₀) = 0 but ∂_θ²v(θ₀) ≠ 0 … Otherwise, it is bounded."
- [CIM], Step 2: the set I of angles with π = 0, π′ = 0, π″ = 0, or the second alternative (the digits of this line are damaged in the text layer; π = 1 by the symmetry x ↔ y, that is, v = −1). "If I is empty, then the curvature invariant R_{αβγδ}R^{αβγδ} blows up uniformly along all timelike or null paths approaching the singularity".
- Topology: "(with C^∞ topology)" on "the space of initial data for the polarised Gowdy spacetimes". In [CIM] Section 2 this space is the set of functions (U,∂_tU,A,∂_tA) at some fixed time, for the normalized form (R = t).

`hgen` is "I is empty" with v = 1−2π. **Same statement.** `dense_of_generic` is correct: if v = ±1 on an open set, then v′ = v″ = 0 there.

### 3.2 Open and dense (PROVED)
Data = (P,P_τ)|_{t=1} ∈ C^∞(S¹)² with ∫P_θP_τ = 0, and one constant for λ.
1. *Isomorphism.* On the mode e^{inθ}, n ≠ 0, the solution is aJ₀(nt)+bY₀(nt); then v_n = −2b/π and φ_n = a+(2b/π)(ln(n/2)+γ). The 2×2 matrix (P,P_τ)_n ↦ (v_n,φ_n) has determinant −1 and polynomially bounded entries (checked at n = 1, 10, 100, 1000). So data ↦ (v,φ) is an isomorphism of C^∞(S¹)² that maps the constraint to ∫vφ′ = 0.
2. *Open.* If the condition holds, |v²−1|+|v′|+|v″| has a positive minimum on S¹. This is stable for small changes of v in C².
3. *Dense.* Replace v by v+s, s constant. The constraint is unchanged, because ∫φ′ = 0. By Sard's theorem ±1 are regular values of v+s for almost every s; then v′ ≠ 0 where v² = 1.

[CIM] write "we may essentially ignore the integral constraint". Step 3 closes this point. **Item 3 holds.**

The weaker condition "{v ≠ ±1} is dense" is sufficient in Lean (`no_big_bang_point_gowdy_torus_dense`), and one should state the theorem with it. It is the condition of [CU3] for C².

---

## 4. The conclusion

### 4.1 In words
¬ ∀ε>0, ∃ᶠ z in 𝓝 q, z ∈ W ∧ t(z) < ε. That is: **for each point q of the chart that is not in M there are ε > 0 and a neighborhood O of q such that t ≥ ε on O ∩ M.** So no sequence of points of M with t → 0 converges to q, in any manner: no causal curve, no time orientation, and no limit angle is assumed. This is stronger than "∂⁻M = ∅" at t = 0. **It is the correct formal statement of "no continuous extension through t = 0".** It is not, alone, the statement "M is inextendible".

### 4.2 The other boundary points
Let q ∉ M be a limit of x_k ∈ M in an extension.
- *Times in [a,b], 0 < a ≤ b < ∞, for infinitely many k:* impossible. [a,b]×T³ is compact, so a subsequence converges to m ∈ M; limits in a Hausdorff space are unique, so q = m ∈ M. In Lean this is `TorusChart.mem_of_time`.
- *t → 0:* excluded by the Lean theorem.
- *t → ∞:* not excluded point by point. It is excluded through [GLS] (Section 5, step 6).

### 4.3 The expanding direction
- [CIM], Step 3: "Using the asymptotic expansion form (7) to study the behaviour of geodesics for large t, we establish [14] this geodesic completeness for all cases." Reference 14 is not a proof in [CIM].
- [J], last corollary: "Every inextendable, future directed, nonspacelike geodesic in an arbitrary polarized Gowdy manifold is in its future direction complete." Proof in the same paper, for the metric form (G) below. I read the statement, not the proof.
- [Ann], Remark in 1.4: "All T³-Gowdy spacetimes have the property that every causal geodesic is complete to the future and incomplete to the past". Also [R], after Proposition 6.
- [GLS]: "If (M,g) is future timelike geodesically complete, then ∂⁺M = ∅", for M smooth and globally hyperbolic; and "∂⁺M ∪ ∂⁻M ≠ ∅" for each C⁰-extension. ∂^±M is defined by smooth timelike curves of the extension with one end point on ∂M.

Future completeness alone does **not** give inextendibility. It gives ∂⁺M = ∅; the past half comes from the Lean theorem.

### 4.4 `TorusChart`
| field | meaning | verdict |
|---|---|---|
| `U`, `g`, `cont`, `lorentz` | chart image, continuous Lorentzian metric | as in `LocalExtension` |
| `W`, `φ`, `maps`, `inj` | W = image of M ∩ chart, φ = (t,[θ],[x],[y]) ∈ ℝ×Π AddCircle(Λ_j) | correct |
| `lift` | near z ∈ W a C¹ lift ψ of φ to ℝ⁴, with ψ^\*𝔥 = g at z | correct; it holds at each z, with a lift for each z |
| `closed` | if x_k ∈ W, x_k → z ∈ U, φ(x_k) → Q with Q₀ > 0, then z ∈ W | correct: the Hausdorff property |
| q | any q ∈ U∖W; `LocalExtension` requires also q ∈ closure W | weaker hypothesis; for q ∉ closure W the conclusion is trivial |

A chart that omits part of M ∩ U would violate `closed`. So W cannot be chosen too small, and q is then a true boundary point. No condition on time orientation, symmetry, or field equations of the extension is present. C¹ regularity of the embedding is sufficient.

**Lattice.** Λ = (Λ₀,Λ₁,Λ₂), any positive periods, rectangular. The constant ℓ of [R] (1) is covered: x → √ℓ x changes only the periods. **The constants g^a are not covered.** With x′^a = x^a+g^aθ the metric has the form (G), and the lattice contains (Λ₀, g¹Λ₀, g²Λ₀), which is not rectangular. A tilted lattice in the (x,y) plane is also not covered. [Ann], after (1): "we have set some constants to zero. However, the discrepancy can be eliminated by a coordinate transformation which is local in space." [CL], footnote: the constants "can be eliminated after passing from the torus T³ to its universal cover". I expect that the Lean proof works for each lattice that preserves 𝔥: the lattice is used in `hper` and in the compactness of the torus. **Not checked. The theorem must name the form (G).** [CIM] and [J] use the same normalized form.

**Item 4 holds, with this restriction.**

---

## 5. From a manifold extension to `TorusChart`, complete

(G): M = (0,∞)×T³, T³ = ℝ/Λ₀×ℝ/Λ₁×ℝ/Λ₂, g = t^{−1/2}e^{−λ/2}(−dt²+dθ²)+t(e^Pdx²+e^{−P}dy²). Time orientation: ∂_t is future directed.

**Suppose** ι : M → M̃ is a C¹ isometric embedding onto a proper open subset of a connected Hausdorff 4-manifold with a continuous Lorentzian metric g̃. We write M for ι(M).

1. *Orientability.* If M̃ is not time orientable, take its time-orientation double cover. It is connected and Hausdorff. M is time oriented, so its preimage is two disjoint copies of M. One copy is open and is not the whole cover, since the cover is connected. So we may assume that M̃ is time oriented, and that its orientation agrees with that of M (M is connected).
2. *Boundary points.* By [GLS] (lemma from Sbierski) ∂⁺M ∪ ∂⁻M ≠ ∅. M is globally hyperbolic (the areal slices are compact Cauchy surfaces) and future complete, so ∂⁺M = ∅. So there are p ∈ M̃∖M and a smooth future directed timelike curve γ : [0,1] → M̃ with γ(0) = p and γ((0,1]) ⊂ M.
3. *t → 0 at p.* t∘γ is increasing on (0,1], so it has a limit t_\* ≥ 0 for s → 0. If t_\* > 0, then γ(s) ∈ [t_\*,t(γ(1))]×T³, which is compact. For some s_k → 0, γ(s_k) → m ∈ M. By uniqueness of limits p = m ∈ M, a contradiction. So t_\* = 0.
4. *The chart.* Let c : Ũ → U ⊂ ℝ⁴ be a chart of M̃ with p ∈ Ũ. Put q = c(p), g_z(u,v) = g̃(dc^{−1}u,dc^{−1}v), W = c(Ũ ∩ M), φ = ι^{−1}∘c^{−1} on W (any value outside W). Then:
   - U and W are open; g is continuous; g_z has signature (−,+,+,+), so Sylvester's theorem gives `lorentz`.
   - `maps`: t > 0. `inj`: ι and c are injective.
   - `lift`: ℝ⁴ ⊃ {t > 0} → M is a smooth covering map and a local isometry for the periodic metric 𝔥. For z ∈ W let s be a smooth local section near φ(z). Then ψ = s∘φ is C¹ near z, cov∘ψ = φ near z, and ψ^\*𝔥 = φ^\*g_M = g. The topology of AddCircle is the quotient topology of ℝ/Λ_jℤ.
   - `closed`: let x_k ∈ W, x_k → z ∈ U, φ(x_k) → Q ∈ M. Then c^{−1}(x_k) = ι(φ(x_k)) → ι(Q), and c^{−1}(x_k) → c^{−1}(z). M̃ is Hausdorff, so c^{−1}(z) = ι(Q), and z ∈ W.
5. *Contradiction.* q ∈ U∖W. The points c(γ(s)) ∈ W converge to q for s → 0, and their times tend to 0 (step 3). So for each ε > 0 there are points z ∈ W with t(z) < ε in each neighborhood of q. The Lean theorem states the negation. ∎
6. *What excludes t → ∞.* Only step 2. There the assumption that an extension exists is contradicted as a whole.

**Item 5 holds.** Steps 2 and 3 are the paper step of LEAN_GOWDY Section 5; step 4 is the "manifold-to-chart step". Neither is in Lean. "Three lines" describes step 4 only.

---

## 6. The final theorem

### 6.1 Exact words
> **Theorem.** *Let g be a smooth polarized vacuum Gowdy metric on (0,∞)×T³ of the form*
> *(G) g = t^{−1/2}e^{−λ/2}(−dt²+dθ²)+t(e^Pdx²+e^{−P}dy²), with P, λ functions of (t,θ) and θ, x, y periodic coordinates,*
> *and let v(θ) = −lim_{t→0} tP_t(t,θ) be its asymptotic velocity. If {θ : v(θ) ≠ ±1} is dense in S¹, then ((0,∞)×T³, g) has no extension to a connected Hausdorff Lorentzian manifold with continuous metric. The extension need not be symmetric or satisfy field equations. The condition holds for an open dense set of data (P, P_t, λ) on the slice t = 1, in the C^∞ topology, subject to the constraint; it holds in particular if v′ ≠ 0 or v″ ≠ 0 at each angle with v² = 1.*
> *The step "no boundary point is a limit of points with t → 0" is checked in Lean 4, with the asymptotic expansion at t → 0 as a hypothesis. The remaining steps are published theorems or are written on paper.*

The development is maximal: an inextendible globally hyperbolic development is maximal; or Moncrief 1981.

### 6.2 Inputs
| input | source | level |
|---|---|---|
| no limit point with t → 0, given `PolExpansion` and `hgen` | Lean | machine-checked, statement read here |
| expansion (35), uniform in θ | [R], [CIM] (4a), and 2.2 here | published and short proof |
| λ equations with the sign of (G) | [R] (15), (30), (31); 1.2 here | published and recomputed |
| global existence for t ∈ (0,∞) | Moncrief 1981, through [R] | published; the equation is linear |
| genericity | [CIM], and 3.2 here | published and short proof |
| future completeness | [J], [Ann], [R] | published |
| ∂⁺M = ∅; ∂⁺M ∪ ∂⁻M ≠ ∅ | [GLS], Sbierski | published |
| manifold to chart | Section 5 | paper, checked here by one reader |

### 6.3 Words that the project must not use
- "generic polarized T³ Gowdy data" without "(G)" or "with the constants g^a equal to 0".
- "proved in Lean" for the whole theorem.
- "strong cosmic censorship for generic vacuum data" without the name of the symmetry class.

### 6.4 Novelty (SEARCH)
**C² form: known.** [CIM] 1990; [R] fixes "the differentiability class C²". [CU3], abstract: "C²-inextendible if its asymptotic velocity differs from one on a dense subset of the singular circle". This is the same density condition, for all T³ Gowdy.

**C⁰ form at angles with v ≠ ±1: follows from a preprint that LEAN_GOWDY does not cite.** [Hex] (posted 26 December 2026), Theorem 1.6(1): for a local collar −τ^{2q(x)}N²dτ²+Σα-power terms with locally Lipschitz exponents, "α₁(x) < 0 and α_i(x)−q(x) < 1", and log-Lipschitz coefficients with positive limits, "for every proper C⁰ Lorentzian extension", the boundary points reached by timelike curves with (τ,x) → (0,x_\*) are absent. It has its own Lean formalization. Polarized Gowdy near an angle with v ≠ ±1 satisfies these conditions (1.4, 2.2). The timelike curve of Section 5 converges to some (0,x_\*) there, because the speeds are integrable. So **for data with v ≠ ±1 at all angles (a nonempty open set) the C⁰ statement is a corollary of [Hex], the expansion, [GLS], and [J].** SCC_CASES 1.2 says this; LEAN_GOWDY and the ledger entry (6) do not.
[Hex], on its limits: "Regimes outside the scope of this collar class include … borderline ballistic points p₃(x) = 1 (such as smoothly extendible flat Kasner (0,0,1))". These are the angles v = ±1. They occur for an open set of data (v crosses 1 with v′ ≠ 0), so [Hex] does not give the open dense statement.

**Other sources searched for a C⁰ statement on Gowdy:** [CUS] (S³): C² only. arXiv:2607.14741v2: warped ends, and diagonal metrics with *constant* exponents and concave coefficients; does not contain Gowdy with variable v. Miethke 2408.05257: exact Kasner. Sbierski 1507.00601, 2007.12049, 2208.07752, 2312.07443, 2409.18838, 2511.13422, and 2609.05167: no Gowdy statement in title or abstract (texts not all opened). [GLS]: none on Gowdy. arXiv:2605.31585: stability of T²-symmetric solutions, no inextendibility statement found by text search. arXiv listings to 28 December 2026: "Gowdy" (60 records), "inextendibility" (70), "strong cosmic censorship" (70), "polarized Gowdy" (42), "Gowdy" with "inextendible" (3). Hexagon search "gowdy": [Hex] only. Web: three queries. MathSciNet and zbMATH: not searched.

**Status in one sentence:** "We found no source that states the C⁰ form for an open dense set of polarized T³ Gowdy data; the C² form is known, and the C⁰ exclusion at angles with v ≠ ±1 follows from hexagon:2612.08052." This is a search result, not priority.

---

## 7. Corrections to make
1. LEAN_GOWDY 0 item 4, title and first bullet of 1.5; ledger entry (6), last sentence: use the sentence of 1.3 item 4.
2. LEAN_GOWDY 1: [CIM] and [J] are available; replace "closed access".
3. LEAN_GOWDY 4 and the ledger entry: add "of the form (G)"; add [Hex] and [CU3].
4. The ledger entry still says after (6) "Not covered: polarized Gowdy angles with v = ±1". This contradicts (6). Delete it.
5. LEAN_GOWDY 1.2: "The difference has no effect here" is correct; add that the bound in [Is] without τ is false in general.
6. Optional, stronger: a `TorusChart` for a general lattice of rank 3 that preserves 𝔥. This would remove the restriction g^a = 0.

## 8. Not checked
The Lean proof below the final statements (the build and the axiom list are taken from LEAN_GOWDY and the ledger; I read the definitions, the statements, `gowdyAsym_of_expansion`, `dense_of_generic`, `kasnerNear_gowdy`, and `exists_lifted`). The proofs of [J], [GLS], and Moncrief 1981. [IM]. The Lean code of [Hex]. The tilted lattice. S³ and S²×S¹.
