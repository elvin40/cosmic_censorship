# The amplitude ordering in the outer-shell limit (2026-12-30)

Notation as in LOGCONVEX.md: labels (y,v), λ = ∂_vr = e^{−K}, w = 1−λ, σ = s², κ = s∂_sK for the data s·h, p = φ_v on the first cone, D = 4. (E) is the ordering: w/σ is nondecreasing in σ at each label. "Core" means data with p = 0 for v ≥ 1. All amplitudes are below the first trapped or singular one.
c(u) = lapse ratio at infinity on the cone u, M(u) = Bondi mass there, and

 T(y;σ) = ∫₀^y c du, 𝒫(y;σ) = 2∫₀^y cM du.

In the time t of the distant observer (dt = c du), T(y) is the time at which the ingoing ray from r = y reaches the center, and 𝒫(y) = 2∫₀^{T(y)}M dt.
Evidence levels: PROVED, NUMERICAL (double precision, grids stated), CONJECTURE, OPEN. One author, no second reader. Files: `shell_limit/`.

## 1. Results

| no. | statement | level |
|---|---|---|
| 1.1 | Exact identity: **T(y;σ) = y + ∫_y^∞ w(y,v;σ) dv.** | PROVED (2.1) |
| 1.2 | In the limit V → ∞, (E) at the far labels says exactly two things for each core and each y: **(a) T is nondecreasing in σ, (b) 𝒫/σ is nondecreasing in σ.** | PROVED (2.2, 2.3) |
| 1.3 | (a) is **weaker** than (E) for the core alone. (E) for the core gives (T−y)/σ nondecreasing. So (a) cannot refute (E) unless (E) already fails for the core without a shell. | PROVED (2.4) |
| 1.4 | Convexity of √S in s (SQRTS.md 1.2, OPEN) implies (a), also (T−y)/σ nondecreasing, and T convex in σ. | PROVED implication (2.5) |
| 1.5 | No violation of (a), of (b), of (T−y)/σ nondecreasing, or of T_σσ ≥ 0 on resolved grids. | NUMERICAL (3) |
| 1.6 | **Theorem 1.** There are absolute q₀ > 0 and C such that, if q = sup_{v>0} v·abs(h′(v)) ≤ q₀, then κ ≥ (2−Cq²)K at **every** label 0 < y ≤ v < ∞. So K, w, and T(y;·) increase with the amplitude, for cores on any range of scales. | PROVED (4) |
| 1.7 | For every core and every admissible σ: T ≥ y = T(y;0). (a) and (b) hold for 0 < y < y₀(core, σ), with no smallness of the core. | PROVED (5.1) |
| 1.8 | (a) and (b) for all cores and all amplitudes. | OPEN |

**Meaning.** The outer-shell limit was expected to give a new test of the ordering. It does not: the shell sees only the integral of w over the cone, and the ordering of the core already controls this integral. The limit statement is proved for data of small scale-invariant size and is open for strong data.

## 2. The limit statement

2.1 **Identity [PROVED].** r(y,V) = V − ∫₀^yν(u,V)du, and ν(u,V) → c(u) for V → ∞. So T(y) = lim[V − r(y,V)]. Also V − y − r(y,V) = ∫_y^V w dv. ∎ (w = O(v^{−2}) by 2.2, so the integral converges.)
- Hence T_σ = ∫_y^∞ w_σ dv: (a) says that the radius of the sphere (y,V) on a distant ingoing ray V decreases with the amplitude.
- *Check [NUMERICAL]* (`chk.py`, 801 and 1601 rays, V = 10² to 10⁴): ∫(c−1)du and V − y − r(y,V) + 𝒫/V agree to 3·10⁻⁵ relative or better on 1601 rays for V ≤ 10³.

2.2 **Far labels without a shell [PROVED].** K_u = (c−ν)/r = 2cm/r² at each label. For v = V → ∞ and bounded u: r = V + O(1), m → M(u). So
 (2.1) V²·w(y,V;σ) → 𝒫(y;σ).
- (E) says that w/σ is nondecreasing at each V. The limit keeps this. So (E) ⇒ (b).

2.3 **Far labels with a shell.** Add bH(v/V) to h as in LOGCONVEX.md 2.1. For fixed b > 0, V·f → b²Φ_b(σ)T(y;σ). Divide by b² and let b → 0: Φ_b tends to a constant. So (E) ⇒ (a). For fixed b, Φ_b is itself nondecreasing in σ, so b → 0 is the strongest case.
- *Both effects in one limit.* With b² = β/V, at the label (y,zV):
 (2.2) V²·w → 𝒫(y;σ)/z² + βσΦ₀T(y;σ), Φ₀ = z^{−2}∫₀^zθ_H²dζ.
 After division by σ this is nondecreasing for all β ≥ 0 **if and only if** (a) and (b) hold. Nothing else survives at far labels in this family.
- The limits are PROVED order by order in σ (LOGCONVEX.md 2.1). For finite σ below threshold the same estimates apply on the compact range u ≤ y, but I did not write them out. The implications (E) ⇒ (a) and (E) ⇒ (b) do not depend on this: see 2.2 and 2.4.
- *Check [NUMERICAL]* (`chk.py`, β = 2, z = 1.5, s = 0.9, 2401 rays): V²w and its s-derivative agree with (2.2) to 0.65 % at V = 300 and to 0.13 % at V = 3000. At V = 3·10⁴ the difference is 0.3 %, because the grid is too coarse there.

2.4 **(a) follows from the core [PROVED].** By 2.1, (T−y)/σ = ∫_y^∞(w/σ)dv. If (E) holds for the core at all labels (y,v), v > y, then (T−y)/σ is nondecreasing, hence
 (2.3) σT_σ ≥ T − y,
 and this is > 0 if p is not zero. ∎
- For (a) alone it is enough that K(y,v;·) is nondecreasing, without the rate in (E).
- So a violation of (a) would imply that K decreases with the amplitude at some label of the core. All earlier searches of κ < 0 and M < 0 already cover this case.

2.5 **Relation to √S [PROVED].** S(y,v) = v − y − r, so T − y = S(y,∞). If √S is convex in s, then it is nondecreasing with √S/s nondecreasing, because √S = 0 at s = 0. This gives (2.3). Also S_ss ≥ S_s²/(2S) ≥ S_s/s, and 4s²S_σσ = S_ss − S_s/s ≥ 0. So T is convex in σ. ∎
- The conjecture f″ ≥ 0 of LOGCONVEX.md 5.1 also requires T_σσ ≥ 0, by the limit b → 0.

2.6 **Large y.** By (2.1), y·(T−y) → 𝒫(∞;σ) = 2∫₀^∞M dt (FORMAL: the exchange of y → ∞ and v → ∞ is not justified here). So (b) contains the statement: the time integral of the Bondi mass grows at least in proportion to σ.

## 3. Counterexample search [NUMERICAL]

3.1 **Quantities.** R_T = σT_σ/(T−y) and R_P = σ𝒫_σ/𝒫. (E) for the core implies R_T ≥ 1 and R_P ≥ 1. A violation of (a) needs R_T < 0. So the test R_T ≥ 1 is stricter than (a). Also T_σσ, and
 m_T = (R_T−1)/log(T/y), m_C = σ²T_σσ/(2(T−y)log(T/y)).
 The amplitude derivatives are Taylor coefficients in the discrete scheme (`core.py`, reference code `refcode/ref.py`).
- In the weak limit m_T → ½ + ½(log T)″(0)/((log T)′(0))². So m_T can be slightly below ½, by LOGCONVEX.md 3.4.

3.2 **Power-law and multi-scale cores** (`power.py`, 601 and 1201 rays). p = (1+v)^{δ−1}, δ = 0.26, 0.32, 0.38, cut at e^{12} and e^{20}, and the core that gave the smallest value of 2c₁c₃/c₂² in LOGCONVEX.md (range e^{16}). Amplitudes 0.01 to 0.999 of threshold. Example, 1201 rays, minimum over y:

| core | s/s* | log c(0) | R_T | R_P | m_T | T·T_σσ/T_σ² |
|---|---|---|---|---|---|---|
| δ = 0.26, e^{20} | 0.1 | 0.038 | 1.0046 | 1.0043 | 0.5030 | 0.99991 |
| | 0.6 | 1.36 | 1.26 | 1.24 | 0.599 | 1.000 |
| | 0.999 | 3.77 | 3.55 | 3.83 | 0.756 | 1.000 |
| LOGCONVEX core, e^{16} | 0.1 | 0.055 | 1.0003 | 1.0003 | 0.5026 | 0.99974 |
| | 0.9 | 4.47 | 1.16 | 1.057 | 0.793 | 1.015 |
| | 0.999 | 5.51 | 5.50 | 2.34 | 0.852 | 1.044 |

- The last column shows the known failure of log-convexity (values < 1). T_σσ > 0 in all these runs. So the data that refute log-convexity are far from a violation of (a), and the margin grows with the amplitude.

3.3 **Optimization** (`search.py`, `search.jsonl`, `sumsearch.py`). Two families: a spline with 9 values on a logarithmic range e⁶ or e^{16}; four free pulses (12 parameters) on a range e⁴ or e^{10}. Amplitudes 0.4, 0.9, 0.99 of threshold. Targets m_T, R_P, m_C, three starts each, optimization on 241 rays, final values on 481 and 961 rays.

108 searches, all resolved on both final grids. Smallest values on 961 rays (481 rays in brackets):

| target | s/s* = 0.4 | 0.9 | 0.99 |
|---|---|---|---|
| m_T | 0.5017 (0.5018) | 0.5068 (0.5068) | 0.5243 (0.5263) |
| m_C | 0.5032 (0.5032) | 0.5565 (0.5567) | 0.6626 (0.6630) |
| (R_P−1)/log(1+max(T/y−1)) | 6.7·10⁻⁴ (6.7·10⁻⁴) | 1.07·10⁻³ (1.03·10⁻³) | 1.21·10⁻³ (1.21·10⁻³) |

- On 961 rays R_T ≥ 1.00005, R_P ≥ 1.00005, and T_σσ > 0 at all labels of all 108 results. The values close to 1 occur where the field at the relevant scale is weak: there R_T = 1 + O(σ).
- The small values in the last row have the same reason. 𝒫 is dominated by a weak outer part of the core, and the normalization uses the strong inner part.
- On 481 rays, three results had R_T slightly below 1 (at least 0.9996) or T_σσ < 0 (relative size up to 0.04). None of them remains on 961 rays. They are grid errors.
- (T/y, m_T): the infimum of m_T is close to ½ and is approached for weak fields. For the data of 3.2 it is 0.4999. So R_T ≥ 1 + ½log(T/y) is almost true, and it fails slightly for the data that refute log-convexity.

3.4 **Near-critical amplitudes** (`crit.py`, `crit.jsonl`, `neg.py`). Reason: T contains a term (1−s/s*)^{2γ} times a log-periodic function (SQRTS.md 6.1, heuristic). Since 2γ < 1, its derivative diverges, and it could be negative. Five profiles, among them two with an outer pulse of each sign, 29 amplitudes with 1−s/s* from 10⁻¹ to 10⁻⁸, grids clustered at the critical label.

| profile | min R_T | min R_P | min σ²T_σσ·4/(T−y) | first 1−s/s* with R_T < 1, 1201 rays | 2401 rays |
|---|---|---|---|---|---|
| one pulse | 1.230 | 1.247 | 2.12 | 3·10⁻⁸ | none |
| two opposite pulses | 1.149 | 1.174 | 1.31 | 2·10⁻⁸ | none |
| wave packet | 1.256 | 1.309 | 2.39 | 3·10⁻⁸ | none |
| core and outer pulse, same sign | 1.361 | 1.381 | 3.79 | none | none |
| core and outer pulse, opposite sign | 1.377 | 1.400 | 3.75 | none | none |

- The minima are for 1−s/s* ≥ 2·10⁻⁶ on 2401 rays. The values on 1201 rays differ by at most 0.04.
- *Unresolved values.* On 1201 rays T_σσ < 0 occurs from 2·10⁻⁷ to 3·10⁻⁸ on. On 2401 rays it occurs only at or below 2·10⁻⁸, for the first three profiles. On 4801 rays (`crit4801.py`, 1−s/s* = 10⁻⁸, these three profiles) all signs are positive, with R_T ≥ 1.285, 1.183, and 1.316. So these negative values are grid errors.
- On the late cones R_T and R_P grow like a negative power of 1−s/s*. Example, first profile, y = 1.5 critical labels: R_P = 3.26, 11.7, 38.7 at 10⁻², 10⁻⁴, 10⁻⁶. **The divergent term has the favorable sign.**

3.5 *Conclusion.* No violation of the limit statement, so there is none to continue to a finite V. No interval or exact confirmation was necessary. The searches are local and give no lower bound.

## 4. Theorem 1: small scale-invariant size, all labels

4.1 **Statement [PROVED].** Let h ∈ C¹([0,∞)), q = sup_{v>0} v·abs(h′(v)) ≤ q₀. Then the solution is regular for all labels, and for 0 < y ≤ v < ∞
 (4.1) κ(y,v) ≥ (2 − Cq²)K(y,v).
 The set {sup v·abs(h′) ≤ q₀} is star-shaped. So K(y,v;sh) and w(y,v;sh) are nondecreasing in s ∈ [0,1], and strictly increasing if h is not constant on [0,v]. For a core, **σT_σ ≥ ½∫_y^∞λ(2−Cq²)K dv > 0**, and σ𝒫_σ ≥ (1−Cq²)𝒫.
- *What is new.* The earlier theorems (REDSHIFT.md Theorem C, CONVEX_PROOF.md Theorem 2, ORDER2.md Theorem A) need V·sup abs(h′) small and treat arrival (V,V). For T one needs y fixed and v → ∞, where V·sup abs(h′) → ∞. The quantity q here is invariant under dilations and does not see the range of scales. It covers the weak power-law cores of LOGCONVEX.md 3.2, which refute log-convexity.

4.2 *Tools.* ρ = (w−u)/w at the label (u,w), here w is a ray label. C is absolute. ε = Cq² ≤ 1/16. C(u) = e^{−K(u,u)}, g = exp∫_u^wθ²λ/r. ⟨f⟩(u,w) = r^{−1}∫_u^wfλ. A dot is s∂_s.
 (4.2) K_u = C(u)r^{−2}∫_u^wθ²gλdw′ (since ν = C⟨g⟩, c = Cg, and g − ⟨g⟩ = r^{−1}∫θ²gλ).
 (4.3) K_{uw} = C(u)θ²gλr^{−2} − 2λK_u/r, h_u = K_uθ, (h_w)_u = K_{uw}θ + K_uθ_w, θ_w = h_w − θλ/r.

4.3 *Background.* Bootstrap: abs(h_w) ≤ 2q/w, K ≤ log 2. Then r ≥ (w−u)/2. From rθ = ∫r h_w: abs(θ) ≤ Cqρ, abs(θ_w) ≤ Cq/w.
- log g ≤ Cq²∫ρ²dw′/(w′−u) ≤ Cq²log(w/u). So 1 ≤ g ≤ (w/u)^ε.
- (4.2) gives K_u ≤ Cq²w^{−1}ρ(w/u)^ε. So K(u,w) ≤ Cq²(u/w)^{1−ε}.
- abs((h_w)_u) ≤ Cq³w^{−2}(w/u)^ε. Its integral over (0,w) is ≤ Cq³/w. This closes the bootstrap. ∎

4.4 *First variation, pointwise.* Write ḣ = h + ζ and θ̇ = θ + ϑ. For the data sh, ζ = 0 at u = 0. With T₃ = ⟨(h−φ(w))κ⟩,
 (4.4) ϑ = ζ − ⟨ζ⟩ + T₃, ζ_u = κ_uθ + K_uϑ.
 (Differentiate rφ = ∫hλ and use δr = −∫κλ.) Bootstrap: abs(κ) ≤ C₁q²(u/w)^{1/2}.
- abs(h(w′)−φ(w)) ≤ abs(θ(w′)) + ∫_{w′}^wabs(θ)λ/r. So abs(T₃) ≤ Cq³ρ(u/w)^{1/2}, and by Fubini abs(T₃) ≤ Cq²⟨abs(θ)⟩.
- The sources of ζ_w are at most Cq³w^{−2}(w/u′)^{2ε}. So abs(ζ_w) ≤ Cq³w^{−1}(u/w)^{1/2}, and abs(ϑ) ≤ Cq³ρ(u/w)^{1/2}. **The factor (u/w)^{1/2} is decisive:** it makes ∫abs(θϑ)λ/r ≤ Cq⁴ on the whole infinite cone, without a logarithm.
- Hence (log g)˙ = 2log g + 2∫θϑλ/r + O(q²)log g ≥ −Cq⁴, and it is ≤ C(w/u)^ε. Insert this in the variation of (4.2). It gives abs(κ_u) ≤ Cq²w^{−1}(w/u)^{2ε}, which closes the bootstrap.

4.5 *Lower bound of κ.* The factors C(u), r^{−2}, λ in (4.2) change by relative amounts O(q²). So
 κ_u ≥ (2−Cq²)K_u − 2C(u)r^{−2}∫_u^vabs(θϑ)gλ.
 With J(y,v) = ∫₀^yr(u,v)^{−2}∫_u^vϑ²g dw du and the Cauchy–Schwarz inequality,
 (4.5) κ(y,v) ≥ (2−Cq²)K − C(K·J)^{1/2}.
 It remains to prove **J ≤ Cq⁴K.** Put Π(u)² = ∫_u^vθ²g(u,·)dw and Π_ϑ(u)² = ∫_u^vϑ²g(u,·)dw. Then K ≥ C^{−1}∫₀^y(v−u)^{−2}Π²du. J is finite by 4.4.

4.6 *Cones u ≤ v/2.* By (4.4) and the pointwise bounds of κ_u and K_u,
 ‖ζ(u,·)(w/u)^{ε/2}‖_{L²(u,v)} ≤ Cq²u^{−1}∫₀^u(u/u′)^{2ε}(Π+Π_ϑ)(u′)du′.
- The averages ⟨ζ⟩ and T₃ (≤ Cq²⟨abs(θ)⟩) are bounded in the same weighted norm by Hardy's inequality. The constant is ∫₀¹t^{−1/2−ε/2}dt.
- The operator f ↦ u^{−1}∫₀^u(u/u′)^{2ε}f du′ is bounded on L²(du), with norm ∫₀¹t^{−1/2−2ε}dt. So the part of J with u ≤ v/2 is at most Cq⁴v^{−2}∫₀^y(Π²+Π_ϑ²)du ≤ Cq⁴(K+J).

4.7 *Cones u ≥ v/2.* Scale v = 1. Then ∫_u^1(ζ−⟨ζ⟩)²dw ≤ C(1−u)²Z(u)², Z(u) = ‖ζ_w(u,·)‖_{L²(max(u,½),1)}. The part T₃ contributes ≤ Cq⁴K directly. So the rest of J is ≤ C∫Z²du + Cq⁴K. For w ≥ ½ the source of ζ_w is
 κ_{uw}θ + κ_uθ_w + K_{uw}ϑ + K_uϑ_w.
- By (4.3), its variation, and θ/r = O(q) for w ≥ ½, it is at most Cq²(abs(θ)+abs(ϑ)+⟨abs(θ)⟩+abs(ζ_w))g² + Cq(abs(κ_u)+K_u).
- By (4.2) and Cauchy–Schwarz, K_u + abs(κ_u) ≤ C u′^{−2ε}r^{−2}(Π+Π_ϑ)(∫_{u′}^wθ²)^{1/2} ≤ Cq·u′^{−2ε}(w−u′)^{−1/2}(Π+Π_ϑ)(u′).
- Therefore Z(u) ≤ Cq²∫₀^uu′^{−2ε}[1 + log^{1/2}((1−u′)/(u−u′))](Π+Π_ϑ+Z)(u′)du′. The kernel is square integrable on the triangle. So ∫₀^yZ² ≤ Cq⁴∫₀^y(Π²+Π_ϑ²)du ≤ Cq⁴(K+J).

4.8 *End.* J ≤ Cq⁴(K+J), so J ≤ Cq⁴K for small q. (4.5) gives (4.1). For a core, w ≤ C(σ)v^{−2} locally uniformly in σ, so 2.1 may be differentiated. For 𝒫 use (2.1) and w ≤ K, or directly: κ ≥ (2−Cq²)K says that K/σ^{1−Cq²} is nondecreasing in σ, and V²K → 𝒫. ∎
- q₀ is not computed. The theorem gives the monotonicity, not the full rate κ ≥ 2(e^K−1): the loss Cq²K has the same order as the gain K² in (E), or a larger one.

## 5. Strong cores

5.1 **What holds without smallness [PROVED].**
- w ≥ 0 gives T(y;σ) ≥ y = T(y;0). So T is larger than its value at amplitude zero. This is not monotonicity.
- y → 0: T/y → c(0) = e^{σL}, L = ∫p²r dr. Its σ-derivative is Le^{σL} > 0. And 𝒫/y → ∫₀^∞(e^{σL}−e^{σL(r)})dr, L(r) = ∫₀^rp²r dr, a power series in σ with nonnegative coefficients and without constant term. T/y and 𝒫/y are C¹ in σ, uniformly for small y. So (a) and (b) hold for 0 < y < y₀(core, σ).
- σ → 0: (T−y)/σ increases, because the next coefficient ∫_y^∞c₂dv is positive (SQRTS.md Theorem 1).
- If T(y;·) is unbounded on a sequence σ_n ↑ σ₁, then T_σ > 0 at amplitudes arbitrarily close to σ₁.

5.2 **Why the lapse itself is not monotone.** T_σ = ∫₀^yc·(log c)_σdu. For small u, (log c)_σ > 0. After the wave has passed the center, S(u,∞) = T(u)−u decreases in u, so c(u) < 1 there. With c = 1 at σ = 0, c decreases in σ on part of the interval. For example, for p = e^{−v²}, s = 0.8, T−y falls from 0.031 at y = 0.5 to 0.007 at y = 5 (`t1.py`, NUMERICAL). **So a proof by monotonicity of c, or of log c, in σ at fixed u is impossible.** (a) is a statement on the integral over u. This is the same structure as for K at arrival.

5.3 **First unproved line.** For strong data, the term 2C(u)r^{−2}∫θϑgλ in κ_u, which is the change of the field beyond scaling. A lower bound of ∫₀^y∫_v of this term by the positive terms 2K_u and 2C(u)r^{−2}∫θ²(log g)gλ is needed, integrated over all cones and over v > y. In Section 4 it is only bounded in absolute value by Cq²K. This is the missing estimate of RAYMEAN.md 6.7, here in a form averaged over v. No sign or bound at q of order 1 was found.

## 6. From the limit to finite V

6.1 (a) and (b) are the values of the ordering at v = ∞. They do not imply (E) at labels with v of the order of the core. No argument was found that carries the inequality inward, and 2.4 gives only the implication in the other direction.
6.2 What the limit gives at finite V: if T_σ ≥ τ₀ > 0 on a compact set of (y,σ), then (E) holds at the labels (y,zV) of core plus shell for V ≥ V₀. This uses (2.2) with uniform errors, which 2.3 states only order by order. V₀ depends on the core, on b, and on τ₀.
6.3 For the route to weak cosmic censorship, a proof of (a) and (b) is a necessary step, not a sufficient one. The remaining part is (E), or κ ≥ 0, at the labels of the core.

## 7. Not checked

- 7.1 No second reader. Read first: 4.4 (the factor (u/w)^{1/2}) and 4.7.
- 7.2 The constants of Theorem 1 are not computed. The proof was not tested numerically term by term.
- 7.3 Searches are local, with 9 to 12 parameters.
- 7.4 No literature search. No novelty is claimed.

## 8. Files (`shell_limit/`)

`core.py` (T, 𝒫, and their derivatives), `t1.py`, `chk.py` (2.1 to 2.3), `power.py`, `power.log` (3.2), `search.py`, `runs.sh`, `search.jsonl`, `sumsearch.py` (3.3), `crit.py`, `crit_grid.py`, `crit.jsonl`, `sumcrit.py`, `neg.py`, `crit4801.py`, `crit4801.log` (3.4), `test.log` (runs of an earlier version of the search with weaker masks, not used). Run with `. ../refcode/env.sh; $PY`.
