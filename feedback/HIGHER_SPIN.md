# The higher-spin charge tower at null infinity and a naked vertex (2026-12-31)

One author (AI), one session, no second reader. Script: `higher_spin/checks.py`, `checks.log`.
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC** (script); **CITED** [R] = text read at the source, [A] = abstract only; **OUTLINE**; **HEURISTIC**; **OPEN**.
Notation: 𝓘 = future null infinity, u = Bondi time, u_O = retarded time of the vertex O, τ = u_O − u, C = asymptotic shear (spin 2), N = ∂_uC̄ (news), ð = raising operator on S², H = future cone of O, N_O = past cone of O. FPR = arXiv:2112.15573, G = arXiv:2403.05195, RSR = arXiv:1912.08478.

## 0. Results

**Outcome: nothing. The tower gives no obstruction and no selection rule on the exponent, period, or harmonic content of the signal. The reason is exact (Theorem 3).**

| no. | statement | level |
|---|---|---|
| 0.1 | The tower is exact in vacuum for s ≤ 3. For s ≥ 4 the simple law holds only after a redefinition of the charge that is nonlocal in u, integrated from u = +∞ | CITED [R] |
| 0.2 | For slowly decaying data the charges s ≥ 1 or s ≥ 2 need not exist. For data that are exactly Kerr outside a ball (X_R) this limit does not apply | CITED, OUTLINE (1.3) |
| 0.3 | Q_s has length weight **s+1**. The last scale τ before the vertex contributes O(τ^{s+1}) to Q_s. So higher charges see **less** of the vertex, not more | PROVED, SYMBOLIC |
| 0.4 | **Theorem 1.** If the news has finite energy near u_O, with angular derivatives, then the Bondi mass and all Q_s, s ≥ 1, have finite limits at u_O. The only threshold is γ > ½, from s = 0. It is the known energy condition | PROVED |
| 0.5 | **Theorem 2.** For *every* log-periodic profile, of every period and angular content, the full tower has exactly one exactly log-periodic solution | PROVED |
| 0.6 | **Theorem 3 (no-go).** Tower, finite energy, and positive mass exclude no signal with γ > ½. Every signal on [u₀,u₁], u₁ < u_O, with arbitrary values of all charges, occurs in a vacuum solution near 𝓘 | formal part PROVED; realization CITED |
| 0.7 | For s ≥ 2 no smeared charge changes with a fixed sign | PROVED |
| 0.8 | The sigma model has the same type of tower (scalar version), also triangular with positive weights. Its stable naked vertex satisfies all of it. So the tower does not separate vacuum from the sigma model | SYMBOLIC, PROVED; vertex: ledger 3.1 |
| 0.9 | One s-dependent effect exists. If H has drift with angular rate J > 1, charges of high spin diverge at u_O at repelling directions. This is loss of angular smoothness of H, and not a contradiction. On shear-free generators J < 1 always | exponents HEURISTIC (scaling), J PROVED (4.3) |
| 0.10 | At the angular scale v^{−1/2} of S1_WEAK all terms of the tower have equal size. So the tower stops to be an expansion exactly where control is needed | PROVED (linear), Section 6 |

**Closes / does not close: does not close anything. Removes or weakens an assumed lemma: no (M1 and M4 unchanged).**

**Plain meaning.** Far away from a source, gravity has an infinite list of balance laws. We asked if a visible singular point would break one of them. It cannot. Each law says how one number changes when waves pass, and each number is free at the start. A short burst from a tiny region changes the higher numbers only by tiny amounts. **Implication:** this list records the signal and does not restrict it. **Verdict: bad as a route to M1 or M4; good as a clean no-go, so the project does not need to return to it.**

## 1. The tower

### 1.1 Definitions and equations
FPR, equation (dotQss) [R]: "Q̇_s = D Q_{s−1} + ((1+s)/2) C Q_{s−2}, s ≥ −1", with Q_{−2} = 𝒩/2 (𝒩 = ∂_uN̂ up to normalization, so Q_{−2} ∝ ∂_u²C̄), Q_{−1} = energy current, Q_0 = complex mass aspect, Q_1 = angular momentum aspect, Q_2 = spin-2 tensor.
- Weyl tensor [R]: Ψ_{2−s} = r^{−(3+s)}Q_s − …; Ψ₀ = r^{−5}Q₂ − r^{−6}D̄Q₃ + Σ_{s≥4} r^{−(3+s)}((−1)^s/(s−2)!)(D̄^{s−2}Q_s + …).
- *Status in s.* s ≤ 2: Einstein equations at leading order. s = 3: from Newman–Penrose 1968, verified in FPR. s ≥ 4, FPR [R]: "we conjecture that the simple evolution … corresponds to a truncation of the evolution equations". The omitted terms are "of cubic or higher order in C, C̄ or … purely quadratic in the same helicity fields C̄".
- *s ≥ 4 in the full theory,* G [R]: "for s ≥ 4 a fine-tuned choice of Φ₀^{s−2} … is required", with "anti-derivatives (i.e. non-local terms) in time"; the charges then satisfy the law "*by definition*". "The physical meaning of this redefinition is however unclear". G gives the exact equations of Ψ₀² (s = 4) and Ψ₀³ (s = 5).

### 1.2 Assumptions of these papers
- *Expansion in 1/r without logarithms.* G [R]: "We exclude terms in ln(r) from this expansion although they are allowed by the Einstein equations."
- *Late times.* FPR [R] assume N̂ = O(|u|^{−1−s−ε}) and "that the geometry reverts to the vacuum at late retarded times", lim_{u→+∞}Q_s = 0. The integrals start at u = +∞. **For a naked vertex 𝓘 ends at u_O, so this normalization is not available.** Here all integrals start at a cut u₀, with free initial values.

### 1.3 Which charges exist

| data | Weyl decay | charges |
|---|---|---|
| Christodoulou–Klainerman class | Ψ₀, Ψ₁ = O(r^{−7/2}) (quoted in 2105.08079 [R]) | s ≤ 0 |
| the same with extra weight r^{1/2+ε} | ε > 0: Ψ₁ peels; ε > 1: Ψ₀ peels (Klainerman–Nicolò, quoted there [R]) | s ≤ 1; s ≤ 2. Nothing is stated for s ≥ 3 |
| infalling masses, no incoming radiation | logarithms, Ψ₀ = O(r^{−4}) (Christodoulou's argument, quoted there [R]; a footnote there corrects details of the rate) | s ≤ 0; s = 1 fails by a logarithm in that argument |
| polyhomogeneous | flux of generalized BMS charges "insensitive to the fate of peeling", charges sensitive (2407.07978 [A]); the ten Newman–Penrose quantities stop being constant, ten others exist (gr-qc/9805094 [A]) | modified laws |
| **X_R (Kerr outside a ball)** | smooth 𝓘 near spatial infinity | **all orders, u < u\*** [OUTLINE: smooth hyperboloidal data; smoothness of the conformal metric persists as long as the solution exists] |

- So the concern "only s ≤ 2 or 3" is correct for general decay. It is not the reason for the negative result: T-W uses X_R, and there the tower exists.
- Example (scalar, spherical): ∂_v(rφ) = B\*(log r − log|u|)r^{−3}+O(r^{−3}), B\* ≠ 0, for rφ ~ |t|^{−1} (2105.08079, theorem [R]).

### 1.4 The Newman–Penrose constants
D̄Q₃ has only harmonics l ≥ 3. The l = 2 part of the r^{−6} coefficient of Ψ₀ is ten constants (exact, vacuum). In a signal with a vertex they are ten constants up to u_O. They contain no information on γ.

## 2. The signal of a vertex

2.1 *Form.* C(u,ω) = (smooth in u) + τ^γ c(log τ, ω)+…, c periodic (echoing) or constant (self-similar). Then N ~ τ^{γ−1}.
2.2 *Exponent.* A field of scaling weight zero gives rφ ~ τ, so γ = 1 without drift and focusing. With both, the non-smooth branch at H is |w|^{1+q}, q = (a₊+½|j|)/(1−a₊) ≥ 0 at the attracting generator (EXTERIOR 1.2, HORIZON_LOSS). So γ = 1+q ≥ 1 there. For the scalar solution of parameter k: γ = 1/(1−k²).
2.3 *Transfer to 𝓘.* The solution is asymptotically flat only beyond a radius ~1. Across the smooth region between, the leading singular term at u_O is transported linearly along H and the exponent is kept [OUTLINE].
2.4 *Resonance.* At γ = 1 a logarithm can occur. In the sigma model N ~ log(1/τ) (INFORMATION 5.3). This is square integrable.
2.5 *Published numerics.* In the critical scalar collapse, Bondi mass and news "reflect the DSS behavior" (gr-qc/0411078 [A]).

## 3. Theorems

### 3.1 Weights
[C] = length, [∂_u] = 1/length. So Q_{−2}, Q_{−1}, Q_0, Q_1, Q_s have length weights −1, 0, 1, 2, **s+1**. The coefficient Ψ₀ⁿ has weight n+3. All terms of the exact equations for Ψ₀² and Ψ₀³ in G, also the nonlocal corrections, have the same weight (`checks.py` 1). So the truncation does not matter for scaling.

### 3.2 Theorem 1: no thresholds above the energy condition
> **Theorem 1 [PROVED].** *Let ∫_{u₀}^{u_O}|∂_ω^kN|²du be bounded, uniformly in ω, for each k. Then for the tower with arbitrary initial values at u₀, the Bondi mass aspect and all Q_s, s ≥ 1, are continuous up to u_O. The same holds for the exact coefficients Ψ₀⁰, Ψ₀¹, Ψ₀², Ψ₀³.*

*Proof.* N ∈ L² ⊂ L¹, so C is bounded, with angular derivatives. The mass aspect has ∂_uM = (linear in ð²N) − |N|² ∈ L¹, up to constants. Q_0 = M + (bounded)·N + (bounded) ∈ L¹. Q_{−1} is ðN up to a constant. So ∂_uQ_1 = ðQ_0 + CQ_{−1} ∈ L¹. For s ≥ 2 the right side ðQ_{s−1}+((s+1)/2)CQ_{s−2} is in L¹ by induction. In the exact equations for Ψ₀², Ψ₀³ the right side is a polynomial in C, C̄, Ψ₁⁰, Ψ₂⁰, Ψ₀^m (m smaller), at most one factor N, never N·Ψ₂⁰, and no ∂_uN. So it is in L¹. ∎

*Exponents* (`checks.py` 2, exact nonlinear tower on a flat screen, s ≤ 6):

| case | non-smooth part of Q_s |
|---|---|
| C(u_O) ≠ 0, charges ≠ 0 at u_O | γ−1, γ, γ, γ+1, γ+1, … for s = 0, 1, 2, 3, 4, … |
| C(u_O) = Q_s(u_O) = 0 | linear part γ+s, quadratic part 2γ+s−1 |

- For s ≥ 1 all exponents are positive if γ > 0. The s = 0 entry γ−1 is only the term C·N in the definition of Q_0. The mass itself needs 2γ−1 > 0.
- **γ > ½ is implied by finite Bondi mass loss. It is not new, and it is satisfied with a margin, since γ ≥ 1 at the attracting generator.**

### 3.3 Theorem 2: all periods and harmonics are compatible
> **Theorem 2 [PROVED].** *Let C = τc(σ,ω), σ = −log τ, c smooth and periodic in σ. Then the tower has exactly one solution of the form Q_s = τ^{s+1}q_s(σ,ω), q_s periodic with the same period, for all s ≥ 0.*

*Proof.* Insertion gives ∂_σq_s = (s+1)q_s + (periodic function of c, q_{s−1}, q_{s−2}). Since s+1 ≠ 0, this linear equation has exactly one periodic solution. Induction. ∎
- The general solution adds constants K_s, that is K_se^{(s+1)σ} in scaled variables. These are the finite values at u_O. They belong to the exterior field and not to the vertex.
- The mass is M = ∫_u^{u_O}|N|²du′ + K_0 in the mean over the sphere. Positivity requires only K_0 ≥ 0.

### 3.4 Theorem 3: no-go
> **Theorem 3.** *(a) [PROVED] For every smooth C on [u₀,u_O)×S² and every choice of the initial values Q_s(u₀), s ≥ 0 (for Im Q_0 the value fixed by C), the tower has exactly one solution. So it contains no condition on C.*
> *(b) [CITED: 2006.13757, Theorem 1 and main theorem, read; time reversed] For u₁ < u_O, smooth news on [u₀,u₁] and smooth characteristic data on the outgoing cone u = u₁ are realized by a vacuum solution with smooth 𝓘 in a neighborhood of 𝓘∩[u₀,u₁]. The data on the cone include arbitrary coefficients Ψ₀ⁿ (Borel's lemma).*
> *(c) Hence no argument that uses only the tower, its initial values, finite energy, and mass positivity excludes a signal of the form 2.1 with γ > ½, for any period and any harmonic content.*

*Proof of (a).* The system is triangular: ∂_uQ_s contains only C and charges of smaller spin. Integrate. For s ≥ 4 in the exact theory the same is true of Ψ₀ⁿ, for n = 2, 3 by G, and for all n since the equation at order r^{−(n+5)} determines ∂_uΨ₀ⁿ by lower orders. (c): (a), Theorem 1, and a large K_0. ∎

*Scope.* (b) gives a neighborhood that can shrink as u₁ → u_O. It says nothing on the interior. A proof that uses the interior, a regular center, or smoothness on N_O is not covered. But then the tower adds nothing to it:
- **What the tower knows of the solution on a cone u = const is the Taylor series at 1/r = 0.** For smooth data this series does not determine the solution at finite r. The vertex is at finite r.
- *Linear example [PROVED].* In flat space the mode solutions with regular center are derivatives of f(t−r) − f(t+r), divided by powers of r. Take f with a non-smooth term τ^γ·(periodic in log τ) at u_O. The solution is smooth before O, all linear flux laws hold, and O is the vertex. Its defect is non-smoothness on N_O (v = u_O). **The tower does not see this defect.** It is the condition that ledger 2.2 and 3.3 use.

### 3.5 No sign for s ≥ 2
> **Proposition 4 [PROVED].** *Let s ≥ 2 and T ≠ 0 smooth of spin weight −s. Then ∮TQ_s is not monotone along the tower.*

*Proof.* Take zero initial values and C = εc. The change of ∮TQ_s is ε·const·∮(ð^{s+2}T)·∫(u₁−u)^sN du + O(ε²). On harmonics l ≥ s, ð^{s+2} from weight −s to 2 has the factors (l−q)(l+q+1), −s ≤ q ≤ 1. None vanishes for l ≥ s ≥ 2 (`checks.py` 4). So the linear term is nonzero for some c. It changes sign with c. ∎
- The linear term is absent only for s = 0, l = 0, 1 (energy and momentum) and s = 1, l = 1 (angular momentum and center of mass). Of these only energy-momentum has a sign.
- *Nonlinear functionals.* A continuous scale-free functional that is monotone along all tower solutions is constant on each solution of Theorem 2. This agrees with ledger 4.1. The mass has weight 1. M/τ has derivative M/τ−∮|N|² in σ, without a sign.

## 4. Tests

### 4.1 Spherical scalar field and sigma model
C = 0, and Q_s = 0 for s ≥ 1, since a section of spin weight s ≥ 1 has no l = 0 part. Only the mass law remains, with matter flux. The scalar analog, with ψ = rF = ψ₀+ψ₁/r+ψ₂/r²+…, ψ₀ = radiation field, equations (3.1) of INFORMATION (`checks.py` 3, coefficients up to k = 4 checked):

| model | ∂_uψ₁ | ∂_uψ₂ | ∂_uψ₃ |
|---|---|---|---|
| scalar (W = 0) | 0 (Newman–Penrose constant) | (Mψ₀−ψ₁)/2 | (4/3)Mψ₁ − αψ₀³/6 − ψ₂ |
| sigma model (W = sin²F) | ψ₀ | Mψ₀/2 | (4/3)Mψ₁ − αψ₀³ − (2/9)ψ₀³ − (2/3)ψ₂ |

- ψ_k has weight k+1 > 0. The system is triangular and contains no ∂_uψ₀ (for k ≤ 4). So Theorems 1 to 3 (a), (c) hold in the same form: all ψ_k are finite at u_O if ψ₀ is bounded.
- *Echoing and self-similar scalar solutions:* ψ₀ is bounded for truncated data. Consistent.
- **Sigma model, stable naked vertex:** ∂_uψ₀ ~ log(1/τ) is square integrable. All laws hold. The matter does not relax a condition, since there is no condition. Any obstruction from laws of this form would exclude this solution, which exists (ledger 3.1). For nonspherical perturbations the vacuum tower gets sources from the stress tensor; the triangular form does not change [OUTLINE].

So the no-go of INFORMATION extends to this input. The vacuum-specific part, the nonlinear terms C·Q_{s−2}, only adds known functions to a system that can always be integrated.

### 4.2 RSR vacuum solutions
- Regularity [R]: g ∈ C^N off the past cone, C^{1,cε²} across it; "future null infinity 𝓘⁺ is incomplete".
- *Data on the outgoing cone u = −v̲² [R]:* for v ≥ 2 the metric on the spheres is conformal to the round one, lapse 1, shift 0. So χ̂ = 0 and Ψ₀ = 0 there. **All coefficients Ψ₀ⁿ vanish at the first cut** (as far as finite angular regularity permits a definition).
- So a naked vacuum exterior exists with *zero* initial charges for s ≥ 2 and arbitrary small twist. After the first cut the charges are the moments of the news. No condition on the charges can be violated.
- What the paper does not give: its bound on the incoming shear allows a factor (v/|u|)^p, p ≪ 1. It is not uniform at 𝓘, so the exponent γ and the limits of the charges at u_O are not in the paper. If the news is square integrable with derivatives, Theorem 1 applies.
- The low regularity sits at N_O. By 3.4 the tower does not see it. **So the tower also cannot separate the rough vacuum solutions, which exist, from a smooth one, which M4 must exclude.** An obstruction from the tower that holds at this regularity would contradict RSR (given that the laws hold there up to finite order; not proved in the paper).

### 4.3 Drift on H: the only effect that depends on s
Let the homothety move the generators of H with a field Y. The signal then depends on angle through the flow of Y, C ~ τ^γc(φ_{log τ}ω), and near a repelling direction each angular derivative costs τ^{−J}.
- *Rates [PROVED].* On a generator at a zero of Y let the extension along H in direction i grow like (affine parameter)^{e_i}. Raychaudhuri gives e₁+e₂ = e₁²+e₂². With K·s = (1+a)s and K·w = (1−a)w, the rate of Y is y_i = 1−(1+a)e_i, and per unit of log τ
 J_i = (1−(1+a)e_i)/(1−a). So **J_i < 1 ⇔ e_i > a/(1+a)** (−1 < a < 1). A shear-free generator has e = 1, J = |a|/(1+|a|) < 1 for a < 0.
- *Exponents [HEURISTIC, scaling].* Linear part of Q_s: γ+s−(s+2)J. Quadratic part: 2γ+s−1−sJ. For J < 1 they increase with s. For J > 1 they become negative for s > (2γ−1)/(J−1).
- *Meaning.* "All Q_s bounded at u_O" is equivalent at this level to J ≤ 1, apart from small s. This is smoothness in angle of the signal at u_O. A solution is not required to have it: the laws hold for u < u_O, and u_O is the end of 𝓘. Shear-free generators satisfy it automatically. So it is a description of H and not a selection rule.
- In RSR the drift is O(ε), so J is small.

## 5. Answers to the four questions

1. **Infinite set of conditions on the signal?** No. The laws are evolution equations with free initial values. All exponents γ > ½, all periods, and all harmonics are compatible (Theorems 1 to 3).
2. **Vacuum against sigma model?** Not separated (4.1).
3. **Monotone quantity or thresholds?** No sign for s ≥ 2 (Proposition 4). The threshold does not increase with s. It decreases (3.2).
4. **M1?** No control (Section 6).

*Relation to S1_VACUUM Theorem 4.* The exclusion of a self-similar loss at a point of 𝓘 uses s = 0, l = 0, 1 only: weight and sign together. The higher charges have a weight but no sign. So they add nothing there. In that class the solution is already flat.

## 6. Relation to M1

- *Size of the terms.* Linear theory, FPR [R]: ∂_uΨ₀^{(n+1)} = −(1/(n+1))(D̄D+½n(n+5))Ψ₀^{(n)}. On harmonics l this is the factor ((l−2)(l+3)−n(n+5))/(2(n+1)). It vanishes exactly at n = l−2 (Newman–Penrose constants). Over a time d and at distance v, successive terms of the 1/r series have the ratio ~ **l²d/v**, for bounded n < l.
- The critical angular scale of S1_WEAK is l ~ (v/d)^{1/2}. There the ratio is ~1. **All spins contribute equally, and the tower is no longer an expansion.** To bound all terms uniformly there is the same as the missing estimate.
- *Derivatives.* Q_s is bounded by s+2 angular derivatives of the news. The flux laws lose one derivative per spin. M1 needs a gain.
- *Limits.* Each Q_s(u), u < u\*, is a limit v → ∞ at fixed angular resolution. The first loss of 𝓘 is a loss of uniformity in v as u → u\*. A fixed number of charges cannot see it. S1_SCRI already states this for the ten constants. It now holds for each finite part of the tower.
- *Control.* The photon rocket has regular 𝓘 on each cut before u\*, so it has all charges there (with matter sources), and it loses 𝓘 in one direction.

So the higher charges do not control the shear at angular scale v^{−1/2}.

## 7. The no-go in one paragraph

*Every quantity at null infinity that is built locally from the 1/r expansion, has positive length weight, and satisfies a triangular flux law at most quadratic in the news and without its u-derivative is finite at u_O for every signal of finite energy, and its flux law restricts nothing.* The Q_s for s ≥ 0 are of this type. Quantities of weight zero (news, energy current) are pointwise free data. So asymptotic charges at 𝓘, of any spin, cannot prove or weaken M4. For M1, a finite set of charges is insufficient, and control of all of them at the critical scale is equivalent in strength to the missing bound [the last statement: linear theory only].

**When to reopen:** only if a new law at 𝓘 connects the charges with the *interior* (regular center or smoothness on N_O), or if a combination of charges of weight zero with a sign is found. By ledger 4.1 the second cannot hold for all solutions.

## 8. Prior work

| channel | result |
|---|---|
| arXiv sources read in part | 2112.15573, 2403.05195 (definitions, evolution equations), 2105.08079 (introduction, theorems), 1912.08478 (main theorem, gluing, norms), 2006.13757 (two theorems) |
| arXiv abstracts | 2407.07978 (logarithmic case), 2507.02237 (Newman–Penrose-like laws), 2507.07977 (peeling from initial data), 2512.00890 (charges of a *static* naked singularity, q-metric), 2608.16781 (tower on a null surface at finite distance), gr-qc/9805094, gr-qc/0411078 |
| arXiv search (4 queries), web (4), GitHub (2), Zenodo (1) | no use of the tower for critical collapse or censorship. Zenodo and GitHub: no hits. Physics Commons and Hexagon not searched |

Moments of the news as higher charges are known (2109.03832 [R in part]). The search is short. **No novelty claim.**

## 9. Three places where an error is most likely

1. **Is the triangular form true in the full theory for s ≥ 4?** The simple law is a truncation. Checked on the exact equations of G for Ψ₀² and Ψ₀³: right sides contain only lower orders, all terms have weight 4 and 5 (`checks.py` 1), at most one factor N. For general n, triangularity follows from the order in 1/r. I did not check the number of factors N for n ≥ 4, so Theorem 1 is stated for exact coefficients only up to n = 3. *Holds as stated.*
2. **Exponents with C(u_O) ≠ 0.** My first formula was wrong (exponents that increase without bound). The script refuted it: the term C·Q_{s−2}(u_O) keeps the exponent at γ+1 for s ≥ 3. The table in 3.2 is the corrected result. The conclusion needs only that the exponents are positive for s ≥ 1. *Holds.*
3. **Theorem 3 (b), direction of time and scope.** The cited theorem has data on past null infinity and an incoming cone, and solves to the future. Time reversal gives future null infinity up to u₁ and the outgoing cone u₁, solved to the past. This is the required configuration. The neighborhood is thin and not uniform at u_O. So (b) shows that 𝓘 up to each u₁ < u_O gives no restriction. It does not construct a vertex. *Holds with this scope.* The no-go (c) needs only (a) and Theorem 1.

*Not checked:* the exponents with drift (4.3) are scaling only; 2.3 (transfer to 𝓘) and the persistence of smooth 𝓘 in X_R are outlines; the proofs of cited theorems were not checked.

## 10. Files
`higher_spin/checks.py` (run with `../.venv/bin/python`, a few seconds), `higher_spin/checks.log`.
