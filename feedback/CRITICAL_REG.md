# Does small critical size exclude concentration at smaller scales? (2026-12-30)

One author, no second reader. Scripts and logs: `critical_reg/naked_scales.py`, `critical_reg/ray_identity.py`.
Labels: **PROVED** (argument here, from named theorems); **PROVED, OUTLINE** (routine parts not written); **CITED** (statement read at the source); **CONDITIONAL**; **NUMERICAL**; **FORMAL**; **CONJECTURE**.
Marks: [R] read in the paper; [A] abstract or title only; [L] taken from another file of this folder.

## 0. Results

(Q) = "small scale-invariant size of a smooth vacuum solution on a region excludes concentration at smaller scales". The answer depends on the norm **and on whether the norm is small at one time or at all later times**.

| no. | statement | verdict |
|---|---|---|
| 0.1 | Normalized energy r⁻¹∫_{B_r}(|k|²+|∂g|²), small **for all balls of all sizes** at one time | **REFUTED**, smooth vacuum data (Prop. 1, from An–Luk). A trapped surface forms |
| 0.2 | ‖(∂g,k)‖_{L³} small at one time, a critical norm | **REFUTED** by the same data. It tends to 0 while a trapped surface forms |
| 0.3 | Critical size small in **each** dyadic frequency (norm with sup over frequencies, or an ℓ^p sum with p > 2) | **REFUTED for Einstein–scalar field**, for data of limited (Hölder) regularity (Prop. 4). For vacuum: the same by a formal computation (Section 4.3) |
| 0.4 | Critical size small in the **square sum** over scales (Ḣ^{3/2}×Ḣ^{1/2} type), at one time | **TRUE in spherical symmetry with scalar field**: Shen–Wan 2611.34283 (November 2026), and a stronger local form here (Theorem 3). **OPEN in vacuum** |
| 0.5 | Square sum versus sup: exponent 2 is exactly the threshold in the scalar model | Theorem 3 with Prop. 4 |
| 0.6 | Estimate (T) of EPS_REGULARITY.md 6.2, \|∫∫k·Q\| ≤ Cε^c sup E | **Not a correct target.** Its linearized form is false (PROVED, Prop. 6). For exact vacuum solutions the version with c = 1 is false (PROVED, OUTLINE). The loss is only a logarithm, not a power |
| 0.7 | Reason: along a null ray the first-order energy change is an exact boundary term (Lemma 5). The null structure removes the loss (νs)^{1/2} | PROVED for linear waves on Minkowski space |
| 0.8 | The remaining problem has the form of critical wave maps before renormalization. The renormalization is a frequency- and direction-dependent **boost** | CONJECTURE, with the missing estimate stated (Section 5.4) |
| 0.9 | At a first singularity with small normalized energy, s^{3/2}‖∇R‖_{L²} → ∞ | PROVED (Prop. 7) |

**Not achieved.** The vacuum statement with the critical square-sum norm is neither proved nor refuted. No case of censorship is proved here.

---

## 1. Definitions and prior work

**1.1 Scaling.** Under g ↦ λ⁻²g, k and ∂g scale like (length)⁻¹ and R like (length)⁻². ε_j denotes the size of the part of (∂g,k) at frequency 2^j in Ḣ^{1/2}, that is 2^{j/2}‖P_j(∂g,k)‖_{L²}. The norms are
 X_p := (Σ_j ε_j^p)^{1/p}, X_∞ := sup_j ε_j. X₂ is Ḣ^{3/2}×Ḣ^{1/2}. X₁ ⊂ X₂ ⊂ X_p ⊂ X_∞ for p > 2. All are scale-invariant.

**1.2 Closest published results.**

| source | content used here |
|---|---|
| Klainerman–Rodnianski–Szeftel 1204.1767, 1204.1772 [R, parts] | small L² curvature at one scale. In search extracts of their text: well-posedness near the critical exponent "may in fact be wrong" |
| **Luk–Moschidis 2204.09855** [R: introduction] | small X₁ on a slice excludes trapped surfaces **in that slice**, no symmetry. For small X₂ this fails without constraints. It also fails with the scalar constraints if the scalar field is not small. If (k, ψ₀, ψ₁) are all small in the critical norm, it holds for spherical surfaces. Their Problem 2.1 asks the evolution question for H^s, s ≥ 3/2 |
| **Shen–Wan 2611.34283** [R: introduction, theorems] | spherical scalar field, small Ḣ^{1/2} norm of ∂_r(rφ) on a cone: global regular solution. Below exponent 1/2: small data form trapped spheres |
| An–Luk 1409.6270 [R: main theorem and discussion] | trapped surfaces from vacuum data "only large in H^{3/2}", small in H^s for s < 3/2 |
| 2607.11236 [A] | short-pulse data prescribed directly on a spacelike slice |
| Ettinger–Lindblad 1603.05167 [R] | Section 3.1 |
| Klainerman–Luk–Rodnianski 1302.5951 [R as quoted in 1409.6270] | a large pulse in one small set of directions is enough |

**1.3 Search record.** arXiv API (12 queries), INSPIRE forward citations of 1204.1767, 1409.6270, 2204.09855, 2611.34283, web (4), Zenodo (4), GitHub (11, no relevant hits). INSPIRE has no usable record for 1603.05167, so its forward citations were **not** checked. The INSPIRE list for 1204.1767 is short and looks incomplete. "Hexagon" and Physics Commons: one web query, nothing. I found no result in vacuum on (Q), and no statement of Theorem 3, Prop. 4, or the use of Lemma 5 made here. Zenodo 25687425 smooths trapped data in W^{1,3}×L³ for a mass inequality. It is a different question.
**Overlap:** Theorem 3 has the same conclusion as Shen–Wan's second main theorem under a weaker hypothesis. I found their paper after I had the argument. They have priority for the Ḣ^{1/2} statement.

---

## 2. Table of scale-invariant quantities

"One time" = small on one slice (or cone) near scale s. "All times" = small at all later times, all scales, and all points in the past of p. "Large" values refer to the An–Luk family with a fixed large constant a, pulse width δ → 0, unit radius, pulse amplitude a^{1/2}.

| quantity | An–Luk data | one time ⇒ regular? | all times ⇒ regular? |
|---|---|---|---|
| (a) s^{1/2}‖R‖_{L²(B_s)} + matching k, volume | (a/δ)^{1/2}, large | **proved** (KRS rescaled, EPS_REGULARITY Theorem 1) | proved |
| (b) s·sup(\|k\|+\|∇log n\|) | a^{1/2}, large | not known | **proved** (EPS_REGULARITY Theorem 3) |
| (c₁) X₁ | ≳ a^{1/2}, large | open. No trapped surface **in the slice** (Luk–Moschidis) | open |
| (c₂) X₂ | ~a^{1/2}, large | **open; true in the scalar model** | open |
| (c_p) X_p, 2 < p ≤ ∞ | ≳ a^{1/2}, large | **false in the scalar model** for Hölder data (Prop. 4); vacuum: formal | false for Hölder data in the scalar model at p = ∞; open for smooth data |
| (d) L³ of (∂g,k) | a^{1/2}δ^{1/3} → 0 | **false** (Prop. 1) | open for smooth data |
| (e) sup_{x,r} r⁻¹∫_{B_r}(\|k\|²+\|∂g\|²) | aδ → 0 | **false** (Prop. 1) | false in Hölder classes [L]; open for smooth data |
| (f) the same at one scale only, 2m/r | aδ → 0 | false | — |
| (g) past-cone flux of curvature, or of shear | — | — | open; the vertex term is missing (EPS_REGULARITY 6.3) |

**Relations.** (a) ⇒ (c₂), locally, by interpolation with (e). (c₂) ⇒ (d) by Sobolev. (d) ⇒ (e) by Hölder. No reverse implication holds.

**The dividing line.** At one time, the weakest quantity known to work in the scalar model is a square sum over scales of an L² mean oscillation (𝒮 in Section 4, implied by X₂). L³ and energy do not see phase alignment: an incoming thin shell has small L³ norm and small energy in every ball, and it focuses.

---

## 3. Counterexamples

### 3.1 Ettinger–Lindblad: no geometric concentration
Their solution is a plane-fronted wave. The only non-zero curvature component is R_{A L̲ B L̲}. Their theorem itself states ‖R(t,·)‖_{L²} ≤ Cε for all t, while the wave-coordinate metric leaves H² at once. The loss comes from the coordinate component g_{L̲L̲} = −tχ̃₂(x₁−t).
**Verdict:** the example refutes H² well-posedness in wave coordinates. It says nothing about (Q). Lindblad's quasilinear example is "just due to concentration of characteristics" [R, their introduction]. It uses an equation without the structure of Lemma 5.

### 3.2 Proposition 1: small energy in every ball, small L³, and a trapped surface
**Proposition 1 [PROVED on the characteristic data; OUTLINE on a spacelike ball].** For each ε > 0 there are smooth vacuum data on a ball of radius about 1, equal to flat data in the interior, with
 sup_{x, r} r⁻¹∫_{B_r(x)}(|k|²+|∂g|²) ≤ ε, ‖(∂g,k)‖_{L³} ≤ ε,
without trapped surface near the data in the domain of the theorem, whose domain of dependence contains a trapped surface. Its radius tends to 0 with ε.
*Proof.*
1. An–Luk, main theorem [R]: if Σ_{i≤7}‖∇^iχ̂₀‖_{L^∞L²(S)} ≤ a^{1/2} on 0 ≤ u̲ ≤ δ, b₀ ≤ b ≤ a, δa^{1/2}b < 1, and ∫₀^δ|χ̂₀|² ≥ 4bδa^{1/2} in every direction, then the sphere of radius bδa^{1/2} at u̲ = δ is trapped.
2. Fix b = b₀ and a = Cb₀², universal. Choose the smooth χ̂₀ as in An–Luk. Let δ → 0.
3. In the slab near u = 1, |χ̂| ≤ Ca^{1/2}. The other connection coefficients, minus their Minkowski values, are bounded by powers of a times δ^{1/2} or better.
4. Take the slice u + u̲ = const that ends at the sphere (u,u̲) ≈ (1,δ). It is flat outside a shell of width δ. In the shell (∂g,k) = O(a^{1/2}). So the energy of B_r is ≤ C a r²min(r,δ), and r⁻¹ times it is ≤ Caδ. The L³ norm is ≤ C(a^{3/2}δ)^{1/3}. The domain of dependence of this ball contains the slab. ∎
On the same slice X₂² ~ a: the frequency 1/δ carries ‖k‖²_{L²}/δ ~ aδ/δ = a. The normalized L² curvature is (a/δ)^{1/2}.

**What happens later.** In a ball of radius r ~ δ around the focus the normalized energy becomes O(1). So the quantity (e) is not propagated. Smallness at one time and smallness at all times are different hypotheses.

### 3.3 Other candidates

| solution | values | conclusion |
|---|---|---|
| Christodoulou short pulse, \|χ̂\| ~ δ^{−1/2} | (e): O(1). In balls of radius δ on the initial slice: O(δ). (c₂): δ^{−1/2} | trapped surface of size O(1). Smallness in balls of the pulse width does not help |
| Klainerman–Luk–Rodnianski | as above, but only in a small set of directions | an infimum over angles is not needed for concentration |
| Khan–Penrose (plane symmetry) | jump of χ̂ of size A. In a ball of radius s: (e) ~ (As)², (a) = ∞, (c₂) = ∞ (logarithmic), X_∞ ~ As | singular at s ~ 1/A, where (e) is O(1). Not a counterexample with small (e). Not localized |
| Luk–Rodnianski impulsive waves | as above, As small | regular away from the fronts. (a) = ∞ does not imply concentration |
| Rodnianski–Shlapentokh-Rothman | Section 4.3 | X_∞ = O(ε), X₂ ≥ c |

---

## 4. The threshold is a square sum over scales

### 4.1 Theorem 3 (scalar field, spherical symmetry)
**Notation.** Double null coordinates; axis u = v; λ = ∂_vr; ν = ∂_ur; μ = 2m/r; θ = ∂_v(rφ)/λ; ψ = θ − φ = r∂_rφ. Equations:
 ∂_uθ = gψ, g := μ|ν|/((1−μ)r); ∂_u log λ = −g; ∂_v log|ν| = μλ/((1−μ)r); ∂_r(2m) = (1−μ)ψ².
φ(u,v) is the average of θ(u,·) over [u,v] with measure λdv.
Data: a C¹ function θ₀ on the cone u = u₀ with λ = ½ there. For an interval I let osc(θ;I) be the L² mean oscillation, (|I|⁻¹∫_I|θ−θ_I|²)^{1/2}. Put
 osc*(a,ℓ) = sup{osc(θ₀;I) : a ∈ I ⊂ [u₀,∞), ℓ ≤ |I| ≤ 2ℓ}, **𝒮(θ₀) = sup_a ∫₀^∞ osc*(a,ℓ)² dℓ/ℓ.**

**Theorem 3 [PROVED, given Christodoulou's C¹ extension theorem].** There is a universal ε₀ > 0. If 𝒮(θ₀) ≤ ε₀², then the solution is C¹ for all u ≥ u₀, μ ≤ C𝒮, and the total blueshift ∫g du along every incoming ray is ≤ C𝒮. If θ₀ is given only on [u₀,V], the same holds in the domain of dependence.

**Relation to other norms.**
- 𝒮(θ₀) ≤ C[θ₀]²_{Ḣ^{1/2}}. *Proof:* osc(I)² ≤ ½|I|⁻²∫∫_{I×I}|θ(s)−θ(t)|². For I ∋ a, integrate dℓ/ℓ over ℓ ≥ ½max(|s−a|,|t−a|) ≥ |s−t|/4. ∎ So Shen–Wan's theorem at the critical exponent is contained in Theorem 3, as far as regularity is concerned.
- It is strictly weaker. For θ₀ = aΣ_kχ(v−2^k), example (iii) of Shen–Wan, the Ḣ^{1/2} norm is infinite. Here osc*² ≤ Ca²min(ℓ², ℓ⁻¹log ℓ), so 𝒮 ≤ Ca².
- It is not comparable with small total variation. A jump gives 𝒮 = ∞.

*Proof.* Let osc*(a,ℓ) now also include all cones u₀ ≤ u ≤ U and intervals I ⊂ [u,∞), and let M(U)² be the resulting 𝒮. M is finite and continuous in U for C¹ data that are constant for large v. The general case follows by a cutoff (last step). C is universal. Assume M ≤ c small.

1. *Geometry.* By Hardy's inequality |[u,v]|⁻¹∫_u^vψ² ≤ C osc(θ(u);[u,v])². So μ(u,v) ≤ C osc(θ(u);[u,v])². An interval can be enlarged to the right, so every oscillation is ≤ CM. Hence:
 - ∫_u^∞μλdv/((1−μ)r) ≤ CM² (intervals with left end a = u), so |ν| ~ ½;
 - ∫g du ≤ CM² on every incoming ray v = a (intervals [u,a]), so λ ~ ½ and r ~ ½(v−u).
2. *Source.* osc(θ(u″);I) ≤ osc(θ₀;I) + ‖∫_{u₀}^{u″}(gψ − c(u′))du′‖, with the mean L² norm on I. Let I = [α,β] ∋ a, |I| = ℓ, u″ ≤ α.
3. *Near part, α−ℓ ≤ u′ ≤ α.* Let Ĩ = [α−ℓ,β], and c = the mean of θ(α−ℓ,·) on Ĩ. (If α−ℓ < u₀, start at u₀.) Let N(w) = ∫g|ψ|du′ at v = w over this range, u′ ≤ w, and θ^♯(w) = sup_{u′}|θ(u′,w)−c| ≤ |θ(α−ℓ,w)−c| + N(w). φ(u′,w)−c is an average of θ(u′,·)−c over [u′,w] ⊂ Ĩ. So |ψ| ≤ θ^♯ + C·Max(θ^♯), with the Hardy–Littlewood maximal function on Ĩ. Hence N ≤ CM²(θ^♯ + Max θ^♯). The maximal function is bounded on L². The term with N is absorbed, and ‖N‖ ≤ CM²osc*(a,2ℓ).
4. *Far part, R := α−u′ ≥ ℓ, 2^kℓ ≤ R < 2^{k+1}ℓ.* Join I to [u′,β] by intervals I_j ∋ a of length ~2^jℓ. This gives ‖ψ‖_I ≤ CΣ_{j≤k+2}osc*(a,2^jℓ) =: CP_k(ℓ). Also osc_Iφ ≤ C(ℓ/R)‖ψ‖_I, and osc_I g ≤ C(ℓ/R²)(sup_Iμ + ‖ψ‖_I²) ≤ C(ℓ/R²)P_k². Therefore
 ‖gψ−c‖_I ≤ C g(u′,β)[osc*(a,ℓ) + 2^{−k}P_k] + C(ℓ/R²)P_k³.
 Integrate over u′. The total is ≤ CM²osc*(a,ℓ) + CΣ_k2^{−k}(1+k)²M²P_k(ℓ).
5. *Sum over scales.* The L²(dℓ/ℓ) norm of P_k is ≤ C(1+k)M, by Minkowski's inequality and invariance of dℓ/ℓ. So M(U) ≤ C₀𝒮(θ₀)^{1/2} + C₁M(U)³. Continuity gives M ≤ 2C₀𝒮^{1/2} for all U.
6. *Regularity.* Then μ ≤ C𝒮 everywhere. Christodoulou's extension theorem [L, quoted as Theorem 1.1 of 2610.20468] excludes a first singularity on the axis. Away from the axis C¹ solutions extend while μ is bounded below 1.
7. *Cutoff.* Replace θ₀ by χ(v/L)(θ₀−mean). For ℓ ≤ L this adds (ℓ/L)(1+log(L/ℓ))·C𝒮^{1/2}, for ℓ ≥ L it adds (L/ℓ)^{1/2}C𝒮^{1/2}. Both are square summable. For data on [u₀,V], reflect at V first. ∎

**Corollary (number of scales) [PROVED].** Suppose osc ≤ η on all intervals, osc ≤ ηℓ/w for ℓ < w, and θ₀ constant beyond distance 1. If a singularity forms, then w ≤ exp(−cε₀²/η²). *Proof:* 𝒮 ≤ Cη²(1+log(1/w)).

### 4.2 Proposition 4: the square cannot be replaced by a higher power
**Proposition 4.** For the k-self-similar solutions of Christodoulou (0 < k² < 1/3, singular first point, θ of class C^{k²/(1−k²)}), as k → 0:
- osc(θ;I) ≤ Ck for all I. [PROVED from the self-similar equation, with the bounds μ ≤ Ck², |ψ| ≤ C/k: |x∂_xθ| ≤ Ck, x = relative distance to the past cone N of the singular point]
- The oscillation in one-sided intervals of length ℓ at N is about k·ℓ^{k²}. So ∫osc^p dℓ/ℓ ≈ k^{p−2}/p → 0 for p > 2, but ≈ 1/2 for p = 2.

| k | sup osc / k | p = 2 | p = 3 | p = 4 | sup μ |
|---|---|---|---|---|---|
| 0.4 | 0.965 | 0.4650 | 0.133 | 0.0419 | 0.138 |
| 0.2 | 0.991 | 0.4841 | 0.0653 | 0.0099 | 0.0385 |
| 0.1 | 0.998 | 0.4953 | 0.0330 | 0.0025 | 0.0099 |
| 0.05 | 0.9995 | 0.4988 | 0.0166 | 0.0006 | 0.0025 |

[Asymptotic law FORMAL; table NUMERICAL, `naked_scales.py`; the end values ψ = 1/k and μ = k²/(1+k²) are reproduced to 10⁻⁵.]
Choose the data beyond N as the even reflection near N, then constant. Then X_p of the whole cone data is ≤ Ck^{1−2/p}. The singular point does not depend on the data beyond N. So **smallness of X_p, p > 2, does not imply regularity**. This is a counterexample at one time in the class C^γ, γ = k²/(1−k²).

*Why 2.* The blueshift on N is Σ_j ε_j² over dyadic scales. In the naked solutions, each scale gives k², and the growth exponent is also k². The number of active scales is 1/k². The product is a number that does not depend on k.

*Smooth data.* Add a small exterior perturbation (Christodoulou 1999: a trapped surface then forms) and mollify. This should give smooth data with small X_p, p > 2, and a trapped surface. [CONDITIONAL on two points that I did not verify: the admissible perturbations in the 1999 theorem, and continuity for the mollification.]

### 4.3 The same number in vacuum [FORMAL]
Use VACUUM.md Section 2 [L]: on a self-similar cone the outgoing shear is f₀ + v^{2κ}U(log v)G, with U generated by a skew operator 𝓛, and (𝓛−2κ)f₀ = −(source H₀) up to signs. For the constructed solutions G ≈ −f₀. The change per unit of log v at depth σ = log(1/v) has size e^{−2κσ}‖(𝓛−2κ)G‖. Hence
 ∫osc² dℓ/ℓ ≈ ‖H₀‖²/(4κ), since 𝓛 is skew.
With H₀ = −(ℓ(ℓ+1)/4)S and 4κ = ¼·mean|S|² for a divergence-free shift of degree ℓ: **the sum is (ℓ(ℓ+1))²/4 (spherical mean), independent of ε.** Each scale has size O(ε).
**Implication.** The known vacuum naked singularities have arbitrarily small X_∞ and X_p, p > 2, and X₂ bounded below. They do not contradict (Q) for X₂. They would refute it for X_p, p > 2, in their Hölder class.
Gaps: leading order only; mean square in angle; exterior side only; passage from the cone to a slice.

---

## 5. The critical estimate in vacuum

### 5.1 Lemma 5: the energy change along a ray is a boundary term
**Lemma 5 [PROVED; numerical check to 10⁻¹²].** Let h be a transverse trace-free solution of □h = 0 on Minkowski space (Schwartz data), k = −½∂_th, n a unit vector. For a wave h = ∫e^{i(x·ξ+σt|ξ|)}a(ξ)dξ, σ = ±1,
 ∫₀^t ∂_th_{nn}(s,x₀+sn)ds = [Φ_nh]₀^t, Φ_n = Fourier multiplication with a_{nn}/(1+σn·ξ̂),
and |a_{nn}/(1+σn·ξ̂)| ≤ √2|a|.
*Proof.* Integrate the phase: iσ|ξ|a_{nn}/(i(n·ξ+σ|ξ|)) = a_{nn}/(1+σn·ξ̂). By transversality and zero trace, |a_{nn}| ≤ (1−(n·ξ̂)²)|a|/√2. ∎
(This is the classical response formula for a light signal in a gravitational wave. I did not search for its first use.)

**Meaning.** A curvature packet of very high frequency that moves along the ray has d log E/dt = 3k_{nn}, up to the sign convention. EPS_REGULARITY 6.1 bounded this by Strichartz and lost (νs)^{1/2}. The exact value is bounded by Bernstein:
 (5.1) |log E(t)/E(0)| ≤ C Σ_{2^j ≤ N}ε_j, N = the frequency of the packet.
- X₁ small: bounded change.
- X₂ small: ≤ Cε(log N)^{1/2}. The factor is smaller than any power of N.
- X_∞ small: ≤ Cε log N, so a factor N^{Cε}.
The parallel interaction, where the denominator vanishes, is cancelled by the numerator. This is the null structure.

### 5.2 Proposition 6: the proposed estimate (T) has a logarithmic divergence
**Proposition 6.** Let 𝒯(h,W) = ∫₀¹∫k^{ab}Q_{ab00}[W]dxdt, W a linear Weyl field on Minkowski space.
- (i) [PROVED] There is no C with |𝒯(h,W)| ≤ C‖h‖_{X₂}·sup_tE[W].
- (ii) [PROVED, OUTLINE] For exact smooth vacuum solutions, no universal C gives |∫∫n(k·Q+…)| ≤ Cε sup E on every slab with critical norm ε.
*Proof.* (i) Choose h with J dyadic parts, each of critical size J^{−1/2}, with phases such that all parts of Φ_nh add at the origin, and with Φ_nh dispersed at the point (1,n). This is possible after a separation of the frequencies. Then [Φ_nh]₀¹ ≥ cJ^{1/2}, while ‖h‖_{X₂} ≤ C. Take W a wave packet concentrated at this ray, with frequency → ∞. Then 𝒯 → cJ^{1/2}E.
(ii) Fix J. Take exact solutions with linear part ηh + W_N, where W_N is a packet with critical norm τ, η²2^J ≪ τ²N, τ ≪ η, η → 0. Then the energy of W_N dominates E, and the total critical norm is ≤ 2η. The background is smooth for fixed J and tends to flat space, so its quadratic errors are O_J(η²), and geometric optics applies as N → ∞. The quotient tends to at least cJ^{1/2}. J is arbitrary. ∎

**What this does not say.** For c < 1, (T) is not refuted for exact solutions, because the limits η → 0 and J → ∞ were not interchanged. But the linear form admits only c = 1, so no perturbative proof of (T) exists.
Also, if (T) is used once per dyadic time slab with a loss (log N)^{1/2} in each slab, the losses multiply to exp(ε(log 1/s)^{3/2}), which is too large. The boundary terms of Lemma 5 **telescope** over the slabs. A proof must keep them as boundary terms.

### 5.3 Comparison with critical wave maps

| | wave maps (Tao, Sterbenz–Tataru) | vacuum |
|---|---|---|
| bad interaction | low-frequency connection × high-frequency derivative | low-frequency k × high-frequency curvature |
| size of the phase or gauge factor | logarithmic at Ḣ^{n/2} | logarithmic at X₂, by (5.1) |
| group of the gauge | compact rotations: energy unchanged | Lorentz group: rotations **and boosts** |
| effect | removable, unitary | the boost part e^{3Φ} is a real change of energy |

- So the obstacle has the same type, a logarithm from low × high. It is not a missing power.
- The analog of the microlocal gauge is a direction-dependent frame: replace T by a boosted vector T_{n,N}, with rapidity ½Φ_n h_{<N}. The corrected energy is Ẽ = Σ_{packets (n,N)}e^{±3Φ_nh_{<N}/2}E_{(n,N)}.
- The difference is essential. The correction factor is not bounded for X₂. In naked singularities a second-order change with a definite sign, ε² per scale, is the blueshift. Section 4 shows that this second-order sum is what decides.

### 5.4 The correct missing statement
**(T\*) [CONJECTURE].** *There are universal ε, C such that for a smooth vacuum solution whose X₂ norm is ≤ ε at all times on the past of p (in a suitable gauge), E(t) ≤ C(data)·s^{−Cε}.*
**Consequence [CONDITIONAL on (T\*) and the volume bound].** If Cε < 1, then sE(s) → 0, and p is regular by Theorem 1 of EPS_REGULARITY.md. A power loss is allowed. This is why a logarithm in (5.1) does no harm for smooth solutions. By (5.1) the same form is plausible also with X_∞ ≤ ε at all times. This is no contradiction to Prop. 4, whose data are not smooth.
**(Q₂) [CONJECTURE].** Small X₂ at one time implies regularity. This needs (T\*) and also propagation of the X₂ norm, as in step 5 of Theorem 3.

**First unproved lines for (T\*).**
1. *Low × high:* a parametrix for the Bianchi equations on a background with only critical control. Φ_nh depends on n in a singular way for ξ parallel to n (it contains a spin-2 phase), so commutators with the angular localization are not small by Lemma 5 alone. The cone geometry (radius of injectivity) is known only with L² curvature flux.
2. *High × high:* k at frequency ≥ N. There ε_j ≤ C2^{−j/2}E^{1/2}. This is the regime of the trilinear estimate of Klainerman–Rodnianski–Szeftel, but the constant must be scale-invariant.
3. *Quadratic terms:* a bound C·Σε_j² for the second-order change of Ẽ.
**A first theorem in reach.** On a fixed linearized background h with X₂ small, prove E[W](t) ≤ Cexp(Cε(log N)^{1/2})E[W](0) for W at frequency N. I did not do this.

### 5.5 What follows from the L² curvature theorem alone
**Proposition 7 [PROVED].** For each Λ there is δ(Λ) > 0. Let B be a ball of radius λ in a maximal slice, as in Theorem 1 of EPS_REGULARITY.md (volume ratio, position of the past set). If λ^{1/2}(‖R‖+‖∇k‖)_{L²(B)} + λ^{3/2}(‖∇R‖+‖∇²k‖)_{L²(B)} ≤ Λ, and the normalized H¹×L² size of (g−flat, k) on B in some harmonic chart is ≤ δ(Λ), then the point is regular.
*Proof.* Set λ = 1. If the claim is false, take a sequence with δ_i → 0. The harmonic radius on interior balls is bounded below. A subsequence of (g_i,k_i) converges strongly in H²×H¹ on interior balls (Rellich), and the limit is flat with k = 0. So the norm in Theorem 1 tends to 0, on a ball whose radius is a fixed fraction of λ. This contradicts that theorem. (Its factor 1/Λ₀ for the position of the past set changes accordingly.) ∎
**Corollary.** If the normalized energy tends to 0 along scales s_i → 0 at a first singularity, then the normalized norms s_i^{3/2}(‖∇R‖+‖∇²k‖) or s_i^{1/2}(‖R‖+‖∇k‖) are unbounded. So a singularity with vanishing energy has no scale-recurrent smooth limit. It must move energy to ever higher relative frequencies.

---

## 6. Consequences for the three reports

**6.1 Routes that are closed.**
- *S1_SCRI.md 6.3 in the form "small energy on a patch excludes concentration".* False for smooth vacuum solutions, also if the energy is small in every ball at that time, and also in L³ (Prop. 1). The clause "from fixed smooth data" must carry the proof, or the norm must be square-sum critical.
- *EPS_REGULARITY.md 6.2, estimate (T).* Replace it by (T\*).
- *Any criterion with a quantity that is only small at each scale (sup over scales)* cannot be proved without a smoothness hypothesis that enters quantitatively. This covers the analog of 2m/r in FULL_WCC_REDUCTION.md 6.1 (A).
- *Ettinger–Lindblad as evidence against (Q).* It is not evidence.

**6.2 What S1 and the instability input gain.**
- The blueshift exponent of S2 and the critical square sum are the same quantity in the scalar model: Theorem 3 says that a first singularity requires 𝒮 ≥ ε₀² on **every** earlier cone. The naked examples have nearly equal amounts in 1/k² scales.
- In vacuum this suggests the correct form of the lower bound in S2: not "each scale has concentration ≥ ε", but "the sum of the squares over scales is ≥ ε₀²". It is unproved in vacuum.
- S1: after the boost and rescaling, it is sufficient to have small X₂ on one patch, if (Q₂) holds. Theorem 2 of S1_SCRI.md needs five angular derivatives. So (Q₂) would be a large gain, but it is open.
- Unconditional gain in vacuum: Prop. 7 only.

**6.3 Next step with the best ratio.** The linear problem at the end of 5.4. It tests whether the boost renormalization works with an angular decomposition. Second: make Section 4.3 rigorous; its input is published, and it would show that X_p, p > 2, fails in vacuum.

## 7. Hostile pass
- Theorem 3: check first step 3 (absorption with the maximal function; λdv against dv) and the bound of osc_I g in step 4. The proof has not been read by a second person, and no evolution code was run against it.
- Prop. 1, step 3: the bounds near u = 1 follow the An–Luk hierarchy, but I did not copy their norms. The slice version can also be based on 2607.11236, which I did not read beyond the statement.
- Prop. 4: "singular first point" is for C^γ data. It does not refute a statement restricted to smooth data.
- Prop. 6 (i): the choice of phases (large at one endpoint, small at the other) is by dispersion. (ii) is an outline.
- Section 4.3 is formal. In the RSR class the size of f₀ is not settled (VACUUM.md 5.3), but the skewness of 𝓛 makes the sum independent of that size.
- X₂ in vacuum needs a gauge. I did not define a gauge-invariant version. The L² curvature with weight, Σ_j2^{−j}‖P_jR‖², is the natural candidate.

**Plain meaning.** Weak waves in every region at one moment can still focus into a black hole. What prevents focusing, in the case that is solved, is a small total over all length scales of the squared critical size. A small value at each length scale is not enough. For pure gravity the same statement is open. The remaining difficulty is a logarithm, and it comes from repeated boosts of short waves by long waves.
