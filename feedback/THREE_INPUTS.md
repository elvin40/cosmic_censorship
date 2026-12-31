# Three unused inputs, tested (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `three_inputs/`. Notation of OPEN_PROBLEM. H is the time after which φ changes sign (zero drift) or the period (drift).
Labels: **PROVED** (argument here, not refereed), **NUMERICAL** (double precision, no enclosure), **CONJECTURE**, **REFUTED**.

**Link to WCC/SCC.** Weak and strong censorship for generic smooth data both need a smooth growing mode at every collapse whose tip is not enclosed by trapped surfaces. This file tests three inputs for that statement in the round scalar model. It proves no case of either conjecture. One input (7.3) survives and is a candidate for a proof method.

| question | verdict |
|---|---|
| Q1, energy variation (7.1) | **REFUTED as posed.** A system with all laws, physical rate −0.050, and cH = 5.48 exists; solution 1 has cH = 6.8. A one-sided time average still separates the computed cases (2.11 against 3.45), without proof |
| Q2, exterior (7.2) | **Survives, weak evidence.** One echoing solution, (4,1), satisfies θ² ≥ ζ² on C (min 0.015), and it is trapped. No proof |
| Q3, cone field (7.3) | **REFUTED for the cone δθ ≥ 0. Survives for a cone with bounds in the core.** One cone with fixed constants is mapped strictly into itself across the sign change for P = 11.3 and P = 15.0, two grids each |

**Plain meaning.** We looked for a simple region in the space of disturbances that the evolution maps into itself. Such a region forces a growing disturbance. The first proposed region fails because of the center. A modified region works on the computer for both long-period solutions, and with other constants for three trapped ones.
**Implication:** a proof can try to establish this region for all long periods. It needs control of the wave reflection at the center. **Verdict: good for Q3, bad for Q1, neutral for Q2.**

---

## 1. Q1: variation of the wave energy

**Quantities.** Let e₊(t) and e₋(t) be the extreme eigenvalues of ∂_tP₀ relative to P₀, c = sup max(|e₊|,|e₋|), and A = ∫₀^H max(e₊,0)dt. The same with ∂_tP₁, P₁ = P₀+b, gives c₁ and A₁. For solutions 2 to 4, P₀ is not positive; there the reference is R₀ = 2∫(1−x)τ²+Var_{2x dx}(ψ̄).

| case (`q1_field.py`, `q1_sample.py`) | cH | A | c₁H | A₁ |
|---|---|---|---|---|
| solution 1 (two grids) | 6.8 | 2.11 | 17.1 | 8.15 |
| solution 2 (two grids, reference R₀) | 3.5 | 1.06 | 15.5 | 4.89 |
| solution 3 (one grid, reference R₀) | 5.3 | 1.16 | 18.8 | 4.78 |
| solution 4 (one grid, reference R₀) | 6.9 | 1.18 | 23.9 | 4.52 |
| K = 1/3 (N = 0) | 0 | 0 | 0 | 0 |
| 22 stored systems without growing mode: minimum (median) | 38.6 (80) | 9.7 (14) | 40 (126) | 7.0 (13) |
| 50 new random systems, rate < −0.05: minimum (median) | 28.1 (65) | 7.9 (14) | 40 (93) | 5.3 (12) |
| system optimized for cH, rate −0.050 | **5.48** | 4.56 | above 300 | – |
| optimized for A, rate −0.020 | 16.4 | **3.45** | above 700 | – |
| optimized for c₁H, rate −3.69 | 680 | 399 | **2.8 to 5.4** (depends on the grid) | – |

- Random systems suggest a clear separation (28 against 6.8). The optimization removes it.
- *Search* (`q1_opt.py`): evolution strategy over ζ, w_h, q_h, P₀ on the complement of h, and γ, with Law 6, 0 < q_h < 2 log(1+a), b ≤ 0, P₀ > 0.
- *Check by integration* (`q1_check.py`, 512 and 1024 points) of the first optimized system: rates 0.624 (shift, 1−κ), 0, 0, **−0.050**. Defects of the known solutions ≤ 8e−4, of Law 6 ≤ 5e−7. Off the grid: min P₀ = 0.252, max b < 0 except on constants, cH = 5.479.
- **So the threshold constant of 7.1 (called c₁ there) is at most 5.5, and not above 6.8.** The bound that solution 1 satisfies does not force a growing mode, even with L1 to L4 and Law 6. The variation of the full form P₁ does not separate the cases either.
- K = 1/3 has zero variation and N = 0. So no bound of this type works without zero drift.
- *What remains [CONJECTURE, weak].* A ≤ 2.11 in the four solutions, and the smallest value found in the stable systems is 3.45. The second number is the result of a local search and not a proved minimum. A threshold in dimension 4 also does not transfer to the operators in infinite dimension.
- *A transport inequality in the other direction does not exist.* In the true flow a perturbation can vanish in finite time (OPEN_PROBLEM 2.5). So transport gives no lower bound on the decay of a given perturbation.

## 2. Q2: θ² ≥ ζ² on C and the exterior

`flux.py`, two grids each; the exterior column is from STABLE_NAKED 4.3 and OPEN_PROBLEM 4. Put R = |c₀|/(Pκ).

| solution | min f, max f on C | part of the period with f < 0 | R | exterior |
|---|---|---|---|---|
| 1; 2; 3; 4 | −0.657, 0.209; −0.781, 0.727; −0.783, 0.780; −0.786, 0.786 | 0.74; 0.71; 0.73; 0.74 | 0 | untrapped (1 to 3) |
| (3,2) | −0.728, 0.796 | 0.56 to 0.61 | 0.71 | trapped |
| (2,1) | −0.260, 0.912 | 0.28 | 0.93 | trapped |
| (3,1) | −0.067, 0.832 | 0.125 | 1.02 | trapped |
| **(4,1)** | **+0.015**, 0.798 | **0** | 1.03 | trapped |
| (5,1) | −0.002, 0.790 | 0.05 | 1.03 | trapped |
| (6,1) | −0.029, 0.788 | 0.21 | 1.03 | trapped |
| K = 1/3 | 8/3 | 0 | √3 | trapped |

- **(4,1) is the first echoing solution found with θ² > ζ² on all of C.** So the hypothesis of 7.2 is not empty in the echoing class, and the conclusion holds there. The converse "trapped ⇒ f ≥ 0" is REFUTED by five of the six drift solutions.
- For (4,1), f > 0 everywhere and N = 4. So growth does not need "f < 0 somewhere".
- **Identity [PROVED].** *⟨aθ⟩ = c₀/P, so R is the absolute value of the mean of θ on C with weight a/κ.* Proof: average θ′ = aθ+ζ over the period, with ζ = −φ_C′, and use κ = ⟨a⟩. ∎ Also ⟨a⟩ = ⟨ζ²⟩, so R ≤ κ^{−1/2}.
- The critical ratio of SMOOTH_NAKED 3.4 is 1.0007 for cone data of the type in OPEN_PROBLEM 7.2. So Q2 would follow from two steps, both open: (i) regular center and f ≥ 0 imply R ≥ 1; (ii) R > 1 and f ≥ 0 imply a trapped sphere. The cone example of OPEN_PROBLEM has θ near 0.5, so R is near 0.5, and it violates (i), as it must. All data in the table agree with (i) and (ii).
- *Limit.* The test had little power. All known untrapped solutions have zero drift, and for these f < 0 somewhere is already a theorem. I found no proof of (i).

## 3. Q3: a cone field

### 3.1 The cone δθ ≥ 0 fails
Write τ = δθ and Jτ = average of τ over (0,x). σS is the map over H with the sign σ of the leading multiplier.
- **REFUTED [NUMERICAL].** The leading eigenvector has δθ, and also Jδθ, of both signs at each of the 9 to 16 phases tested for solutions 1 to 4 (`harnack_k2.log`). If σS maps a closed cone with nonempty interior into itself, the cone contains this eigenvector up to sign (iterate a ψ with ℓ(ψ) ≠ 0). So neither {δθ ≥ 0} nor {Jδθ ≥ 0} is such a cone. The sign change is in the core near the center.
- The left eigenvector ℓ has its weight in the core. For solution 4 at the phases 0.69 and 0.75 its density is 1 at x = 0.02 (normalized) and at most 2e−4 for x > 0.2 (`profiles_s4.log`).
- **Lemma [PROVED].** *Let τ be supported in x_c ≤ x ≤ 1 and L = log(1/x_c). Under the plateau flow, |τ(t)| ≤ e^{t}·I₀(2√(3tL))·sup|τ(0)|, I₀ the modified Bessel function.* Proof: with s = log x, Jⁿ has the kernel (s−s′)^{n−1}e^{−(s−s′)}/(n−1)!. So |Jⁿτ| ≤ (Lⁿ/n!) sup|τ|, and Σ(3t)ⁿLⁿ/(n!)² = I₀(2√(3tL)). ∎
 *Meaning:* for fixed L the plateau alone gives only the rate 1. More growth needs perturbations that reach down to the core. So the core cannot be treated as a small error, which 7.3 hoped for.

### 3.2 A cone with core bounds works
> K(x₀;m,M,α,β) = { m·Jτ ≤ τ ≤ M·Jτ for x ≥ x₀ ; α·Jτ(x₀) ≤ τ ≤ β·Jτ(x₀) for x < x₀ }.

The outer condition is invariant under the plateau flow if it is imposed at all x, since J is positive and commutes with e^{3tJ}.

> **Criterion [PROVED; input L5].** *Let N(ψ) = ∫₀¹τdx. Let σSᵏ map K into K, N ≥ 0 on K and not identically 0, and N(σSᵏψ) ≥ gN(ψ) on K with log g/(kH) > max(ρ_p,1). Then a smooth physical mode of rate ≥ log g/(kH) exists.*
> *Proof.* Take ψ in K with N(ψ) > 0. Then N((σSᵏ)ʲψ) ≥ gʲN(ψ), and N is bounded on L^p. So the spectral radius of Sᵏ is at least g. By L5 there is a smooth eigenvector of rate ≥ log g/(kH). It is above 1, so it is physical. ∎

**Test** (`common_cone.py`, `corecone.py`, `corescan2.py`). Each constraint of the image is minimized over K by a linear program (150 to 310 programs per case). "Invariant" means that every minimum is positive.

*One set of constants, m = 1.07, M = 1.6, α = −0.4, β = 1.8, k = 1:*

| solution | grid | phase, x₀ | result | rate from the criterion | true rate |
|---|---|---|---|---|---|
| 3 | 127 nodes | 0.64, 0.15 | **invariant** | ≥ 2.48 | 3.092 |
| 3 | 133 nodes | 0.63 to 0.65, 0.14 and 0.15 | **invariant** (6 of 6) | ≥ 2.43 to 2.65 | |
| 4 | 133 nodes | 0.78, 0.05 | **invariant** | ≥ 2.81 | 3.213 |
| 4 | 127 nodes | 0.77, 0.045 and 0.05; 0.78, 0.05 | **invariant** (3 of 3) | ≥ 2.77 to 2.86 | |
| 2 | 109 nodes | three phases | not invariant (20 or more of 216 constraints fail) | – | 2.877 |
| 5 (background not resolved) | 155 nodes | phases 0.70 to 0.84 | not invariant (5 or more of 308 fail) | – | 3.15 |

*Constants adapted to each solution* (widened by 2 to 10 % around the eigenvector):

| solution | result |
|---|---|
| 1 | one core interval: no cone (181 tried). Two core intervals: invariant for k = 2 |
| 2 | one core interval: invariant for k = 2 only. Two: invariant for k = 1, rate ≥ 2.44 at 10 % |
| 3 | one interval: invariant, k = 1, up to 10 % |
| 4 | one interval: invariant, k = 1, up to 5 % |
| 5, provisional | two intervals: invariant, k = 1, up to 10 % at x₀ = 0.02 |
| (3,2), (5,1), (6,1) | one interval, k = 1: **invariant** on two grids each, rate ≥ 1.8 to 1.9 |

- For (5,1) and (6,1) one set of constants works for both: m = 1.2, M = 4.5, −α = β = 2.4, x₀ = 0.1. For (3,2) it fails.
- *Control K = 1/3.* No cone that satisfies the criterion can exist, since N₁ = 0. The four best candidates around the shift are not invariant (worst margin −7 to −15).
- The symmetric choice −α = β fails for solutions 1, 3, 4, and works for solution 2 only in a marginal case. The lower core bound must be tighter than the upper one.

### 3.3 What this shows, and what it does not
- **The passage across the sign change of θ, with the reflection at the center, maps an explicit cone strictly into itself for the two resolved long-period solutions, with the same four constants.** This is the numerical form of a positive answer to 7.3, for a modified cone. The gain relative to the leading multiplier is 0.02 to 0.08 and does not fall from solution 3 to solution 4.
- *The evidence is weaker than it looks in three ways.* (1) The constants were chosen after the eigenvector was known. Near a simple, dominant, real multiplier with a large gap, a narrow cone around the eigenvector is always invariant after enough periods. The content is the small number of constants, k = 1, and that they are shared. (2) Two solutions show no trend. (3) x₀ must be adapted: 0.15, then 0.05. Inequalities are imposed at the grid nodes only.
- *What a proof needs:* (a) asymptotics of the passage for P → ∞ with an error bound in the norm of K; (b) the reflection at the core as an explicit operator, with the sign α ≥ −0.4; (c) existence of such solutions is not needed for a statement "for all P ≥ P₀".
> **Conjecture.** *Constants m, M, α, β and P₀ exist such that every zero-drift echoing solution with P ≥ P₀ and P(1−κ) bounded has a phase and an x₀ for which σS maps K strictly into itself with rate above 1.* Then N₁ ≥ 1 for all of these.
- *Vacuum.* The criterion uses only an invariant cone and the essential rate. L5 has a vacuum counterpart (OPEN_PROBLEM 8). The plateau state has none that is known.

## 4. Fourth input
The positivity of ℓ on the narrower cone {m·Jτ ≤ τ ≤ M·Jτ at all x} is new. For solutions 2 to 4 each such perturbation with m = 0.7, M = 2.05 grows in N over one and two half periods on most of the plateau (`harnack_s3_s4.log`, `harnack_k2.log`). For solution 4 the rate is ≥ 2.79 after one half period and ≥ 3.00 after two, at phase 0.72. The image leaves this cone in the core, for x < 0.04. So it gives growth over finitely many periods only, and no mode.

## 5. Limits
- No enclosure, no referee, no literature search, and no claim of novelty.
- An earlier run of `harnack.py` for solution 4 is in `harnack_s3_s4.log`. Its lines with "nan" or "0 nodes" are not valid, because linear programs failed on badly scaled data. The corrected script scales them and counts unsolved programs; `harnack_k2.log` is valid.
- The background of solution 5 has a residual that does not vanish. Its rows are provisional.
