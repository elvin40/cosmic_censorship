# Weak censorship in topologies of low differentiability (2027-01-01)

**Link to WCC/SCC:** the external papers claim an open set of smooth vacuum data with incomplete null infinity, open only at high Sobolev order. The corrected weak censorship statement LR(j) says: smooth data with complete future null infinity are dense in H^j×H^{j−1}, j low. It is the vacuum analog of the campaign's reviewed scalar theorem. This file finds the threshold order and proves what it can. Strong censorship is not treated.

**Result:** does not close LR(j) up to the expected threshold. It closes the lowest range.
1. **LR(j) holds for every j < 1/2 (Theorem 1, proved here, not reviewed).** The good data are slices of Minkowski space. The proof does not use the collapse, and it approximates *every* pair (h,k), with or without constraints. Given the external claim, the bad data are dense there too (Corollary 2). So this range does not distinguish good data from bad data.
2. **For every j < 3/2, smooth data whose development contains a strictly trapped sphere are dense (Theorem 3, proved here from cited gluing theorems).** So no set of data without trapped surfaces is open at such an order.
3. **For 1/2 ≤ j < j_c the statement is open.** j_c = ½+1/κ_\* is the linear threshold of the external solutions, and j_c > 952. Three named nonlinear steps are missing (Section 6).

**Implication:** the critical order of LR lies between 1/2 and the order J of the external theorem. "A trapped surface forms after a small rough change" is now established for j < 3/2. "Null infinity then becomes complete" is not. The low range j < 1/2 is true for a reason without physical content, so a useful statement needs j ≥ 1.

**Verdict: good** for the trapping half below order 3/2 and for the location of the trivial range. **Neutral** for the corrected conjecture, whose main range stays open.

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (source, number, compared with the use), **EXTERNAL** (read in the external papers; file and number; claimed there), **PROJECT** (campaign file), **INFERENCE**, **CLAIMED** (reduction without review), **OPEN**.
Checks: `low_regularity_wcc/check.py`, `check.log` (floating point, no error bounds).
[II] to [VI] = "Vacuum gravitational collapse II–VI", openai/math, commit a2bbc6fd79, `build/main.tex`. Theorem numbers were computed from the source counters. [CW] = CORRECTED_WCC_STATEMENTS, [RD] = RATE_DICHOTOMY, [SW] = SCALAR_WCC.

---

## 1. Regularity in the external papers

| item | content | source |
|---|---|---|
| linear rate at order j | essential radius over one echo: exp(P[1−(j−½)κ_min]). Decay if and only if j > j_c = ½+1/κ_min, for 1 ≤ j ≤ J | EXTERNAL [V] Proposition 87.1 |
| meaning of κ | κ_\* = mean loss of log frequency on the marked null ray. κ_min = κ_\* = 2−4/ν, so j_c = (ν−1)/(ν−2) | EXTERNAL [V] Proposition 86.2, proof of 87.1 |
| same law for the wave equation | r_ess = exp((s−j)κL), s = ½+1/κ | EXTERNAL [III] Theorem 29.1, Corollary 29.2 (through [RD]) |
| size of κ | 0 < κ < 10^{−3}, all mean rates within 5% of κ | EXTERNAL [V] Section 3.2 |
| so | j_c > ½+1/(1.05·10^{−3}) = 952.9 | INFERENCE, arithmetic |
| choice of κ for given J | \|½+1/κ−0.8J\| < 0.01, so j_c ≈ 0.8J | EXTERNAL [V] Theorem 3.1 (ii) |
| nonlinear stability | the ball of data is open at the *same* order J, "for every sufficiently large integer J" | EXTERNAL [V] Theorem 3.1 (i) |
| data on ℝ³ | order 1000 at the end, order j "sufficiently high" in a ball | EXTERNAL [VI] Theorem 10.1, through [CW] |
| below j_c | every smooth perturbation still decays. A residual set of rough pairs has subsequences of growth | EXTERNAL [V] Corollary 87.2 |
| instability | "We infer no instability among vacuum constraint data" | EXTERNAL [V] Section 1 |

- **Threshold.** s\* = j_c = ½+1/κ_\* for each external solution. A perturbation at order j < j_c can grow by e^{(1−(j−½)κ_\*)τ}.
- **Smallest order with an open set.** The papers give no value. They need J > j_c, so J ≥ 953. Nonlinear stability is stated at J only, not at each order between j_c and J.
- κ_\* < 1 gives j_c > 3/2 for every limit set of this type. [INFERENCE]
- On constraint data the same linear growth is a PROJECT result (REVIEW_CLAIMED 2.4), if its hypotheses hold for this background. They were not checked.

---

## 2. The conjecture and its exact form

### 2.1 Statement
X = smooth vacuum data on ℝ³ in the Smooth AF class of [V]. Norm: ‖h−δ‖_{H^j_{−1/2}}+‖k‖_{H^{j−1}_{−3/2}}. The subscript follows [V]: the norm sums R^{−2ℓ}‖f(R·)‖²_{H^j} over dyadic annuli. Negative orders on a domain are restriction norms. "Complete" = infinite Bondi time on each generator of 𝓘⁺.

> **LR(j).** *Every d ∈ X is a limit, in this norm, of data in X with complete 𝓘⁺.*

LR(j) implies LR(j′) for j′ ≤ j. Put j_\* = sup{j : LR(j)}. The external claim gives j_\* ≤ J. Theorem 1 gives j_\* ≥ 1/2.

> **Conjecture.** *j_\* = inf j_c(S), over the compact unenclosed limit sets S without growing smooth mode ([RD] 4.4). In particular j_\* ≥ 3/2, and each datum of the external open set of order J is such a limit for j < j_c ≈ 0.8J.* [OPEN for j ≥ 1/2]

### 2.2 Weights
- The weight −1/2 permits h−δ = O(r^{−1}). The ADM mass is not continuous in this norm. Theorem 1 uses this: its approximating data have mass zero.
- In the finer norm of [V] (weights −3/2, −5/2, mass split off) Theorem 1 is **not** proved. Theorem 3 holds there, since the end does not change.

### 2.3 Dense or residual
**Proposition 0 [PROVED HERE].** *X with the topology of order j is meagre in itself. So "residual in X" has no content for a topology of finite order.*
*Proof.* X is the union of the sets B_n = {‖·‖_{j+1} ≤ n}, which are closed at order j. Let d ∈ B_n be nonflat or flat, and choose a small smooth diffeomorphism ψ_λ = x+λ^{−j−3/2}χ(x)cos(λx₁)e on a ball. Then ψ_λ^\*d−d has size λ^{−1/2} at order j, and size λ^{1/2} at order j+1, for suitable e. The pullback solves the constraints. So B_n has no interior. ∎

| range | correct claim | reason |
|---|---|---|
| j < 2 | dense | no general development for data of order j |
| 2 ≤ j < j_\* | dense; residual is a meaningful further claim | space 𝒴_j = closure of X in H^j×H^{j−1}, a complete metric space. Local solutions exist at j = 2 by the bounded L² curvature theorem (CITED arXiv:1204.1767, abstract) |

- The Baire argument of TOPOLOGICAL_TOOLS Theorem A runs in the smooth Fréchet space. It needs a growing *smooth* mode. The external solutions claim to have none, so it does not apply.
- The scalar theorem ([SW] Theorem 3) has the right pattern: density by explicit rough perturbations, then P_R closed in the closure space 𝒴_β. In vacuum one must show that bad sets with bounded parameters are closed in 𝒴_j. **OPEN.**

---

## 3. Theorem 1: the range j < 1/2

> **Theorem 1 [PROVED HERE].** *Let j < 1/2. Let (h,k) be smooth on ℝ³, h a metric, with h−δ ∈ H^1_{−1/2}, k ∈ L²_{−3/2}. No constraint is assumed. Then there are smooth spacelike Cauchy hypersurfaces Σ_n of Minkowski space, parametrized by ℝ³ and equal to a flat plane outside a compact set, whose induced data converge to (h,k) in H^j_{−1/2}×H^{j−1}_{−3/2}. So LR(j) holds.*

The induced data are smooth vacuum data in X. Their maximal development is Minkowski space, so 𝓘⁺ is complete. It remains to construct Σ_n. We may assume 0 ≤ j < 1/2.

### 3.1 Cutoff
Replace (h,k) by (δ+χ(r/R)(h−δ), χ(r/R)k). The error is a tail of a convergent sum. So h = δ and k = 0 for r ≥ R.

### 3.2 A longer flat metric
Choose Λ′ with h < Λ′²δ. Put ψ(x) = x+F(r)x/r, with:
- F = (Λ′−1)r for r ≤ 2R;
- F strictly increasing up to r = 1.5R′, with total further increase at most 1 and derivatives of the order of those of −R/r;
- F decreases to 0 at r = 4R′, with \|F′\| ≤ C/R′ there.

ψ is a diffeomorphism. G = ψ^\*δ−h is positive definite for r ≤ 1.5R′. Let χ₁ be a cutoff, 1 for r ≤ R′, 0 near r ≥ 1.5R′. Put h̃ = ψ^\*δ−χ₁²G. Then h̃−h = (1−χ₁²)(ψ^\*δ−h) has size C/ρ on the annulus r ~ ρ ∈ [R′,4R′], with C independent of R′. Its weighted norm squared is at most Cρ·ρ^{−2} ~ 1/R′ → 0.
By Nash's decomposition χ₁²G = Σ_{l≤L}a_l²ν_l⊗ν_l, with constant covectors ν_l and a_l smooth, compactly supported. Each partial difference ψ^\*δ−Σ_{l≤m}a_l²ν_l² is at least (1−χ₁²)ψ^\*δ+χ₁²h, so it is positive definite.

### 3.3 One corrugation step
Let X: ℝ³ → ℝ^{3,1} be a smooth spacelike immersion with metric p, and let p−a²ν⊗ν be positive definite. Let n = \|ν\|_p, let e be the unit tangent vector with e^♭ = ν/n, and N the unit normal, ⟨N,N⟩ = −1. Put r₀ = (n^{−2}−a²)^{½}, θ = α(x)cos φ with I₀(α) = 1/(nr₀), and
 ∂_φΓ₁ = r₀cosh θ−1/n, ∂_φΓ₂ = r₀sinh θ, X_λ = X+λ^{−1}(Γ₁(x,λν·x)e+Γ₂(x,λν·x)N).
- Both derivatives have mean zero, so Γ₁, Γ₂ are periodic. α is a smooth multiple of a, since 1/(nr₀) = (1−a²n²)^{−½}.
- The metric of X_λ is p+[(1/n+Γ₁′)²−n^{−2}−Γ₂′²]ν²+O(1/λ) = p−a²ν²+λ^{−1}E(x,λν·x;λ), E bounded with derivatives.
- The error has size λ^{−1} in L^∞ and O(1) in H¹. So it is O(λ^{j−1}) in H^j, and it tends to 0 for j < 1. [check.py, parts 1 and 2]

Start with X = (ψ,0), and apply L steps with λ₁ ≪ λ₂ ≪ … . The result is a smooth hypersurface X₁ with metric p₁, ‖p₁−h̃‖_{H^j} as small as desired. Its second fundamental form K₁ is smooth and compactly supported, and it can be very large. X₁ is now **fixed**.

### 3.4 Correction of the second fundamental form
Put b = k−K₁, smooth with compact support. Use K_{ij} = ⟨∂_iN,∂_jX⟩.

**Lemma [PROVED HERE].** *There are hypersurfaces X₁+vN with metric p′ and second fundamental form K′ such that p′−p₁ → 0 in H^j and K′−K₁−b → 0 in H^{j−1}, for 0 ≤ j < 1/2.*
*Proof.*
1. *Formula.* For small v, the normal of X₁+vN gives K′ = c∂_i∂_jv+S(x,v,dv), S(x,0,0) = K₁, S smooth, c = (1−\|dv\|²_{p₁})^{−½}+O(v).
2. *Profiles.* For f ∈ C_c^∞(ℝ³) with \|∇f\| ≤ ρ₀ < 1 let Q[f] = ∫∇²f(1−\|∇f\|²)^{−½}dy. Then:
 - Q is additive for disjoint supports, Q[−f] = −Q[f], and f_μ = μf(·/μ) gives Q[f_μ] = μ²Q[f]. So the values Q[f] form a linear space V of symmetric matrices. V is invariant under rotations, hence V is 0, ℝδ, the trace-free matrices, or all.
 - The leading term of Q[εf] is ½ε³∫\|∇f\|²∇²f. For radial f its trace is (8π/3)ε³∫rf′³dr ≠ 0 if f is monotone. So V contains a multiple of δ.
 - For f = F((y₁/α,y₂,y₃)), F radial, α → ∞, the entry 11 is O(ε³/α). The entry 22 is ε³α(π/3)∫dz₁∫(∂_ρF)³dρ+O(ε³/α), ρ = radius in the (y₂,y₃) plane, which is not 0. So V contains a matrix that is not a multiple of δ. Hence V is the full space. [check.py, part 3]
 - Write each coefficient as a difference of two numbers in [1,3]. Then a ball of values q₀ is reached by profiles with uniform bounds on all derivatives. For a general metric p₁(x_i) use a linear change of y.
3. *Bumps.* Take a lattice {x_i} with spacing d = Aλ^{−2/3}, A fixed and small, and v = Σ_iλ^{−1}f_i(λ(x−x_i)), with Q[f_i] = A³b(x_i) in the metric p₁(x_i). The bumps are disjoint, since λd → ∞. They cover a volume fraction C/λ. Also \|v\| ≤ C/λ, \|dv\| ≤ ρ₀.
4. *Metric.* p′−p₁ is bounded, supported on volume C/λ, with derivative O(λ). So its H^j norm is O(λ^{j−½}).
5. *Lower terms.* S−K₁, and the error from replacing c by its value at x_i with v = 0, are O(1) on volume C/λ. They are O(λ^{−½}) in L².
6. *Main term.* M = Σ_iλm_i(λ(x−x_i)), ∫M over the cell of x_i equals d³b(x_i). Let M̄ = b(x_i) on this cell, so ‖M̄−b‖_{L²} = O(d). For φ ∈ H^{1−j}, with cell means φ̄, ⟨M−M̄,φ⟩ = Σ_i∫(M−M̄)(φ−φ̄). By the scale-invariant Poincaré–Sobolev inequality with q = 6/(1+2j), the M part is at most
 Cλ^{1−3/q′}Σ_i[φ]_{H^{1−j}(cell i)} ≤ Cλ^{j−3/2}d^{−3/2}[φ] = Cλ^{j−1/2}[φ].
 The M̄ part is at most Cd^{1−j}[φ]. Both tend to 0. [check.py, part 4: computed exponents −0.48, −0.24, −0.10 for j = 0, ¼, 0.4] ∎

### 3.5 Cauchy property
The final map X′ is a smooth spacelike immersion equal to (x,0) outside a compact set. Its projection to ℝ³ is a proper local diffeomorphism, hence a diffeomorphism. So the image is a graph t = u(y), u compactly supported, \|∇u\| < 1. By compactness sup\|∇u\| < 1. Such a graph is a Cauchy hypersurface. ∎

### 3.6 Consequences
> **Corollary 2 [PROVED HERE, conditional on the external claim].** *For j < 1/2 the data with incomplete 𝓘⁺ are also dense in X in this norm.*
> *Proof.* Take a bad datum with an exact Schwarzschild end (EXTERNAL [I] Theorem 6.2 (2); I assume a static slice there). Scale it to mass μm. In the plane part of the hypersurface of Theorem 1, at distance 8R′ from the center, remove a ball of radius Cμ and put in this datum. The graph t = u(y) lies in the domain of dependence of the Schwarzschild end, because \|u\| is less than the distance to the edge of its support. So it is a Cauchy hypersurface of the scaled bad development. As μ → 0 its data converge smoothly away from the ball. The ball costs Cμ^{3/2−j}, and the tail μm/r costs Cμ. ∎

- **Meaning.** At j < 1/2 the constraints do not survive limits. Small hypersurface wrinkles reproduce every (h,k). The result says nothing on gravitational collapse.
- **Where this method stops.** Let j ≥ 1, h_n → h in H¹_loc with uniform bounds C^{−1}δ ≤ h_n ≤ Cδ, and k_n → k in L²_loc. If the (h_n,k_n) are data of Minkowski slices, so is (h,k): in the Gauss and Codazzi equations the second derivatives are linear, and the quadratic terms converge in L¹. The vacuum constraints pass to the limit in the same way. [PROVED HERE] So for j ≥ 1 good data near a bad datum must contain real dynamics. The range ½ ≤ j < 1 is undecided for this method.
- **Earlier work.** Nash–Kuiper theorems for spacelike hypersurfaces exist (arXiv:2407.19333 and arXiv:1508.00435; seen in a search summary, not opened). The metric part, 3.3, is of this type. Two searches found no statement on pairs (h,k) or on the constraints. No claim of novelty.

---

## 4. Theorem 3: trapped spheres for j < 3/2

> **Theorem 3 [PROVED HERE from the cited inputs].** *Let j < 3/2, let d ∈ X, and let p be a point such that d has no KIDs (Killing initial data) on a neighborhood U of p. Then there are d_ε ∈ X with d_ε = d outside U, d_ε → d in H^j×H^{j−1}, and a closed strictly future-trapped surface in the development of each d_ε. Since data without local KIDs are generic, data with trapped surfaces in the development are dense at order j.*

*Inputs, compared with the use.*
| input | content | comparison |
|---|---|---|
| Li–Yu, arXiv:1207.3164, Main Theorem | complete vacuum data on ℝ³, a Minkowski slice inside, a Kerr slice outside, whose development contains a trapped surface | used as the small datum d̂ |
| Hintz, arXiv:2210.13960, Theorems 1.1, 1.2, and the detailed version | gluing of ε-rescaled asymptotically flat data at a point without local KIDs. The removed set may be empty. The result equals d outside U. In rescaled coordinates it *equals* d̂ on a fixed ball of any chosen radius R̂₀ | the exact Kerr end has the needed expansions |
| Beig–Chruściel–Schoen, gr-qc/0403042 | generic asymptotically flat vacuum data have no local Killing vectors | abstract read; the topology there was not compared in detail |

*Proof.*
1. Let S be the trapped surface of d̂. J⁻(S)∩Σ is compact. Choose R̂₀ so that the rescaled ball contains it. Then the development of d_ε contains a scaled copy of S.
2. By the expansions of the theorem, on the annulus \|x\| ~ ρ, ε ≤ ρ ≤ 1, the difference h_ε−h is O((ε/ρ)^a) with scaled derivatives, for a fixed a ∈ (½,1), and k_ε−k is O(ρ^{−1}(ε/ρ)^a). [INFERENCE from the stated joint regularity]
3. Sum over dyadic annuli: ‖h_ε−h‖_{H^1} ≤ Cε^{½}, ‖h_ε−h‖_{H^2} ≤ Cε^{−½}. Interpolation gives Cε^{3/2−j} for 1 ≤ j < 3/2. The same holds for k at order j−1. ∎

**Consequences.**
- EXTERNAL [V] Theorem B (1) and [VI] Theorem 10.1 assert "no closed weakly future-trapped surface" on their open sets. By Theorem 3 this property holds on no nonempty set that is open at an order j < 3/2. So their sets cannot be open there in the form stated. [PROVED HERE]
- This agrees with An–Luk, arXiv:1409.6270, Theorem 1.2 and the text after it: trapping data that are small in H^s for each s < 3/2. Their setting has an incoming Minkowski cone.
- **It is not LR(j).** The small black hole can sit far from the singular end. EXTERNAL [VI] Theorem 21.8 has trapped spheres and incomplete null infinity together.

---

## 5. The perturbation that should remove the singular end

### 5.1 Order j < 3/2: a small black hole on the singular observer
EXTERNAL [V] Proposition 4.2 gives freely falling observers that end at the singular end. Put the small black hole of Theorem 3 on one of them.

> **Proposition 4 [PROVED HERE from EXTERNAL [V] (4.1), Proposition 4.2].** *Let a body of rest mass μ follow such an observer, without reaction on the metric. At logarithmic time τ the local scale is s = e^{−τ}, and the energy E of the body for the slices satisfies, up to bounded factors on the periodic model,*
>  E/s ≍ μe^{(2−κ_\*)τ} ≍ μ/ρ, *ρ = remaining proper time. So E ≍ s at the scale s_c = μ^{1/(2−κ_\*)}, which is much larger than μ.*
> *Proof.* The Lorentz factor is e^τ\|p\| with \|p\| ≍ e^{−κ_\*τ}. Also dρ/dτ ≍ −e^{−2τ}/\|p\|. ∎

- So a hole of any small mass becomes dominant before the end. The growth does not depend on j. Its cost is μ^{3/2−j}.
- The exponent 2−κ_\* is twice the rate 1−κ_\*/2 at j = 1. So the hole and a wave packet at the energy order grow equally. [check.py, part 5]
- CITED: Hintz, arXiv:2408.06715 (abstract) and arXiv:2306.07409, Theorem 1.1. On each precompact set of the original development there is a true vacuum solution with a hole of mass ε on the given timelike geodesic. *Comparison:* this covers every fixed τ as ε → 0. The use needs τ up to (log 1/ε)/(2−κ_\*), which tends to infinity. **Not covered.**

### 5.2 Order 3/2 ≤ j < j_c: a short pulse on the marked ray
For j ≥ 3/2 a small black hole costs a fixed amount or more, so another perturbation is needed.
- Choose at depth T a pulse of energy s, width s/N, and fixed angular width around the marked ray. In the linear theory it comes from initial data of size
 (5.1) N^{j−1}e^{−(1−(j−½)κ_\*)T}, up to constants.
 This tends to 0 as T → ∞, for fixed N, if and only if j < j_c. [INFERENCE from EXTERNAL [V] 87.1]
- Nearby rays leave the marked ray in forward time. So the initial pulse must be very narrow in angle, and only its part near the ray is used.

### 5.3 Formation of a trapped surface
| theorem | hypothesis | comparison with the use |
|---|---|---|
| Christodoulou, arXiv:0805.3880 (abstract; theorem as quoted in the next two papers) | lower bound for the pulse in *every* direction, incoming Minkowski cone | fails: the pulse is near one generator |
| Klainerman–Rodnianski, arXiv:0912.5097 (abstract) | larger class of pulses | the same lower bound problem |
| **Klainerman–Luk–Rodnianski, arXiv:1302.5951, "Main theorem" and its quantitative form** | lower bound M_\* only in an angular ball of radius ε, smooth short pulse, incoming cone Minkowskian or with its conditions MA1–MA4 | **fits the direction.** Center the cone at a regular point near the marked ray. Take its radius r₀ so small that the cone is nearly flat, then take the pulse strength so large that r₀·∫\|χ̂\|² ≥ M_\*, then N large |
| An–Luk, arXiv:1409.6270, Theorem 1.2 | scale-critical size, lower bound in every direction | needed only for weaker pulses. They write that the combination with one direction is not done |
| An, arXiv:2401.02003, Theorems 1.1 to 1.3 | Einstein–scalar; background = Christodoulou's symmetric naked singularity; perturbation on a cone *through the singular end*, of bounded variation or C⁰, in an angular ball | the closest analog: an anisotropic perturbation hides the end, for each small cone label. It uses the exact blueshift of a symmetric background. The external background is not symmetric and is known only by its periodic model |

So a pulse that arrives as in (5.1) with sufficient strength gives a trapped surface. [CLAIMED] That the nonlinear solution delivers such a pulse is step 1 of Section 6.

### 5.4 From a trapped surface to complete null infinity
In the scalar model one trapped sphere suffices (reviewed, REVIEW_SCALAR_WCC 3.6). In vacuum it does not ([VI] Theorem 21.8). One needs in addition:
1. **Enclosure.** Every future-incomplete causal geodesic from Σ enters J⁺ of the trapped region. In 21.8 exactly this fails: the visible end lies outside the trapped balls.
2. **Exterior.** The region outside has infinite Bondi time. Given enclosure, this is statement EX of [CW] 6.4, which is open.

---

## 6. The missing steps

> **Proposition 5 [CLAIMED; a reduction].** *Let d be a datum of the external open set, and let j < j_c. Suppose that there are d_n → d in H^j×H^{j−1}, smooth, with:*
> - ***(1) Delivery.*** *At some depth T_n the development of d_n is close to the model outside a narrow set, and it contains a pulse (or a small black hole) with E/s ≥ A_0, where A_0 depends on the model only.*
> - ***(2) Enclosure.*** *A trapped surface forms, and each future-incomplete causal geodesic from Σ enters its causal future.*
> - ***(3) Exterior stability.*** *The exterior of this region, which contains the radiation of all larger scales, has complete 𝓘⁺.*
>
> *Then d is a limit of good data at order j. If this holds for each d in a dense subset of the bad data, LR(j) holds.*

| step | 1/2 ≤ j < 3/2 | 3/2 ≤ j < j_c | available | missing |
|---|---|---|---|---|
| small initial data | **done** (Theorem 3) | linear only | 5.2 | constraint data with one pulse and negligible other parts |
| (1) delivery | fixed depth: cited | open | Hintz for fixed depth; [V] for smooth perturbations of order J | control for a time ~ log(1/size). The perturbation is small in energy and large in H^J. The sum of energies is geometric, so the difficulty is high frequency and not size |
| (2) trapped surface | open | follows from (1) through KLR | 5.3 | enclosure of all singular ends |
| (3) exterior | open | open | stability theorems near Kerr | data at scale s_c that are not near Kerr, with a tail of fixed scale-invariant size |

**The first step that fails for every j ≥ 1/2 is (3), with (2).** No cited theorem gives a complete exterior after a collapse of fixed strength inside this background. κ̄ is close to 1, so the background is strongly curved at each scale. A perturbative treatment as a hole in weak radiation is therefore not available. [INFERENCE]

**A smaller problem that would decide j < 3/2 for one model.** Rescale by s_c. As μ → 0 one expects convergence to one fixed problem: the periodic model, continued to infinite scale, with a null shock of energy comparable to s on the marked ray. Its parameters are the phase of the echo, the position, and the spin. They form a compact set. If for *one* parameter value the solution has an enclosed interior and a stable exterior, LR(j) should follow for this basin and all j < 3/2. [CLAIMED, OPEN] Near the hole the background is, in its rest frame, a singular plane wave with tidal field of size ρ^{−2}. [INFERENCE]

Dispersal, in place of trapping, would also be enough for LR(j). Nothing here excludes it or proves it.

---

## 7. Search for a counterexample

Question: can a set of smooth data with incomplete 𝓘⁺ be open at low order?

| order | answer | reason |
|---|---|---|
| j < 1/2 | **no**, for any set | Theorem 1, weight −1/2, unconditional |
| 1/2 ≤ j < 3/2 | not if the set has no trapped surfaces | Theorem 3. A set that permits hidden small black holes is not excluded |
| 3/2 ≤ j ≤ j_c | the external proof gives none | the linear evolution is unstable at order j ([V] 87.1). "No compact additive change" restores stability, so added feedback does not help |
| j_c < j < J | plausible | linear decay holds; the nonlinear theorem is stated at J |
| j = J | yes, EXTERNAL | [V] Theorem 3.1 |

**Obstruction to a smaller j in a variant.**
- A variant must have a larger frequency loss κ_\* = 1−κ̄, that is, a weaker blueshift. For open sets at j = 2 it needs κ_\* > 2/3. Their averaging uses κ < 10^{−3}. I found no variant with large κ_\*.
- For every variant of this type j_c > 3/2, since κ_\* < 1. So orders j ≤ 3/2 are outside the reach of the mechanism. [INFERENCE]
- Hidden small black holes show why (1,2) is not decided: a hole that misses the singular end leaves it visible. To be bad on a whole H^j-open set, *every* such hole must fail, also the holes on the singular observers. Proposition 4 is evidence against this, not a proof.

**No counterexample to LR(j) for j < j_c was found, and none is excluded for 1/2 ≤ j < j_c.**

---

## 8. What the statement means

- A genericity statement in a rough topology about smooth data is standard. Christodoulou's scalar theorem uses data of bounded variation. It says: a rough change of small size removes the singularity. It does not say that visible singularities are rare among smooth data with bounded high derivatives. The external claim says that they are not.
- **The order matters.** For j < 1/2 both good and bad data are dense, so nearness in this topology has no dynamical meaning. For j ≥ 1 the constraints are stable under limits (with uniform bounds on h). j = 1 is the energy order, j = 3/2 is scale-critical, and j = 2 is the order with local solutions. A physical statement should use j ≥ 1, and preferably j ≥ 2.
- **Strongest defensible conjecture.** *For 2 ≤ j < j_\*, smooth data with complete 𝓘⁺ are dense in X at order j, and their analog is residual in 𝒴_j; j_\* = inf j_c(S).* Its content for the external sets is the range 2 ≤ j < 0.8J.
- **Part proved here.** LR(j) for j < 1/2, and density of data with trapped surfaces for j < 3/2.

---

## 9. Limits
- Theorem 1 has one reader. Weakest points: step 6 of the lemma, and the uniform choice of profiles. The matrix space argument was checked numerically for two profiles only.
- In Theorem 3, the bounds in step 2 are read from the regularity class of the cited theorem. The theorem numbers 1.1 and 1.2 are those of the introduction.
- The sources were read in extracts: [V] Sections 1, 3.2, 3.3, 4.1, 4.2, and 87. [II], [III], [IV], and [VI] were used through word searches, [CW], [RD], and the text of Theorem 21.8.
- The external results are taken as a working assumption and were not verified.
- Downloads were kept outside the repository, were not executed, and are deleted.
