# From strain to trapping for self-similar vacuum vertices (2026-12-30)

One author (AI), no second reader. Scripts and logs in `strain/`: `cone_data.py` (symbolic), `checks.py` (numerical).
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL**; **CONDITIONAL**; **CITED**; **CONJECTURE**; **OPEN**; **REFUTED**.
[C] = CENTER.md, [Int] = INTERFERENCE.md, [VV] = VACUUM_VERTEX.md, [BC] = BOTH_CONES.md, [T3] = THIRD_ORDER.md, [Nos] = NOSYM_INSTABILITY.md, [Red] = FULL_WCC_REDUCTION.md, [A44] = `../astra/ROUND4_VACUUM.md`.
Notation: O vertex, P its past, N its past cone, t < 0 on P with t∘Φ = μt, K the homothety field pointing away from O (L_Kg = 2g). T = future unit normal of the slices, k = −∇T (positive for contraction), H = tr k, n = lapse, a = ∇log n.

## 0. Results

**The target is neither proved nor refuted.** The proposed route (strain at least 1, so shear, so a trapped sphere) does not work: three of its links are false.

| no. | statement | level |
|---|---|---|
| 0.1 | The balance law of [C] is confirmed. Its strain contains the mean curvature H, is a supremum in one foliation, and needs finite curvature energy up to N | PROVED (1) |
| 0.2 | **The lapse gradient cannot act alone.** If k = 0 on all invariant slices, the solution is flat | PROVED (2.1) |
| 0.3 | On maximal slices with \|t\|n = 1 on the boundary, ∫\|a\|² ≤ ∫\|k\|². So the shear has a lower bound in the mean, (2.3), explicit up to a factor F that measures how evenly the curvature is spread | PROVED, given such slices |
| 0.4 | **The loss through N does not contain the curvature component that focuses outgoing light.** It focuses N itself | PROVED (3.1) |
| 0.5 | The Hardy constant ¼ is not a trapping threshold here. On N and on a regular future cone H⁺ the bound "mean ½\|σ\|² ≤ ¼" holds automatically. Kasner is trapped with ½\|σ\|² = 0.09 | PROVED (3.2, 3.3) |
| 0.6 | **Exact identity on N:** weighted mean of the outgoing expansion = 8π − 2∮\|ζ\|², ζ = torsion of the sections. It holds in the homothetic and in the echoing case | PROVED; checked on Kasner to 6 decimals (4.1) |
| 0.7 | **Exact slice identity** with regular center: outgoing expansion of ∂Ω in terms of ∫n\|k\|² | PROVED; the version (4.3) checked on Kasner |
| 0.8 | All homothetic data on N are given freely by a metric γ and a vector field Y on S². Everything else follows from linear transport equations. For twist data there is a closed formula | PROVED; formula SYMBOLIC (5.1, 5.2) |
| 0.9 | **The window is not empty at the level of N.** For Y = ε cos θ ∂_φ no section of N is outer trapped if ε < 0.961091 | formula SYMBOLIC, number NUMERICAL (5.3) |
| 0.10 | Whether a nonzero member of the window has a smooth N *and* a regular center | **OPEN**. Only data near zero are excluded |

**Plain meaning.** We wanted to show: a repeating collapse of pure gravity needs strong distortion, and strong distortion traps light. The first half is true, but the distortion that is required is much smaller than the distortion that traps. Also, the energy that leaves through the past cone bends the past cone itself, not the outgoing light. The quantity that decides trapping on the past cone is a twist (torsion), and we now have an exact formula for it.

**Implication:** a naked vacuum vertex is not excluded by this route, and the data it must have on N are now explicit. **Verdict: bad for the proposed proof; good for the numerical search, which now has explicit data and a first range.**

---

## 1. The balance law, derived again

**1.1 Derivation [PROVED].** J_a = −Q_abcd T^bT^cT^d, div Q = 0, ∇_aT_b = −k_ab−T_a a_b. So div J = 3(k_ijQ_ij00+a_iQ_i000). Integrate over P between two slices. Curvature energy 𝓔(t) = ∫_{Ω_t}(|E|²+|B|²) has scale weight −1. So
 (1.1) |t|𝓖/𝓔 = 1+|t|𝓛/𝓔 (homothetic), the mean over a period in the echoing case.
With |Q_i000| ≤ e and |tf(Q_ij00)| ≤ 2e/√6:
 (1.2) |t|·sup n(H+√6|k_tf|+3|a|) ≥ 1.
- *Foliation:* level sets of any t with t∘Φ = μt, dt timelike, slices compact with boundary on N. Its existence is a hypothesis. It is not maximal, and nothing in (1.1) selects it.
- *Direct check of the loss.* In Kasner Q_i000 = 0 and the past of O has volume ∝ t³ on a slice, with t^{Σ(1−p_i)} = t² in the coordinates. So the loss is d log(t²)/d log t = 2, without subtraction. This agrees with gain 3.

**1.2 Points on [C] and on the task text.** The identity is correct. Four remarks matter for the present use:
1. **The bounded quantity contains H.** So "trace-free k or lapse gradient" is correct only on maximal slices. In general isotropic contraction can pay. (Example: hyperboloids in flat space have |t|H = 3 and no curvature.)
2. (1.2) is not a property of the solution but of a pair (solution, foliation). A bent foliation of flat space violates "small strain" without any curvature. The content is: *no* invariant foliation has strain below 1.
3. It is a mean with weight e/𝓔, or a supremum. It does not give a bound on a whole sphere.
4. **It uses 𝓔 < ∞ up to N.** This is where smoothness at N enters. If the transversal regularity is only C^{1,s} with curvature ~ δ^{s−1}, then 𝓔 = ∞ for s ≤ ½, and (1.2) can fail. So the rough visible solutions of Rodnianski–Shlapentokh-Rothman (1912.08478) and Shlapentokh-Rothman (2204.09891) do not contradict it. They also indicate that the target is false with only C^{1,s} regularity at N (CITED: the interior is exactly homothetic, the published exterior only asymptotically at the cone, see [VV] 3.2). So a proof must use smoothness at N.

---

## 2. Can the lapse gradient carry the strain?

### 2.1 Not alone
> **Proposition 1 [PROVED].** *Let (R) of [C] 3.2 hold, homothetic or echoing. If k = 0 on every slice, then g is flat.*

*Proof.* Follow the normal lines of the slices to the past. They stay in P. Since k = 0, this map Ω_{μt} → Ω_t is an isometry onto its image. Compose it with Φ: Ω_t → Ω_{μt}, which multiplies h by μ². The result is a map ψ of the compact ball Ω_t into itself with ψ\*h = μ²h. For p in Ω_t, |Ric_h|(p) = μ^{2j}|Ric_h|(ψ^j p) → 0. So h is flat (dimension 3). With k = 0 the Gauss and Codazzi equations and Ric(g) = 0 give E = Ric_h = 0 and B = 0. ∎
- The lapse can then still be nonconstant: n is affine linear, and K is scaling plus a boost. There 3|a| can reach 1 in flat space. So the pointwise lapse term in (1.2) has a gauge part, and **no pointwise bound "|a| ≤ C|k|" can hold.**

> **Corollary 2 [PROVED].** *In a class of nonflat homothetic or echoing vertices with uniform bounds (C^{3,α} on a fixed neighborhood of P∪N, uniform foliation, uniform contraction, period in a fixed interval), sup|t||k| ≥ c > 0. The constant is not explicit.*

*Proof.* Otherwise a limit has k = 0 and is flat. Members of the sequence are then near flat on a slice larger than P, so flat by [BC] Theorem 1 (iii). ∎

### 2.2 The elliptic equation
For K = −|t|nT+β on a slice, L_Kg = 2g and the evolution of k give (sign checked on flat hyperboloids)
 (2.1) ½L_βh = h − |t|n k, div β = 3−|t|nH, **Δn = n|k|² − (H+β(H))/|t|.**
On maximal slices Δn = n|k|². On slices with constant H there is the additional source −H/|t|.

> **Proposition 3 [PROVED, given the slices].** *Let the invariant slices be maximal, t = −1, and let |t|n = 1 on ∂Ω. Then n ≤ 1, |Ω| = |∂Ω|/3, and*
>  (2.2) **∫|a|² = ∫(1−n)|k|² ≤ ∫|k|², ∫n²|a|² = ∫n(1−n)|k|² ≤ ∫n|k|²,**
>  (2.3) **⨍_Ωn|k|² ≥ F/(3+√6)² = 0.0337·F, F = 𝓔²/(|Ω|∫e²) ∈ (0,1].**

*Proof.* n is subharmonic, so n ≤ 1. K is tangent to N, so K = −n(T−ν)+Y on ∂Ω and β·ν = n = 1. With div β = 3 this gives the volume. ∮∂_νn = ∫n|k|². Integrate Δlog n = |k|²−|a|² and ½Δn² = n²|k|²+|∇n|² for (2.2). By (1.1), 𝓔 ≤ ∫n(√6|k|+3|a|)e ≤ (√6+3)(∫n|k|²)^{1/2}‖e‖₂, by n² ≤ n and (2.2). ∎
- *The value |t|n on ∂Ω is geometric:* it does not change if t is multiplied by a constant. If it is a constant c, then n ≤ c, |Ω| = c|∂Ω|/3, and the bound in (2.3) is divided by c.
- *Without constant boundary lapse:* ∫|a|² = ∫|k|²−∮∂_ν log n. The last term is the boost part.
- **So the gap "lapse gradient instead of shear" is closed in the mean, but the bound is small.** Compare with (4.4): mean trapping needs ⨍n|k|² ≈ 3.

---

## 3. From shear to trapping: three numbers

### 3.1 The loss does not focus outgoing light
L̲ = T−ν is the generator of N, L = T+ν. The loss density is Q(L̲,T,T,T) = ⅛Q(L̲,L+L̲,L+L̲,L+L̲). It contains α̲ = R(·,L̲,·,L̲), β̲, ρ, \*ρ, β. It does **not** contain α = R(·,L,·,L), since |α|² occurs only in Q(L,L,L,L) [PROVED, algebra].
- Shear of outgoing cones: ∇_Lχ̂ = −trχ χ̂ − α. Its source is α. The component α̲ is the source of the shear of N.
- **So "loss 2 in Kasner" or "loss > 0" gives no outgoing focusing. Task item 3 (a) is REFUTED.** The loss measures radiation that crosses N to the outside. Trapping by [Nos] (3.3) needs radiation that moves parallel to N, with shear energy per unit angle at least Jθ_L. That energy enters from the exterior, and P∪N does not bound it.

### 3.2 The Hardy threshold on outgoing cones
Along an outgoing generator, 𝒟 = (area density)^{1/2} satisfies 𝒟″ = −½|σ|²𝒟.
> **Proposition 4 [PROVED].** *(i) If ½|σ|² ≥ c²/s² for s ≥ s₁ with c > ½, then 𝒟′ < 0 before s = s₁e^{π/√(c²−¼)}. If this holds on all generators of a cone that stays smooth and embedded that far, it has a trapped section. (ii) If ½|σ|² ≤ 1/(4s²), a solution with θ > 0 for all s exists. (iii) Let O have a regular future cone H⁺, invariant, with θ > 0, and let m = s𝒟′/𝒟 on H⁺. For each invariant probability measure on H⁺/Φ:*
>  (3.1) ∫½|σ_P|² = ∫m(1−m) ≤ ¼.

*Proof.* (i) 𝒟 = s^{1/2}f(log s) with f″+(c²−¼)f ≤ 0 as long as f > 0. By Sturm comparison f has a zero in each interval of length π/√(c²−¼), and 𝒟 is concave, so 𝒟′ < 0 before the zero. The set {𝒟′ < 0 < 𝒟} is an open interval on each generator, so a smooth section can be chosen in it. (ii) 𝒟 = s^{1/2} is a supersolution. (iii) s dm/ds = m−m²−½|σ_P|². ∎

- **Which cones see all scales?** An outgoing cone that starts just outside N at scale |u| runs away from O. At distance s ≫ |u| it is, after rescaling, near H⁺, *if* H⁺ exists. So c² is then the shear on H⁺, and (3.1) says that it is never supercritical. If it were supercritical, H⁺ could not be regular. The criterion is true, but it only says "H⁺ regular ⇒ subcritical". The shear on H⁺ is a result of the evolution outside N, and the balance law on P does not bound it.
- *Constant families.* For spheres invariant under K the sign of θ_L is constant along the homothety. Iteration over scales gives nothing.

### 3.3 The numbers ¼, 1, and the tidal ¼
| number | meaning | relation to trapping |
|---|---|---|
| mean ½\|σ_P\|² ≤ ¼ on N ([Int] 2.3) | N reaches O and not a caustic earlier. By (5.4) every shear profile satisfies it: ½\|σ_P\|² = x/(1+x)² ≤ ¼ for all x ≥ 0 | none. It concerns the *ingoing* family |
| c² > ¼ on outgoing cones, s → ∞ | sufficient for trapping in that direction | sufficient, not necessary |
| tidal eigenvalue ≤ ¼ at the center | Kasner: p(1−p) = ¼−(½−p)². The same algebra m(1−m): a power law t^p never oscillates | none. Exponents can be real and all lengths can still contract |
| strain ≥ 1 | with H = 0, a = 0: sup \|k\|² ≥ 1/6. Shear of a null cone from flat-type spheres: \|σ\|² ≤ \|k_tf\|² | the Hardy value is \|σ\|² = ½. So the balance law is too small by at least the factor 3. Loss ≥ √3−1 would be necessary to reach ½ in the supremum |

*Kasner.* |t|²|k_tf|² = 2/3 > ½. Equatorial outgoing light has transverse factor 𝒟² = t^{p₁+p₂} = t^{1/3} and affine parameter ∝ t^{5/3} (plane fronts). So 𝒟 = s^{1/10}, ½|σ|² = 0.09/s², **subcritical**. It is trapped since outgoing light runs to the singular time s → 0 on a contracting power law. So in Kasner s → 0 is the *end* of the outgoing cone, and in the naked case the cone has s → ∞. For the first type there is no threshold at all: the sign of the exponent decides. This is the reconciliation: the constant ¼ separates oscillation from power laws, and trapping in Kasner happens inside the power-law regime.

---

## 4. Two exact identities for the outgoing expansion

### 4.1 On N
Let S_τ be sections of N with ΦS_τ = S_{τ+Δ} (or invariant under K). L̲ = generator with L̲τ = 1, g(L,L̲) = −2, ∇_{L̲}L̲ = κ̲L̲, ζ_A = ½g(∇_AL,L̲).
> **Theorem 5 [PROVED].** *In the homothetic case, for each section,*
>  (4.1) **∮(−κ̲)θ_L dA = 8π − 2∮|ζ|²dA.**
> *In the echoing case the same holds after integration over one period in τ (right side 8πΔ−2∫∮|ζ|²).*

*Proof.* The cross-focusing equation in vacuum is L̲θ_L+θ_Lθ_{L̲} = −κ̲θ_L−2K_S+2div ζ+2|ζ|². Integrate over S_τ: d/dτ∮θ_LdA = ∮(−κ̲θ_L)−8π+2∮|ζ|². Under Φ, L̲ is invariant, L gets the factor μ^{−2}, dA the factor μ². So ∮θ_LdA is periodic, and constant in the homothetic case. ∎

> **Proposition 6 [PROVED].** *(i) If −κ̲ > 0 and ∮|ζ|² ≥ 4π, then θ_L ≤ 0 somewhere on S_τ. (ii) If one invariant family S_τ (in the echoing case: one with θ_L > 0 for all τ) has θ_L > 0, then no section of N is outer trapped.*

*Proof.* (ii) Let S′ be a section. At the maximum and at the minimum of τ on S′ it is tangent to some S_τ, and θ_L(S′) = θ_L(S_τ)+cΔτ with a fixed sign of c. At one of the two points the correction is ≥ 0. ∎

*Matter.* With a scalar field (Ric = 2dφ⊗dφ) the right side gets the additional term −2∮|∇φ|², which is 0 in spherical symmetry. There is no other change. For the spherical self-similar solutions ζ = 0, −κ̲ = 1+k², so r²θ_L = 2/(1+k²) and 1−2m/r = 1/(1+k²): untrapped on N for every k. The trapped spheres for k² ≥ ⅓ are outside N. **So absence of trapping on N does not mean that O is visible.**

### 4.2 On slices with regular center
> **Theorem 7 [PROVED].** *Homothetic case, t = −1, S = ∂Ω, f = n|_S, L = T+ν, K = −f(T−ν)+Y. Then*
>  (4.2) ∮(k−Hh)(β,ν) = −∫_Ω[2H+n(|k|²−H²)],
>  (4.3) **∮fθ_L = 2|S| − 2∫_Ω[2H+n(|k|²−H²)] − 2∮k(Y,ν).**
> *On maximal slices with f = 1:*
>  (4.4) **⨍_Sθ_L = 2 − (2/3)⨍_Ωn|k|² − 2⨍_Sk(Y,ν).**

*Proof.* k−Hh is divergence-free. Contract with ∇β, whose symmetric part is h−nk, and integrate. This is (4.2), and the center gives no term since Ω is a ball. (k−Hh)(ν,ν) = −tr_Sk. The area law ∮f(H_S+tr_Sk) = 2|S| comes from L_K dA = 2dA. Combine with θ_L = H_S−tr_Sk. For (4.4) use |Ω| = |S|/3. ∎
- By the Hamiltonian constraint |k|²−H² = R_h. Existence of invariant maximal slices is not known in general.
- **Meaning.** This is the correct link between strain and trapping. The mean outgoing expansion is ≤ 0 if and only if ⨍n|k|² ≥ 3(1−⨍k(Y,ν)). (2.3) gives only 0.034·F for ⨍n|k|². So the balance law and trapping differ by a factor of about 90 in the square of the strain, or 9 to 10 in the strain, apart from the drift term.
- In units f = 1, k(Y,ν) = ζ(Y).

### 4.3 Checks on Kasner (−1,2,2)/3, cut t = const [NUMERICAL, 128 and 256 points agree]
|S| = 68.013362. (4.1): 14.002776 on both sides (−κ̲ = 1+p(ν,ν) between 2/3 and 5/3; ∮|ζ|² = 0.4428·4π). (4.3): −12.169039 on both sides. Residuals of (5.1), (5.2) ≤ 10⁻⁸. The plain mean of θ_L is negative and the weighted mean in (4.1) is positive. So the sign of a mean depends on the weight, and a mean alone does not decide trapping.

---

## 5. Data on N and the untrapped window

### 5.1 Reduction [PROVED]
Restrict to a section S and put L̲ = −K+Y. L_Kγ = 2γ gives χ̲ = −γ+½L_Yγ. With θ̲ = −2+div Y:
 (5.1) κ̲θ̲ = Yθ̲+½θ̲²+|χ̲̂|² (Raychaudhuri),
 (5.2) L_Yζ+θ̲ζ = dκ̲−div χ̲̂+½dθ̲ (torsion),
 (5.3) div(Yθ_L)+κ̲θ_L = −2K_S+2div ζ+2|ζ|².
**So (γ,Y) on S² is free, up to diffeomorphisms and the choice of S: two functions.** (5.1) gives κ̲ where θ̲ < 0. (5.2) and (5.3) are linear first-order equations on S². For small Y they have unique solutions (method of characteristics); for large Y the fixed points of Y must be nonresonant [not worked out]. Theorem 5 is the integral of (5.3).

### 5.2 Twist data in closed form [SYMBOLIC]
Round γ, Y = w(θ)∂_φ, x := ¼sin²θ w′² = ½|χ̲̂|². Then
 (5.4) −κ̲ = 1+x, ½|σ_P|² = x/(1+x)²; ζ_φ = (sin³θ w′)′/(4 sin θ), ζ_θ = ½w′ζ_φ+½x′,
 (5.5) **θ_L = 2(1−div ζ−|ζ|²)/(1+x).**
`cone_data.py` solves Ric(L̲,L̲) = Ric(L̲,A) = γ^{AB}Ric_AB = 0 at N for a general metric of this form and general w. The difference from (5.5) is identically 0.

### 5.3 The window for w = ε cos θ
With y = sin²θ: θ_L = 2[1−ε²(5y−6y²)−ε⁴y³(1−y)]/(1+ε²y²/4).

| ε | min θ_L | mean θ_L = 2(1−2m/R) | mean \|ζ\|² | max ½\|σ_P\|² | ⨍n\|k\|² required by (4.4) |
|---|---|---|---|---|---|
| 0.1 | 1.978 | 1.995 | 0.0013 | 0.0025 | 0.012 |
| 0.3 | 1.804 | 1.951 | 0.012 | 0.022 | 0.11 |
| 0.6 | 1.219 | 1.793 | 0.055 | 0.076 | 0.45 |
| 0.9 | 0.245 | 1.497 | 0.141 | 0.140 | 1.08 |
| 1.0 | −0.165 | 1.363 | 0.184 | 0.160 | 1.36 |
| 1.5 | −2.85 | 0.372 | 0.557 | 0.230 | 3.34 |
| 2.0 | −6.56 | −1.21 | 1.35 | 0.250 | 6.41 |

- **ε < 0.961091: θ_L > 0 on S_τ, so no section of N is outer trapped (Proposition 6).** The weighted mean in (4.1) changes sign at ε = 1.820607. For ε between these values, and above, these sections do not decide.
- θ_L > 0 at the poles and at the equator for every ε. So this section is never trapped.
- The shear on N is within the bound ¼ for each ε. That bound excludes nothing.

### 5.4 Compatibility with a regular center and a smooth N
What is known:
1. *Near ε = 0:* excluded. A smooth vertex near flat space is flat ([BC] Theorem 1). For rough N the exterior and interior exist for small twist (CITED, 1912.08478, 2204.09891; there N is only C^{1,s}).
2. *Necessary sign from the center.* On maximal slices (4.4) requires ⨍_S(1−½θ_L−ζ(Y)) ≥ 0, with equality only in the flat case (Proposition 1). In the table it is positive. No obstruction.
3. *Positivity of quasi-local mass (Liu–Yau)*: ∮(H₀−|H|) ≥ 0. For twist data |H|² = 2θ_L, H₀ = 2, and ∮|H| ≤ 2∮(1−div ζ−|ζ|²)^{1/2} ≤ 8π by Cauchy–Schwarz. Satisfied always while θ_L > 0. No obstruction.
4. *Lower end, CONDITIONAL* on maximal slices with n = 1 on this ∂Ω: (2.3) and the last column (≈ 1.2ε² for small ε) require ε ≥ 0.17·F^{1/2}. F depends on the unknown interior.

So the window that remains for this family is about 0.17·F^{1/2} ≤ ε < 0.961 for "N not trapped". **It is not empty as a set of data on N.** Smoothness at N and regularity at the center are two functions of conditions on two free functions ([BC] 2.2). For most members of the window they fail, and no argument here shows that they fail for all data (γ,Y). The twist family itself is one function, so a solution need not lie in it.

---

## 6. Controls
| control | result |
|---|---|
| Minkowski | Y conformal, ζ = 0 for Y = 0: (4.1) is 8π = 8π. k = 0, untrapped |
| Kasner (−1,2,2)/3 | (4.1), (4.3) hold. Trapped spheres outside N by [VV] Proposition 3, not by a Hardy threshold |
| scalar field, k² < ⅓ | visible. The line that fails is div Q = 0: the matter current pays in (1.1), so (1.2) and (2.3) fail. (4.1) stays valid and gives θ_L > 0 |
| sigma model | same line. On N the field is constant ([BC] Section 4), so the flux on N is zero and r²θ_L = 2 |
| rough vacuum solutions | 𝓔 < ∞ fails or is not known (1.2, item 4). This step uses smoothness |

---

## 7. Conclusion

**7.1 Strongest theorem.** Theorems 5 and 7 with Propositions 1 and 6: *for a homothetic vacuum vertex the outgoing expansion on N has the exact weighted mean 8π−2∮|ζ|², and by a regular center it is also tied to the interior strain by (4.3). A nonflat vertex cannot have its strain only in the lapse gradient.*

**7.2 First unproved line [OPEN].**
> *Let g be a smooth homothetic vacuum solution near P∪N, with regular center, and θ_L > 0 on an invariant family of sections of N. Then either Y is conformal on S² and g is flat, or the smooth exterior contains an outer trapped sphere that encloses O.*

For θ_L ≤ 0 on a full section, slightly strict, O is hidden by [Red] Proposition 3.2. Two parts are missing:
1. an estimate that uses center and smooth N together with a constant of order one. The balance law gives strain ~1 in a supremum, and trapping needs a mean of n|k|² near 3;
2. control of α just outside N. For smooth solutions it is determined by the data on N order by order, but no sign is known.

**7.3 The precise counter-scenario.** Data (γ,Y) on S², Y not conformal, with 1−div ζ−|ζ|² > 0 (or its general form from (5.3)); far from flat; smooth transversal expansion at N; interior closing at a regular center; exterior with subcritical shear (3.1) on a regular H⁺. No such solution is known, and none is excluded.

**7.4 Numerical search.** Unknowns: axisymmetric (γ,Y), two functions of θ. Start with twist and ε between 0.2 and 1. Solve inward from N with the smooth expansion, and minimize the defect at the center. Use Kasner (known (γ,Y) with drift toward the equator) as test and as start of a continuation. Evaluate θ_L by (5.3) first, before computing the exterior.

**7.5 Approximately self-similar vertices.** If 7.2 is proved with "outer trapped" strict, then: *under (B) of [VV] 4.2 on balls that extend beyond the trapped sphere, each vertex with one nonflat homothetic blow-up limit is hidden* [PROVED as an implication: θ_L < 0 is open in C¹ of the metric, then [Red] 3.2]. Still missing: existence of limits (B), limits that are not self-similar, and flat limits.

## 8. Prior work
Searched 30 December 2026: two web searches (trapped surfaces in self-similar vacuum; Hardy/Hille–Nehari threshold in the Raychaudhuri equation), one arXiv abstract query (no hit), three GitHub code searches in SRestia/strong-cosmic-censorship ("Raychaudhuri", "Hardy", "trapped surface": 0 hits each; the index is probably incomplete, so this is no evidence). I found no source for a Hardy-type trapping threshold or for (4.1) at a vertex. The cross-focusing and torsion equations are standard (Hayward; Damour; Gourgoulhon). Integrals of the same type are known for Killing horizons. 2605.16235 (scalar field) appeared in the search; not read. **No claim of novelty.**

## 9. Points for a second reader
1. Theorem 5: signs of κ̲ and ζ. Checked on Kasner and by the symbolic Ricci computation, two independent tests.
2. Proposition 3 and (4.4) need invariant maximal slices with |t|n = 1 on ∂Ω. This is a condition on the section, not proved to be possible.
3. (2.1): the term β(H) for non-CMC slices was derived by hand and checked only for flat hyperboloids.
4. 5.4 item 4 combines a bound with the factor F that depends on the unknown solution.
5. Section 3.3: the comparison |σ|² ≤ |k_tf|² ignores the second fundamental form of the spheres in the slice.
