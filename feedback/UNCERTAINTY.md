# Phase-space cells, the uncertainty principle, and lemmas M1 to M3 (2026-12-31)

One author (AI), one session, no second reader. Script, log: `uncertainty/checks.py`, `checks.log`.
Labels: **PROVED** (argument here, not refereed); **OUTLINE**; **CITED** [R] = read in the TeX or HTML source, [A] = abstract; **NUMERICAL**; **HEURISTIC**; **CONDITIONAL**; **CONJECTURE**; **OPEN**; **REFUTED**.
[E] = ESTABLISHED, [TD2] = TOP_DOWN_2, [LL] = L2_L3, [Crit] = CRITICAL_REG, [Log] = LOG_ENERGY, [Eps] = EPS_REGULARITY, [SV] = S1_VACUUM, [SW] = S1_WEAK, [Mar] = MARGIN, [ST] = STRAIN_TRAP, [Rate] = RATE_ONE, [SI] = SHEAR_INEQUALITY.

## 0. Results

**The dichotomy on one cell number does not close M1, M2, or M3.** Half (A) is refuted in the form that M2 needs, and also in its small-constant form for rough data. Half (B) has published theorems, with hypotheses that one large cell does not supply.

| no. | statement | level |
|---|---|---|
| 0.1 | Trapping number of a cell of width ℓ and angle θ: N(Q) = θ⁴·ℓ⁻¹·(mean flux). Two derivations agree: a Lorentz boost, and the inequality for trapped sections of a flat incoming cone | sufficiency PROVED at leading order (1.3); necessity HEURISTIC |
| 0.2 | **Anisotropic cells give nothing stronger.** The number of a cap is ≤ Cθ² times that of the full sphere at the same width. The family of all cells has the strength of the critical norm "sup over frequencies" ([Crit] X_∞), localized in position | PROVED (1.4) |
| 0.3 | **"All cells bounded, even small, implies bounded normalized curvature energy" is false as a local statement** | PROVED (3.1), exact plane waves |
| 0.4 | "All cells small implies regular" is false for rough data. A Carleson square-function norm fails too: for functions it is BMO, and BMO is O(k) on the naked scalar solutions | PROVED for the spherical scalar field from cited results (3.2); vacuum FORMAL |
| 0.5 | The two halves need **different numbers**: (A) a sum of squares over scales, (B) one large cell. A solution with cells of moderate size at every scale satisfies neither. All vertices are of this type | PROVED for the known examples (3.3) |
| 0.6 | **Theorem 1.** For focusing along one generator of a light cone with regular vertex there is a true two-sided criterion, with number B = sup_x x∫_x^b ½\|σ\|². B ≤ ¼: no focusing. B ≥ 1: focusing. Both constants are sharp | PROVED (2) |
| 0.7 | The factor 4 between ¼ and 1 is exactly the uncertainty principle in log scale: shear in one scale needs 1, shear spread over T units of log scale needs ¼+π²/T² (T large) | PROVED (2.2) |
| 0.8 | Sharp Hardy constant for trace-free divergence-free tensors on ℝ³: **0.5907** (scalar: 0.25). It does not close the gap | reduction PROVED, value NUMERICAL, two methods (4.3) |
| 0.9 | The single logarithm is the lifetime of a packet in a cell: log N₀/(1−κ\*) units of log scale | packet level, from [Rate] (5.1) |
| 0.10 | Genericity does not recover the logarithm. Topologically generic phases saturate it. Independent random phases give √log N on one ray, but again log N for the maximum over all rays in a tree model | PROVED in the stated models (5.2) |
| 0.11 | **Proposition 5.** M2 and M3 can be replaced by one statement (C_σ): a cell-flux bound with decay (ℓ/s)^{1+2σ}, any σ > 0. It is weaker than statement (C) of [TD2] and stronger than M2. It does not contain M1 | OUTLINE (6) |

**Plain meaning.** The idea was: in each small box of space and direction, gravity waves are either weak, and then nothing bad happens, or strong, and then a black hole forms. This is false, because there is a middle zone. Waves can be of moderate strength in the boxes of every size at once. No box is strong enough for a black hole, and the total is too large for regularity. The dangerous case lies in this zone. The uncertainty principle says how short a wave must be to fit into a box. It does not forbid that the evolution makes short waves.
**Implication:** the project must still decide the middle zone with other tools. One can now use one assumed statement in place of two (M2 and M3), at the price of a slightly stronger statement. **Verdict: bad for the idea as a proof, small gain in bookkeeping, good for precision.**

---

## 1. The cell number, and the complete conditional argument

### 1.1 Definition
Fix a point p and incoming cones that converge near p. H = an outgoing cone, r = area radius, v = outgoing parameter with ∂_vr = ½, χ̂ = outgoing shear. A cell Q = (p; v₀, ℓ, ω₀, θ) is I×K, I an interval of length ℓ at v₀ and K a cap of angle θ around ω₀. Let f = rχ̂, and let f_ℓ be its part at frequencies ~1/ℓ in v. Put
 (1.1) 𝔐(Q) = ℓ⁻¹⨍_K∫_I|f_ℓ|²dv dω, **N(Q) = θ⁴𝔐(Q).**
Both are invariant under scaling. In flat space rχ̂ is transported along incoming cones, so 𝔐(Q) is the same on H and near the focus r ~ ℓ.
- *The frequency part is necessary.* For ℓ⁻¹∫_I|rχ̂|² without it, ℓ → 0 gives |rχ̂|²(v₀). This is not small at a regular point with nonzero shear. An oscillation, with the mean removed, serves as well ([Crit] Section 4).
- Incoming cones: exchange the two shears.

### 1.2 Relation to norms (flat space, linear waves) [PROVED up to constants]
Let 𝔐(p,ℓ) be the number of the full sphere (θ ~ 1) for the cone that focuses at p. The energy at frequency 1/ℓ that enters B_ℓ(p) is ~ℓ𝔐(p,ℓ). Sum over an ℓ-net of points of a ball of radius s:
 (1.2) 𝔐_tot(ℓ) := Σ_p𝔐(p,ℓ) ~ ε_ℓ² = square of the critical norm (Ḣ^{1/2} of (∂g,k)) at frequency 1/ℓ,
 (1.3) **s𝓔_s ~ Σ_{ℓ≤s}(s/ℓ)·𝔐_tot(ℓ).**
*Proof.* The energy at frequency ν is E_ν = ν⁻¹ε_ν². The curvature energy is ν²E_ν. ∎
So the normalized curvature energy of M2 is the cell sum with the **subcritical** weight s/ℓ. A bound of cells alone has no weight. This is the reason for 3.1.

### 1.3 Trapping by one cell: the power θ⁴
Model (leading order of the published theorems): Minkowski incoming cone, short pulse, m(ω) = ∫r²|χ̂|²dv. For the section r = R(ω) of the cone behind the pulse
 (1.4) θ_L = (2/R)(1−Δlog R) − m/R². With R = e^{−ψ}: θ_L < 0 ⇔ **1+Δψ < ½m e^ψ.**
> **Proposition 1 [PROVED for (1.4)].** *If m ≥ 0 is continuous and not identically 0, (1.4) has trapped solutions. If m ≥ m₀ on a cap of angle θ, there is one with min R ≥ c·m₀θ⁴. Each solution has max R < ½max m.*

*Proof.* Take Δψ = g−1, g ≥ 0 supported in the cap, ∫g = 4π, and add a large constant to ψ: this is the first claim. For the second take g = 2/(1−cosθ) on the cap: ψ differs by 2log(1/θ)+O(1) between the cap and the rest, and g ~ 4/θ². At a maximum of R, −Δlog R ≥ 0. ∎
NUMERICAL: min R/(m₀θ⁴) = 0.0104, 0.0112, 0.0114, 0.0115, 0.0115, 0.0115 for θ = 1.5, 0.8, 0.4, 0.2, 0.1, 0.05.
- The section must lie where the pulse is still thin: min R ≥ Cℓ. So the condition is **N(Q) ≥ C.** (Klainerman–Luk–Rodnianski have ε⁵. The power 4 is the scaling one.)
- *Second derivation [HEURISTIC].* A packet of width ℓ and angular spread θ becomes, after a boost of factor 1/θ, a packet of size ℓ/θ with angles ~1. Energy ~θ²ℓ𝔐 becomes θ³ℓ𝔐. Trapping needs energy ≥ size: θ⁴𝔐 ≥ C. This is also the uncertainty principle: the focal region is ℓ/θ across, and N(Q)^{1/2} is the amplitude of the metric there.

### 1.4 Anisotropic cells are not stronger
> **Proposition 2 [PROVED].** *N(Q) ≤ Cθ²𝔐(full sphere, same I).* (A mean over a cap is at most C/θ² times the mean over the sphere.)

So smallness of the full-sphere numbers gives smallness of all anisotropic numbers. The converse fails. The proposal "the full family is stronger than the isotropic one" is false after the normalization that trapping needs. The gain over energy comes only from scale invariance. This leads back to the norms X_p of [Crit].

### 1.5 The conditional argument
Let p be a singular end point of smooth vacuum data, s the remaining scale.
1. *(A) [ASSUMED]:* if all N(Q) < c_reg for cells at all late scales near p, the normalized curvature energy is bounded and p is regular.
2. *(B) [ASSUMED]:* if some N(Q) ≥ c_trap at arbitrarily late scales, then a trapped surface encloses a point of P, so p is hidden.
3. *(C) [ASSUMED]:* c_reg ≥ c_trap.
4. (A), (B), (C) would give: each singular end is hidden. **This is the vertex case itself, without genericity.** So (C) is not a technical step. For M2 one needs another form:
 *(A₂)* all N(Q) ≤ K implies s𝓔 ≤ F(K).

(B) enters M2 only by the remark "if a cell is large, the end is hidden, and step 9 of T-W applies". The form that [Mar] needs is (A₂) on the ball of radius Rs, exterior included, for a foliation that is suitable in Kasner.

### 1.6 The published theorems for (B), and the gap
| theorem | hypotheses [R] | conclusion |
|---|---|---|
| An–Luk 1409.6270, main theorem | "initial incoming hypersurface … required to coincide with a backwards light cone in Minkowski space"; Σ_{i≤7}‖∇^iχ̂₀‖_{L^∞L²(S)} ≤ a^{1/2} on 0 ≤ v ≤ δ; b₀ ≤ b ≤ a; δa^{1/2}b < 1; inf_ω∫₀^δ\|χ̂₀\|² ≥ 4bδa^{1/2} in every direction; b₀ a "universal large constant" | regular for u ≥ δa^{1/2}b; the sphere at u = bδa^{1/2} is trapped |
| An–Han 2010.12524 | the same incoming cone; Σ_{i≤5,j≤3}a^{−1/2}‖v^j∇₄^j∇^iχ̂₀‖ ≤ B; ∫₀^v\|χ̂₀\|² = f·va for each 0 < v ≤ δ, with 0 ≤ f ≤ 1 and f ≥ m on **one** ball B_p(ε) | a marginally trapped surface on each incoming cone |
| Klainerman–Luk–Rodnianski 1302.5951 | Christodoulou's short-pulse bound δ^{1/2+k}\|∇₄^k∇^iχ̂₀\| ≤ B; ∫\|χ̂₀\|² ≥ M_\* on one ball of radius ε; δ small depending on B, M_\*, ε | trapped surface at radius c₀M_\*ε⁵ |
| Christodoulou 1991, spherical scalar field (quoted in 1409.6270) | ∫₀^δ(∂_vφ)² ≥ C₀δlog(1/δ) on a sphere of radius 1; **no upper bound**, incoming cone arbitrary | trapped surface |

Select a cell with N(Q) ≥ ½sup N. (For smooth data and s fixed the supremum is finite.) What follows, and what does not:

| needed | from the selection? |
|---|---|
| ratio "lower bound² ≥ C·upper bound" (4b√a against a, so a ≥ 16b₀²) | **yes** for the cell numbers, if N(Q) is large |
| pointwise bound a^{1/2} of χ̂ in v | **no.** Cells of smaller ℓ in the same place are ≤ 2N(Q) each, but their number is not bounded |
| 5 to 7 angular derivatives | **no**, for the same reason |
| Minkowski incoming cone | **no.** Cells of larger ℓ that arrive earlier can also have size 2N(Q). At a vertex they do |
| small incoming shear | **no.** It is an independent quantity |

So the first missing theorem for (B) is a scale-critical trapping theorem over a background whose cells are as large as the pulse. An 2401.02003 and An–Wu 2609.04723 treat curved cones of special type. They use Ω → 0 on the cone.

---

## 2. Where the uncertainty principle gives a true dichotomy: focusing

Let C be the light cone of a regular point, s affine, 𝒟 = (area density)^{1/2}, V = ½|σ|² ≥ 0: 𝒟″ = −V𝒟, 𝒟(0) = 0, 𝒟′(0) = 1. Put **B(b) = sup_{0<x<b} x∫_x^bV ds.**
> **Theorem 1 [PROVED].** *(i) B(b) ≤ ¼ implies 𝒟 > 0 and 𝒟′ ≥ 0 on (0,b]. (ii) B(b) > 1 implies 𝒟′ < 0 somewhere before b and before the first focal point. (iii) ¼ and 1 are optimal. No other bound of the shear and no derivative is used.*

*Proof.*
- (i) For y(0) = 0 the inequality of Hardy, Hille, and Maz'ya gives ∫₀^bVy² ≤ 4B∫₀^by′². If 𝒟 had a first zero c ≤ b, then y = 𝒟 on [0,c], 0 beyond, gives equality with 4B ≤ 1. So y is a minimizer and solves the equation on [0,b), which is false for c < b. For c = b, y would also satisfy y′(b) = 0, so y = 0, again false. So 𝒟 > 0, and 𝒟(b)𝒟′(b) = ∫(𝒟′²−V𝒟²) ≥ 0. The same holds for each smaller b, since B is monotone.
- (ii) Suppose 𝒟 > 0 and 𝒟′ ≥ 0 on (0,b]. 𝒟 is concave, so 𝒟(x) ≥ x𝒟′(x) and 𝒟 ≥ 𝒟(x) on [x,b]. Then 0 ≤ 𝒟′(b) ≤ 𝒟(x)(1/x−∫_x^bV), so B(b) ≤ 1. If 𝒟 has a zero before b, then 𝒟′ < 0 before it.
- (iii) V = c/s² on [ε,b], ε → 0, c > ¼ (2.2). V = αδ(s−x), b ↓ x: 𝒟′ = 1−αx. ∎

NUMERICAL: for 300 profiles, critical B between 0.268 and 0.995.
> **Corollary [PROVED].** *If (ii) holds for all generators, with the cone smooth and embedded up to there, the cone has a trapped section. If (i) holds for all generators up to b, no section before b is outer trapped.*

*Proof.* The sign of θ_L at a point of the cone does not depend on the section. For (ii) choose a smooth section in the open set {𝒟′ < 0 < 𝒟}. ∎

### 2.1 What this is worth
- It is a dichotomy for one number per generator, with gap factor 4, and without upper bounds, a Minkowski cone, or small constants.
- It is a criterion on the cone where the shear is, not a prediction from earlier data. (An–Luk is a prediction.)
- On a cone with infinite range near a vertex the shear is scale-invariant, and [ST] Proposition 4 gives mean ½|σ|² ≤ ¼ automatically if the future cone is regular. Vertices are then on the side of (i), or in the gap.
- (i) concerns this cone only. It does not say that no trapped surface passes elsewhere, and it does not give regularity.

### 2.2 The gap is the uncertainty principle in log scale
Put τ = log s, 𝒟 = s^{1/2}f, q = s²V: f″ = (¼−q)f. Focusing within a range of T units of τ is the existence of a state of −∂²−q below −¼.
- *All shear in one scale:* a delta function of strength α has energy −α²/4, so α ≥ 1 is needed.
- *Constant q on T units:* q ≥ ¼+ω², where ω is fixed by the end conditions and ωT → π [PROVED]. (NUMERICAL: q = 0.4044, 0.3090, 0.2698, 0.2559, 0.2516 for T = 4.6, 9.2, 18.4, 36.8, 73.7.)

So "spread over scales" lowers the threshold from 1 to ¼, and no lower. The cell-by-cell condition of Fefferman–Phong type is exact for this operator up to the factor 4.

---

## 3. Half (A)

### 3.1 (A₂) is false as a local statement
> **Proposition 3 [PROVED].** *For each a > 0 small there are smooth vacuum metrics g_ν on a fixed unit region with strain ≤ Ca, all cell numbers N(Q) ≤ Ca², volume ratio near 1, and ∫(|E|²+|B|²) ~ a²ν² → ∞.*

*Proof.* The plane waves of [LL] Proposition 3.4. The oscillating part of the metric has size a/ν at frequency ν, so N ≤ C(a/ν)² at ℓ ~ 1/ν. The slowly varying part has size a² at unit scale. All connection coefficients are ≤ Ca, so for every ℓ ≤ 1 the flux of |χ̂|² is ≤ Ca²ℓ, and N(Q) ≤ Ca². ∎
- These waves do not concentrate: each cell at frequency ν is nearly empty, and the number of cells is large. (1.3) counts them with weight s/ℓ.
- So "no concentration" and "bounded curvature energy" are different. **The uncertainty principle has the wrong direction for M2:** it says that energy in a box of size ℓ has frequency ≥ 1/ℓ, which bounds curvature from *below*. An upper bound needs a proof that high frequency is not created.
- The example is local. For smooth data and one fixed end, (A₂) is not refuted. A proof must use the history. This is the failing line of M2 in [TD2].

### 3.2 (A) with small constants
| class | is there c_reg > 0 with "all N(Q) ≤ c_reg ⇒ regular"? | level |
|---|---|---|
| spherical scalar field, Hölder data | **no.** Naked solutions with all oscillations ≤ Ck, k → 0 | PROVED from [Crit] Proposition 4 |
| the same, Carleson norm sup_J\|J\|⁻¹∫_J∫₀^{\|J\|}\|f_ℓ\|²dℓ/ℓ dv | **no.** By Fefferman–Stein this is ~‖f‖²_BMO ≤ Ck² | PROVED, given the same |
| the same, sum over scales at each point, sup_a∫osc\*(a,ℓ)²dℓ/ℓ | **yes** | [Crit] Theorem 3; Shen–Wan 2611.34283 |
| vacuum, rough | **no** (Rodnianski–Shlapentokh-Rothman: size O(ε) per scale) | FORMAL ([Crit] 4.3) |
| vacuum, smooth, cells of one slice only | no (An–Luk data: each ball has small energy) if only energies are counted; OPEN for critical cells | [Crit] Proposition 1 |
| vacuum, smooth, *pointwise* scale-invariant strain at all late times | **yes** | [Eps] Theorem 3 |
| vacuum, smooth, cell numbers at all late times | OPEN; equivalent in type to [Log] (5.1) | – |

- *Consequence for the proposal.* A Carleson norm averages over base points. Regularity needs the square sum **at the worst point**, here the vertex. The Carleson form cannot be used.
- *L2 (radiation):* its failure is Proposition 3: many cells of high frequency, each harmless. No cell number detects it.
- *L3 (one logarithm):* its failure needs cells of size ~1 at all scales between 1 and 1/N, for one packet. Each cell is allowed, the sum is log N. This is the difference between supremum and sum.

### 3.3 Christodoulou's dichotomy, exactly
| | spherical scalar field | vacuum |
|---|---|---|
| f | θ = ∂_v(rφ)/∂_vr, minus its mean | rχ̂ at frequency 1/ℓ |
| small ⇒ regular | total variation ≤ ε₀ (1993); square sum ≤ ε₀² | OPEN; proved for pointwise strain |
| large ⇒ trapped | ∫₀^δ(∂_vφ)² ≥ C₀δlog(1/δ), one scale, no upper bound | with a Minkowski cone and upper bounds |
| between | naked solutions, 0 < k² < 1/3: oscillation ~k in every scale, 2m/r = k²/(1+k²) < ¼ on N | rough naked solutions; for smooth data the vertex question |
| what removes the middle | blueshift instability for rough genericity; not a dichotomy on size | same mechanism, rough only ([E] 2.1) |

So also in the solved model the dichotomy on size is **not** complete. Christodoulou needed the instability theorem for the middle.
*What monotonicity of the mass gives there:* (a) large flux is not lost before it reaches the center, without an upper bound; (b) smallness of 2m/r controls all lower-order terms; (c) one scalar function decides trapping.
*What replaces it in vacuum:* Raychaudhuri's equation has a sign, which replaces (a) on **one** cone (Theorem 1). The upper bounds of An–Luk replace (a) from one cone to the next. For (b) and (c) nothing is known. The Hawking mass has no sign in ∂_v for nonround sections, and mass bounds do not control nonspherical curvature.

---

## 4. The two thresholds

### 4.1 Values
Normalization: F = s²·½|σ|² per unit of log scale (or n|k|²s² where noted). Different rows measure different cones or slices. They are compared only in order of size.

| quantity | value | source |
|---|---|---|
| **lower side** | | |
| rough data, cell supremum | c_reg = 0 | 3.2 |
| focusing impossible | B ≤ ¼ | Theorem 1 |
| smooth vertices: s·sup n(√6\|k_tf\|+3\|∇log n\|) | ≥ 1; without lapse term s²\|k\|² ≥ 1/6 | [ST] (1.2) |
| smooth vertices, mean of s²n\|k\|² | ≥ 0.034·F₀, F₀ ≤ 1 a factor of the solution | [ST] (2.3) |
| shear on a metric-smooth past cone, small data | sup\|χ̂\| ≥ 1.185 | [SI] 5.2 |
| **upper side** | | |
| focusing certain on a generator | B > 1 | Theorem 1 |
| outgoing expansion ≤ 0 in the mean on N | mean of s²n\|k\|² = 3 (no drift) | [ST] (4.4) |
| untrapped formal exteriors exist | up to sup\|χ̂\| = 2.441 | [SI] 0.10 |
| An–Luk | 𝔐 ≥ 4b₀√a, a ≥ 16b₀², b₀ large, not explicit | 1.6 |

In the mean of n|k|² the two sides differ by a factor of about 90, by 18 if one compares 1/6 with 3.

### 4.2 The gap cannot be closed by constants
1. **Rough class:** c_reg = 0 is exact. No sharper inequality helps.
2. **One number on N does not order the examples.** Kasner has |χ̂| = 3/√2 = 2.12 at the equator, and it is hidden. The formal exteriors with sup|χ̂| = 2.31 and 2.44 are untrapped. The equatorial outgoing shear of Kasner is F = 0.09 < ¼, and Kasner is trapped. So with the two thresholds on one number, c_trap depends on the profile ([SI]: "the profile matters"; [E] 3.8).
3. The gap is therefore not a loss in the proofs. (A) and (B) are statements on different functionals: ℓ² over scales at one point, and one scale over all angles.

### 4.3 Hardy constant for spin 2
> **Proposition 4 [PROVED up to the numerical minimization].** *For symmetric trace-free divergence-free h on ℝ³, smooth with compact support away from 0: ∫|∇h|² ≥ C_H∫|h|²/r², C_H = 0.5907.* The scalar value is ¼.

*Proof.* Mellin transform in r: h = r^{−1/2+iλ}Σ_Lc_LT_L, with T_L the tensor harmonics of orbital number L, for each total j ≥ 2. The quotient is λ²+¼+Σ L(L+1)|c_L|²/Σ|c_L|². The condition div h = 0 gives two linear equations for even parity (L = j−2, j, j+2) and one for odd parity (L = j±1). There are no solutions on the critical line for j = 0, 1. The minimum is at j = 2, even, λ = 0. ∎ Values: even j = 2, 3, 4, 5: 0.5907, 5.465, 13.48, 23.64; odd: 2.689, 7.789, 15.28, 24.98 (grid 0 ≤ λ ≤ 6). Second method, explicit Cartesian fields for j = 2: 0.590723, the same.
- *For wave equations of fixed ℓ ≥ 2* the radial constant is (ℓ+½)² ≥ 25/4. Both constants say that spin-2 fields concentrate at a point with more difficulty than scalars.
- *Effect.* A better constant raises lower bounds (c_reg) in elliptic estimates on a slice. The factor is 2.36 in squares. The gap in 4.1 is 18 to 90, and [SI] 0.9 shows that methods on N alone stop below the needed value. The spin-2 estimate was already used there (1.098 → 1.185). **It narrows the gap and cannot close it.**
- The constant of 2.2 is not changed by spin. The Raychaudhuri equation is a scalar equation.

---

## 5. Fixed frequency, and the logarithm

### 5.1 How many scales a mode occupies
On a self-similar background a linear mode is e^{λτ}, τ = log(1/s). A solution that lives in T units of τ has a spread ≥ c/T in λ. So growth rates that differ by less than 1/T cannot be separated within T scales. This alone gives no logarithm.
The logarithm comes from the transversal uncertainty relation. A packet near the past cone with normalized frequency N₀ has direction spread ≥ 1/N₀. The spread grows like s^{−(1−κ\*)} ([Rate] Proposition 1). So the packet stays in the cell for
 (5.1) **T(N₀) = log N₀/(1−κ\*)+O(1)**,
with equality for packets of minimal spread. With gain or phase ≤ Cε per scale the total is ≤ CεT(N₀). This is the one logarithm of [E] 5.8 and [Log] Theorem 3, and it is attained there (X_∞ ≤ ε, shift cεJ). **At this level the logarithm is sharp.**
- Kasner (−1,2,2)/3: κ\* = −1/3, T = ¾log N₀.
- On a *fixed* smooth background with κ\* < 1 it is harmless for packets near N: smooth data give O(N₀^{−j}) for every j. In the nonlinear problem the interaction can create N₀, and this is the open line.

### 5.2 Does genericity recover it?
Model: a packet passes J = log₂N scales with total phase Φ = εΣ_{j≤J}ξ_j, |ξ_j| ≤ 1.
> **Proposition 5a [PROVED].** *(i) In Π_j[−1,1] with the product topology, {limsup J⁻¹Σ_{j≤J}ξ_j = 1} is residual. (ii) If the ξ_j are independent with mean 0, then Φ = O(ε(J log log J)^{1/2}) almost surely, and the mean of e^{3Φ} is ≤ N^{Cε²} instead of N^{Cε}. (iii) If the rays form a binary tree with independent centered nondegenerate bounded ξ on the edges, the maximum of Φ over the 2^J rays is ~c·εJ, c > 0, almost surely.*

*Proof.* (i) {some J ≥ n has mean > 1−1/n} is open, and dense, since a given beginning can be continued by ones. (ii) Law of the iterated logarithm; Hoeffding's lemma. (iii) Maximum of a branching random walk (Hammersley, Kingman, Biggins). ∎ (Illustration with Gaussian steps: maximum/J = 0.80 to 0.99 for J = 8 to 20, limit 1.177.)
- **So no.** In the topological sense, which [E] 1.1 uses, generic phases are the worst case. In the probabilistic sense the mean improves from ε to ε² in the exponent, but M2 and M3 need all rays, and the maximum has the full logarithm again.
- ε² per scale is the size of the second-order blueshift in the naked solutions ([Crit] 4.2). So independence does not go below the dangerous size.
- *Reason in the real problem.* At a vertex the phases belong to the background, which repeats in each scale. A perturbation of the packet spreads energy over cells, and each cell sees the same rate. The norm grows with the largest rate.
- (i) does not apply to norm topologies in which the coefficients must decay.

---

## 6. Conclusion for M1 to M3: one statement in place of two

For an end P and the rescaled slice part within Rs, let 𝔐_tot(ℓ;s) be as in (1.2).
> **(C_σ).** *Let 𝒪 be an open set of data for which nonmeagre many x have a singular end P with compact trace (visible, or case (2a)). Then for nonmeagre many x one such P is noncollapsed, and for each R and all small s, 𝔐_tot(ℓ;s) ≤ K_R(x)(ℓ/s)^{1+2σ} for ℓ ≤ s, with K_R of polynomial growth, on slices of a foliation with bounded strain that is suitable in the sense of [Mar] 1.5.*

By (1.2) and (1.3) this is a bound of the normalized H^{2+σ}×H^{1+σ} norm of (g,k), up to an arbitrarily small change of σ. The nonlinear definition uses this norm in local harmonic charts. For σ > 0 a supremum over ℓ is sufficient, since the sum over ℓ converges.

> **Proposition 5 [OUTLINE].** *(C_σ) for one σ > 0 implies the conclusion of M2, and it makes M3 unnecessary in T-W, T-W′, and case (2a) of T-S. So the lists become {M1, C_σ, M4}, {M10, M11, C_σ, M4}, and {C_σ, M4, M6, M7, M8, M9}.*

*Steps.*
1. *M2:* (1.3) converges: s𝓔 ≤ CK_RΣ(ℓ/s)^{2σ}.
2. *Compactness:* bounded in H^{2+σ}×H^{1+σ} with noncollapse implies relatively compact in H²×H¹ on smaller balls (harmonic charts, Rellich). So the curvature converges strongly in L², and the defect measure is zero.
3. *M3 (a) along these orbits:* if the limit is flat, all three terms tend to 0.
4. *M3 (b):* the limit at the start determines the limit at the end: local uniqueness and continuous dependence for vacuum in H^{2+σ} [CITED from memory: Klainerman–Rodnianski, Annals 2005; Smith–Tataru].
5. *M3 (c):* if the limit is regular at p, then λ^{1/2}‖Rm‖_{L²(B_λ)} is small for one small λ. By strong convergence this holds for the sequence, and [Eps] Theorem 1 makes the end points regular.
6. The bound is lower semicontinuous, so step 6 of T-W works with it. M4 is needed only for orbits in the smaller space. ∎

*Not written:* patching of charts; [Eps] Theorem 1 for foliations that are not maximal; the gauge continuity that is already open in step 10.

**Is it a real reduction?**
- *Number of assumed lemmas:* one fewer. *Strength:* (C_σ) is stronger than M2, and I do not derive it from M2 and M3. It is weaker than statement (C) of [TD2] 2.1, which already made M3 unnecessary with one full derivative. The gain is "one derivative" → "any positive fraction".
- *Is it plausible?* It holds, with every power of ℓ/s, at homothetic and echoing ends with compact smooth P∪N. It fails for the rough vacuum solutions: there 𝔐_tot ~ (ℓ/s)^{2p}, p = 2κ/(1−2κ), and 2p > 1 only for κ > 1/6. This agrees with [Eps] Section 2.
- *First failing line:* the same as for M2, creation of high frequency from bounded first derivatives.
- **The uncertainty principle does not contribute to (C_σ).** It enters only in the dictionary (1.2), (1.3).

**M1 is not contained.** In cell units at null infinity a bounded norm with k > 5 angular derivatives **and** scaled energy → 0 would give extension by interpolation ([SV] Theorem 3). But [SW] Theorem 2 gives energy → 0 only outside solid angle CM/v. This is a fixed fraction CM/d of a cell, and there the scaled energy is only bounded. So a bound of type (C_σ) at null infinity closes the first loss only together with an energy bound o(v) on a sequence of cones (Lemma E of [SV]). M1 stays a separate lemma.

**No-go, exact reason.** *A dichotomy "all cells below c / some cell above c" cannot prove regularity or trapping, for any c: (a) regularity needs a sum over scales at one point, and the curvature energy needs a sum over all cells with weight s/ℓ; (b) trapping needs one cell with control of the cells before and inside it; (c) solutions with moderate cells at every scale satisfy neither, and in the solved model and for rough vacuum data they exist and are naked.* A dichotomy on one number (rule [E] 1.3) can be exact only for the scalar equation of one light ray (Theorem 1).

---

## 7. Three places where an error is most likely
1. **Count of cells in (1.2), (1.3).** A first version identified the supremum over p with the critical norm. Then plane waves (each cell a²/ν², curvature energy a²ν²) contradicted (1.3). With the sum over ~ν³ points: 𝔐_tot = a²ν, times s/ℓ = ν: a²ν². *Corrected; holds.* Second test: rough vacuum cones give the known border κ = 1/6. In a supremum form over p the exponent in (C_σ) would have to be 4+2σ.
2. **Theorem 1, constants and equality.** The Hardy constant for ∫_x^bV on a finite interval with y(0) = 0 and y free at b is 4B: standard. The test function in (i) vanishes beyond c, which is admissible. *Checked* on 300 profiles of three types; both ends of [¼,1] are approached. The factor ½ in V = ½|σ|² follows [ST] 3.2.
3. **Power θ⁴ in 1.3.** Klainerman–Luk–Rodnianski have ε⁵, and [DIRECTION 1.4] has Θ⁻² per solid angle at fixed final radius s. Both are consistent: energy per angle m₀ ≥ C·min R·θ⁻⁴ with max R ~ min R·θ⁻² gives m₀ ≥ C·max R·θ⁻². *Checked* by the direct solution of (1.4). The formula for θ_L was checked against θ_Lθ_{L̲} = −4K for sections of the Minkowski cone. This is the leading-order model; validity of the space-time up to min R ~ Cℓ√a is part of the published hypotheses.

*Other limits.* Proposition 5 is an outline. The table in 3.2, rows 4 and 5, rests on [Crit]. Proposition 4 uses a grid in λ and j ≤ 5; for larger j the quotient is ≥ ¼+(j−2)(j−1).

## 8. Prior work (brief)
Searched 31 December 2026: arXiv API (11 queries: trapped surface + scale-critical, or scale-invariant; uncertainty principle + Einstein vacuum; phase space, wave packets, concentration compactness, Fefferman + relativity; critical collapse in vacuum; short pulse on spacelike slices), web (2), GitHub (2 repository queries, nothing relevant). **Zenodo: code 429 on the one query that I sent; not repeated, so no information.** The query with "uncertainty principle" and "Einstein vacuum" had no hit. Some other queries matched loosely, so absence is weak evidence.

| source | relation | read |
|---|---|---|
| An–Luk [1409.6270](https://arxiv.org/abs/1409.6270); An–Han [2010.12524](https://arxiv.org/abs/2010.12524); Klainerman–Luk–Rodnianski [1302.5951](https://arxiv.org/abs/1302.5951); An [2401.02003](https://arxiv.org/abs/2401.02003) | half (B) | theorems [R] |
| Luk–Moschidis [2204.09855](https://arxiv.org/abs/2204.09855) | no trapped surface **in the slice** if the critical Besov norm (ℓ¹ over scales) is small; false for H^{3/2} without the constraints | [R] main theorem, Proposition 1.2 |
| An [1903.02967](https://arxiv.org/abs/1903.02967) | second proof of the scale-critical criterion | [A] |
| Mondal–Yau [2511.09508](https://arxiv.org/abs/2511.09508) | trapped surfaces from a radius × boundary-expansion criterion, 3π/2: a sharp-constant criterion of spectral type, on slices | [A] |
| Chen–Klainerman [2607.11236](https://arxiv.org/abs/2607.11236) | short-pulse data on spacelike slices | [A] |
| Klainerman–Rodnianski, microlocalized Einstein metrics, [math/0110090](https://arxiv.org/abs/math/0110090) | phase-space methods for local regularity | search extract |

I found no dichotomy theorem for vacuum without symmetry. Theorem 1 combines classical inequalities (Hille, Nehari, Maz'ya, Muckenhoupt) with Raychaudhuri's equation. Hardy constants under a divergence condition are known for vector fields (Costin–Maz'ya, from memory). I did not search for the tensor constant. **No claim of novelty.**

## 9. One line
**Does not close. No assumed lemma is weakened. M2 and M3 can be merged into one stronger statement (C_σ), in outline, so the number of assumed lemmas falls by one and the difficulty does not.**
