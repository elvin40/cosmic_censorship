# Does a zero-drift echoing solution without growing mode contradict the equations? (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `no_mode/`.
Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center, 3+1. Notation of RETURN_MAP 1.1 and REVIEW_RETURN_MAP.
Levels: **PROVED** (argument here, not refereed, from the named inputs); **NUMERICAL** (double precision, no enclosure); **OUTLINE**; **OPEN**; **REFUTED**.
[RRM] = REVIEW_RETURN_MAP, [RM] = RETURN_MAP, [R2], [EE] = EXIT_ECHO.

**Link to WCC/SCC.** Weak censorship for generic smooth data needs that each collapse with an unenclosed tip is unstable under smooth perturbations. In the round model [RRM] reduces this, for one zero-drift echoing limit, to one inequality on the mass response. This file tries to close that inequality. It does not close it. It proves that some sets of facts do not imply it, and it gives a criterion that also covers drift. It gives nothing on strong censorship.

## 0. Results

**One line: the theorem is not proved. Strategies A, B, and C stop at one line: no estimate connects the smoothness of h(t₀) at the past cone C with the late response.**

| no. | statement | level |
|---|---|---|
| 0.1 | **Proposition 1.** For each smooth echoing or self-similar Z, each finite T, and each smooth ψ there is a smooth ψ_T with the same response as ψ up to T and response exactly 0 after T+P. ψ_T differs from ψ only on rays that reach the center after T. So no property of the response on a finite time interval gives a growing mode | PROVED (2.2); checked on solution 1 and K = 1/3 |
| 0.2 | **Proposition 2.** The two-variable argument of Strategy A gives no contradiction. A periodic linear flow with no physical mode exists that has the true a, ζ, θ, the true flux equation on C, the true coordinate modes, and the true values of q_{h(t₀)} and of ∂_t q(t;t₀) at t = t₀, for all t₀ | PROVED (2.3) |
| 0.3 | The step "c_h = 0, so q_h → τ(a−ζ²), against q_h ≥ δ₀" is **REFUTED** as an inference. The bound δ₀ is for the profile h(t), and the limit is for the evolved perturbation | PROVED (2.1) |
| 0.4 | **Theorem 1.** Three criteria: (a) a response ≥ 0 that does not decay exponentially, zero drift; (b) **any drift:** a response with growth rate above 1−κ; (c) a part of the added mass that is not radiated through C gives a mode with rate ≥ 1+κ | PROVED (3.1) |
| 0.5 | In terms of loss: K = 1/3 has loss = 2a exactly, the border of (b). Solutions 2 and 3 have loss < 2a at every time tested. Solution 1 has it in the mean only | exact for K = 1/3; NUMERICAL (3.2) |
| 0.6 | **Proposition 3.** Strategy C is equivalent to criterion (a): an invariant cone with nonnegative mass response exists if and only if a response of this type exists | PROVED (4.1) |
| 0.7 | The cone "more mass at every radius" is not invariant, for solutions 1, 2, 3, and K = 1/3 | NUMERICAL (4.2) |
| 0.8 | The shift coefficient of the amplitude perturbation has both signs over the phases, for solutions 1, 2, and 3. So "c > 0" ([RM] 4.4) is not available as a general input | NUMERICAL (2.4) |

**Plain meaning.** We assumed a pulsating collapse that no disturbance can destabilize, and we looked for a contradiction. We compared what a stronger wave does at the moment when it is added with what must happen much later. These two facts do not conflict, because a change of the wave very close to the last light ray can cancel every later effect. Only the smoothness of the wave at that ray limits such a change. A proof must use this smoothness with numbers, and we have no such estimate.
**Implication:** arguments that use only signs at the insertion time, or over finitely many echoes, are excluded. **Verdict: bad for the three strategies as proposed, neutral for the conjecture, good for the drift case, which now has a criterion.**

---

## 1. Setting

t = −log r_C, x = r/r_C, h = ∂_r(rφ), θ = h−h̄, G = g/ḡ(1), B = ḡ/ḡ(1). Label frame: h_t = (B−x)h_x+(G−B)θ/x on 0 ≤ x ≤ 1. S(t,s) = linearized flow, L = generator, D = Lh−h_t.
On C: θ′ = aθ+ζ, a′ = (1+a)(a−ζ²), κ = ⟨a⟩ = ⟨ζ²⟩, f = θ²−ζ², b′ = 1−a. *Zero drift* means ⟨ζ⟩ = 0.
q_ψ(t) = response of log(1+a_C) at fixed V and fixed r_C. q_h = value for ψ = h at the insertion time. For every ψ
 (1.1) q′ = (1+a)q−2ζδζ, with δζ = −(δφ_C)′.
On one cone, from ζ_σ = −aζ−θ and B = exp∫_0^σ a:
 (1.2) ζ = −∫₀¹Bθ dx/x.
**No-mode hypothesis (NM):** no physical multiplier with |z| ≥ 1. Then by [RRM] Lemma A, for every smooth ψ
 (1.3) q_ψ = c·e^{b}f+τ(a−ζ²)+O(e^{−νt}).

---

## 2. Strategy A

### 2.1 The proposed contradiction and its gap
Let q(t;t₀) be the response at t of h(t₀) inserted at t₀.
- True: q(t+P;t₀+P) = q(t;t₀); q(t₀;t₀) = q_{h(t₀)} ≥ δ₀ > 0; under (NM), q(t;t₀) has the form (1.3) with c(t₀), τ(t₀).
- **The gap.** Sign of f and growth of b show: if q(t;t₀) is bounded below for t → ∞, then c(t₀) = 0. No lower bound for t → ∞ is known. The bound δ₀ holds only on the diagonal t = t₀. The two agree up to ∫S D, which is the open term.
- **Differentiation in t₀.** h′ = Lh−D gives ∂_{t₀}[S(t,t₀)h(t₀)] = −S(t,t₀)D(t₀). In spectral parts, with ĉ the coefficient relative to the periodic shift vector and ℓ̂_s, ℓ₀ the left eigenvectors of shift and phase:
 (2.1) ĉ′ = (1−κ)ĉ−ℓ̂_s(D), τ′ = −ℓ₀(D). *So* (1−κ)⟨ĉ⟩ = ⟨ℓ̂_s(D)⟩ and ⟨ℓ₀(D)⟩ = 0.
 This is Identity B of [RM] for the two coordinate modes. It holds for each periodic linear flow and each periodic curve h, with D defined by D = Lh−h′. So it is an identity and not a restriction. A contradiction would need a sign of ℓ₀(D). No sign is known. ℓ₀ is not a positive measure: near x = 1 its density has the exponent −1/(1−κ) < −1, so it is a finite-part distribution [the exponent is a formal local computation].

### 2.2 Finite times decide nothing
> **Proposition 1 [PROVED; input: [R2] Corollary 4].** *Let Z be smooth, echoing or self-similar, nonflat, regular center, untrapped up to C. Let ψ be smooth on [0,1], T > t₀, t₁ = T+P. There is a smooth ψ_T on [0,1] with q_{ψ_T} = q_ψ on [t₀,T] and S(t,t₀)ψ_T = 0 for t ≥ t₁. ψ_T = ψ on all rays that reach the center before T.*

*Proof.*
1. *Prescribed δζ.* Let δζ be smooth on [t₀,t₁] and zero near t₁. Solve ψ_t = Lψ backward from ψ(t₁) = 0. Backward in t the rays x′ = −(B−x) enter at x = 0, because B(t,0) > 0. They do not cross x = 1. So one boundary value ψ(t,0) is needed. Take the mean of the linearized flow over [0,1]:
 −δζ = ∫₀¹(B−x)ψ_x dx+(bounded functional of ψ(t,·)) = −B(t,0)ψ(t,0)+(bounded functional of ψ(t,·)).
 So ψ(t,0) is a bounded functional of ψ(t,·) and δζ. The problem is a linear transport equation with bounded nonlocal terms. Iteration on short intervals gives a unique solution on [t₀,t₁]. The equation at x = 0 gives ψ_x(t,0) from ψ_t(t,0), and so on for higher derivatives. The data vanish near t₁, so there is no corner condition. ψ is smooth on [0,1].
2. *Choice of δζ.* On [t₀,T] take δζ_ψ. On [T,t₁] continue smoothly to zero such that
 ∫_T^{t₁}exp(−∫_T^s(1+a))2ζδζ ds = q_ψ(T).
 This is possible, because ⟨ζ²⟩ = κ > 0, so ζ ≢ 0 on a period. The response solves (1.1) with value 0 at t₁. So it has the value q_ψ(T) at T, and it equals q_ψ on [t₀,T].
3. *Location.* w = ψ_T−ψ has δζ = 0, q = 0 on [t₀,T]. The backward solution on rays that enter the center before T depends only on the data on C before T. So w is a constant there; remove it. ∎

- **Consequences.** (i) The set of ψ whose whole perturbation vanishes after a finite time is large for *every* Z, stable or not. (ii) "q_h > 0 during n echoes" does not give a mode, for any n. (iii) (M) and Theorem 2′ (d) of [RRM] are statements on the behavior of h at x → 1. The rays that enter the center after T lie at 1−x ≲ e^{−b(T)}, up to constants. The cost of the change is the size of ψ_T−ψ in C^j, j > κ/(1−κ).
- *Check* (`two.py`, part 3). Least squares for ψ_T: response of h on [t₀,t₀+H/2], and 0 on [t₀+H,t₀+3H].

| solution | nodes | error on the first interval | response on the second | response of h there |
|---|---|---|---|---|
| 1 | 105 / 151 | 2e−9 / 5e−11 | 1e−4 / 1e−5 | 7.0e5 |
| K = 1/3 | 57 / 99 | 2e−7 / 6e−8 | 3e−7 / 4e−8 | 11.3 |

 For solution 2 the residual response is 1e5 against 5e14 (162 nodes). This is not a clean test.

### 2.3 The diagonal data are consistent with (NM)
> **Proposition 2 [PROVED].** *Let Z be echoing with zero drift, and a, ζ, θ its functions on C. There are a P-periodic linear flow on ℝ⁴, a P-periodic smooth curve h(t₀), and P-periodic linear functionals q_t, δζ_t with these properties.*
> *(i) Each solution satisfies (1.1). (ii) The multipliers are e^{(1−κ)P}, 1, e^{−νP}, e^{−νP}. The first two modes have the responses e^{b}f and a−ζ². (iii) For all t₀, q(t₀;t₀) and ∂_tq(t;t₀) at t = t₀ are equal to the values of the true flow for the amplitude perturbation.*

*Proof.* Fix ν > 0, β = q_h > 0, δζ_h the true value at insertion. Put C₀ = (1+κ+ν)/κ and
 R′/R = 1+a+ν−C₀ζ², ϕ′ = ζ, e = (cos ϕ, sin ϕ), e^⊥ = (−sin ϕ, cos ϕ), p = Re.
R is periodic, since the mean of the right side is 0. ϕ is periodic, since the drift is 0. On v ∈ ℝ² let the flow be e^{−ν(t−t₀)}v and q_t(v) = p(t)·v. Then (1+a)q−q′ = ζ[C₀p−Re^⊥]·v. So (1.1) holds with the smooth functional δζ = ½[C₀ζp−Re^⊥]·v. Add the two coordinate modes; for these, (1.1) holds with δζ = e^{b}(ζ′−aζ−θ) and δζ = ζ′. Let
 h(t₀) = (β/R)(e+k e^⊥), k = C₀ζ−2δζ_h/β,
with coordinate parts 0. Then q(t₀;t₀) = β, and ∂_tq at t = t₀ is β(1+a+(k−C₀ζ)ζ) = (1+a)β−2ζδζ_h. ∎

- *Check* (`two.py`, part 2): the defect of periodicity of p is ≤ 5e−7 and the values on the diagonal agree, for solutions 1, 2, 3.
- **Meaning.** Floquet structure, Lemma A, the flux equation, q_h ≥ δ₀ at all phases, and the full first-order behavior at insertion do not exclude (NM). This model is not the field equation. It refutes the implication from the listed facts to a mode. The equations inside C at t > t₀ are not among these facts. Proposition 1 refutes the implication from responses on a bounded time interval.

### 2.4 What happens in the true solutions
q_{h(t₀)} = growing physical part + shift + phase + rest (`two.py`, part 1; same values on two grids to 1e−3 for solutions 1 and 2) [NUMERICAL]:

| solution, phase | q_h | growing | shift | phase | rest | f |
|---|---|---|---|---|---|---|
| 1, 0 | 0.477 | +0.695 | −0.378 | +0.133 | +0.027 | −0.642 |
| 1, 0.5 | 0.457 | +0.186 | −0.050 | +0.250 | +0.071 | +0.152 |
| 2, 0.375 | 0.672 | −0.048 | +0.044 | +0.686 | −0.010 | +0.685 |
| 2, 0.5 | 0.975 | +0.621 | +0.095 | −0.137 | +0.396 | +0.260 |
| 3, 0.125 | 0.428 | +0.893 | +0.272 | −0.911 | +0.173 | −0.573 |

- At some phases the phase mode and the decaying part give more than half of q_h. So positivity at insertion is not produced by the growing mode.
- Shift part divided by f is the coefficient ĉ, up to a positive factor. It is 0.59 at phase 0 and −0.33 at phase 0.5 of solution 1. So ĉ has no fixed sign.
- **First failing line of Strategy A:** a sign or a lower bound for ℓ₀(D), or for c(t₀), that does not use the spectrum.

---

## 3. Strategy B: exact criteria

### 3.1 Theorem
> **Theorem 1 [PROVED; inputs [RRM] Lemma A, Lemma 1′, [R2] Corollary 4].** *Let Z be smooth, nonflat, echoing, regular center, untrapped up to C. Let ψ be smooth, q = q_ψ.*
> *(a) Let f < 0 somewhere (automatic for zero drift). If q ≥ 0 at all late times and q is not O(e^{−εt}) for any ε > 0, there is a physical mode with |z| ≥ 1.*
> *(b) No condition on the drift; Z may be self-similar. If limsup t^{−1}log|q| = ρ > 1−κ, there is a physical growing mode with Re λ ≥ ρ. In particular it is sufficient that q > 0 at late times and*
>  (3.1) *∫_{t₁}^t(ℒ−2a)ds ≤ −εt+const, ℒ := 2ζδζ/q ("loss"), ε > 0.*
> *(c) U(t) := q(t)exp(−∫_{t₀}^t(1+a)) satisfies U(t) = q(t₀)−∫_{t₀}^te^{−∫(1+a)}2ζδζ ds. If U does not tend to 0, there is a physical growing mode with Re λ ≥ 1+κ. So under (NM), for every smooth ψ,*
>  (3.2) *q_ψ(t₀) = ∫_{t₀}^∞exp(−∫_{t₀}^s(1+a))2ζδζ ds.*

*Proof.* (a) Under (NM), (1.3) holds. f has both signs. If c ≠ 0, q has values that tend to −∞. So c = 0. Then τ(a−ζ²) ≥ 0 with mean 0, so it vanishes, and q = O(e^{−νt}). Contradiction.
(b) Lemma A without (NM): the coordinate modes have growth rates 1−κ and 0. A larger rate comes from a physical mode. By (1.1), (log q)′ = 1+a−ℒ = b′+(2a−ℒ). With (3.1), q ≥ const·e^{b+εt}, and b = (1−κ)t+O(1).
(c) Integrate (1.1). If all physical modes have Re λ < 1+κ, then q = O(e^{(1+κ−ε)t}) for some ε > 0, since 1−κ < 1+κ. So U → 0. ∎

- (a) replaces "liminf q > 0" of [RRM] Theorem 2′ (a) by a weaker hypothesis.
- (b) needs no sign change of f. *It is the extension to drift.* For exit one needs |z| > 1, and (b) gives it.
- (c) in words: without a mode of rate ≥ 1+κ, all added mass is radiated through C.

### 3.2 Values [NUMERICAL] (`loss.py`, `loss.log`)
Amplitude direction, 8 or 9 start phases, 4 basic times.

| solution | κ | largest rate | ℒ−2a, maximum at late times (share of times > 0) | ℒ−(1+a), maximum at late times | U at 4H relative to start |
|---|---|---|---|---|---|
| 1 (105, 151 nodes) | 0.386 | 2.674 | +0.48 (0.11 to 0.15) | −0.23 | 2e3 to 1.2e4 |
| 2 (96, 162 nodes) | 0.661 | 2.877 | −0.23 (0) | −0.83 | 5e7 to 4e8 |
| 3 (127 nodes) | 0.768 | 3.092 | −0.53 (0) | −1.12 | ≥ 1e13 |
| (5,1), drift (163) | 0.805 | 2.315 | +4.5 (0.13) | +3.8 | ≥ 2.8e4 |
| (6,1), drift (131) | 0.840 | 2.276 | +3.7 (0.12) | +3.0 | ≥ 1.9e4 |
| K = 1/3 (99, 163 nodes) | 1/3 | 2/3 | +0.008 → 0 | −0.66 | 6e−3 → 0 |

- **K = 1/3 is the border of (b).** There the response is the shift, so ℒ → 2a = 2/3 exactly. (a) is silent since f > 0. (c) is silent since U → 0. So the control escapes each criterion at a named place.
- In all five echoing solutions the largest rate is above 1+κ, so (c) detects it. "Every zero-drift Z has a mode with rate ≥ 1+κ" is a stronger conjecture than needed; it is supported here only by these cases.
- For solutions 1, 2, 3, and K = 1/3, ℒ < 1+a at every time computed, so q increases at each moment. For (5,1), (6,1) it does not.

### 3.3 Where B stops
- *At insertion.* For the five echoing solutions and K = 1/3, ℒ_h < 1+a at each phase, with margin ≥ 0.59 (0.26 for K = 1/3). So one can ask for a one-cone inequality. **It is REFUTED for general profiles, in closed form:** θ = sx, s → 0. (1.2) gives ζ = −s, q_h = 2s²/3, 2ζδζ = 2s², so ℒ_h → 3 > 1.
- *Along the evolution* a bound of ℒ needs a bound of δζ. This is (1.2) for the evolved perturbation. By Proposition 1 no bound on a finite time is sufficient.
- *Two-ray identity.* [RM] 2.4 gives its linear form without a sign. I found no use of it at a zero of f.
- **First failing line of Strategy B:** for h(t₀), one zero t₀* of f, and all large j, a lower bound for the variation of q(t₀*+jP;t₀). No formula for the late response exists except through ℓ.

---

## 4. Strategy C: cones

### 4.1 Equivalence
For t let 𝒞_t = {ψ ∈ C^j([0,1])/constants : q_t′[S(t′,t)ψ] ≥ 0 for all t′ ≥ t}.
> **Proposition 3 [PROVED].** *𝒞_t is a closed convex cone, P-periodic, and S(t′,t)𝒞_t ⊂ 𝒞_{t′}. Each invariant family of cones on which the mass response is ≥ 0 is contained in it. Let f < 0 somewhere. If some such family contains a smooth ψ whose response does not decay exponentially, a physical mode with |z| ≥ 1 exists. The existence of such a family is equivalent to the hypothesis of Theorem 1 (a).*

*Proof.* The first statements follow from the definition, since q_t is bounded on C^j. The third is Theorem 1 (a). For the equivalence: if q_ψ ≥ 0 for t ≥ t₁, then S(t₁,t₀)ψ ∈ 𝒞_{t₁}. ∎
- So a cone argument contains no additional information. It needs a cone that is described *without* the evolution, and a proof of invariance on C.
- The shift mode is not in 𝒞_t up to sign, by Lemma 1′. This is the only place where zero drift enters. For K = 1/3 the shift is in 𝒞_t.

### 4.2 The candidate "more mass at every radius"
Cone {ψ : δa(x) ≥ 0 for all x ≤ 1}. By (1.1), invariance needs: δa(1) = 0 implies ζδζ ≤ 0. Linear programs (`two.py`, part 4), ψ of degree 12 with bounded coefficients, 8 insertion phases; constraints at the nodes x > 0.02 [NUMERICAL]:

| solution | (minimum)/(maximum) of the later response over the cone, within one basic time, smallest value over the phases | after time | phases with ratio ≤ −0.1 |
|---|---|---|---|
| 1 (105, 151 nodes) | −0.98 | 0.78 | 8 of 8 |
| 2 (96 / 162 nodes) | −0.46 / −0.49 | 0.58 | 4 of 8 |
| 3 (127 nodes) | −0.42 | 0.85 | 1 of 8 |
| K = 1/3 (57, 99 nodes) | −0.38 | 1.64 | all (Z is stationary) |

- So this cone is not invariant, and elements of it lose the sign of the mass response within one basic time. A larger cone does not help: it contains the same elements.
- A smaller cone must contain h(t₀) at all phases, or another ψ with a response that does not decay. I found no candidate. At the plateau state the cone δθ ≥ 0 is invariant ([R1] Theorem 2); the passage through the center is missing there.
- **First failing line of Strategy C:** invariance on the face δa(1) = 0. There q′ = −2ζδζ, and δζ = −∫(Bδθ+θδB)dx/x has no sign that follows from the sign of δa.

---

## 5. Controls

| control | where the argument stops |
|---|---|
| K = 1/3, N = 0 | Theorem 1 (a): f = 8/3 > 0. (b): rate equal to 1−κ, not larger. (c): U → 0. Proposition 2 is not applicable (ϕ is not periodic) |
| stable naked sigma-model solution | not in this model. Proposition 1 uses only a transport equation with bounded nonlocal terms, so I expect the same obstruction there [not checked]. It is consistent: a sign at finite times cannot distinguish stable from unstable solutions |
| "not hidden" | is not a hypothesis anywhere in this file |

## 6. Nonzero drift
- Theorem 1 (b) and (c) hold for each drift. (b) asks that a perturbation grows faster than the shift of the label.
- All solutions computed here with drift satisfy it (2.315 > 0.195; 2.276 > 0.160) [NUMERICAL]. The pointwise form ℒ < 2a fails there.
- For θ² ≥ ζ² on C, positivity of the response is not sufficient (K = 1/3). Growth above 1−κ is needed. K = 1/3 has equality, so no strict inequality can hold for all solutions with drift. A statement for this class must exclude K = 1/3 by another property.
- **First failing line:** the same as in 3.3.

## 7. Vacuum form
Frame centered at O, t = −log(scale). I assume that all coordinate modes have rates ≤ 1, as for a translation that is regular at O. *This is a hypothesis.* It needs a check for vertices with Killing fields X, [K,X] = −cX, c > 1 (Kasner has such fields).
> **(V′) [OUTLINE].** *Let g₀ be a homothetic or echoing vacuum vertex, regular center, metric smooth across N, with (H1), (H2). If a smooth solution of the linearized equations has, modulo gauge that fixes O, growth rate above 1, then a growing mode exists that is not a coordinate mode.*
- This is the analog of Theorem 1 (b). Under the hypothesis on the coordinate modes it follows from the spectral theorem (ledger 5.9 (a); in the echoing form not written). It uses neither the sign of the net shear flux nor zero drift. For the exit theorem one needs N > m (ledger 3.10).
- It is silent for Kasner (−1,2,2)/3, whose growing modes have rates 2/3, 1/3, 1/3. So it is sufficient and not necessary.
- **First missing step:** the list of the coordinate modes with their rates. *Second:* a lower bound for the growth of one explicit perturbation. Already on one cone the sign of the change of the Hawking mass with the shear amplitude is not known for strong shear ([RRM] 3.3).
- *Transfer of Proposition 1* [OUTLINE]: solve the linearized equations backward from N with shear that is cut off near O. If this problem is well posed, no finite-time property of the shear flux through N decides stability. First missing step: well-posedness of this backward problem with a regular center, for sections of N that are not round.

---

## 8. Conclusion

| strategy | result | first failing line |
|---|---|---|
| A | the two-variable identity is consistent with (NM) (Propositions 1, 2) | sign of ℓ₀(D) or c(t₀) without the spectrum |
| B | criteria (a), (b), (c); control at the border | lower bound for the late response of one explicit ψ |
| C | equivalent to criterion (a) | invariance on the face δa(1) = 0 |

**What is missing in all three:** an estimate that uses the C^j norm of h(t₀) at C, j > κ/(1−κ), uniformly in t−t₀. By Proposition 1, the response on [t₀,T] alone does not determine whether the later response vanishes.
**Next step with a definite output:** quantify Proposition 1. Let m_j(T) be the minimum C^j norm of a perturbation with the response of h up to T and response 0 after T+P. Under (NM), h minus its two coordinate parts decays, so the correction needed after time T is small in C^j at time T. A lower bound of m_j(T) from the equations near C would be the missing input.

## 9. Weak points
| place | risk | check |
|---|---|---|
| Proposition 1, step 1 | the boundary value at x = 0, and smoothness there | coefficient B(t,0) > 0 always; numerical test on two solutions. A second reader should write the higher derivatives in full |
| Theorem 1 (c) | the sentence uses Lemma A, which has one reader | shift and phase have rates 1−κ, 0 < 1+κ; K = 1/3 gives U → 0 |
| Table 4.2 | constraints only at nodes, degree 12 | two grids for solutions 1, 2, K = 1/3; one grid for 3. Small ratios (abs < 0.05) are not interpreted |

## 10. Files and limits
- `lib.py` (loads backgrounds with the head of `review_return_map/sweep.py` and `return_map/family.py`, so it is not independent of them), `loss.py`, `two.py`; logs `loss.log`, `two.log`. Memory at most 0.76 GB, each run below 1 minute, one process at a time.
- *Error of mine, corrected:* the first version took the mean over the whole grid and not over [0,1], where the grid extends beyond C. It showed as ⟨ζ²⟩ ≠ κ. The logs are from the corrected version.
- Only the statements in Sections 2 to 4 marked NUMERICAL were computed. Solutions 4, 5, (3,2) were not run here. No solution with zero drift and N = 0 is known, so no direct test of (NM) is possible.
- *Read:* ESTABLISHED_2, REVIEW_RETURN_MAP, R2 in full; RETURN_MAP almost in full; R1, R1_CERT, EXIT_ECHO in part. No literature search. **No claim of novelty.** No existing file was changed. No git command was run.

**Model stability statement for zero-drift echoing solutions: reduced to [one smooth perturbation whose mass response is ≥ 0 at late times and does not decay exponentially, or does not converge at one zero of θ²−ζ²; for "growing" and not only "growing or neutral", the response must grow exponentially]; this statement is OPEN.**
