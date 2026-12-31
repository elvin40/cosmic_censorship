# The pointwise inequality for √S on a cone: refuted, and replaced by a weaker one (2026-12-30)

Notation of SQRTS.md: y = label of the outgoing cone, v = label of the ingoing ray, λ = ∂_v r = e^{−K}, w = 1−λ, S = v−y−r = ∫_y^v w, ρ = S′/S. A prime is the derivative along a line in data space. μ = 2m/r, L₀(v) = ∫₀^vθ₀²dr/r on the first cone.
The inequalities:
- **(V):** w″ − ρw′ + ½ρ²w ≥ 0. Equivalent: S″ − S′²/(2S) is nondecreasing in v.
- **(V1):** wS″ + Sw″ − S′w′ ≥ 0. Equivalent: 2SS″ − S′² is nondecreasing in v.
- **(R):** along lines through zero data, s ↦ √(1−λ(y,v;sh)) is convex.

Labels: PROVED (argument given here), SYMBOLIC (identity checked by computer algebra), NUMERICAL (double precision, not certified), REFUTED, OPEN. One author, no second reader. Files: `localv/`.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **(V) is false for general lines.** It fails for smooth data on cones y > 0 near the center (Section 2). | REFUTED: PROVED for regular solutions near y = 0 |
| 1.2 | (V) also fails for explicit smooth data for which all rays arrive, with sup μ = 0.447. Relative size −0.0165 and −0.0289. Two codes, up to three grids. | REFUTED, NUMERICAL |
| 1.3 | On the first cone (limit y → 0), (V) holds for all data with L₀(v) ≤ a, and all directions, if and only if a ≤ a*. | equivalence PROVED; a* = 13.77 NUMERICAL (proved before: a* ≥ 2.4) |
| 1.4 | **(V1) is weaker than (V) where S″ − S′²/(2S) ≥ 0, and it still implies that √S is convex.** | PROVED (3.1) |
| 1.5 | **Theorem 1.** On the first cone (V1) holds for all data, all directions, and any field strength. | PROVED (Section 4) |
| 1.6 | (V1) holds for null dust at any strength, and locally near zero data at fourth order (as in SQRTS.md 3.7). | PROVED (3.2) |
| 1.7 | **Theorem 2.** On the first cone √(1−λ) is convex along every line through zero, at any strength. So (V) also holds there on these lines. | PROVED (Section 5) |
| 1.8 | (V1) at all labels for all data; (R) at all labels for all data. | OPEN; no violation in the tests (Section 6) |
| 1.9 | √S is convex; sharper form 1 − S′²/(2SS″) ≥ S/(v−y). Both are not refuted. They hold on the counterexamples to (V). | OPEN, NUMERICAL |
| 1.10 | The difference between the field and null dust is one term: 2AA″ − A′² with A = r(1−λ) (3.2). The central lapse is not the obstruction (3.4). | PROVED, SYMBOLIC |

1.11 **Plain meaning.** The proposed pointwise inequality is wrong. It fails for fields that vary slowly over many length scales, and the earlier searches did not reach such data. The claim that it should prove (convexity of √S) survives. A slightly weaker pointwise inequality also implies that claim. It is now proved near the center for fields of any strength, and it passed all tests elsewhere. For the ordering of the blueshift in the amplitude, inequality (R) on lines through zero is enough.

## 2. Refutation of (V)

2.1 **Reduction [PROVED].** Put Y_t = e^{L₀(t)} − 1 and X = mean of Y_t over t ∈ [0,v]. For y → 0, S/y → X and w/y → (Y_v−X)/v. With f_t(ρ) = Y_t″ − ρY_t′ + ½ρ²Y_t, (V) becomes
 (2.1) f_v(ρ) ≥ mean of f_t(ρ) over t, at ρ = X′/X.
- The Lemma of SQRTS.md 4.3 says f_t(ρ_v) ≤ f_v(ρ_v), ρ_v = Y_v′/Y_v. SQRTS.md notes that it is false for large L₀, but it treats it only as a sufficient condition. **It is also necessary.**
- *Proof.* Let L₀ be close to a step function: the state (L₀,L₀′,L₀″) is that of t on a fraction p of [0,v], and that of v on the rest. Then (2.1) is p·[f_v(ρ) − f_t(ρ)] ≥ 0, and ρ → ρ_v as p → 0. So a pair with f_v(ρ_v) < f_t(ρ_v) gives a violation for small p. ∎

2.2 **Explicit violation [PROVED, interval arithmetic]** (`exact.py`, item 5). State t: L₀ = 30, L₀′ = 1.7, L₀″ = 1.7²/60. Increment to v: ½, −0.7, 0.49. Fraction p = 1/100. The left side minus the right side of (2.1), times e^{−30.5}, is −1.42714e−4 (enclosure of width 1e−44). (V1) at the same place is positive.
- *Realization.* Before t, θ₀ is constant in log r over many scales, very close to the center, and the direction is a multiple of θ₀. The increment is a narrow pulse at r = pv. Its direction is a negative multiple. Smooth data come arbitrarily close to the step function, and the states stay bounded, so the means converge.
- *From the limit to y > 0.* For smooth data S/y and w/y, with two amplitude derivatives, converge as y → 0 (ANALYTIC.md Theorem 1). So (V) fails at (y,v) for all small y > 0. ∎ This part does not say that all rays arrive.

2.3 **Sharp constant** (`lemma2.py`, `terms.py`). The minimum of f_v(ρ_v) − f_t(ρ_v) over all pairs is 0 for L₀(v) ≤ 13.7658 and negative above. NUMERICAL. The minimizing pulse has L₀-size about 0.33 at the threshold and 0.4 to 0.6 for larger L₀.

2.4 **Data for which all rays arrive [NUMERICAL]** (`cex.py`, `cex.log`). On 0 ≤ v ≤ 1 let h = (rφ)′ with
 rφ′ = x·r²/(r²+ε²)·A²/(r²+A²) + B·exp(−(log(r/c)/σ)²), x = 0.9, B = 1, σ = 0.22, A = 1.7e−5, c = 0.0067.
The direction is the same function with B replaced by B·d.

| data | rays | max constraint error | sup μ | smallest (V)/(sum of absolute terms) | smallest (V1), same measure | smallest G(v−y)/S, G = 1−S′²/(2SS″) |
|---|---|---|---|---|---|---|
| P: ε = 6e−27, d = −35 | 601 | 1.7e−3 | 0.4474 | −0.01640 | 0.0021 | 1.459 |
| | 1201 | 9.7e−5 | 0.4475 | −0.01649 | 0.0017 | 1.395 |
| | 2401 | 6.2e−6 | 0.4475 | **−0.01652** | 0.0016 | 1.382 |
| Q: ε = 4e−59, d = −87 | 1201 | 2.7e−3 | 0.4474 | −0.02886 | 0.0017 | 1.398 |
| | 2401 | 1.5e−4 | 0.4475 | **−0.02887** | 0.0016 | 1.383 |

- For Q at 601 rays the constraint error is 0.049, above the limit 0.01, so that run is not listed (it gives −0.0289 too). All rays arrive. The largest K at arrival is 0.45. So these data are far from a trapped sphere.
- The first-cone integral gives −0.01656 and −0.02887.
- (V) is negative at 0.6 % and 1.2 % of the grid labels, always at y very small. For Q it is still −0.018 at y = 1e6·ε.
- *Second code* (`cex_s4.py`, `review_four/s4.py`), v = 1, y ≈ ε: −0.01607 (both codes, P), −0.0288 (both codes, Q).
- *No amplitude derivatives*, three runs of `ref.py`: the error at steps 0.004 and 0.002 falls by 4.0 (P) and 3.9 (Q). Extrapolated: −0.0160 and −0.0275.
- Slowly varying data x·log r disperse up to x ≈ 1.0, also with L₀ ≈ 100 (`slow.py`; 401 and 801 rays). So L₀ > 13.8 is easy to reach without collapse.

2.5 **Why the earlier searches missed it.** The violation needs L₀ > 13.77 and also a special direction: small and positive on the slow part, large and negative on one later pulse. SQRTS.md 4.3 went to L₀ = 700, but its optimizer did not find the direction.

## 3. Null dust and the field: the exact difference

3.1 **(V1) implies convexity of √S [PROVED].** Let Q = 2SS″ − S′². Then Q_v = 2(wS″ + Sw″ − S′w′), and Q → 0 as v → y. So (V1) gives Q ≥ 0. Also S ≥ 0, so (√S)″ = Q/(4S^{3/2}) ≥ 0. ∎
- With H = S″ − S′²/(2S): (V1) = S·(V) + wH. So (V) at all labels of a cone implies (V1). At arrival both say that √(1−λ(V,V)) is convex.
- (V) says that H is nondecreasing. (V1) says that S·H is nondecreasing.

3.2 **Identity [PROVED, SYMBOLIC]** (`exact.py`, items 1 and 2). Put A = r(1−λ). Then S_v = w = A/r, r = v−y−S, and
 (3.1) (V)/w = 2(A′/(2A) + S′/r − ρ/2)² + **(2AA″ − A′²)/(2A²)** + (3/2)ρ²S/r + H/r.
 (3.2) A_y = (c/r)(2m − A), A = 0 at y = 0, c = e^{−K(y,y)}·exp∫θ²dr/r.
- *Proof of (3.2).* λ_y = −λK_y, K_y = (c−ν)/r, r_y = −ν, ν = c(1−μ). So A_y = −ν(1−λ) + λ(c−ν) = c(μ − 1 + λ). ∎
- *In null dust* A is half the local mass, and it does not depend on y. √A is a norm of the data, so 2AA″ − A′² ≥ 0. Every term of (3.1) is ≥ 0 when H ≥ 0. This is the proof of SQRTS.md 4.2.
- *For the field* A(y,v) is a weighted mean of 2m along the ingoing ray, over all earlier cones: A = ∫₀^y2m(c/r)exp(−∫c/r)dy′. The outgoing flux enters through the change of 2m on the ray. The metric factor c enters through the weight. √A is not convex.
- So (V1) is equivalent to one bound:
 (3.3) −(2AA″ − A′²)/(2A²) ≤ 2(A′/(2A) + S′/r − ρ/2)² + (3/2)ρ²S/r + H/r + H/S.
 For (V) the same without the term H/S.

3.3 **Size of the terms for P, v = 1** (`terms.log`):

| y/ε | (V)/w | square | term with A | terms with 1/r | H/S |
|---|---|---|---|---|---|
| 1.03 | −61.1 | 1874.6 | −1935.7 | 3e−6 | 2429 |
| 91 | −22.8 | 1874.6 | −1897.4 | 8e−6 | 2110 |
| 1.05e4 | 70.3 | 1874.6 | −1804.3 | 2e−5 | 1743 |

So the term with A nearly cancels the square. The additional term H/S of (V1) is larger than the deficit by a factor of about 40.

3.4 **The central lapse is not the obstruction.** SQRTS.md 5.5 names a bound of −K″(y,y) as the missing piece. On the first cone K(0,0) = 0 for all data, so this term is absent, and (V) fails there. No estimate of the central lapse can prove (V).

## 4. Theorem 1: (V1) on the first cone

4.1 **Statement [PROVED].** For all θ₀ and all directions, (Y_v−X)X″ + X(Y_v−X)″ − X′(Y_v−X)′ ≥ 0. By 2.1 this is (V1) at leading order in y. No smallness is used.

4.2 **Reduction to three states.** Let B(f,g) = fg″ + gf″ − f′g′. Since X is a mean, the claim is: mean_t B(Y_v,Y_t) ≥ mean_{s,t} B(Y_s,Y_t). It is enough to prove for all s ≤ t ≤ v
 (4.1) 2C := B(Y_v,Y_t) + B(Y_v,Y_s) − 2B(Y_s,Y_t) ≥ 0.
- State at s: L₀ = σ, L₀′ = b, L₀″ = c_s ≥ b²/(2σ). Increments to t: δ, p, ≥ p²/(2δ). Increments from t to v: δ₂, q, ≥ q²/(2δ₂). These are Cauchy–Schwarz inequalities, since L₀ is an integral of a square.
- Now let S = e^σ, T = e^{σ+δ}, 𝒱 = e^{σ+δ+δ₂} (S is a number in this section), b_t = b+p, F = c + b² for each state. Then B(Y_1,Y_2) = E₁E₂(F₁+F₂−b₁b₂) − E₁F₁ − E₂F₂, E = Y+1.
- All coefficients of the second derivatives, after they are written as sums of increments, are ≥ 0: 𝒱(T+S−2), T(2T−S−1) and (T−S)(2T−1) or larger. So take the smallest second derivatives.

4.3 **Elimination of q [SYMBOLIC, item 3a].** With W = T+S−2 and ℓ = (T+2S−4)b_t − Sb,
 2C = 𝒱W(1+1/(2δ₂))q² + 𝒱ℓq + 𝒫 + (𝒱−T)𝒦,
 𝒫 = B(Y_t,Y_t) − B(Y_s,Y_t), 𝒦 = (2T+S−2)F_t + SF_s − Tb_t² − Sb_tb.
- The minimum over q subtracts 𝒱ℓ²δ₂/(2W(1+2δ₂)). This is at most (𝒱−T)ℓ²/(2W), since 1+2δ₂ ≤ e^{δ₂}(1+δ₂).
- So it is enough that **(a) 𝒦 ≥ ℓ²/(2W)** and **(b) 𝒫 ≥ 0**. Put u = S−1, m₀ = e^δ−1, k = Sm₀. So W = 2u+k, σ ≤ u, δ ≤ m₀ ≤ k. The case σ = 0 or δ = 0 follows by a limit.

4.4 **Proof of (a).** 𝒦 − ℓ²/(2W) = Zb² + Mbp + Pp² [SYMBOLIC, item 3b], with
 Z = W/2 + 2 − 2/W + (W+1)/σ, M = k + 2 + 2(u−1)/W, P = k/2 + 1 − (u−1)²/(2W) + (3u+1+2k)/(2δ).
- *Case M ≥ 0.* (W+1)/σ ≥ (W+1)/u ≥ 2 + 1/u and 2/W ≤ 1/u. So Z ≥ k/2+4. Next, k/δ ≥ 1+u. For u ≤ 1, (u−1)²/(2W) ≤ 1/(2δ). For u ≥ 1 it is ≤ u/4. So P ≥ k/2+2. Also M ≤ k+3. So 4ZP ≥ (k+8)(k+4) ≥ M².
- *Case M < 0.* Then u < 1 and abs(M) < 2/W. Z ≥ 1/u − 2/W = k/(uW). P ≥ (1+3u)/(2δ) − 1/(2W) ≥ (W−δ)/(2δW) ≥ u/(δW). So 4ZP ≥ 4k/(δW²) ≥ 4/W² ≥ M². ∎

4.5 **Proof of (b).** 𝒫 = zb² + 𝓂bp + πp² [SYMBOLIC, item 3c], with T = 1+u+k and
 z = k[u+k + (2u+2k+1)/(2σ)], 𝓂 = T(2k+u−1), π = T[k−1 + (u+2k)/(2δ)].
- Use 1/σ ≥ 1/u and 1/δ ≥ S/k. Then π ≥ T[k+u+Su/(2k)], and z ≥ k[T + (2k+1)/(2u)].
- So 4zπ ≥ 𝓂² follows from 4[T + (2k+1)/(2u)]·R ≥ T(2k+u−1)², R = k(k+u) + u(1+u)/2.
- 4R − (2k+u−1)² = u²+4u+4k−1. If this is ≥ 0, the claim holds.
- Otherwise the deficit is at most T, and the other term is at least (2k+1)(1+u) ≥ 1+u+k = T. ∎

4.6 **Checks.** `exact.py` (identities), `gridlemma.py` (4e5 random points: all discriminants and 2C are positive), `chain.py` (minimization of (4.1): no value below rounding error).

## 5. Theorem 2: lines through zero

5.1 **Statement [PROVED].** For data s·h, the leading coefficient of 1−λ in y, that is (Y_v−X)/v, has a convex square root in s. So on the first cone (R) holds, and (V) also holds on lines through zero, at any strength.
- *Proof.* Take s = 1 and l = L₀(t). Then f_t(ρ) = e^l(4l²+2l−2ρl+½ρ²) − ½ρ², and
 (5.1) ∂f_t(ρ)/∂l = e^l[½(ρ−2l−2)² + 2l² + 6l] ≥ 0 for every ρ (SYMBOLIC, item 4).
 L₀ is nondecreasing in t. So f_t(ρ) ≤ f_v(ρ), and f_v(ρ) − mean f_t(ρ) ≥ 0 for every ρ. A function g ≥ 0 has g″ − ρg′ + ½ρ²g ≥ 0 for every ρ if and only if 2gg″ ≥ g′². ∎

5.2 **(R) is enough for the amplitude ordering [PROVED].** If (R) holds at a label, then √(1−λ) is convex in s and vanishes at s = 0. So (1−λ)/s² is nondecreasing, and s∂_sK ≥ 2(e^K−1) at that label.
- (R) needs no integral over the cone. It implies convexity of √S on lines through zero, since √S is then an L² norm of nonnegative convex functions.
- At fourth order (R) is W₄(y,v) ≥ 0, which SQRTS.md Theorem 1 proves at every label.
- (R) says nothing about general lines. Convexity of the set of dispersing data needs general lines, so it needs √S or (V1).

## 6. Tests [NUMERICAL], reference code `refcode/ref.py`

6.1 **Lines near the threshold** (`lines2.py`, `sumlines.log`). The six profiles of SQRTS.md 6.1 with three directions each, 1−s/s* = 0.5, 0.1, 1e−2, 1e−4, and 1e−6, grids of 301 and 601 rays. All 180 runs have a constraint error below 0.01.

| quantity (smallest value) | 301 rays | 601 rays |
|---|---|---|
| (V)/(sum of absolute terms)/(1−λ), lines through zero | 0.3069 | 0.3060 |
| same, general lines | 0.5217 | 0.5209 |
| (V1)/(sum of absolute terms)/(1−λ+S/(v−y)), lines through zero | 0.3702 | 0.3696 |
| same, general lines | 0.4736 | 0.4735 |
| G(v−y)/S, all lines | 1.0017 | 1.0014 |

- So the numbers of SQRTS.md 4.4 and 6.1 are confirmed with a second code. This sample does not contain the data of Section 2.
- S″ > 0 at all labels.

6.2 **(R)** (`rest.py`). Smallest value of [1 − w′²/(2ww″)]/w over all labels: 0.922 on the six lines (0.3, 0.9, 0.9999 of threshold, two grids that agree to 1e−3), 1.176 on lines through the data P and Q.

6.3 **Sharp form as the propagated statement** (`terms.log`, `terms2.log`). Test whether 2SS″(1−S/(v−y)) − S′² is nondecreasing in v. This would imply 1 − S′²/(2SS″) ≥ S/(v−y), because the quantity is 0 at v = y. No negative value: three profiles, two directions, 0.5 and 0.99 of threshold, two grids, and also P and Q. On the first cone it is (V1) at leading order, so Theorem 1 proves it there. OPEN in general.

6.4 **Adversarial search** (`adv2.py`, `adv3.py`; free data and free direction, 200 to 220 steps per chain, final values on three grids).

| quantity, smallest value on the finest grid | cosines | logarithmic steps | ten pulses | slow core over 31 e-folds and four pulses |
|---|---|---|---|---|
| (V1), measure of 6.1 | 0.331 | 0.422 | 0.378 | 0.310 |
| G(v−y)/S (must be ≥ 1) | 1.025 | 1.034 | 1.021 | 1.018 |
| (R), measure of 6.2 | 0.619 | 0.949 | 0.695 | 0.986 |
| (V) on lines through zero, measure of 6.1 | 0.206 | 0.423 | 0.150 | 0.223 |

- 48 chains at 0.6, 0.95, and 0.999 of threshold. All final values are positive, and the sharp form stays above 1. The last two grids differ by at most 14 %.
- *Limit.* On the coarsest grid one chain for (R) followed a grid error (−435 at 241 rays, 1.037 and 1.035 at 481 and 961 rays). For the last class the optimizer is weak. The search for (V1) did not start at the data P and Q; there (V1) holds by 2.4.

## 7. Attempts and first failing line

| attempt | first failing line | label |
|---|---|---|
| 7.1 Prove (V) with a bound of the second derivative of the central lapse, by the fourth-order method | (V) fails on the first cone, where this term is zero (3.4) | REFUTED |
| 7.2 Dust argument for the field: every term of (3.1) is ≥ 0 | (2AA″−A′²)/(2A²) ≥ 0. Value −1935.7 for P | REFUTED |
| 7.3 Propagate (V) in v | same line, without compensation: −1935.7 + 1874.6 < 0 | REFUTED |
| 7.4 Propagate (V1) in v at y > 0 | (3.3). It holds in all tests. A is a mean of 2m over earlier cones with a weight that also depends on the data. No bound of its second derivative by S on the same cone was found. | OPEN |
| 7.5 Propagate (V1) in y | ∂_y(wS″+Sw″−S′w′) ≥ 0 is false at 15 to 40 % of the labels, relative size up to −0.17 on the finer grids (`terms2.log`) | REFUTED |
| 7.6 Use the sharp form to prove (V) | on the first cone S/(v−y) = O(y), so the sharp form reduces there to convexity of √S, which is true, while (V) is false | REFUTED |
| 7.7 Simpler proof of Theorem 1: B(Y_v,Y_s) nondecreasing in v for fixed s | false for infinitesimal steps when L₀ > ½ and the state at s has b = 0. The sum (4.1) of two terms is necessary. | REFUTED (short calculation) |
| 7.8 Restart at the cone y and apply Theorem 1 there | the radii on the cone y are the new labels, and they depend on the amplitude. Theorem 1 needs labels that are fixed along the line. | OPEN |
| 7.9 Single pulse and monotone data at y > 0 | no separate argument was found. On lines through zero, 7.8 is the obstruction. | OPEN |

## 8. Corrections to earlier files

- 8.1 SQRTS.md 1.5 and 1.7, and the recommendation in Section 5 there: (V) is refuted for general lines. Replace it by (V1). The implication "(V) implies √S convex" stays correct but has a false hypothesis.
- 8.2 SQRTS.md 1.6: the dust proof, the first-cone statement for L₀ ≤ 2.4, and Theorem 1 there are not affected. The sentence "(V) on the first cone still had no violation" for large L₀ is false as a general statement.
- 8.3 SQRTS.md 5.5: the missing estimate is (3.3), not a bound of the central lapse.
- 8.4 ATOMS.md Proposition 1 and the claim that √S is convex are not affected.

## 9. Next steps

- 9.1 For the amplitude ordering: prove (R) at y > 0. It is the simplest open statement here. It has a proof at both ends (fourth order at all labels; any strength at y → 0).
- 9.2 For general lines: prove (3.3). The first-cone proof shows which cancellation is needed: three states on the cone, not two.

## 10. Not checked

- 10.1 No second reader. Read first: 2.1, 4.2 to 4.5, and 5.1.
- 10.2 That all rays arrive for P and Q is numerical. The proof in 2.2 covers only small y.
- 10.3 a* is a numerical minimum of an explicit function of two variables. It is not certified.
- 10.4 The searches are local and short. SQRTS.md missed the violation of (V) for this reason, so the tests of (V1) and (R) are weak evidence.
- 10.5 Novelty of (V1), (R), and Theorems 1 and 2 was not searched. No novelty is claimed.

## 11. Files (`localv/`; run inside after `. ./env.sh` with `$PY`)

data.py, gauss.py, prof.py (data and grids), ev.py (evaluation), lemma2.py, first.py, gauss2.py, gauss3.py (path to the counterexample), slow.py, **cex.py**, cex_s4.py (2.4), **exact.py** (needs sympy and mpmath: `../.venv/bin/python -B`), gridlemma.py, chain.py (4.6), lines2.py, sumlines.py, rest.py (6.1, 6.2), terms.py, terms2.py (3.3, 6.3, 7.5), adv2.py, adv3.py (6.4). Logs have the names of the scripts.
