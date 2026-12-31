# Does the 2+1 dimensional proof of C^k weak censorship transfer to 3+1? (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, 3+1. One author, one session, no second reader. Script: `transfer/check.py`, log `transfer/check.log`.
Labels: PROVED (argument here, from the named inputs), PROOF OUTLINED, CONDITIONAL, NUMERICAL (no error bounds), CITED (statement read, proof not checked by me), OPEN. PROVED does not mean refereed.
Notation of GROWTH_A.md and WCC.md: C = past cone of the first singular point O, t = −log r_C, a = μ/(1−μ), γ(t) = ∫a_C dt, b = t − γ, M(t) = max_{s≤t} b(s), f = rφ_v on the first cone (r = v/2 there), V = label of C, P = untrapped singular data, P_R = those with V ≤ R. "Order n" is the order of f, so φ has order n+1.
"[C]" = Cicortas, arXiv:2605.19143. I read the TeX source (version of June 2026): all of Sections 1 to 6 and the start of the appendix. I did not read the rest of the appendix (extension of local data to asymptotically AdS data).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **The C^k conclusion does not transfer.** The proof in [C] works for every k because its blueshift rate is at least 2, thus greater than 1. The property "linear" is not sufficient. In 3+1 the same argument gives order n only for n < κ/(1−κ), κ = blueshift rate. | PROVED (Sections 3, 4) |
| 1.2 | **Theorem A (the transfer, sharp in the order).** Let f ∈ P be absolutely continuous near V, n > 0, and sup_t[γ(t) − nM(t) − (4n+½)log(2+t)] = ∞. Then for **every** λ ≠ 0 the datum f + λ(v−V)₊^nχ has trapped spheres that accumulate at O. | PROVED (Section 4) |
| 1.3 | With Theorem 2 of GROWTH_A.md this holds for every smooth f ∈ P and 0 < n < m₀/(1−m₀). GROWTH_A Theorem 4 had only n < m₀/(4(1+5m₀)). | PROVED, given Theorem 2 |
| 1.4 | **Theorem B (converse).** If b(t) ≥ ct − C and sup_t[γ − nb] < ∞, then for small λ the same change makes no trapped sphere in a collar of fixed relative width. So near C the limit order κ/(1−κ) is a property of the equations, not of the proof. | PROVED (Section 5) |
| 1.5 | **Theorem C (conditional C^k censorship).** If the smooth data in P satisfy liminf γ/t ≥ m_*, then each P_R is closed and nowhere dense in C^k for every k < m_*/(1−m_*). With the proved universal m₀ ≤ 1/3 only k = 0 is reached (and Hölder orders below ½). k = 1 needs m_* > ½. | PROVED as an implication (4.4) |
| 1.6 | m_* > ½ is not available. Over all first singular points it is false (K = 1/3). For naked points the threshold solution has γ/t = 0.386. | false: PROVED; naked: NUMERICAL |
| 1.7 | The 2+1 analog of the state K = 1/3 is the collapsing flat homogeneous universe with Λ < 0. Its blueshift rate is **5/2**. So the obstruction is absent in 2+1. | PROVED (Section 6) |
| 1.8 | The paper "A blueshift criterion for continuation …" is not public. Two related public manuscripts exist. Both are extension criteria (finite blueshift ⇒ regular). I found no linear rate and no smooth genericity in them. | Section 2.5 |

1.9 **Plain meaning.** In 2+1 dimensions the light is compressed so strongly near a singular point that a disturbance of any smoothness, placed just outside the light cone, always grows. In 3+1 dimensions the compression is weaker. Then only slightly rough disturbances grow, and smooth ones die out. Our linear lower bound is of the same type as the bound in 2+1, but its rate is too small. A better constant alone cannot repair this for the known threshold solution.

## 2. What [C] proves

### 2.1 Main theorem (verbatim, Theorem 1.1)
> "For any k ≥ 2, the maximal development of generic C^k asymptotically AdS characteristic data does not contain naked singularities. More precisely, we have that: 𝔐_generic := 𝔐_black ⊔ int(𝔐_non) is open and dense in 𝔐, 𝔐_naked ⊂ cl(𝔐_black)∖𝔐_black ⊂ 𝔐∖𝔐_generic, 𝔐_loc.naked ⊂ cl(𝔐_black^spacelike)∖𝔐_black^spacelike. In particular, naked singularity spacetimes are non-generic and are unstable to black hole formation. Additionally, locally naked singularities are unstable to the formation of spacelike-only singularities."

- System: Ric − ½Rg + Λg = dφdφ − ½g abs(∇φ)², Λ < 0, circular symmetry, regular center, reflective condition at infinity.
- Class: characteristic data on an outgoing cone. Norm Σ_{i≤k} ‖𝒯^iφ‖_{H^{k+1−i}} (weighted; 𝒯 = Kodama field). "C^k" names this L² class with k+1 derivatives.
- The topology is finer for larger k, but k is finite. C^∞ is not stated.
- Genericity is "open and dense", not positive codimension. The paper says that the reason is the condition at infinity.

### 2.2 Mass gap (verbatim, Theorem 1.2)
> "For any k ≥ 2, let (𝓜,g,φ) be the maximal globally hyperbolic development of C^k characteristic data on the outgoing null cone C₀⁺ = {u = u₀, v_Γ ≤ v ≤ ṽ} with r(u₀,v_Γ) = 0, r(u₀,ṽ) < ∞. If m(u₀,v₀) = 1 − δ < 1 for some v_Γ < v₀ < ṽ, then (𝓜,g,φ) is regular in the domain of dependence of C₀⁺ ∩ {v ≤ v₀}."

Here m = 1 − g(∇r,∇r) − Λr², so m has no dimension. Higher derivatives (k > 2) are left to a "propagation of regularity argument, which we do not carry out here".

### 2.3 Blueshift (verbatim, Proposition 5.1)
> "The blueshift 𝐛: [u₀,0) → [0,∞) is unbounded on C₀⁻ and satisfies the quantitative estimate: 𝐛(u) ≥ 2 log(u₀/u). The lower bound holds more generally for any solution (𝓜,g,φ) with a first singularity b_Γ ∈ Γ̄∖Γ (which is not necessarily locally naked)."

- Definition: 𝐛(u) = ∫(abs(Λ)/2)rγ̂ du on the past cone, γ̂ = Ω²/∂_vr, and ∂_vr = ½e^{−𝐛}. (I write γ̂ for the paper's γ.) So 𝐛 = −log(2∂_vr), which is **the same quantity as our γ(t)**.
- Proof: m ≥ 1 on the last cone. Put τ = −log r on the last cone. Then
 (2.1) d𝐛/dτ = 2abs(Λ)r²/(abs(Λ)r² + 1 − m) ≥ 2.
- **There is no hypothesis on the blueshift in the theorem.** The bound is a consequence of the mass gap.

### 2.4 The step from linear blueshift to C^k (Section 6; Proposition 6.1 there)
> "For any λ ∈ ℝ∖{0}, the spacetime (𝓜_λ,g_λ) contains a sequence of trapped surfaces converging to b_Γ."

- The change is θ_λ = θ + λv^n for v ≥ 0, n > k+1 an integer, θ = √r ∂_vφ/∂_vr. It vanishes for v ≤ 0. So the past of the singular point does not change.
- *Relative width.* δ(u,v) = r(u,v)/r(u,0) − 1 satisfies
 (2.2) δ ≤ 200 e^{−𝐛(u)}v/abs(u) ≤ 200 abs(u)v/abs(u₀)².
 The second inequality is the use of rate 2. **The circle at fixed v comes closer to the cone, relative to r, as u → 0.**
- *Amplification.* θ_λ − θ = e^{𝐛}λv^n(1+small) in mean square, as long as v^{1/(10n)}∫rd𝐛/2 is small.
- *Trapping.* The criterion is Δm/(abs(Λ)r²) > δ. By [C], (Δm/(abs(Λ)r²))/δ is at least a constant times
 (2.3) λ²v^{2n}e^{𝐛}/(abs(u)Ω²(u,0)), with Ω² decreasing.
 At fixed small v this tends to infinity. The paper uses the curve abs(λ)v^n = e^{−𝐛}abs(u)^{1/2−1/(10n)}√γ̂, on which v → 0. n enters only in the speed of v → 0.
- The paper's own summary: "the different scaling in our setting and the quantitative lower bound (1.15) allow us to use the blueshift instability in the class of C^k solutions, for any k ≥ 2."
- Cicortas–Rodnianski, arXiv:2612.15843, Section on the exterior region: "the blueshift instability can be excited at any order, so the data … would need to be infinitely fine tuned". They construct (C³ data, n ≥ 4) locally naked threshold solutions in 2+1. In [C] the rate of these is stated as 3 − 1/(2q), q ≥ 4.

### 2.5 The "blueshift criterion" paper
- *Title and authors:* "A blueshift criterion for continuation of the spherically symmetric Einstein–scalar field system", J. Anderson, S. Cicortas, C. Kehle, W. Li, J. Luk, Y. Shlapentokh-Rothman, M. Van de Moortel, in preparation. Source: a search-engine summary of a GitHub repository. The repository address gave "not found" when I opened it, directly and with the fetch tool. **I did not see a text, an abstract, or slides.**
- *Public manuscript 1* (author's web page): "Uniformly bounded blueshift and continuation at the centre", 7 October 2026. C¹ characteristic data. If sup over all incoming cones of ∫μ(−∂_ur)/((1−μ)r)du is finite, then sup 2m/r → 0 in the past of the point, and the solution extends. Machine-written; Lean check stated there.
- *Public manuscript 2* (same page): Cicortas, Kehle, Shlapentokh-Rothman, Van de Moortel, "Extension criterion for the spherically-symmetric Einstein–Maxwell-charged-scalar-field equations with absolutely continuous initial data", 30 October 2026. Finite blueshift on the last cone only, absolutely continuous data, charge permitted. The authors call it a working draft written with AI. It says: "Nor do we assert codimension two in AC, openness of the nonexceptional set, or genericity in a C¹ or smooth-data topology." It also says: "there is no analogous gap for the dimensionless mass ratio µ = 2m/r in the AC class in 3 + 1 dimensions: Christodoulou's naked-singularity examples [7] have arbitrarily small positive limiting values of µ along the terminal cone."
- An–Chen–He, arXiv:2610.20469 and 2612.33501, contain the parallel extension principles. They state that the group of Cicortas found a different proof.
- I read the abstracts, introductions, and theorem statements of the two manuscripts, and searched the full texts for rates. I did not check the proofs. I found one conference talk by Cicortas (Fields Institute, May 2026) as a video. I did not open it, so its content is unknown to me.

## 3. The two dimensions side by side

3.1 **Common structure.** In both cases ∂_vr = const·e^{−B} on C, with B = blueshift, and the relative width of the sphere with label v is σ ≈ v e^{τ−B}. The scale-invariant outgoing field r∂_vφ/∂_vr has the leading propagator e^{B−wτ}, with w = 0 in 3+1 and w = ½ in 2+1. (The radiation field is r^{(d−1)/2}∂_vφ, d = 2 or 3, so w = (3−d)/2.) If B = βτ, a change λv^n has at relative width σ the amplitude

 (3.1) λσ^n·exp{[β − w − n(1−β)]τ}.

 - β > 1: the factor n(1−β) is negative. All orders n grow, and a higher order grows faster.
 - β < 1: only n < (β−w)/(1−β) grows.
 - So **rate 1 is the border between "every C^k" and "finite order".** k enters only through n > k. It does not enter the bound of the blueshift.

3.2 **Table of steps.**

| step in [C] | 3+1 | transfers? |
|---|---|---|
| singular ⇒ m ≥ 1 on the last cone (mass gap) | no lower bound of μ_C at a single time. Rough examples have arbitrarily small μ (k-family). For smooth data: Theorem 1 of GROWTH_A, bounded length of phases with small a_C | replaced by a weaker statement |
| rate d𝐛/dτ ≥ 2 at each time, (2.1) | dγ/dt = μ/(1−μ). Theorem 2: mean ≥ m₀, m₀ ≤ 1/3 | linear bound: yes. Rate > 1: **no** |
| criterion for trapped surfaces | Christodoulou 1991; WCC.md (3.4): Δμ ≥ Cδlog(1/δ) | yes, the logarithm costs a factor t^{1/2} |
| no trapped surface ⇒ energy bound in the collar | WCC.md (3.6) | yes |
| δ(u,v) ≤ e^{−𝐛}v/abs(u) → 0 at fixed v, (2.2) | δ ≈ ve^{b(t)}, b = t−γ. It **increases** if the rate is below 1 | **no: first failing line** |
| amplification e^𝐛λv^n | the same, e^γλv^n, for v ≤ ce^{−M(t)}t^{−4} | yes, in a smaller region |
| curve v = v_♯(u) in this region, any n | possible only if γ > nM + C log t | only n < κ/(1−κ) |
| trapped is open, hence open and dense | P_R closed (GROWTH_A referee 5.2) | yes |
| extension of the data to infinity | asymptotically flat data: a cut-off | easier |

3.3 **Role of the dimension.**
- In 2+1 the mass has no dimension. Scaling to small r keeps the threshold m = 1 and sends abs(Λ)r² to 0. So a singular point must have 1 ≤ m ≤ 1 + abs(Λ)r² before trapping, and (2.1) gives the floor 2. For Λ = 0, ∂_u∂_vr = 0 and there is no blueshift.
- In 3+1 the invariant quantity is 2m/r, and rate 1 is 2m/r = ½. No theorem puts the last cone above ½, and the examples are below it.
- The weight w = ½ in 2+1 acts against growth. So the gain comes only from the rate.

## 4. Theorem A: the transfer in 3+1

4.1 **Theorem A [PROVED; inputs: WCC.md Lemma 2 (trapping criterion) and (3.2), (3.3); NOLIMIT.md 3.1 (a_C ≤ A)].** *Let f ∈ P, absolutely continuous, V its label, χ a smooth cut-off with χ = 1 near V, n > 0. Suppose*
 (4.1) sup_t[γ(t) − nM(t) − (4n+½)log(2+t)] = ∞.
*Then for each λ ≠ 0 the solution of f_λ = f + λ(v−V)₊^nχ has trapped spheres that accumulate at O.*

*Proof.* Measure v from V. Take t = 0 on the first cone, r_C = e^{−t}, so M ≥ 0. Put ℓ(σ) = σlog(e/σ), w = ∂_vr·θ. On the first cone ∂_vr is the same constant for both data, and θ = 2f. Normalize w = θ there.
Suppose that for some v̄ > 0 the solution of f_λ has no trapped or marginal sphere for 0 ≤ v ≤ v̄, before O. The solution of f has this property for some v̄. Fix a large T and
 v_T = c₀e^{−M(T)}T^{−4}.
Constants C do not depend on T.
1. *Width.* For t ≤ T, v_Te^{b(t)} ≤ c₀T^{−4}. Assume ∂_vr ≤ 2e^{−γ} (normalized) for v ≤ v_T. Then σ ≤ CT^{−4}. By the criterion, for both solutions,
 ∫₀^σθ² ≤ Cℓ(σ), abs(a−a_C) ≤ Cℓ, abs(W−1) ≤ Cσ, abs(ζ−ζ_C) ≤ C(1+abs(ζ_C))ℓ.
 This is Step 1 of WCC.md 3.3. It uses a_C ≤ A only, not a gap for b. So abs(∂_tlog ∂_vr + a_C) ≤ Cℓ(σ), and the integral over [0,T] is at most CT^{−3}log T. This closes the assumption: ∂_vr = e^{−γ}(1+o(1)).
2. *Differences.* Let Y(t,v) = (v^{−1}∫₀^v(Δw)²)^{1/2}, Z = sup_{t′≤t}Y, Λ* = sup_{v′≤v}abs(Δlog ∂_vr), ℓ_T = CT^{−4}log T. Step 3 of WCC.md 3.3 gives, at fixed t,
 abs(Δa) + abs(ΔW) + abs(Δζ)/(1+abs(ζ_C)) ≤ Cℓ(σ)(e^γY+Λ*).
 So Λ*(t) ≤ C∫₀^tℓ_T(e^γZ+Λ*)dt′. γ does not decrease. By Gronwall, Λ*(t) ≤ CTℓ_Te^{γ(t)}Z(t).
3. *Transport.* ∂_tw = ∂_vr·ζW. So abs(∂_tΔw) ≤ Ce^{−γ}(1+abs(ζ_C))(Λ*+ℓ(e^γY+Λ*)) ≤ CTℓ_T(1+abs(ζ_C))Z. By (3.3) of WCC.md, ∫₀^Tζ_C² ≤ C(1+T), so ∫₀^T(1+abs(ζ_C)) ≤ CT. The total change of Y on [0,T] is at most CT²ℓ_TZ ≤ CT^{−2}log T·Z. For large T, Y(T,v_T) ≥ ½Y(0,v_T).
4. *End.* At (T,v_T): ∫₀^σ(Δθ)² ≤ Cℓ(σ) by step 1, and e^γσ^{1/2}Y ≤ C(ℓ(σ)^{1/2}+ℓ(σ)^{1/2}Λ*), Λ* ≤ C. Also log(e/σ(T,v_T)) ≤ CT, because σ ≥ cv_Te^{b(T)} and b ≥ −At. So
 (4.2) Y(0,v_T) ≤ CT^{1/2}e^{−γ(T)}.
5. *Contradiction.* Y(0,v) = c_nabs(λ)v^n, c_n > 0, for small v. So (4.2) gives γ(T) ≤ nM(T) + (4n+½)log T + C(λ) for all large T. This contradicts (4.1).
So for each v̄ > 0 there is a trapped or marginal sphere with v ≤ v̄. ∂_vr decreases strictly in u, so a marginal sphere is followed by trapped ones. For fixed u before O, ∂_vr(u,V) > 0. So as v̄ → 0 these spheres tend to O. ∎

4.2 *Relation to known statements.* The comparison is that of WCC.md Theorem 1 and Theorem 12 of the other body, and the referee of GROWTH_A wrote the version with M(t) in outline (REVIEW_GROWTH_A.md 5.4). New here is the form of [C], Proposition 6.1: one explicit direction, all λ ≠ 0, sharp order. For self-similar backgrounds the order κ/(1−κ) is in Li, arXiv:2508.07655.

4.3 **Corollary 1 [PROVED, given Theorem 2 of GROWTH_A.md].** For smooth f ∈ P and 0 < n < m₀/(1−m₀), every f_λ, λ ≠ 0, has trapped spheres that accumulate at O. *Proof.* For m < m₀ and late t, γ ≥ mt−C and M ≤ (1−m)t+C. Take m with m > n(1−m). ∎
- This replaces the range of GROWTH_A Theorem 4. It gives also a proof of the "meager" part of GROWTH_A Theorem 3 without Theorem 12: P_R is closed, smooth data are dense in Y_β, and for β < n < e₀ the change λ(v−V)₊^nχ is small in Y_β.

4.4 **Theorem C [PROVED as an implication; inputs Theorem A and closedness of P_R].** *Suppose liminf γ/t ≥ m_* for every smooth f ∈ P, with one m_* in (0,1). Let k ≥ 0 be an integer with k < m_*/(1−m_*). Then P_R is closed and nowhere dense in C^k_loc ∩ X for every R. If m_* ≥ 1, this holds for every k, and in C^∞.*
*Proof.* Suppose P_R contains a C^k ball. It contains a smooth f. Choose n with k < n < m_*/(1−m_*). For small λ, f_λ is in the ball, so in P_R. This contradicts Theorem A. For m_* ≥ 1: M = o(t), so all n are permitted. In C^∞, a ball contains all smooth g that are close to f in some C^k. The set outside P_R is open, so mollify f_λ. ∎

| wanted k (f ∈ C^k, φ ∈ C^{k+1}) | needed rate m_* > k/(k+1) |
|---|---|
| 0 | 0 (proved: Theorem 2) |
| 1 | 1/2 |
| 2 | 2/3 |
| all | 1 |

4.5 **What this gives without a new input.** Each datum of P with (4.1) for all n (for example M(t) = o(t)) is a limit of data with trapped spheres in each C^k in which it lies. In C^k, k ≥ 1, this treats only data with sup_t[γ − nM − (4n+½)log t] = ∞ for some n > k. This agrees with SYNTHESIS.md Theorem C, which removes the same data in the sense of category.

## 5. Theorem B: the limit order is sharp

5.1 **Theorem B [PROVED; same inputs as Theorem A].** *Let f be a datum with a first singular point at C, f Lipschitz near V. Suppose b(t) ≥ b(t′) + c(t−t′) − C₁ for t′ ≤ t, c > 0, and sup_t(γ−nb) < ∞, n > 0. Suppose that the solution has no trapped sphere, and ∫₀^σθ² ≤ Cℓ(σ), for σ ≤ σ₀. Then there are σ₂, λ₂ > 0 such that for abs(λ) ≤ λ₂ the solution of f_λ exists and has no trapped or marginal sphere for σ ≤ σ₂, at all t before O, and e^γY ≤ Cabs(λ) there.*
*Proof.* Assume along a ray, up to time t, e^γY ≤ 1 and σ ≤ σ₂. Then ∫₀^σθ_λ² ≤ 2∫θ²+2∫(Δθ)² ≤ Cℓ(σ). So a_λ is within Cℓ of a_C ≤ A, and the sphere is not trapped. No information from absence of trapping of f_λ is used. By the gap, σ is geometric in t along the ray, so all integrals of ℓ(σ) are at most Cℓ(σ₂). Steps 4 and 5 of WCC.md 3.3 give Y(t,v) ≤ (3/2)Y(0,v) ≤ Cabs(λ)v^n. With v ≤ Cσ₂e^{−b(t)}: e^γY ≤ Cabs(λ)σ₂^n e^{γ−nb} ≤ C′abs(λ). For small λ this is less than ½, and the assumption closes. Existence follows, since r > 0 and ∂_vr > 0. ∎

5.2 **Consequences.**
- For an echoing or self-similar cone with mean κ < 1 the border is exactly n = κ/(1−κ) (n equal to the border included in Theorem B if γ − nb is bounded).
- At K = 1/3 the border is ½. There a_C = 1/3, and the state has an untrapped smooth collar σ ≤ σ₀ outside C. (Its trapped spheres are at a fixed larger relative distance.) So Theorem B applies to it.
- The proof uses only abs(Δw) ≤ Cabs(λ)v^n on the first cone. A C^k change that vanishes for v ≤ V has this property with n = k. So if κ ≤ k/(k+1) (self-similar or echoing cone), no small C^k change outside C makes a trapped sphere in the collar. This does not depend on how the blueshift is estimated.
- *Limit of Theorem B.* It covers σ ≤ σ₂ only. For a naked background whose rescaled exterior is compact and untrapped, continuous dependence extends it to each bounded range of σ. PROOF OUTLINED. Trapped spheres at relative distance σ → ∞ are not treated.

## 6. The K = 1/3 example and its analog

6.1 **3+1.** The state is the flat homogeneous collapsing universe, with γ/t = 1/3. The obstruction has two parts: (i) no interior mode grows, except the shift of O; (ii) exterior changes of order n > ½ decay.
- The proof in [C] never needs (i). It uses changes outside the cone only. So the example obstructs it only through (ii).

6.2 **2+1 analog [PROVED].** Metric α²(−dη²+dR²+R²dϑ²), field φ(η), Λ < 0, s = −η. The equations are α_s² = c − abs(Λ)α⁴, c > 0. So α = √c·s(1 − abs(Λ)cs⁴/10 + …). O is s = R = 0, C is R = s, r_C = αs ≈ √c s².
- ∂_vr = ½(α − sα_s) = (abs(Λ)c^{3/2}/5)s⁵(1+…) on C. So ∂_vr ~ r_C^{5/2} and the rate is **5/2**.
- Check by (2.1): abs(Λ)r² + 1 − m = g(∇r,∇r) = 1 − (sα_s/α)² = (4/5)abs(Λ)cs⁴ = (4/5)abs(Λ)r². So the rate is 2/(4/5) = 5/2.
- `check.py` integrates the equations and finds 2.500 from both formulas. The value equals 3 − 1/(2q) at q = 1. (The published statement is for q ≥ 4.)
- The leading metric (Λ = 0) has ∂_vr = 0 on C. The whole blueshift rate comes from the Λ term. This is why the 2+1 rate is not near 1/3.

6.3 **Growth exponents (3.1) for order j = 0, 1, 2, 3 at relative width σ** (`check.py`):

| background | rate | j = 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| 2+1, smallest permitted rate | 2 | 1.5 | 2.5 | 3.5 | 4.5 |
| 2+1, homogeneous | 5/2 | 2 | 3.5 | 5 | 6.5 |
| 2+1, q = 4 threshold | 23/8 | 2.375 | 4.25 | 6.125 | 8 |
| 3+1, K = 1/3 | 1/3 | 0.333 | −0.333 | −1 | −1.667 |
| 3+1, echoing 1 (NUMERICAL background) | 0.386 | 0.386 | −0.228 | −0.842 | −1.455 |
| 3+1, echoing 2 (NUMERICAL background) | 0.661 | 0.661 | 0.322 | −0.017 | −0.356 |

6.4 **Conclusion.** The 2+1 mechanism avoids the obstruction, because fact (ii) is false there. No statement on interior modes replaces it. In 3+1, (ii) is true at K = 1/3 and, numerically, at the threshold solution. So the mechanism is not available there.

## 7. First failing line, and the minimal extra statement

7.1 **First failing line.** [C], proof of Proposition 5.2: "δ(u,v) = ∫₀^v∂_vr dv′/r(u,0) ≤ 200e^{−𝐛(u)}v/abs(u) ≤ 200abs(u)v/abs(u₀)²". The last inequality needs 𝐛 ≥ log(u₀/u) − C at least. In 3+1 this is b(t) ≤ C, thus rate ≥ 1. With Theorem 2 one has only δ ≤ Cv e^{(1−m₀+o(1))t}, which grows.
- The statement of [C] before it, m ≥ 1 on C₀⁻, also has no 3+1 analog. Theorem 2 replaces it for the linear bound, but not for the rate.

7.2 **Minimal extra statement for C^k by this method.**

 > (R_k) For a C^k-dense set of the smooth data in the interior of P_R (each R) there is n > k with sup_t[γ(t) − nM(t) − (4n+½)log(2+t)] = ∞.

 - (R_k) ⇒ P_R is nowhere dense in C^k. PROVED (4.4).
 - Conversely, if P_R is nowhere dense in C^k, its interior is empty and (R_k) is true with no content. So **(R_k) is equivalent to the claim itself.** A smooth datum in the interior already satisfies γ ≤ kM + C log t (SYNTHESIS.md Theorem C). The exterior method gives no further information on it.
 - The stronger form "(4.1) with n > 1 for *every* smooth naked datum" is not expected. It fails for data that approach threshold solution 1, where κ/(1−κ) = 0.63. NUMERICAL for the background.
 - So the transfer alone gives no progress in C^k, k ≥ 1.

7.3 **What must be added.** One statement on *interior* changes, the exit lemma (SYNTHESIS.md 7.5): each smooth f ∈ P_R with sup_t(γ − nM − (4n+½)log t) < ∞ for all n > k is a C^k limit of data outside P_R. By K = 1/3, it must use that f is untrapped outside C. This is not in [C], and [C] has no substitute for it.

7.4 **An improvement of m₀** is useful for Hölder orders up to ½ only. For *naked* data the constant could be larger than 1/3, but not larger than 0.386, if the threshold solution is naked and smooth (NUMERICAL). Then the method stops at order 0.63.

## 8. Attribution

| item in GROWTH_A.md | already in [C] or implied by its method? |
|---|---|
| scheme: linear lower bound at **every** first central singularity ⇒ censorship in a smoother topology | **Yes.** [C], Propositions 5.1 and 6.1, Theorem 1.1. It must be cited as the model |
| the bound holds without the assumption "naked" | same feature in [C], Proposition 5.1 |
| changes that vanish on the past side and to finite order at C | yes, [C] (2.4), after Christodoulou 1999 |
| density plus openness of trapping ⇒ genericity | yes, [C] Section 7; Li, arXiv:2508.07655, Remark 1.7 (Baire form) |
| γ unbounded in 3+1 | contained in arXiv:2612.33501 and in the public manuscript 2 of 2.5, for absolutely continuous data. Not a separate result of ours |
| order limit κ/(1−κ) | for the k-family: Li 2508.07655. The 2+1 paper does not meet this limit, since its rate is ≥ 2 |
| Lemma 1, Theorem 1 (bounded length of quiet phases), 3+1 | not in [C]. Its mass gap plays the same role, with a different proof |
| Theorem 2 (universal linear rate for smooth data, 3+1) | not in [C]; not implied by its method, because there is no mass gap in 3+1. Not found in the two public manuscripts |
| Theorem 3 (closure of smooth data in C^{0,β}) | the statement is not in [C]. The proof is the scheme of [C] with a smaller rate |
| Theorem 5 (K = 1/3) | not in [C] |

- The seven-author paper is not public. Its title permits an overlap with Theorem 1 or 2. **No novelty statement should be made for these before its text is available.**
- Manuscript 1 has an observation estimate on cylinders r = const (its Theorem 3.3, Corollaries 3.4, 3.5: decay of a boundary energy by a fixed factor). It could give a proof of our Theorem 1 with explicit constants. CONJECTURE; I did not try it.

## 9. Points to check first
1. Theorem A, step 2: Gronwall for Λ* with γ nondecreasing, and the claim that Step 3 of WCC.md 3.3 uses (H2) but not (H3).
2. Theorem A, step 4: log(e/σ) ≤ CT.
3. Theorem B: the start of the ray (t = 0) and rays that enter σ ≤ σ₂ only at t = 0. With the gap, b − max b ≥ −C₁, so a ray with small σ at time t had σ ≤ Cσ₂ before.
4. *Not checked:* the proof of the 2+1 mass gap for k > 2; the appendix of [C]; the proofs in the manuscripts of 2.5; Theorem 2 of GROWTH_A.md beyond its referee report.

## 10. Sources
[arXiv:2605.19143](https://arxiv.org/abs/2605.19143); [arXiv:2612.15843](https://arxiv.org/abs/2612.15843); [arXiv:2612.33501](https://arxiv.org/abs/2612.33501); [arXiv:2610.20469](https://arxiv.org/abs/2610.20469); [arXiv:2508.07655](https://arxiv.org/abs/2508.07655) (abstract; the rest as quoted in FEEDBACK.md 2.3); [author page](https://serbancicortas.github.io/) with [manuscript 1](https://serbancicortas.github.io/files/extension_principle.pdf) and [manuscript 2](https://serbancicortas.github.io/files/general_extension_principle.pdf). Downloaded copies were deleted.
