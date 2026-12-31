# Monotone quantities for vacuum without round symmetry (2026-12-30)

One author (AI), one session, no second reader. Scripts and logs: `monotone_vacuum/`.
Levels: **PROVED** (argument here, from the named inputs; not refereed); **OUTLINE** (steps given, routine parts not written); **SYMBOLIC** (exact computer algebra); **NUMERICAL** (double precision, no error bounds); **CITED** (source opened, or marked "memory"); **CONJECTURE**; **OPEN**.
[Ly] = LYAPUNOV.md, [Min] = MINIMAL_CHAIN.md, [C] = CENTER.md, [Inv] = INVERSION.md, [ST] = STRAIN_TRAP.md, [VV] = VACUUM_VERTEX.md, [Dir] = DIRECTION.md.
[WH] = Wainwright–Hsu 1989, read through [Ri] = Ringström [gr-qc/0006035](https://arxiv.org/abs/gr-qc/0006035). [HU] = Heinzle–Uggla [0907.0653](https://arxiv.org/abs/0907.0653). [UEWE] = Uggla–van Elst–Wainwright–Ellis [gr-qc/0304002](https://arxiv.org/abs/gr-qc/0304002). [Lo] = Lott [2008.02674](https://arxiv.org/abs/2008.02674).
Convention: H = ⅓·expansion of the unit normal, V = volume density of the slice relative to a fixed measure of the normal lines, τ = Hubble time, dτ = H·d(proper time). τ increases away from the singularity. Kasner exponents p₁ ≤ p₂ ≤ p₃.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1. A vacuum analog of the round obstruction exists, and it is one explicit exact solution.** The Bianchi II solution with golden-ratio exponents leaves the Kasner state p = (−0.309, 0.5, 0.809) and returns to the same state with permuted axes. A functional of the rescaled state that is invariant under isometries, continuous (in C^∞ on compact sets), and monotone is constant on this whole solution | PROVED; exponents SYMBOLIC |
| 0.2 | **Theorem 2.** Such a functional has one single value on all Kasner states, flat ones included in the slice version, and on all Bianchi II solutions. So it cannot force rescaled limits to be Kasner or self-similar | PROVED, given that the Kasner map has a dense orbit |
| 0.3 | The set of eternal limits is not a way out, unlike in the round model ([Ly] 5.3): the solution of 0.1 is itself a rescaled limit of Bianchi IX solutions | PROVED, given Liebscher et al. 1004.1989 |
| 0.4 | **Dictionary.** The Heinzle–Uggla mechanism for constant rescaling, the only one of their symmetries that acts on the full equations, gives exactly two quantities: H³V (Fischer–Moncrief) and HV (Lott). In Bianchi VIII and IX, N₁N₂N₃ = const/(H³V) | SYMBOLIC and PROVED (3.1) |
| 0.5 | **Theorem 3 (classification).** Along normal geodesics, the pointwise monotone functions of (H, V, shear) in general vacuum are exactly Φ(−log H³V, log V), nondecreasing in each argument. The scale-invariant ones are the functions of H³V | PROVED, one step on local solvability of the constraints in OUTLINE |
| 0.6 | ∫HV satisfies d/dt∫HV = −⅓∫N·R for every lapse, without gradient terms. In Gowdy space-times 12∫HV−6π is exactly the known monotone Gowdy energy. If the slice admits no metric of positive scalar curvature, there is a lapse for which HV is monotone at each point | SYMBOLIC; PROVED (3.3, 3.4) |
| 0.7 | **Theorem 4 (angular quantity on cones).** On the regular past cone of a point, with affine sections, W(s) = 8πs−∮θ_out dA is nondecreasing: W′ = 2∮\|ζ\|²dA, ζ = torsion. W = 0 only if the inside is flat | PROVED (rigidity: PROVED near the vertex in OUTLINE); NUMERICAL check to 5 digits |
| 0.8 | **Corollary.** If the mean of θ_out on the section at s₀ is positive, then ∫₀^{s₀}∮\|ζ\|²dA ds < 4πs₀. This is a scale-invariant a priori bound that uses "not trapped" | PROVED |
| 0.9 | Hawking ratio, Willmore energy, torsion, shear flux, angular entropy of the shear, isoperimetric ratio, all evaluated on the past cone of a vertex: each one goes away and returns along the solution of 0.1. None is monotone | NUMERICAL (Section 5); follows from Theorem 1 |

**Plain meaning.** We asked if a vacuum collapse without round symmetry has a quantity that always increases, so that a zoom must end at a simple state. The answer is no for every quantity that reads only the rescaled geometry. The reason is an exact solution that starts near one Kasner collapse, changes, and returns to the same Kasner collapse. Quantities that are monotone do exist. They count history (volume, or light bending along one fixed cone), and they do not select the final state.

**Implication:** the missing step of [Min] cannot come from a monotone quantity that is valid for all vacuum collapses. It can only come from one that uses visibility, that is, one that is allowed to fail when trapped spheres are present. **Verdict: bad for the direct search, good because the negative result is exact and removes a large class of attempts. 0.8 is a small positive result.**

---

## 1. Prior work

Searched 30 December 2026: 6 web searches (one names Hexagon, Physics Commons, Zenodo, GitHub; no hit from these sites), 6 arXiv API queries (a first set was badly encoded and is not counted), 2 Zenodo queries (invalid replies, so no information), 2 GitHub repository queries (0 hits). Hexagon and Physics Commons were not searched directly.

| source | content used | read |
|---|---|---|
| [HU] | the mechanism, all formulas of Section 2 | source text, Sections 2, 5, 6, tables |
| [Ri] | equations (2.1)–(2.3), monotonicity principle, Z₋₁, Propositions 5.1 and 6.1 | source text in part |
| [UEWE] | equations without symmetry, separable volume gauge | source text, Sections 2, 3. The word "monotone" occurs only for single homogeneous orbits |
| [Lo]; Fischer–Moncrief 2002; Lott [1908.02185](https://arxiv.org/abs/1908.02185) | H³V, HV, pointwise versions, limits under volume hypotheses | [Lo]: introduction, Sections 2, 3.1; the others through [Lo] and abstracts |
| Liebscher–Härterich–Webster–Georgi [1004.1989](https://arxiv.org/abs/1004.1989) | solutions of Bianchi IX that converge to heteroclinic cycles, first of all the 3-cycle | abstract |
| Brehm [1606.08058](https://arxiv.org/abs/1606.08058); Reiterer–Trubowitz [1005.4908](https://arxiv.org/abs/1005.4908) | particle horizons for almost every Bianchi VIII, IX solution | abstracts |
| Choquet-Bruhat–Chruściel–Martín-García [0905.2133](https://arxiv.org/abs/0905.2133); Sauter; Mars–Soria | area comparison on cones; Hawking mass on cones | search extracts, project files |

I found no monotone function for general inhomogeneous vacuum other than the two volume quantities, no statement like Theorems 1 to 3, and no source for W as a monotone quantity. That the golden ratio gives a period-3 cycle is well known. The search is short. **No claim of novelty.**

---

## 2. Homogeneous vacuum models

2.1 **Equations** ([Ri] (2.1)–(2.3), Ω = 0; prime = d/dτ). q = 2(Σ₊²+Σ₋²),
 N₁′ = (q−4Σ₊)N₁, N₂′ = (q+2Σ₊+2√3Σ₋)N₂, N₃′ = (q+2Σ₊−2√3Σ₋)N₃, Σ±′ = −(2−q)Σ±−3S±,
 Σ₊²+Σ₋²+¾[N₁²+N₂²+N₃²−2(N₁N₂+N₂N₃+N₃N₁)] = 1, H′ = −(1+q)H, V′ = 3V.

2.2 **All formulas below were verified modulo the constraint [SYMBOLIC, `homog.log`].**

| type | monotone function | derivative | toward the singularity | stationary set |
|---|---|---|---|---|
| I | none needed; Σ± constant | 0 | – | every state (Kasner circle) |
| II (N₁ ≠ 0) | Σ₊; conserved: Σ₋/(2−Σ₊) | (3/2)N₁²(2−Σ₊) ≥ 0 | decreases | N₁ = 0: Kasner circle |
| VI₀, VII₀ (N₁ = 0) | Σ₊ | −2(1−Σ₊²−Σ₋²)(1+Σ₊) ≤ 0 | increases | Kasner circle; in VII₀ also Σ₊ = ±1, Σ₋ = 0, N₂ = N₃ (Kasner metrics in a rotating frame, flat for −1) |
| VI₀, VII₀ | Z₋₁ = [(4/3)Σ₋²+(N₂−N₃)²]/(N₂N₃) = (4/3)(1−Σ₊²)/(N₂N₃) | −(16/3)Σ₋²(1+Σ₊)/(N₂N₃) | \|Z₋₁\| increases | not defined at N₂N₃ = 0; Σ₊ = −1, or the orbit Σ₋ = 0, N₂ = −N₃ |
| VIII, IX | N₁N₂N₃ | 3qN₁N₂N₃ | \|N₁N₂N₃\| decreases to 0 | N₁N₂N₃ = 0, that is all lower types |

- All of them are invariant under constant rescaling of the metric, since the variables are.
- Ringström's use: a strictly monotone continuous function excludes limit points in the open set where it is strict ([Ri], monotonicity principle). N₁N₂N₃ then gives only that limit points have a lower type. It does **not** give convergence, and generic solutions do not converge.

2.3 **The Heinzle–Uggla mechanism [CITED, Section 5 there; c² = −12, r = 4 SYMBOLIC].** The Hamiltonian is 𝓗 = ½G^{ij}p_ip_j+U(q) = 0 with constant Lorentzian G and q^i = log of the scale factors. Let a constant shift q → q+c satisfy c^i∂_iU = rU. Then
- (a) (c^ip_i)˙ = −rU: a monotone momentum, if U has a sign. For r = 0 it is conserved;
- (b) M = c^jp_j·exp(−(r/2c²)c_iq^i) is monotone if c is timelike; with a second null vector, also if c is null; never if c is spacelike.
- Scale-invariant functions are quotients of (a) by conserved momenta, or M if c is orthogonal to the conserved directions.

| function | generator |
|---|---|
| Σ₊ in type II, (2−Σ₁)/(2−Σ₂), … | shift of β¹ (a), divided by conserved π₂, π₃ |
| Σ₊ in VI₀, VII₀ | shift of β²+β³ (a), divided by conserved π₁ |
| Z₋₁ | the null vector (−½,1,1) (b) |
| N₁N₂N₃ | **constant rescaling, c = (1,1,1), timelike (b)**: M = π₀e^{−2β⁰} ∝ (N₁N₂N₃)^{−1/3} |

(The exponent in the last line is −⅓: M³ = −1728·H³V [SYMBOLIC]. The text of [HU] prints +⅓. This does not affect the monotonicity.)

---

## 3. No symmetry, spacelike slices

### 3.1 What survives: the dictionary
Shifts of single β^i are linear changes of the invariant frame. They map a homogeneous solution to a homogeneous solution. They do not act on general solutions, since d of the frame is not constant. Constant rescaling acts on all vacuum solutions. With π₀ = −12HV:
> **Proposition 1 [PROVED].** *For c = (1,1,1): construction (a) gives HV, construction (b) gives H³V up to a power. In class A, (H³V)·N₁N₂N₃ is a constant of motion. Hence the function for Bianchi VIII and IX is the reciprocal of the Fischer–Moncrief volume density.*

- *With T² symmetry* (Gowdy) the direction β¹ transversal to the orbits is still marked. The area t of the orbits plays the role of the conserved π₁. The energy density is e = t²(P_t²+P_θ²+e^{2P}(Q_t²+Q_θ²)) = 3(2+Σ₁)/(2−Σ₁), that is e+3 ∝ π₀/π₁. **So the Gowdy energy is the Heinzle–Uggla function Σ₁ of types VI₀ and VII₀, integrated over the circle.** [PROVED in the homogeneous case by g_θθ = t^{−1/2}e^{λ/2}, dlog t = (2−Σ₁)dτ; in general e+3 = 12HV, SYMBOLIC.]

### 3.2 Evolution for a general solution
Lapse N, zero shift (this is [UEWE] (hdot), in vacuum, with q = 2Σ²−ΔN/(3NH²)):
 (3.1) ∂_tH = −N(H²+⅓|σ|²)+⅓ΔN, ∂_tV = 3NHV, |σ|²−6H² = R.
 (3.2) **∂_t(H³V) = H²(ΔN−N|σ|²)V,** (3.3) **∂_t(HV) = ⅓(ΔN−RN)V.**

| form | H³V | HV |
|---|---|---|
| pointwise, N = 1 (normal geodesics) | **yes:** nonincreasing in t, always | if R ≤ 0: nondecreasing in t |
| pointwise, constant mean curvature | **yes** (maximum principle for N; [Lo] after (2.16)) | not in general; integrated version if R ≤ 0 |
| pointwise, general N | no: ΔN is free | no, but see 3.4 |
| integrated, closed slice | −∫H²N\|σ\|² − 2∫H∇H·∇N. The gradient term is 0 for constant H or constant N. In the separable volume gauge of [UEWE], N = 1/H, it is **+2∫H⁻¹\|∇H\|², the wrong sign** | **−⅓∫NR for every N**, no gradient term |
| integrated, P∩Σ_t with O at t → 0 | toward O: +∫H²N\|σ\|² − ∮(flux H³ through the cone) − ∮H²∂_νN. Gain and loss have opposite signs | gain and loss in the same way |

- *Check on Kasner:* for ∫_{P∩Σ}H³V the gain is 2 and the loss is 2 per unit of −log t. The value is constant, as it must be ([C] Proposition 4).
- *Weights under g → c²g:* H³V has weight 0. HV has weight 2. So HV gives a scale-invariant function only if a conserved momentum of weight 2 exists. Gowdy has one (the orbit area). General vacuum has none that is local.
- *Direction and equality.* H³V increases toward the singularity. It is stationary only for σ = 0, so on a cone over a hyperbolic space, flat in 3+1. On Kasner H³V ~ t⁻² → ∞. For closed M the infimum of 27∫H³V (the reduced Hamiltonian ∫\|tr k\|³) is (−(3/2)σ(M))^{3/2}, σ(M) = sigma constant [CITED from memory; the constant agrees with the hyperbolic cone]. This bound is reached in the expanding direction, so it gives nothing at a singularity.
- *Limits [CITED, Lo Theorems 1.2, 1.4, 1.5]*, for curvature O(t⁻²) and constant mean curvature: H³V bounded at x ⇒ limits are cones; HV bounded below at x (and R ≤ 0 asymptotically, in the integrated sense stated there) ⇒ limits are Kasner-type; HV not smaller than every power t^β ⇒ Kasner-type at most scales. **These are conditions on the history, and Bianchi IX satisfies only the last one.**

### 3.3 Classification
> **Theorem 3 [PROVED; step 1 in OUTLINE].** *Let F(H,V,σ) be C¹ for H > 0, σ = trace-free second fundamental form (in an orthonormal frame, F invariant under rotations). Suppose F is nondecreasing in t along the normal geodesics of every vacuum solution. Then F = Φ(X,Y) with X = −log(H³V), Y = log V, Φ_X ≥ 0, Φ_Y ≥ 0. Conversely all these F are monotone. The scale-invariant ones, with V as a density relative to labels that scale like a volume, are the nondecreasing functions of X.*

*Proof.* 1. With N = 1: σ̇ = −3Hσ−(trace-free Ricci tensor S of the slice). At one point S is arbitrary for given (H,σ): the 2-jet of the metric is free up to R = |σ|²−6H², and the momentum constraint fixes a part of ∇k only. (Local solvability of the constraints with a prescribed jet is standard and not written here.) Ḟ is affine in S with coefficient −∂F/∂σ. So ∂F/∂σ = 0. 2. X˙ = |σ|²/H and Y˙ = 3H. So Ḟ = Φ_X|σ|²/H+3HΦ_Y, with |σ|² ≥ 0 free. σ = 0 gives Φ_Y ≥ 0, |σ| → ∞ gives Φ_X ≥ 0. 3. Weight: X has weight 0, Y does not. ∎

- For R ≤ 0 one has X˙ ≤ 2Y˙, and exactly one more generator appears: 2Y−X = 3log(HV).
- This is the timelike counterpart of [Ly] Theorem 5. **Correspondence:** (H³V, V) ↔ (𝔅, R), θ²dA ↔ H³V. Difference: on timelike lines one scale-invariant function exists, on null generators none, because the affine parameter has no intrinsic scale.
- *Consequence for the other functions of Section 2.* Σ₊, Z₋₁, Σ², and all functions with ∂F/∂σ ≠ 0 have no pointwise version: the term S contains frame derivatives (∂A, ∂N in [UEWE] (dlsigdot)), it is linear, and it has no sign. Integration removes it only if the coefficient ∂F/∂σ is divergence-free, as with T² symmetry.
- *CONJECTURE.* The same list for functions of finitely many derivatives. Reason: the highest derivatives enter Ḟ linearly and are free (curl terms in Ė = curl B, Ḃ = −curl E). For *invariant functionals of the state* Theorem 2 decides all orders.

### 3.4 A lapse that removes the curvature hypothesis
> **Proposition 2 [PROVED for a given foliation].** *Let the slices be closed, let λ₁ be the first eigenvalue of −Δ+R, and let N > 0 be a first eigenfunction. Then ∂_t(HV) = −⅓λ₁NV at every point. If the 3-manifold carries no metric of positive scalar curvature (for example T³), then λ₁ ≤ 0, so HV does not increase toward the singularity. It is stationary at one time only if the slice is flat.*

*Proof.* (3.3) with ΔN−RN = −λ₁N. As forms −Δ+R ≤ −8Δ+R. If λ₁ > 0 then the conformal Laplacian is positive and a metric of positive scalar curvature exists. If λ₁ = 0, let ψ be the first eigenfunction of −8Δ+R, whose eigenvalue is ≥ 0 by comparison and ≤ 0 by hypothesis. Then 0 ≤ ∫|∇ψ|²+Rψ² = −7∫|∇ψ|², ψ is constant, R = 0, and then Ric = 0, since otherwise a deformation gives positive scalar curvature. ∎
- *Not proved:* existence of such foliations. The lapse is nonlocal.
- *Use:* stationary for all times means flat slices with constant lapse, so Kasner. **This is the only functional found without symmetry whose stationary set is exactly Kasner.** Its defect is weight 2: log(HV) is a history quantity. A lower bound of HV is a hypothesis, and it fails for Bianchi IX.

---

## 4. The obstruction in vacuum

### 4.1 The golden-ratio solution
Vacuum Bianchi II: Σ₋ = κ(2−Σ₊), Σ₊′ = 2(1−Σ₊²−Σ₋²)(2−Σ₊). A Kasner state with p₁ < 0 goes, toward the singularity, to p′ = (−p₁, p₂+2p₁, p₃+2p₁)/(1+2p₁). For u ∈ (1,2), p = (−u, 1+u, u(1+u))/(1+u+u²), this is u → 1/(u−1). For u = (1+√5)/2:
 (4.1) **p = ((1−√5)/4, ½, (1+√5)/4) → p′ = (p₃, p₁, p₂).** [SYMBOLIC]
So the solution is asymptotic to Kasner(p) at large times and to Kasner(p), with permuted axes, at the singularity. These two Kasner metrics are isometric. The solution itself is neither self-similar nor echoing: q goes from 2 down to 0.5 and back to 2.

### 4.2 States
*Slice state:* the data (H²g, H⁻¹·second form) on balls of the universal cover, or any finite or infinite jet. *Vertex state:* the metric H(t)²g on P∩{e^{−m} ≤ H(t)/H ≤ e^{m}} for all m, P = past set of an ideal boundary point O (time reversed when the singularity is in the past), with isometric states identified. Topology: C^∞ on compact subsets; on N, uniform convergence, and C² convergence of the cut away from finitely many generators.

> **Lemma 1 [PROVED].** *Let the Bianchi II solution join p to p′, both without an exponent 1. Then its slice states and its vertex states converge to those of Kasner(p) and Kasner(p′) at the two ends.*

*Proof.* The structure constant N₁ of the normalized frame tends to 0 at both ends. So the metrics on compact sets converge with all derivatives. For P, a null ray that ends at O has position ∫(frame rate), with normalized rates e^{−∫(2−Σ_i)dτ}. The orbit together with its end points is compact and does not contain a point with Σ_i = 2. So 2−Σ_i ≥ c > 0, the integrals converge uniformly at the singular end, and the limits commute with the integral. ∎

> **Theorem 1 [PROVED].** *Let 𝓛 be a function of slice states or of vertex states, invariant under isometries and constant rescaling, continuous in the topology above. If 𝓛 is monotone toward the singularity on the golden-ratio solution, then 𝓛 is constant on it.*

*Proof.* Both limits are 𝓛(Kasner(p)). ∎

> **Theorem 2 [PROVED, given a dense orbit of the Kasner map].** *If 𝓛 is monotone on all Bianchi II solutions, it has the same value on all Kasner states and on all Bianchi II solutions. Slice version: also on the flat Kasner states.*

*Proof.* Let 𝓛 be nondecreasing. Then 𝓛(p) ≤ 𝓛(f(p)), f = Kasner map. f is an expanding map of degree −2 of the circle (conjugate to θ → −2θ; CITED from memory) and has a dense forward orbit that does not meet the countable set of preimages of the Taub points. For two Kasner states a, b this orbit comes near a and later near b. So 𝓛(a) ≤ 𝓛(b) by continuity, and the converse. Then 𝓛 is monotone with equal end values on each Bianchi II solution. ∎

4.3 **Comparison with the round obstruction** ([Ly] Theorem 1).

| | round scalar field | vacuum |
|---|---|---|
| solution | family near K = 1/3, needs an existence theorem | one exact analytic solution |
| excluded regularity | order below ½ (all finite orders in outline) | every order, C^∞ included |
| set of eternal limits | a Lyapunov function exists ([Ly] 5.3) | **none exists.** The golden solution is eternal, and it occurs as a limit: Bianchi IX solutions converge to the 3-cycle (1004.1989). All its rescaled jets are bounded |
| kind of return | to the same state | to the same state for invariant functionals; with labelled axes, after 3 transitions |

- So "heteroclinic, hence monotone functions survive" is correct only for functions that know the *labels* of the axes. Σ₊ in type II is such a function: another wall needs another label. With T² symmetry one label is geometric, and the Gowdy energy survives.
- N₁N₂N₃ is consistent with Theorem 2: it is constant (zero) on all these states.

4.4 **What the theorems do not exclude.**
1. **Functionals that are monotone only when no trapped sphere encloses O.** All states in 4.2 are trapped for p₃ < 1: in Kasner the sphere |x| = ρ of the slice is trapped for ρ > 2t/(1−p₃), since tr_S k ≥ (1−p₃)/t. By Lemma 1 the golden solution has this property near both ends. **This is the class where a useful functional must be.**
2. History quantities: H³V, HV, 𝔅, W of Section 5 for a fixed vertex.
3. Functionals that need a cone N of high smoothness. In Kasner, near the generator along axis i toward axis j, N is a graph like |x_j|^{(1−p_i)/(1−p_j)} [scaling argument; NUMERICAL to 3 digits, `extra.log`]. For the golden state the smallest exponent is 2.618, so N is C² and not C³ on two pairs of generators. Among nonflat Kasner states all exponents are even integers only for (−1,2,2)/3. So if the vertex class demands a C^∞ cone, Theorems 1 and 2 do not apply to functionals that read three or more derivatives of N at these generators. Points of the Bianchi II singularity are ideal end points of smooth data, so a claim about *all* first singular points is covered.
4. Data outside P∪N.

---

## 5. The past cone

### 5.1 Quantities along the cone of one regular point
q regular point with a unit frame, s = affine parameter of its past cone, normalized by the frame, S_s = sections, L = ∂_s, L̲ the other past null normal, g(L,L̲) = −2, θ and σ for L, θ_out = −(expansion along L̲) = expansion toward the future and outside, ζ = torsion. All for s before the first conjugate or cut point.

| quantity | derivative in s | sign | Minkowski | scale weight |
|---|---|---|---|---|
| ∮θ²dA/16π | −(1/8π)∮θ\|σ\|²dA | ≤ 0 while θ > 0 | 1 | 0 |
| ∮dA/4πs² (its deficit is 𝒟 of `../astra/ROUND13_SKY.md`) | (1/4πs²)∮(θ−2/s)dA | ≤ 0 | 1 | 0 |
| any ∮Φ(𝔅,R)dω, Φ monotone ([Ly] Theorem 5) | – | sign of Φ | Φ(0,0) | 0 |
| **W = 8πs−∮θ_out dA** | **2∮\|ζ\|²dA** | **≥ 0** | **0** | 1 (W/s: 0) |
| Hawking mass | signed only for special families of sections (constant θ; CITED, project files) | – | 0 | 1 |

> **Theorem 4 [PROVED].** *W(0) = 0 and W′ = 2∮|ζ|²dA. If W(s₀) = 0 then the cone up to s₀ is shear-free, and the domain it bounds is flat.*

*Proof.* The cross-focusing equation in vacuum with affine s is Lθ̲+θθ̲ = −2K+2div ζ+2|ζ|². Integrate, use (dA)′ = θdA and the Gauss–Bonnet theorem: d/ds∮θ̲dA = −8π+2∮|ζ|². At the vertex ∮θ̲dA → 0. *Rigidity.* W(s₀) = 0 gives ζ = 0. The torsion equation then gives β = 0, and the Codazzi equation gives div σ̂ = ½∇θ. By Raychaudhuri, θ−2/s is quadratic in σ̂. On S² the operator div has no kernel on trace-free symmetric tensors, so ‖σ̂‖ ≤ C‖∇θ‖ ≤ (small)·‖σ̂‖ in C^{1,α} near the vertex, and σ̂ = 0 there. Continue in s [OUTLINE: estimate of the constants]. Then use the light-cone theorem. ∎

- **Why it is not in [Ly] Theorem 5.** Pointwise the derivative contains K and div ζ, which are free. Only the integral over the angles has a sign, by the Gauss–Bonnet theorem. This is exactly the additional structure that the round model does not have: there ζ = 0.
- *Relation to [ST] Theorem 5:* the same equation, there for invariant sections at a self-similar vertex.
- *Small cones:* W′ = (8π/45)s⁴(|E|²+|B|²)+…, so W ≈ (8π/225)s⁵(|E|²+|B|²) [coefficient NUMERICAL on Kasner with B = 0: ratio 0.980 at s = 0.005, tends to 1; the B term by duality]. This is the Bel–Robinson law, as for the Hawking mass.

> **Corollary [PROVED].** *If ∮_{S_{s₀}}θ_out dA > 0 (in particular if no point of S_{s₀} has θ_out ≤ 0), then*
>  (5.1) **(1/s₀)∫₀^{s₀}∮|ζ|²dA ds < 4π.**

- (5.1) is invariant under rescaling. It bounds a critical quantity with a universal constant and without any smallness. Together with [Dir] Proposition 3 (log-mean of ½|σ|²s² at most ¼ on each generator without conjugate point), both the shear and the torsion of an untrapped cone have universal critical bounds in the mean.
- *Limit of its strength.* It bounds; it does not make ζ small, and it does not control α. On Kasner, W/(8πs) is only 0.0046 at s = 20t_q and 0.0087 at s = 490t_q (beyond this the angular grid does not resolve the poles), although an outer trapped point occurs already for s between 8 and 10t_q. **So reaching the bound is far from necessary for trapping.**
- *Along a sequence q_j → O* at comparable scales these quantities become vertex states. Then Theorem 1 applies, and there is no monotonicity in j.

### 5.2 Vertex functionals on the golden-ratio solution [NUMERICAL, `loop.log`]
Cut N∩{τ = const}. Rays and their first variations are integrated to O, no grid derivatives. Controls: Kasner (−1,2,2)/3 gives 2m/R = 0.65350 and |S|H² = 7.55704 ([C], [ST]: 0.653502, 68.013362/9); the second fundamental form is symmetric to 10⁻⁶.

| functional (scale-invariant) | Kasner at the start = at the end | extreme values between | Kasner (−1,2,2)/3 | Minkowski, round cut |
|---|---|---|---|---|
| Hawking ratio 2m/R | 0.6439 | 0.910, then 0.537 | 0.6535 | 0 |
| (1/16π)∮H_S²dA (Willmore type) | 2.512 | 1.66 | 2.091 | 1 (cut of constant time) |
| (1/4π)∮\|ζ\|²dA | 0.4716 | 0.812, then 0.272 | 0.4429 | 0 |
| (1/4π)∮\|σ\|²dA | 0.712 | 0.61, then 8.20 | 0.693 | 0 |
| (1/16π)∮θ²dA, L = T−ν type | 7.343 | 5.59 | 5.800 | 1 |
| angular entropy of \|σ\|² relative to dA | −0.650 | −0.100 | −0.746 | not defined |
| 36π·Vol²/Area³ | 0.3259 | 0.658 | 0.4157 | 1 |
| Area·H² | 9.639 | 17.8 | 7.557 | not defined (H = 0) |

(Start values agree with the end values to about 1 % at Σ₊ = 0.96352, where the quadrature is less accurate, and to 4 digits at the other end.) Each functional has a clear excursion and returns. So none is monotone, for either sign. Consistent with Theorem 1.
- *Volume ratio ω of [Inv] 5.2* is a history quantity in the sense of 4.4: it is unbounded on Kasner.

### 5.3 Schwarzschild
Cones of regular points at r₀ = 6M and 3M, static frame [NUMERICAL, `torsion.log`]: ∮θ²dA/16π = 0.9943, 0.9445 and ∮dA/4πs² = 0.99926, 0.99456 at s = 4M, 2M, both decreasing from 1. After the first conjugate directions ∮θ²dA has no sign, as the table states. For vertices on the singularity the rescaled limit is Kasner (−1,2,2)/3 ([VV] 4.3), so the values are those of the table in 5.2. W was not computed on Schwarzschild cones.

---

## 6. Other tests [NUMERICAL]

| data | result |
|---|---|
| Bianchi IX, 40 random orbits over 120 Hubble times, constraint error ≤ 2·10⁻¹¹ on the four printed orbits | N₁N₂N₃ decreases at every step. HV increases at some steps, where R > 0. q returns to values near 2 up to 43 times in one orbit |
| Gowdy, polarized, 300 random exact solutions (Bessel series, up to 8 modes) | ∮e dθ monotone in all. e at fixed θ: no direction (median wrong share 0.50) |
| same, ∫H³V in slices of constant orbit area | **not monotone:** violated in 212 of 300. Example P = 3J₀(4t)cos 4θ, at two time resolutions. So constant mean curvature (or geodesic slicing) is necessary in 3.2 |
| same, ∫ over \|θ−θ₀\| < a+t of e | monotone in all 200, as the flux sign predicts (e ± flux ≥ 0) |
| same, rescaled average (1/2t)∫_{\|θ−θ₀\|<t}e | **not monotone** (wrong share up to 0.50). The rescaled version loses the sign, because the loss through the cone enters |
| Gowdy, unpolarized, P_τ = 2cos θ and 5cos θ, Q = cos θ (standard spiky data), 2048 points | energy monotone, 15.7 → 4.25 and 81.7 → 3.93; steep features form, max\|P_θ\| = 76 |

*Exact homothetic solutions:* EXACT_CATALOGUE.md is only a skeleton at this time. By the argument of [C] Proposition 4, each scale-invariant vertex functional is constant on them, so they give no additional test of monotonicity.

---

## 7. Consequence for the zoom

7.1 *What a strict functional would give.* Limits in its stationary set, by LaSalle's principle. With "stationary = self-similar" and the enclosure of Kasner ([C] Proposition 5) one would get "a vertex with Kasner limit is hidden", but self-similar visible vertices would still be open ([C] Section 7).
7.2 *What is true.* By Theorem 2 no such functional exists on all vacuum vertices. Step 3 of [Min] is not only false as stated. It also cannot be replaced by any invariant monotone functional whose equality set is smaller than "Kasner and Bianchi II".
7.3 *What the best functionals give.*

| functional | stationary set | conclusion for limits | can it be combined with trapping? |
|---|---|---|---|
| H³V | cones, flat | bounded ⇒ flat limits. In a nonflat case it is unbounded | no |
| HV | Kasner-type | bounded below ⇒ Kasner limits ⇒ enclosed by trapped spheres, if the convergence holds on balls that contain them | **yes, CONDITIONAL** on the lower bound, curvature O(t⁻²), constant mean curvature, and on the curvature sign of 3.2 |
| Gowdy energy | Kasner at each θ | velocity-dominated limits | symmetric class only |
| W | flat | (5.1): a bound, not a structure | it uses "not trapped" as hypothesis |

7.4 *Statement for hidden vertices that needs no functional.* If a sequence of rescaled states converges to **one** Kasner state with p₃ < 1 on balls containing |x| ≤ 2t/(1−p₃)+δ, then trapped spheres enclose O at these scales. One sequence is sufficient. So in the oscillating case convergence to a single limit is not necessary, and the failure of monotonicity does no harm there [PROVED as an implication, from 4.4 item 1]. **The remaining case is a vertex with no Kasner state in its limit set.**

---

## 8. Verdict

**Strongest theorem:** Theorems 1 and 2. *In vacuum, a continuous, invariant, monotone functional of the rescaled geometry, of any order of derivatives, is constant on all Kasner and all Bianchi II solutions.*
**Strongest positive statement:** Theorem 4 with (5.1).

> **First unproved line [OPEN].** *There is a functional of the vertex state that is monotone for all vacuum vertices that are not enclosed by trapped spheres, and that is strict except on self-similar and echoing ones.*

Every proof of it must use the absence of trapped spheres, by Theorem 1. The first test is not available: no nonflat vertex without enclosure is known.
**Useful next problems.** (1) Improve (5.1): choose the weight f(ω) of the affine parameter to minimize the bound, and use θ_out > 0 at every point and not only in the mean. (2) Show that a limit set without Kasner states and without enclosure is empty or self-similar.

| request | outcome |
|---|---|
| homogeneous functions and their symmetry | done, all verified |
| extension without symmetry | exactly H³V and HV; classification proved to first order |
| angular functionals | W found; all vertex functionals refuted |
| analog of the round obstruction | **exists, explicit** |

## 9. Points for a second reader
1. Lemma 1: convergence of the cut up to N near the exceptional generators. Only uniform convergence there is claimed.
2. Theorem 3, step 1: prescribed jets for the constraints.
3. Theorem 4: sign conventions (checked by W′ = 2∮|ζ|² on Kasner to 5 digits, on two grids) and the constants in the rigidity step.
4. Theorem 2: the dense orbit of the Kasner map is quoted from memory.
5. The sigma-constant formula and the statements on the Hawking mass are quoted, not checked in the originals.
6. 5.2: accuracy about 1 % at the first two rows of `loop.log`; elsewhere no error bound.

## 10. Files (`monotone_vacuum/`, under 0.1 MB; run with `../.venv/bin/python`)
`homog.py` (Section 2, dictionary, golden ratio), `gowdy_sym.py` (3.1, 3.2 in Gowdy), `gowdy_test.py`, `bianchi9.py` (Section 6), `loop.py` (5.2; writes `loop.json`), `torsion.py` (W, Schwarzschild), `extra.py` (small cones, long cones, smoothness of N). Logs have the same names.
