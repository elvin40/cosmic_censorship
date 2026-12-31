# S1 in the conformal picture (2026-12-30)

One author, no second reader. Script: `s1_conformal/checks.py` (powers of r only, no proof).
Labels: **PROVED**; **PROVED, OUTLINE** (all steps stated, routine parts not written); **CITED** [R] = read at the source, [M] = from memory; **OPEN**.
Notation of S1_SCRI.md. x = 1/r. Hats are not used for unphysical fields: g is the unphysical metric, Θ the conformal factor (Θ = x near null infinity 𝓘), d = Θ⁻¹·Weyl the rescaled Weyl tensor, L the unphysical Schouten tensor. 𝓘 = {x = 0}. u* = end of regular 𝓘.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | The conformal method does **not** prove S1. It gives a continuation criterion | — |
| 0.2 | **Theorem A.** Suppose S1's hypothesis (no visible singular boundary point with compact trace) and u* < ∞. Then the rescaled Weyl tensor is unbounded near 𝓘 as u → u*. No bound on the connection, the news, or any derivative is needed | PROVED, OUTLINE (Section 4) |
| 0.3 | **Theorem B, stronger.** Under the same hypothesis there is a universal c > 0 such that: for every u₁ < u*, with d = u*−u₁, at arbitrarily large distances v there are outward-boosted observers (Lorentz factor ~(v/d)^{1/2}) that cross the strip u₁ < u < u* in proper time s ~ (vd)^{1/2} and measure curvature ≥ c/s² | PROVED, OUTLINE, given Theorem 2 of S1_SCRI.md (itself an outline) (Section 5) |
| 0.4 | In unphysical terms, 0.3 allows growth: \|d_n\| ≤ c·v^{3−n/2} with small c, n = 0…4, still implies extension | scaling, `checks.py` |
| 0.5 | The proposed mechanism "the coupling contains the factor Θ" is **incorrect as stated**: d enters the equation for L with the factor ∇Θ, which is not zero on 𝓘. A smaller true version holds: the news enters the evolution along 𝓘 only as x·(news) | PROVED (Section 3.1) |
| 0.6 | Thin-collar theorem without control of the inner side: **false** in double null form. With bounded inner data: true, and it is the known strip theorem | Section 3 |
| 0.7 | Compared with (6.1) of S1_SCRI.md: five angular derivatives of the shear are replaced by a pointwise bound of curvature without derivatives. The scaling is the same. The critical regularity question remains | Section 6 |

**Implication:** given the outlines, S1 is equivalent to a bound on curvature alone. A regular-looking failure, with bounded or slowly growing rescaled curvature, is excluded.
**Verdict: mixed.** Good: a clean criterion without derivatives. Bad: S1 stays open, and the obstacle is the same scale-critical one.

---

## 1. Prior work

| channel | found |
|---|---|
| Friedrich, CMP 107 (1986) [M] | hyperboloidal data: local existence up to and beyond 𝓘; global existence for small data. Forward citations on INSPIRE: 356 entries, filtered by title words. No large-data continuation criterion at 𝓘 found |
| **Hilditch–Valiente Kroon–Zhao 2104.14948** [R: introduction, Theorem 2, norms] | conformal equations, characteristic data on a cone that reaches 𝓘 and on an incoming cone. 𝓘 extends by ε. ε depends on norms of Γ, ∇Θ, L, d with up to **three** angular derivatives. This is the nearest result. It is the conformal form of Li–Zhu |
| Li–Zhu 1406.0048 [R in S1_SCRI.md] | physical version, ε depends on weighted norms |
| Forward citations: 2104.14948 (4), 1406.0048 (14), 2006.13757 (14), 1306.6204 (29), all titles read | no criterion in terms of curvature only |
| Interior breakdown criteria: Klainerman–Rodnianski 0801.1709, Wang 1004.2938, Parlongue 1004.4309, Shao 1008.1605 (titles, search extracts) | bounds on the second fundamental form and lapse in the interior. Their asymptotically flat versions concern slices to spatial infinity, not 𝓘 |
| Large data: Luk–Oh 2108.13379; 2502.11289 (title) | specific classes of data, not criteria |
| arXiv abstracts (5 queries): no relevant hit. Zenodo (2): nothing relevant. Web (3) | "Hexagon" and Physics Commons only through one web query. GitHub (2 queries): no result on this question |

I found no statement of Theorem A or B. Theorem A is a short consequence of known techniques, and an expert can regard it as expected. **No claim of novelty.**

---

## 2. Set-up

**2.1 Equations** (Friedrich; form of Paetz 1306.6204, (2.5)–(2.10) [R]; also (1a)–(1f) of 2104.14948 [R]).
- (2.1) ∇^a d_{abcd} = 0
- (2.2) ∇_cL_{db} − ∇_dL_{cb} = ∇_aΘ·d^a{}_{bcd}
- (2.3) ∇_a∇_bΘ = −ΘL_{ab} + s·g_{ab}, ∇_as = −L_{ab}∇^bΘ, 2Θs = |∇Θ|²
- (2.4) Riem[g] = Θd + g∧L (schematic).

In a frame e, the unknowns are (e, Γ, L, d, Θ, ∇Θ, s). The connection and L satisfy transport equations along a gauge vector. d satisfies a symmetric hyperbolic system A^a(e)∂_ad = Γ·d. Paetz's version is a system of wave equations for (g, L, d, Θ, s) with principal part □_g. All right sides are polynomials that are regular at Θ = 0.

**2.2 Region.** u ∈ [u₀,u*), 0 ≤ x ≤ x₀. The Minkowski metric is x⁻²(2du dx − x²du² + dσ²). So the unphysical metric 2du dx − x²du² + dσ² is smooth, 𝓘 is null, and **retarded time is an ordinary finite unphysical time**. The strip has unphysical size x₀ in one null direction, and u*−u₀ in the other.

**2.3 Data.** The data are those on C_{u₀} and on a late incoming cone T_{v₀}. By 8.1 of FULL_WCC_REDUCTION.md, S1's hypothesis makes every T_v regular up to and slightly beyond u*. For data in X_R (Kerr near spatial infinity) 𝓘 is smooth for early u, and C_{u₀} is smooth in x.

**2.4 Regularity classes.**
- *Smooth conformal data:* Kerr ends, or hyperboloidal data without logarithms (Andersson–Chruściel–Friedrich [M]). All of Section 4 applies.
- *Polyhomogeneous data* (Andersson–Chruściel [M]): in general d ~ log x. Then d is not bounded, and Theorem A does not apply. A version with logarithmic weights is likely, but I did not write it.
- *Weak decay* (Ψ₀, Ψ₁ without peeling). Theorem B does not need peeling. On C_{u₁} it needs only that the scaled norms of 5.1 tend to 0. For Ψ₀ this means Ψ₀ = o(r⁻²), with derivatives. This is far below peeling. The remaining restriction is the use of X_R in the results quoted from the other files.

---

## 3. The thin-collar statement

**3.1 Where Θ helps, and where it does not.**
- By (2.4), d enters the connection equations with the factor Θ.
- By (2.2), d enters the equation for L with the factor ∇Θ = n ≠ 0 on 𝓘. On 𝓘 this is ∂_u(news) = d(n,·,n,·). So the background is changed by an amount O(1) in a finite retarded time. **The Gronwall argument with a factor Θ alone does not exist.**
- *True substitute.* 𝓘 is free of shear. The unphysical shear of the incoming cones is x·(news), and its dependence on the news thus contains one factor x. The outgoing shear σ⁰ is not small on 𝓘, but it is a coefficient in the x-direction, which has length x₀. So each nonlinear coupling has either a factor x or an integral over x. The effective parameter is x₀·(size of the fields)², as in S1_SCRI.md, where the condition is v^{−1/2}N₅(v) small.

**3.2 Domain of dependence.** For the hyperboloid t = (a²+r²)^{1/2}, u = a²x/2 + O(x³). So data on the collar {x < ε} determine the solution near 𝓘 only for retarded time a²ε/2 + O(ε³). For a fixed retarded-time interval the inner side must be given.

**3.3 Proposition 1 (no unconditional version) [PROVED].** Fix the data on C_{u₀} ∩ {x ≤ ε} and T > 0. There are smooth vacuum characteristic data with these values on C_{u₀} for which T_{v₀}, starting at x = ε, has a focal point before u₀+T.
*Proof.* The shear χ̲̂ on T_{v₀} is free. Let a² be the area element along a generator, r₀ its initial scale, and T the affine length. If a > r₀/2 on [0,T/2], then a″ = −½|χ̲̂|²a gives −a′(T/2) ≥ ¼r₀∫|χ̲̂|². If ∫₀^{T/2}|χ̲̂|² ≥ 8/T, then −a′ ≥ 2r₀/T, and a reaches 0 before T. If a ≤ r₀/2 somewhere on [0,T/2], then by concavity a reaches 0 before T. ∎
So no ε that depends only on the norm of the initial collar is sufficient for this strip. (The proposition concerns the strip outside T_{v₀}. It does not say that 𝓘 ends.)

**3.4 Conditional version.** If a scale-invariant norm of T_{v₀} is small, the strip exists up to 𝓘: Theorem 1 of S1_SCRI.md. For arbitrary size D of the data on T_{x₀} the thickness that one obtains is ε(D). It reaches 𝓘 only if ε(D(x₀)) ≥ x₀. D(x₀) is finite for each x₀, by S1's hypothesis. **The term that is not controlled is D(x₀) as x₀ → 0.** This is 5.2 of S1_SCRI.md in other variables.

---

## 4. Theorem A: continuation criterion in the rescaled Weyl tensor

**Frame.** Newman–Unti gauge from 𝓘: Bondi cuts S_u with round metric, ℓ = the affine geodesic field normal to the cuts, r with the normalization ρ = −1/r + O(r⁻³), n normalized by ℓ·n = 1 with n → ∂_u. Put d_n := r^{5−n}Ψ_n, n = 0…4. These are the frame components of d.

**Theorem A [PROVED, OUTLINE].** Let x ∈ X_R, no visible singular boundary point with compact trace, u* < ∞. Then for every u₀ < u* and every x₀ > 0, for which the gauge exists on [u₀,u*) × [0,x₀],
 (4.1) **sup{ |d_n| : u₀ ≤ u < u*, 0 ≤ x ≤ x₀, n = 0…4 } = ∞.**
In the proof the gauge is shown to exist for small x₀ if d is bounded. So the statement is: *if d is bounded near 𝓘 up to u*, then 𝓘 extends smoothly beyond u*.*

*Proof.* Suppose |d| ≤ B. T := u*−u₀. D = size of the data on S_{u₀}.

1. **Fields on 𝓘.** They are ordinary differential equations in u, linear, and with only d as source. With signs and constants omitted:
 ∂_uσ⁰ = N, ∂_uN = d₄, ∂_u(ðN) = ð d₄, and ðN = d₃ on 𝓘.
 So |N| ≤ D+BT, |σ⁰| ≤ C(D+BT²). The other free function is ω⁰ = ð̄σ⁰. It needs no derivative of d, since ∂_uω⁰ = ð̄N ~ d₃. So |ω⁰| ≤ D+CBT.
2. **Fields in the strip.** In this gauge κ = ε = π = 0. The radial Newman–Penrose equations for (ρ,σ,τ,α,β,γ,λ,μ,ν) and for the frame are ordinary differential equations in x. They contain no angular derivatives. After removal of the powers of r, all coefficients are regular at x = 0 (`checks.py`, part 2). The sources are d₀,…,d₃. **d₄ does not occur.** The equations are quadratic, but the length x₀ is ours to choose. For x₀ ≤ c/(1+D+B(1+T²))^k, k fixed, the rescaled connection Γ and frame are bounded by C(D,B,T), and the exponential map has no focal point.
3. **Relation to M.**
 - The metric is Lipschitz close to 2du dx − x²du² + dσ², and n = ∂_u + O(x²)∂_x + O(x)∂_ω. An incoming null cone that starts at x = 1/v on C_{u₀} stays in x ≤ C/v up to u*.
 - The part of the strip outside this cone is a globally hyperbolic development of the data on C_{u₀} ∪ T_v. By uniqueness it embeds injectively in the maximal development.
 - For fixed x₁ > 0 and v large, {x ≥ x₁} lies inside T_v. Its points stay in a region of M with compact closure, by S1's hypothesis (Lemma 2 of TRAPPED_TO_SCRI.md). There all physical fields are smooth up to u*.
4. **Higher derivatives.** Let D^k be derivatives along the rescaled frame (∂_x, n, r·m), R = [u₀,u₁]×[0,x₀]×S², u₁ < u*.
 - *Commutation.* (2.1) gives ∇·(D^kd) = ΣD^jΓ·D^md, j+m ≤ k. No other field appears, since [e_a,e_b] = Γ·e.
 - *Energy.* Use the Bel–Robinson current of D^kd with a regular timelike field, a weight w(x) that is monotone, and a cutoff to x ≤ x₀. It controls the flux through C_u (all components except d₄), the flux through 𝓘 (all except d₀), and λ∫∫|D^kd₄|² with λ as large as we want. The boundary 𝓘 is null and gives a good sign.
 - *Terms with j = 0:* |Γ| ≤ C. The part with |D^kd₄|² is absorbed by λ. λ depends only on B, D, T, k. The rest is ∫du(flux through C_u).
 - *Terms with j ≥ 1:* Gagliardo–Nirenberg on R with d, Γ ∈ L^∞ gives ≤ δ‖d‖_{H^k(R)} + C_δ‖Γ‖_{H^k(R)} + C.
 - *Connection.* By steps 1 and 2, commuted, ‖Γ‖²_{H^k(R)} ≤ C(1 + ∫du[flux of D^k(d₀…d₃) through C_u + flux through 𝓘 ∩ {u′ ≤ u}]) + lower terms of the same tame type. Here it is essential that d₄ is only needed on 𝓘, where the flux contains it, and not in the radial equations.
 - *Cutoff region x ~ x₀.* D^kd is a smooth physical tensor in components, plus products with D^{≤k−1}Γ. These are bounded by induction on k.
 - *Gronwall in u₁.* So ‖(d,Γ)‖_{H^k(R)} is bounded uniformly for u₁ < u*, for every k. (Take u₁ ≥ u₀+δ. Then the constants on R are uniform.)
5. **Conclusion.** The unphysical fields extend smoothly to u = u*. The cone C_{u*} has finite norms, and T_{v} is regular beyond u*. The theorem of Li–Zhu, or 2104.14948, Theorem 2, extends 𝓘 beyond u*. This contradicts the definition of u*. ∎

**Remarks.**
- The criterion is for d in L^∞, not in C¹. The reason is that the principal part contains only the frame, and derivatives of the frame are Γ, which is an unknown.
- Converse: if 𝓘 extends smoothly beyond u*, d is bounded up to u*. So for these data, S1 is equivalent to: *u* < ∞ implies a visible singular boundary point with compact trace, or d is bounded near 𝓘*. The second case is then impossible.
- The answer to the question "can d blow up at a point of 𝓘 with a regular interior?" is: this is exactly the open case. (2.1) is linear in d for a given background, but the background is changed by d at order one through ∇Θ.

**First points for a second reader:** the tame estimate for Γ (the terms with d₄ on 𝓘), and Gagliardo–Nirenberg in frames with Γ only bounded.

---

## 5. Theorem B: a scale-invariant criterion

**5.1 Cells.** In this section d without index is the length d = u*−u₁, and d_n are the rescaled Weyl components. Fix u₁ < u*, a universal small ε₀, and put
 λ = (ε₀v/d)^{1/2}, s = v/λ = (vd/ε₀)^{1/2}, u′ = λ(u−u₁)/s ∈ [0,ε₀), v′ = v/(λs).
The cell at (v,ω₀) has angular radius ~(d/v)^{1/2}. In units of s it has size ~1. The unit vector T = λ⁻¹∂_u + λ∂_v at the cell on C_{u₁} is an outward-boosted observer. Let T also denote its geodesic extension.

**(H_c)** *There is V such that for all v ≥ V and all ω₀, |Riem|_T ≤ c·s⁻² in the cell, on the geodesics with tangent T that start from the cell on C_{u₁}, up to u = u*.*

**Theorem B [PROVED, OUTLINE, from Theorem 2 of S1_SCRI.md].** There is a universal c > 0. Let x ∈ X_R, no visible singular boundary point with compact trace. If (H_c) holds for one u₁ < u*, then 𝓘 extends beyond u*.
Equivalently: **a failure of S1 needs, for every u₁ < u*, cells at arbitrarily large v with |Riem|_T·s² > c.**

*Proof.* Let K(v) be the supremum over ω₀ of the scaled norm of T_v ∩ cell: curvature flux with 5 derivatives, and the shear.
1. K(v) < ∞ for each v, since T_v is regular up to u*.
2. *Geometry of a cell.* In the Gaussian gauge of T, the connection satisfies ∂_tΓ = Γ² + Riem. The initial values on C_{u₁} tend to 0 as v → ∞ (step 2 of the proof of Theorem 2, S1_SCRI.md). So |Γ| ≤ Cc on the cell, in units of s.
3. *Tame estimate.* The vacuum equations give ∇·(∇^kRiem) = Σ∇^iRiem*∇^{k−i−1}Riem. With |Riem| ≤ c, each error is ≤ C·c·‖∇^{≤k}Riem‖. So the estimate is **linear in the high norm**, with the small factor c. The size of K does not enter.
4. *Linear decay from v to Mv.* Use the weighted energies of S1_SCRI.md 2.3 (weights r⁴ for β, (ρ,σ), and r² for (ρ,σ), β̲), and the unweighted flux for α̲, for the linear equation. After change to the cell at Mv:
 - a component with a regular limit at 𝓘 is multiplied by s²λ^{2−n}·M^{n−5}, so by M^{−3+n/2} ≤ M⁻¹;
 - the L² average over a patch that is smaller by the factor M costs at most M^{1/2};
 - angular derivatives have a further factor M^{−1/2} each. Derivatives in u′ and v′ have no loss.
 So the linear part is ≤ C₀M^{−1/2}K(v), with C₀ independent of M. The dependence domain of the cell at Mv on T_v has angular radius ≤ C(d/v)^{1/2}, so it is covered by a fixed number of cells.
5. *Iteration.* K(Mv) ≤ (C₀M^{−1/2} + C(M)c)·K(v) + q(v), where q(v) → 0 comes from C_{u₁}. Fix M with C₀M^{−1/2} ≤ ¼. Then choose c with C(M)c ≤ ¼. So K(M^jv) → 0.
6. *End.* ∇₃χ̲̂ = −α̲ + (terms with the factor Γ). So the scaled norm of Ξ with five derivatives tends to 0 in every patch along v = M^jV. Both alternatives of (3.1) in S1_SCRI.md then fail for large j. By Theorem 2 there, 𝓘 extends. ∎

**5.2 Meaning.**
- In terms of the rescaled Weyl tensor, the condition is |d_n| ≤ c·v^{3−n/2} (d fixed). So d₄ can grow like c·v, and d₀ like c·v³. **Hence bounded or slowly growing rescaled curvature is harmless.** Theorem A is contained in this up to the comparison of frames.
- Curvature × (proper time)² is the scale-invariant pointwise quantity. So a failure of S1 looks, for the boosted observers, like an ordinary strong-curvature event in the interior. It occurs at every late scale, farther and farther out.
- *The new step* is that smallness of a pointwise quantity controls all derivatives. The reason is linear dispersion toward 𝓘: a factor M^{−1/2} for each step, which beats the tame constant. S1_SCRI.md needed five derivatives of the shear for the same conclusion.

**First points for a second reader:** step 4 (the hierarchy in patches, with one more use of cutoffs), and step 2 at the edge between neighboring cells.

---

## 6. Comparison and what remains

**6.1 Does the conformal method close (6.1) of S1_SCRI.md?** No. It replaces it by a weaker requirement:
 (6.1′) *For smooth vacuum data with u* < ∞ and no visible singular boundary point with compact trace, there is u₁ < u* such that |Riem|_T·s² ≤ c in all cells with v large.* **OPEN.**

| | S1_SCRI.md (3.1) | here |
|---|---|---|
| quantity | shear on one cone T_v | curvature in the strip |
| derivatives of the shear | 5 angular | 1, no angular |
| where it must be small | one cone, for arbitrarily large v | all cells with v ≥ V |
| scaling | critical | critical |

The two criteria are not comparable word for word, because of the third row.

**6.2 What is not available.** The known quantities at 𝓘 are Bondi energy and its loss. In a cell they control the scaled L² norm of Ξ only up to v^{−1/2}·M_B^{1/2}. So the energy in a cell tends to 0 at 𝓘, for each u₂ < u*. For finite v and u up to u* this is not proved (S1_SCRI.md 3.2). By CRITICAL_REG.md, Prop. 1, small energy does not bound curvature. A proof of (6.1′) needs the vacuum estimate that is called (Q₂) or (T\*) there.

**6.3 What the conformal picture adds.** It shows that no difficulty comes from infinity itself (decay, logarithms, infinite length). For smooth conformal data, 𝓘 is an ordinary null hypersurface. All the difficulty is large-data regularity, at one point or more points of {u = u*} on 𝓘.

**6.4 A next step.** Take cells with |Riem|_T·s² ≥ c at almost maximal curvature, and rescale by the curvature. If the volume does not collapse, a limit is a nonflat vacuum solution with bounded curvature and zero scaled energy at larger scales. To exclude such limits is the analog of a rigidity theorem. I did not carry this out. Bounded curvature gives compactness, but not smallness of energy at the new scale, so the limit is not excluded by 6.2.

---

## 7. Controls

| example | d near 𝓘 | (H_c) | result |
|---|---|---|---|
| Minkowski | 0 | holds | u* = ∞, consistent |
| Kerr | bounded on every finite u-interval | Riem ~ M/v³, Lorentz factor² ~ v/d, so \|Riem\|_T s² = O(v⁻²) for the regular part | u* = ∞, consistent |
| Photon rocket (S1_SCRI.md, Section 4) | unbounded: in the body the rest-frame curvature is ~m₀/R₀³, independent of τ, and r³\|Ψ₂\| ~ e^{3n} | violated: curvature·s² ~ v at fixed d | u* < ∞, no singularity; consistent with the criterion |

**Where the rocket leaves the argument.** The criteria are statements "bounded curvature implies extension". The rocket has unbounded d, so it does not contradict them. It leaves at two points:
- Equation (2.1) becomes ∇^ad_{abcd} = Θ⁻¹J_{bcd}, with J from derivatives of the energy tensor. J is not controlled by d. So steps 4 (Theorem A) and 3 (Theorem B) use vacuum.
- More important: the step that is **missing**, a bound of d from S1's hypothesis, is false for this matter. So any proof of (6.1′) must use the vacuum equations. The two theorems do not pass this test for S1. They only show where it must be passed.

---

## 8. Hostile pass
- 8.1 Theorem B depends on Theorem 2 of S1_SCRI.md, which is an outline with no second reader. If that theorem fails, only Theorem A remains.
- 8.2 Theorem A uses Bondi cuts with round metric. The gauge exists for u < u*, by the definition of the regular segment for data in X_R. I did not check the passage from their double null gauge in detail.
- 8.3 `checks.py` tests powers of r. It does not test signs or coefficients of the Newman–Penrose equations.
- 8.4 Friedrich 1986 and the polyhomogeneous results are quoted from memory.
- 8.5 A reader can say that Theorem A only moves the problem: "no blow-up if no blow-up of curvature". This is correct. Its content is that no other quantity (news, shear, their derivatives, focal points of the gauge) can fail first.

**Plain meaning.** If infinity is moved to a finite place, it becomes an ordinary boundary. The solution can then stop there only if the rescaled curvature becomes infinite. In fact it must grow at a definite fast rate, so that observers who move outward almost with the speed of light meet strong gravity at all late distances. Whether pure gravity can do this remains open.
