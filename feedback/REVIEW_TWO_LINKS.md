# Referee report: SLAB_CAUCHY (arrival of a far pulse) and COMBINE Theorems 1 and 2

31 December 2026. One referee (AI). No Lean check, no human reader.
Abbreviations as in SLAB_CAUCHY: [F] SLAB_FULL, [I] SLAB_INPUTS, [Rev] REVIEW_SLAB, [Int] KERR_INTERIOR, [Den] SCC_DENSITY, [H] Hintz 2606.28253, [MOT] 2308.13031, [DL] 1710.01722. [Loc] LOCAL_DENSITY, [Pr] IDEA_PROBABILITY, [TD2] TOP_DOWN_2.
Read in TeX source: [H] Section 13 (statement, remarks, proof of Theorem 13.1) and the definitions of the component index sets (labels `DefExP`, `DefDMetBasic`); [MOT] the lemma on conic operators and the first gluing theorem; [DL] definition of θ_\*, r_\*, φ_\*, and the frame shift near the Cauchy horizon.
Scripts: `review_two_links/check_cones.py`, `check_law.py`, with logs.
Verdict words: **holds** / **holds after repair** / **fails** / **not checked**.

## 0. Result

1. **A holds after small repairs.** I found no failing line in Sections 2.2–2.8 that has no short repair. One claim is wrong but harmless: the bound on ∂_tg is *not* necessary (Section 1.3).
2. **A is conditional.** The near-Kerr theorem (Theorem 4) depends on [H], an unrefereed preprint, and on [F], which has one referee report.
3. **Numbering.** The brief calls the measure statement "COMBINE Theorem 2". In the file it is **Theorem 1** (with Corollary 2.2). Theorem 2 is the category statement on limit sets, and this is the one that [TD2] step 10 uses. I checked both.
4. **COMBINE Theorem 1 holds, and a stronger form holds** (Section 2.2): the periodic part needs to be only bounded and measurable. This is important, because the smoothness that the file assumes is not satisfied by known laws with kinks.
5. **The removal of the sign and rate conditions is conditional and has one exception.** It needs the exact law. It fails if p = ς/λ is an integer and the leading term is ct^p.
6. **COMBINE Theorem 2 holds as an abstract theorem.** Its setting (3.1 there) is not established for vacuum. [TD2] does not list all of it among its assumptions (Section 3).

---

## 1. Part A: SLAB_CAUCHY

### 1.1 Table

| step | verdict | reason or repair |
|---|---|---|
| 2.1 (S′) and its derivation from [H] | **holds after repair** | Section 1.2. One logarithm is missing in (a) |
| 2.2 Lemma 1, capture and no focusing | **holds as written** | derived again line by line; independent integration of the geodesics gives a minimum 0.707, claimed ≥ 0.40 |
| 2.3 Lemma 2, cones on g | **holds after repair** | Section 1.3. The third bound in (S′)(a) is superfluous |
| 2.4 Proposition 3 (i), telescoping and gauge | **holds as written** | 𝓣V₀ = 0, 𝓣V_{j+1} = −□V_j follows from 𝒢𝓛 = □𝒢 on a vacuum background. B ↦ ι_{∇v}B̄ is onto (the component along the other null direction is a multiple of the tangential trace) |
| 2.4 (ii), bounds of the amplitudes | **holds after repair** | Section 1.4: one term is not listed |
| 2.4 (iii), flux law | **holds as written** | exact, but on the *background* d. Section 1.5 |
| 2.5 Lemma 4, constraints | **holds**, given the [MOT] lemma | Section 1.6 |
| 2.5, data d_n[t] | **holds** | sizes and convergence recomputed |
| 2.6 Proposition 5 | **holds after repair** | Section 1.7: two standard sentences must be written |
| 2.7 Lemma 6, change of gauge | **holds after repair** | Section 1.8: the angle must be specified |
| 2.7 Lemma 7 | **holds** | 𝒦 is a symmetry of the Kerr system, so it is not necessary that 𝒦 is tangent to H_{u_\*} |
| 2.8 Theorem 1 and Corollary 2 | **holds after repair**, given [F] | Section 1.9: growth of C(s₁) |
| 3.2 Lemma 8 | **holds** | Section 1.10 |
| 3.3 Theorem 3, Proposition 9 | **holds** | the logic is that of [Int] Theorem 2 |
| 3.4 (a), w = 3+ε₀ | **holds**, given [H]; the change of slice for a small boost is an outline | |
| 3.4 (b), 3/2 < w with 2609.40068 | **not checked** | outline by the author's own mark |
| 4.1 covering step and all scales | **holds** | Section 1.11 |
| 4.2 Lemma 10, 4.3 Proposition 11 | **holds** | Section 1.11 |
| 5 Theorem 4 | **holds after the repairs, conditional on [H]** | |

### 1.2 Hintz's Theorem 13.1 (check 4)
*Hypotheses, verbatim content.* b₀ subextremal; ε₀ > 0; index set with min Re 𝓔₀ > 1+ε₀ and j𝓔₀ ⊂ 𝓔₀; γ−γ_{b₀} ∈ H_b^{∞,(𝓔₀,3+ε₀)}, k−k_{b₀} ∈ H_b^{∞,(𝓔₀+1,4+ε₀)}; the same norms with *d* derivatives < ε. The data live on {r ≥ 𝔪₀}, so nothing else on Σ matters. *Conclusion:* as SLAB_CAUCHY quotes it. The four rates are quoted correctly, and the remark that b₀ may be replaced by a near b₁ is there. The file uses the hypotheses correctly; data with weights s < 3+ε₀ satisfy them with a smaller ε₀.

*Derivatives.* The theorem does **not** state a bound for ∂_tg. The bound is a consequence of membership in H_b^∞ (fields ⟨U⟩∂_U, r∂_r, Ω near null infinity; t_\*∂_{t_\*} near bounded r) and of the reference metric, which is stationary for r ≤ t_\*/4. I agree with the deduction: ∫W_tdr ≤ Cv_n^{−1}(log v_n)². So "supplied by Hintz's theorem" is right as a deduction, not as a quotation.

*Repair 1.* In r/t_\* ∈ [c,C] the rate is t_\*^{−1}**log t_\***. So |Ω^j(g−η)| ≤ Cr^{−1} in (S′)(a) is not supplied. Replace it by **|Ω^j(g−η)| ≤ Cr^{−1}log r**. In (2.3) this gives 𝓁 = O(log²r) in place of O(log r). All later uses have a factor r^{−2} or W with a free power of log r, so nothing else changes. At null infinity the worst component index is (1,0), without logarithm (definition of the component index sets, read).

### 1.3 Lemma 2 (cones on g)
*The equations (2.3) and the induction are right.* Two remarks.

**The bound on ∂_tg is not necessary.** The author says that without it ∂_θt·∂_vω = O(log v_n) is uncontrolled and "the proof would fail". But the determinant contains also ∂_vt·∂_θω, and the two errors cancel:
- Let Y = (t,ω), y = (v,θ), M = ∂Y/∂y, and write (2.3) as Y′ = G(r,Y,𝓁). Then (log det M)′ = tr ∂_YG + tr(∂_𝓁G·∂_y𝓁·M^{−1}).
- tr ∂_YG = ∂_t(dt/dr)+div_ω(dω/dr) = O(W)+O(r^{−2}(log r)^C). The term ∂_ω(dt/dr) = O(r^{−1}), which causes the logarithm in ∂_θt, is off-diagonal and does not occur.
- ∂_𝓁G = O(r^{−2}(log r)^C), ∂_y𝓁 = O((log r)^C), and the cofactors of M are O((log r)^C).
- So |(det M)′| ≤ CW|det M|+Cr^{−2}(log r)^C, and by (2.1) det M stays within C(R^{−δ/2}+v_n^{−δ/2}) of its value at r = R. ∎

`check_cones.py`, part 3, on a 2+1 model with |Ωg| ~ r^{−1}, ∂_tg ~ r^{−3/2}, and ∂_vω of order one: sup|∂_θt·∂_vω| = 0.24 and 0.62 at r = 200 and 2000, while the determinant differs from its value at R by 0.010 and 0.019.
**Consequence:** the condition on ∂_tg can be deleted from (S′), and (S′) of [I] was sufficient in this respect. **Verdict: good**, the hypothesis becomes weaker.

*(2.4) follows from the same identity:* the density of the volume is the determinant up to factors with derivative O_\*(W̃).

### 1.4 Proposition 3 (ii)
The list of terms of 𝓛B_j omits **2g^{rA}∂_r∂_AB**. In the coordinates (r,v,θ) one has g^{rA} = −Nζ^A+O(r^{−2}(log r)^C), ζ = (∂_θω)^{−1}∂_vω, and this is O(v_n^{−δ/2}), or O(1) without the third bound, and not O(r^{−2}).
*Repair.* Combine it with 2N∂_r∂_vB and with the first-order terms: together they are 𝓣((∂_v−ζ^A∂_A)B)+O_\*(W̃/r)b, because ∂_rζ = O(r^{−2}(log r)^C). Since g(dθ,dv) = 0 and dv is null, g^{AB} = O(r^{−2}(log r)^C) exactly as claimed. The rest of the induction does not change. **Holds after this line.**

### 1.5 The flux law (check 2)
- The current is |B₀|²∇v, with v the optical function of g and g the development of the unperturbed d. It is an identity: ∇_{∇v}|B₀|² = −(□v)|B₀|². It is exact on g, for every g, because v is optical for g itself. It is **not** a law of the perturbed solution.
- The perturbed solution enters through (2.6), with the error C|t−t′|ε_nλ^{−2} in C^K. So the law plus an error term gives the lower bound. This is what the text does; the words "exact conservation law" must not be read as a statement on g_n[t].
- *What the lower bound uses.* The amplitude is prescribed inside, B̸₀ = q on 𝒞. So the arriving size is c|q| by construction. The law transfers it from 𝒞 to H_{u_\*} (a bounded distance). The substantial statement is the opposite one, (ii): the amplitudes on Σ are bounded *above* uniformly in n, so the data are small. **Correct, and the logic is sound.**

### 1.6 Constraints (check 1)
- *Exactness.* The constraints are solved exactly by a contraction, with c_n in place of a gluing theorem. The operators of [MOT] have the quoted form, degrees, supports, and weights (δ < −½ for S, δ < ½ for T).
- *Support.* The kernel moves the support only inside a cone. For a front whose slope after scaling is O((log v_n)^C/v_n), a small cone around the direction of the cap increases r faster than the front moves. So supp c_n ⊂ {v ≥ v_n−¾}. This answers point (i) of the author's list.
- *Source.* The linear part of the constraint error contains −½F_M𝓛B_M and first derivatives of F_M div B̄_M, thus O(τλ^{j−M}). The quadratic part is O(τ²λ^{j+2}). Agreed.
- *Weights.* Linear terms in c have the coefficient d−flat = O(v_n^{−α}) after scaling. Sources decay like r^{−3−α+η} and r^{−4+2η}, so the pointwise tail r^{−1}, r^{−2} follows for η < α.
- *Topology.* The tail O(r^{−1}) of c_n is allowed in 𝒟 and in 𝒟^{(ς)}, ς < 1. It is not allowed in 𝒟_w; there the gluing of 3.4(a) at 3v_n ≤ r ≤ 6v_n is necessary, and it is present.
- *All seminorms.* (2.5) holds for j ≤ K with a fixed M. For j > K one has only |∂^jc_n| ≤ τ(λv_n)^{j+C}. This is sufficient, because m is free: for a fixed finite set of seminorms take m large, and M need not grow. One sentence should say this.
- *Lower bound.* The correction arrives with size ≤ Cε_nv_n^{−5} ≤ Cε_nλ^{−2}. It does not destroy the lower bound.

### 1.7 Proposition 5
Energy estimate, weights, count of λ, and the source ‖∂^{≤K+2}(F_M𝓛B_M)‖ ≤ CW̃λ^{K+1−M} are right. The failing claim of [I] Lemma 4 is repaired by M ≥ K+3.
*To be written:*
1. *Outer boundary.* For f = v+t/(8v_n): g^{−1}(df,df) = g^{−1}(dv,dt)/(4v_n)+O(v_n^{−2}) < 0, of size c/v_n, since dv is null for g. So {f = const} is spacelike for g+δ if |δ| ≤ c′/v_n, and the domain shrinks to the future. The flux has the good sign.
2. *Foliation.* Σ is not a level set of t. One uses the region between Σ and the first later level set; its width in t is O(log v_n)+|β|O(v_n), and the same estimate applies there.
The value g^{−1}(dτ,dτ) in step 4 is correct (recomputed).

### 1.8 Lemma 6 and the angular coordinate
The type count is right. I derived the equations again: ξ_L from ĥ(L,L) = 0; ξ_u, ξ_A on u = u_\* from ĥ(∂_u,L) = ĥ(L,∂_A) = 0; then ∂_uξ_u, ∂_uξ_A with sources h(∂_u,·) of type −1. The number of conditions equals the number of components of ξ. The transversality ι_{∇v}B₀ = 0 is essential, as the remark says.
*Repair 2 (angle).* [DL] use φ_\* that is constant along ∂_u, with b not decaying at the Cauchy horizon. [F] uses φ_\*−b_∞v. "q(θ) with the same zeros for every n" must refer to the angle of **[F]**, in which the end points θ_∞(z) of the geodesics converge. In Section 2.3 either angle may be used (the determinant and Section 1.4 do not change under φ ↦ φ−cv). SLAB_CAUCHY 1.3 names only the [DL] normalization. One sentence is sufficient.

### 1.9 Theorem 1
- Step (1) uses [F] (2.4) with s₁ = R_n = (2σ/κ)log v_n. There the constant C(s₁) is not made explicit. *Repair 3:* the proof in [F] Section 4 step 4 integrates bounded coefficients over length ≤ s₁, so C(s₁) ≤ C(1+s₁)^c. The factor (log v_n)^c is absorbed by v_n^{−δ}.
- The exponents: e^{λ₂R_n}λ = v_n^{σ(2λ₂/κ+1)} ≤ v_n^{1/2}; the error of [F] Lemma 5 is v_n^{−2σ}·v_n^{σ}. Correct.
- The order of the choices (a,M) → K → σ → M → J_♯ → m is free of circles, since C_K depends on K only and [F] gives λ₂ independent of the number of derivatives.
- Corollary 2: in [F] Lemma 8 each error of the form O(ε′) is now O(λ^Cε′). It is compared with ν_nε′, or it has a factor |X|+Ω² = O(v_n^{−1−δ}+e^{−κs}). So K also bounds this C, and σ must be small for it. Harmless.

### 1.10 The meagre sets (check 5)
- **Lemma 8 holds.** The sets {|𝔭| ≤ i, |h_γ| ≤ ir^{−s}, |h_k| ≤ ir^{−1−s} for r ≥ i} are closed. For the empty interior one point should be added: the new datum could belong to the set with *other* parameters 𝔭′. It does not. It equals d at r ≈ ϱ/10, which forces |𝔭′−𝔭| = O(ϱ^{1−s}) in mass and boost, and a compactly supported transverse trace-free pattern of size ηϱ^{−1} at r ≈ ϱ is then not matched.
- So 𝒟_w is meagre in 𝒟, each statement "meagre in 𝒟_w" is empty as a statement on 𝒟, and the author says so. **Correct.**
- "Uniform constants of [H] are not needed": **correct**, since (P) is applied at one datum at a time.
- Theorem 3 (in 𝒟, for data with (S′)) is correct and uses no preprint. It has content only if these data are not meagre. This is open.

### 1.11 The covering step and the words "positive measure" (check 6)
I derived (4.1) and step 3 again. With F = ψ(x−lv,x+(1−l)v) the first-order terms are l(1−l)∂_μΓ^μ_{αβ}v^αv^βF+(1−2l)γ·vF, and Ric = 0 turns them into γ·v∂_l(l(1−l)F), whose integral is 0. The Jacobian of (z,v) ↦ (x_l,v_l) is ρ(z)²/ρ(x_l)² by invariance of the Liouville measure, so it contains no derivative of Γ. **Holds**; two independent readings exist now, in addition to [Den].
*Meaning of "no restriction".* Every class-X extension is reached by a positive-measure set of seeds. That these seeds end on {v = ∞, u < u_f} **is** a restriction. The theorem excludes contact of positive three-dimensional measure with this part of the horizon. It does not exclude an extension that touches it in a null set. SLAB_CAUCHY 4.2 says this exactly; ESTABLISHED 6.3 ("is no restriction") is shorter than the truth.

### 1.12 The strongest statement that I would sign for A
> *Let 0 < |a₀| < m₀, w = 3+ε₀ with 0 < ε₀ < 1. Assume [H] Theorem 13.1. There is an open set 𝒱 ⊂ 𝒟_w(Σ) of smooth vacuum data that are close to Kerr(m₀,a₀) on r ≥ m₀ at one end and arbitrary elsewhere, such that the d ∈ 𝒱 with a future extension (continuous metric, connection in L²_loc) whose boundary meets {v = ∞, u < u_f(d)} in positive three-dimensional measure in an exit chart form a meagre subset of 𝒟_w(Σ).*
> *Without [H]: the same in 𝒟, restricted to the data that satisfy (S′) (with r^{−1}log r, without the condition on ∂_tg) and the hypothesis of [F] Theorem 1.*

*Inputs:* [DL] Theorem 4.24 and its equations; Luk 1107.0898; exterior gluing and the conic operators of [MOT]; [F] and [Int] Theorem 2 (one report each); [Den] Section 2; SLAB_CAUCHY with the repairs 1.2–1.9; and [H] for the first form.

**Closes / does not close (A), the interior item near Kerr for Cauchy data in 𝒟_w: closes, conditional on the unrefereed preprint [H], for the part u < u_f only. Without [H] it does not close.**

---

## 2. Part B: COMBINE Theorem 1 and Corollary 2.2

### 2.1 Table

| step | verdict | reason |
|---|---|---|
| Theorem 1, step 1 (Lusin, Egorov) | **holds** | the supremum of the remainder over t is measurable for the completed measure (analytic sets) |
| step 2 (two expansions at s and s+rε_r) | **holds** | p(s′) → p(s) is used only through ρ_r |
| step 3, both cases | **holds** for smooth Ψ | the scaling identity and Taylor's formula give a monomial |
| Theorem 1 | **holds as written** | |
| Corollary 2.2 | **holds after repair** | the set where a law holds for h_n and J must be universally measurable; it is, if stated so |
| table after 2.2, "rate: any λ > 0; sign: none" | **fails as written** at integer p = ς/λ | Section 2.3 |
| "(E) of [Loc] is replaced by a weaker one" | **fails as a comparison** | Section 2.3 |
| 2.3, countable list at the linear level | **holds** | |
| 2.4, first failing line | **correct** | the law from a growing mode is open |
| Proposition 8 | **holds**, conditional as marked | |

### 2.2 The smoothness of Ψ is not necessary (new, positive)
The file asks that Ψ^± is smooth. Two known situations violate this. (a) RELAX 3.1: on the dispersal side the length functional has kinks, where the maximum changes from one echo to the next. (b) In an open set of naked data the state after the departure is again unstable, so its loss time is not a smooth function of the amplitude. Case (b) is exactly the case in which the theorem would be used. It is therefore important that the hypothesis can be weakened.

> **Theorem 1′.** *Theorem 1 holds if Ψ_s^± are only bounded, measurable, and periodic (continuous dependence in L¹ of one period in place of C^m). Conclusion: |E| = 0 unless φ_s(t) = ct^p for almost every t, p ∈ ℕ.*

*Proof.* Steps 1 and 2 as before, with |u| ≤ L, L large. Put E₀ = e^{Δ(s)} (Δ = 1 if Ψ is constant).
1. Choose one sequence r → 0 and, for each ε in a countable dense subset of [1,2], points s′ = s+rε_r ∈ K with ε_r → ε. On a diagonal subsequence, with g = φ^θ: either some ρ_ε = ∞, then φ_s is a polynomial (as in the file), or g(ε+u) = Q_ε(u)+φ_ε(u) for almost every |u| ≤ L, with φ_ε(E₀u) = E₀^pφ_ε(u) and deg Q_ε ≤ b.
2. Replace u by E₀u and use g(E₀x) = E₀^pg(x): g(ε+E₀u) = E₀^pg(ε+u)+polynomial = g(E₀ε+E₀u)+polynomial. With z = E₀(ε+u): **g(z−(E₀−1)ε)−g(z) is a polynomial in z of degree ≤ b.** By continuity of translations in L¹ this holds for every ε ∈ [1,2].
3. Subtract two values of ε: g(w+δ)−g(w) is a polynomial of degree ≤ b in w near 0, for every small δ. So the distribution g^{(b+1)} is invariant under small translations, hence constant, and g is a polynomial near 0. The scaling identity gives g = ct^p. ∎

(Script part 1: the distance of φ(e+u) from polynomials plus multiples of φ(u) is 0.05 to 0.2 for the laws of RELAX and for unequal sides, and 10^{−15} for t and t².)

**What cannot be removed is exact periodicity.** With only two-sided bounds c r^p ≤ osc ≤ C r^p at every point the statement is false for noninteger p: the Weierstrass function has them everywhere (script part 2: osc/r^{1/2} ∈ [2.3, 9.4] at 200 random points over 20 octaves). So "bounded wiggle" in the sense of RELAX 3.2 is not sufficient for Theorem 1.

### 2.3 Which laws are covered, and what is removed
| law at the threshold | covered by Theorem 1? |
|---|---|
| mass \|t\|^γe^{Ψ(log\|t\|)} on one side, 0 on the other; Ψ periodic | yes: p = γ, not a polynomial |
| threshold coordinate f = t·e^{G(log\|t\|)}, G periodic, not constant or with unequal sides | yes, although p = 1 |
| the same with kinks | yes, by Theorem 1′ only |
| bounded wiggle without a period | no. But if f = 0 on the bad set and \|f\| ≥ c\|t\|^p, bad points are isolated on the line (RELAX Theorem 1), and Theorem 1 is not needed |
| time shift, φ = ct | excluded, correctly |
| p = ς/λ ∈ ℕ and φ = ct^p, for example λ = ς/2 and τ₊ = τ₋; or λ = ς and τ₊ = −τ₋ | **not covered.** The table must say so |

So "non-polynomial leading term" *includes* the known laws with periodic fine structure.

*Comparison with [Loc] 3.6.*
- For λ ≤ ς/2 one has p ≥ 2. The law (2.1) then requires that J(x+th) has a polynomial expansion up to order < p with error o(|t|^p). The requirement on the regular part becomes stronger when λ becomes smaller. The rate condition is exchanged for this.
- (3.6) is an inequality along one sequence, at each datum of an open set. (2.1) is an asymptotic equality for all small t, at a set of positive measure. Neither implies the other. "Replaced by a weaker one" should read "replaced by a different one".
- If J becomes infinite, or jumps, on one side, then p > 0 fails. This case belongs to alternative (a) of Corollary 2.2.

### 2.4 Null on lines, shy, meagre
- Corollary 2.2 gives: B is null on every line parallel to h_n for the part B_n, with a **countable** list. Conditioning on the other coordinates gives one probability measure for all translates. So B is shy. The Nikodym obstruction ([Pr] 2.5) does not occur.
- *Shy to dense:* a shy set has empty interior. *Dense to residual* needs the good set to be a G_δ. It is one for Λ_R (Definition W), and for "J = ∞ almost everywhere" in the class-X problem. It is not known to be one for the per-direction Definition W′. There Theorem 1 gives density only.
- *Meagre and shy are independent.* A dense G_δ can be null, and a closed nowhere dense set can have positive measure on lines. So Theorem 1 does not turn a category statement into a measure statement, and Theorem 2 does not give a measure statement.
- *Data space.* Vacuum Cauchy data are not a linear space. "Shy" needs free data or a chart. For the contradiction with an open bad set 𝒪 this is not a problem: it is sufficient to have, inside 𝒪, a family with parameters (t₁,t₂,…) ∈ [−1,1]^ℕ such that at each member the law holds along at least one coordinate line. Then one coordinate has a set of positive measure on some line, and Theorem 1 is contradicted.
- *Relation to RELAX Theorem 3 (directional porosity).* That theorem allows one direction per datum without a list, but needs a margin c|t| in the data space. Theorem 1 needs the list and no margin. Neither contains the other.

### 2.5 The strongest statement that I would sign for B
> *Let X be a separable Fréchet space, (h_n) a sequence in X, (J_k) countably many real Borel functionals, and B ⊂ X Borel. Suppose that for each x ∈ B there are n, k with J_k(x+th_n) = P(t)+|t|^pΨ^±(log|t|)+o(|t|^p) as t → 0, p > 0, P a polynomial of degree < p, Ψ^± bounded, measurable, and periodic, and |t|^pΨ^± not equal to ct^p almost everywhere. Then B is shy, so it has empty interior. If X∖B is a G_δ, B is also meagre.*

(The selection of p, P, Δ, Ψ is measurable by the measurable selection theorem for analytic sets.)

**Closes / does not close (B), the removal of the sign and rate conditions: the implication closes, except for integer p with φ = ct^p; the removal as a fact on vacuum does not close, because no theorem derives the law from a growing mode.**

---

## 3. COMBINE Theorem 2 (category), as used in [TD2] step 10

| step | verdict | comment |
|---|---|---|
| 1, countably many attractors; chain components determined by them | **holds**, cited facts | also for semiflows on compact metric spaces |
| 2, Z_{F,j} closed | **holds**, given 3.1 | uses the closed graph of Γ and continuity of the germ at one *fixed* depth s₀ |
| 3, finite sets F₊, F₋ | **holds** | on the chain recurrent set, "not in A_k" equals "outside W(A_k)" |
| 4 | **holds after one word** | choose B̄_j inside the neighborhood of (x,p) in the graph where the germ is in ∩W(A_k). Otherwise another point of Γ(x)∩B̄_j can violate it |
| 5 | **holds** | ω(y,q) is chain recurrent, and lies in V by step 3 |
| the theorem | **holds**, given 3.1 | |

*What 3.1 contains for vacuum and what [TD2] assumes.*
1. Γ closed graph: M3(c). Continuous semiflow: M3(b).
2. **Not in M3, and not listed as assumed:** (i) the end points p of *different* data lie in one compact metric space; an end point is an ideal point, so this is a choice of parametrization; (ii) (y,q) ↦ rescaled germ at depth s₀ is continuous on the graph of Γ, in one gauge. [TD2] mentions (ii) as "not verified". It must be added to M3 as a part (d), or the implication T-W is incomplete.
3. **Step 6 of [TD2] uses M3(c) also.** COMBINE Proposition 5 needs a closed condition for "p is an end point". The dependence line "M2 → 5 → 6" must be "{M2, M3(c)(d)} → 6". The number of assumed lemmas does not change.
4. "One bound n" in step 6 must include the scale from which the bound holds: M2 gives a limsup, and Proposition 5 a supremum over s < s₀ with fixed s₀. The countable union over s₀ = 1/i repairs this.

*Genericity.* [TD2] defines generic as "exceptional set meagre". T-W uses Theorem 2 only, in category form, and concludes from "no open bad set" by the G_δ property of Definition W. T-W′ correctly adds M11, since its good set need not be a G_δ. T-S concludes meagreness through closed tests. **The use is consistent. [TD2] nowhere uses COMBINE Theorem 1**, so no statement on measure or shyness enters the top-down proofs, and the limits of Section 2 do not affect them.

---

## 4. Changes in TOP_DOWN_2.md

No assumed lemma returns: the window lemma (L8) stays off the list, and the table 4.2 does not change.

| line | present | change |
|---|---|---|
| 76 | Lemma 8 [PROJ] | [REV; REVIEW_TWO_LINKS], confirmed |
| 106, 116 | step 6 from M2 | from M2 and M3(c), (d) |
| 107, 110, 212 | setting of Theorem 2 | add M3(d): compact parametrization of end points and continuity of the germ map in one gauge |
| 110, 119, 536 | COMBINE Theorem 2 [PROJ] | abstract theorem [REV; REVIEW_TWO_LINKS]; its setting is assumed (M3) |
| 155 | covering step, one derivation | [REV; REVIEW_TWO_LINKS] |
| 165, 453, 511, 535 | arrival "not reviewed" | [REV SLAB_CAUCHY Section 2; REVIEW_TWO_LINKS], with the repairs of Section 1 |
| 251 | (Set) includes the bound on ∂_tg | delete this condition; allow r^{−1}log r for g−η |
| 351 | "with one part not reviewed" | reviewed |
| 387 | 5.1.5, not reviewed | reviewed after repairs; still conditional on the preprint, 𝒟_w only, u < u_f only |
| 388 | 5.1.5a, not reviewed | reviewed after repairs; still content only if settled data are not meagre |
| 512 | "the condition is necessary for the proof" | **false**; the condition is superfluous (Section 1.3) |

ESTABLISHED (proposals; not edited): 6.3, "not yet refereed" can be replaced by a reference to this report, and "is no restriction" by "is no restriction on the extension; that the geodesics end on u < u_f is one". 2.3, "sign and rate are not needed": add "given an exact law or a compact limit set; one exception at integer p".

## 5. Not checked
1. The proofs in [H], [MOT], [DL], and [F] (for [F] I rely on REVIEW_SLAB and read the statements and the proofs that are used here).
2. SLAB_CAUCHY 3.4(b), and 3.4(a) for boosted data beyond the outline: smallness in the same norm on the new slice.
3. The published statements on attractors of semiflows were not opened.
4. The scripts test Lemma 1 on Kerr and a 2+1 model of Lemma 2. No numerical check of the tensor expansion or of Lemma 6 was made.
5. No search for prior work on Theorem 1′. No claim of novelty.

**Implication:** two links that the top-down proofs named as unreviewed now have a second reading and hold after small repairs; the number of assumed lemmas does not decrease, and one lemma (M3) must state one more property.
**Verdict: good for the interior item near Kerr; neutral for the two conjectures.**
