# First theorem for M7: data that are exactly extremal Kerr after a finite time, with arbitrary earlier radiation

31 December 2026. One author (AI), no second reader. Script: `extremal_first/check.py`, log `check.log`.
Levels: **PROVED** (argument here, not refereed, standard theorems named); **THEOREM / PREPRINT (id)**; **CONDITIONAL**; **HEURISTIC**; **OPEN**. [R] = I read the statement in the source.
[E] = EXTREMAL.md, [RE] = REVIEW_EXTREMAL.md, [Deg] = DEGENERATE.md, [SR] = STRONG_REDUCTION.md, [T2] = TOP_DOWN_2.md. G = c = 1.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **First theorem, smooth data with exact Kerr ends:** data that are exactly extremal Kerr in {v ≥ v₁, u ≥ u₁} lie in the boundary of the open set 𝒪_B, for arbitrary earlier radiation with a smooth null infinity up to u₁. So they are nowhere dense | PROVED (Theorem 1) |
| 0.2 | Statement (W) in this class, for each finite u at which the unperturbed null infinity is smooth. It is stronger than asked: m_B(u) is continuous | PROVED from Friedrich's theorem and standard symmetric hyperbolic theory (Lemma 1) |
| 0.3 | The same theorem in the space 𝒟 of the strong-censorship reduction (tails r^{−1}) | density half PROVED; openness of 𝒪_B CONDITIONAL on (W) in 𝒟 (Section 3.4) |
| 0.4 | Exact inequality for the pulse: the area is above 8πm² because the gain is 8πMxε, first order; the mass changes at order ε². The largest possible x is 2M^{3/2}F̄^{1/2}, where F̄ is the mean absorbed shear flux. It agrees with near-extremal Kerr | PROVED for small x; the maximum is a consistency check |
| 0.5 | The first-order change of m_B(u) is zero. No choice of sign of the pulse is needed | PROVED (2.6), and the sign argument of [RE] 2.4 is a second proof |
| 0.6 | **A late pulse does not remove the restriction "remaining radiation ≪ ε²".** Best late pulse from distance R that is small in 𝒟: horizon excess ~ R^{−5}. Expected remaining flux of an extremal hole: ~ v^{−2} | HEURISTIC (power counting; rates for scalar waves are theorems) |
| 0.7 | The restriction can be weakened: the remaining horizon flux must be below ε², but the remaining mass loss to infinity only below ε | CONDITIONAL on the assumption stated in 3.1 |

**Decision for M7″ (and M7): does not close.** The first theorem closes for data with exact Kerr ends. The count for strong censorship (class X) stays **5**.

**Implication:** the area argument works also after arbitrary earlier radiation, as soon as the hole becomes exactly stationary. It gives nothing for a hole that keeps a slowly decaying tail. **Verdict: good for the first theorem; neutral for the count.**

**A caution on content.** I know no smooth member of the class. The known example (Czimek, 2610.35836, PREPRINT) has H^{7/2−}×H^{5/2−} data and no radiation. It is covered by [RE] S2, not by Theorem 1. In the neutral scalar model such data have codimension at least two ([RE] 3.1).

---

## 1. Exact statement

### 1.1 Spaces
- X_R: smooth vacuum data on Σ (one end considered) that agree outside B_R with a slice of a Kerr metric; parameters free, mass > 0. Topology: C^∞ on B̄_R and the parameters.
- X_∞ = ∪_R X_R. A set is open if its intersection with each X_R is open. *X_∞ is not a Baire space.* "Nowhere dense" is meaningful in it, "meagre" is not useful.
- 𝒟: [T2] 1.3, h−h₀ = O(r^{−1}), k = O(r^{−2}) with all derivatives. X_∞ ⊂ 𝒟, and the inclusion is continuous on each X_R.

### 1.2 The sets
**ℰ:** complete null infinity; one final hole that settles to Kerr(M_f,±M_f); complete horizon generators; section areas tend to 8πM_f²; M_f ≤ m_B(u) for all u. m = √(E²−|P|²) is the invariant mass ([RE] 1.3).

**ℰ′_ex ⊂ ℰ:** data d ∈ X_∞ for which
1. for some v₁, u₁ the part {v ≥ v₁, u ≥ u₁} of the closed exterior, with its horizon, is isometric to the same part of {r ≥ M} in extremal Kerr of mass M;
2. null infinity is smooth (smooth conformal completion) from the Kerr region near i⁰ up to retarded time u₁. *For u ≥ u₁ this follows from 1. Near i⁰ it holds because the end is exactly Kerr. Between them it is an assumption on d only.*

Here v is a regular advanced optical function of extremal Kerr, nondecreasing along future causal curves. The Kerr coordinate v_K is used only on the horizon and to define spheres.

**𝒪_B** ([T2] M7, [RE] S1): data for which some slice Σ_T and some retarded time u satisfy
 (a) Σ_T is spacelike, has compact inner boundary S, and reaches null infinity at a cut later than or equal to u; S separates, and θ_out(S) < 0;
 (b) Σ_T is foliated by S_λ, S₀ = S, with mean curvature vector satisfying ⟨H,ν⟩ > 0, with a positive lower bound at infinity (ν = outward normal in Σ_T);
 (c) Area(S) > 8π m_B(u)²;
 null infinity is smooth in a neighborhood of the part before and including the cut of Σ_T.

**(W)** ([RE] 1.5): *null infinity exists up to retarded time u for nearby data, and the news depends weakly continuously on the data.*

> **Theorem 1 (PROVED).** *Let d ∈ ℰ′_ex. There are ε₀ > 0, R′, and d_ε ∈ X_{R′}, 0 < ε < ε₀, with d_ε → d in X_{R′} and d_ε ∈ 𝒪_B. The set 𝒪_B is open in X_∞, and 𝒪_B ∩ ℰ = ∅. So ℰ′_ex ⊂ ∂𝒪_B, and ℰ′_ex is nowhere dense in X_∞.*
> *In particular each open U ⊂ X_∞ that meets ℰ′_ex contains a nonempty open U′ on which the conclusion of M7″ holds.*

R′ > R is necessary in this proof: the pulse starts outside B_R. The theorem does not say that ℰ′_ex∩X_R is nowhere dense in a fixed X_R.

---

## 2. Proof

### 2.1 (W) for finite u
> **Lemma 1 (PROVED).** *Let d₀ ∈ X_R have a smooth null infinity up to a cut u₂ (and slightly beyond). Then all d ∈ X_R close to d₀ have a smooth null infinity up to a cut close to u₂. The conformal metric, the news, and P_B(u) for u ≤ u₂ depend continuously on d. For a family d_ε that is C^k in ε, they are C^k in ε.*

*Proof.*
1. *Hyperboloidal data.* Choose a hyperboloidal slice Σ^h that agrees with Σ in B_{R+1} and is explicit in the Kerr end. Friedrich, 1709.07709, Section on the hyperboloidal problem [R]: for given R there are smooth hyperboloidal hypersurfaces in Schwarzschild that contain {t = 0, r ≤ R}; "Generalizing the construction … for the Schwarzschild solution", the same is used there for data that are stationary near infinity. The conformal data on the compact manifold with boundary Σ̄^h are smooth functions of (d|_{B_{R+1}}, parameters).
2. *Existence.* Friedrich 1983, as quoted in 1709.07709 [R]: "Smooth hyperboloidal Cauchy data develop into a solution to the vacuum equations which admits a smooth conformal extension … in the future of S whose null generators have past end points on the boundary of S." No smallness is needed.
3. *Stability on a fixed compact region.* The proof writes the conformal field equations as a symmetric hyperbolic system in a gauge given by free gauge source functions, and extends the data through the boundary. Null infinity is a null hypersurface of the conformal metric, so the extension does not influence the physical side. Let 𝒦 be the region between Σ^h and a hyperboloidal slice through the cut u₂ (inner part: a slab that is compact by global hyperbolicity). On 𝒦 the solution of d₀ is smooth up to the boundary. Cover 𝒦 by finitely many lens-shaped regions and use the standard continuous and C^k dependence of symmetric hyperbolic systems on their data (Kato) in each. So the solution of d exists on the same region, and is close in every C^k.
4. P_B(u) is an integral over the cut of functions of the conformal fields and of two derivatives of the conformal factor. So it is continuous. ∎

*Level of step 3:* standard, but I did not find a printed statement "Cauchy stability on a finite part of null infinity for a non-Minkowskian background". A referee should ask for this reference. Friedrich's strong stability theorem (1986) is stated for the Minkowski background.

### 2.2 𝒪_B is open and does not meet ℰ
> **Lemma 2 (PROVED).** *𝒪_B is open in X_∞, and 𝒪_B∩ℰ = ∅.*

*Proof. Open:* let d₀ ∈ 𝒪_B∩X_R. (a), (c) are strict inequalities for continuous quantities (Lemma 1, Cauchy stability). For (b): on compact parts this is C² closeness. Near null infinity write g = Ω^{−2}g̃. The leaves are level sets of Ω near the cut (change the leaves there if necessary), and ⟨H,ν⟩ = −2ν̃(Ω)+O(Ω). ν̃(Ω) < 0 at the cut, because Σ_T is transversal to null infinity. So the lower bound is stable under C¹ perturbations of g̃.
*Disjoint:* this is [RE] S1 with a slice that reaches null infinity. Let d ∈ 𝒪_B∩ℰ. S lies in the black hole region BH. A neighborhood of the cut in Σ_T lies in the past of null infinity, so E = (BH∩Σ_T)∪(collar of S) is bounded. The divergence theorem with the unit normal of the leaves gives Area(∂E) ≥ Area(S) (after a small shift of Σ_T that makes the perimeter finite, [RE] Repair 1). ∂E away from S is a horizon section. The area theorem (gr-qc/0001003, Theorem 1.1, case b), read by [RE]) gives Area(S) ≤ 8πM_f² ≤ 8πm_B(u)². This contradicts (c). ∎

### 2.3 The pulse: choice of data
Let d ∈ ℰ′_ex∩X_R. Fix v₂ > v₁ and let S_{v₂} be the horizon section at v₂. J⁻(S_{v₂})∩Σ is compact.

**Step 1 (path).** In extremal Kerr the ingoing principal null geodesic through a horizon point at v = v_* goes back to larger r at constant v_K. For v_* → ∞, in the conformal completion, these geodesics converge on {u₀ ≤ u ≤ u₁} to generators of null infinity (u₀ = a time in the exact Kerr region near i⁰). So for large v_* the geodesic η crosses the region with radiation at large r, enters the Kerr end of d, and meets Σ at a point p with |p| as large as we want. Choose v_* so that p has a neighborhood B outside B_R and outside J⁻(S_{v₂}). Choose r₀ > R with r₀ < |p| < 2r₀, and with J⁻(S_{v₂})∩Σ ⊂ B_{r₀}. Put T = v_*+1.

**Step 2 (linear solution).**
> **Lemma 3 (PROVED from named methods).** *There is a smooth solution h of the linearized constraints with compact support in B whose linear evolution has Ψ₀[h] ≢ 0 on the horizon in v₂ < v < T.*

*Proof.* (i) D(B) is part of Kerr. Let ψ solve the adjoint Teukolsky equation with data supported in B. The Hertz potential formula h = Re 𝒮^†ψ gives an exact solution of the linearized vacuum equations (Wald's identity; used in 1908.09095) with spatially compact support. So its data solve the linearized constraints and vanish outside B. No correction is needed.
(ii) Take ψ = a Gaussian beam of frequency λ along η (Ralston; Sbierski 1311.2477 [R, abstract]: solutions "localised along a given null geodesic for a finite, but arbitrarily long time", on general globally hyperbolic manifolds). Its phase has a complex Hessian, so conjugate points do no harm. For a beam in the ingoing direction, Ψ₀[h] is, up to a nonzero factor, the fourth derivative along ℓ of ψ̄, so it has size λ⁴ on η∩B, and the wave part of the amplitude is not zero.
(iii) In the linearized harmonic gauge h satisfies □h+2Riem·h = 0, a system with scalar principal part. The leading amplitude A_{ab} is therefore parallel along η up to a nonzero scalar factor, and k^aA_{ab} = 0, tr A = 0 modulo k_{(a}w_{b)}. The leading term of the linearized curvature is k_{[a}A_{b][c}k_{d]}. It is zero only if A is pure gauge. So it does not vanish at any point of η. The error is O(λ^{−1}) relative on the compact region (energy estimates).
(iv) At the horizon, k·ℓ ≠ 0, because η is transversal. So Ψ₀ = Riem₁(ℓ,m,ℓ,m) has leading term (k·ℓ)²A(m,m) ≠ 0 for m tangent to the section (the choice m → m+cℓ does not matter). Ψ₀ is gauge and tetrad invariant on Kerr. ∎

**Step 3 (nonlinear data).**
> **Lemma 4 (PROVED, argument of Chruściel–Delay, gr-qc/0301073).** *For small ε there are vacuum data d_ε ∈ X_{4r₀}: d_ε = d in B_{r₀}; d_ε = Kerr with (M_ε^{ADM},J_ε) outside B_{4r₀}; d_ε = d+εh+O(ε²) in each C^k, smooth in ε; and the ADM charges change by O(ε²).*

*Proof.* On the annulus Γ = {r₀ < r < 4r₀} the data d are Kerr data (M₀,J₀). d+εh violates the constraints by O(ε²), with support in B ⊂ Γ. Interpolate near the outer boundary to Kerr data with parameters (M₀+μ,J₀+j). Theorem `projbis` and Corollary C6.11 of gr-qc/0301073 [R] solve the constraints in exponentially weighted spaces up to a projection on the space 𝒦 of initial data for Killing vectors on Γ, with solutions that extend smoothly by zero. If a₀ ≠ 0, 𝒦 is spanned by ∂_t, ∂_φ. If a₀ = 0 (then M₀ > 0), by ∂_t and the rotations. The projections are the changes of the corresponding charges, up to O(ε²+|(μ,j)|²). So (μ,j) ↦ projections is a local diffeomorphism (parameters: μ and j_φ, or μ and the vector j), and the inverse function theorem gives a solution with (μ,j) = O(ε²). This is the last step of the proof of their theorem on data with prescribed multipole moments [R], for an annulus with Kerr background. h has zero linear charges, since it has compact support and solves the linearized constraints. ∎

So d_ε → d in X_{4r₀}.

### 2.4 The horizon at second order
B and Γ do not meet J⁻(S_{v₂}). So the solution of d_ε is equal to that of d near S_{v₂}. Let 𝓗_ε be the outgoing null hypersurface from S_{v₂}. The part outside 𝓗_ε (up to v = T) is determined by data outside S_{v₂}. **So the interior of the hole and the regularity of d across r = M play no role.** On this compact part the metric is a smooth function of ε (Cauchy stability). Choose the gauge 𝓗_ε = {r = M}, with generator L = K = ∂_v+Ω_H∂_φ at ε = 0, affine since κ = 0, and with v an affine parameter for each ε.
- Linearized: ∂_vσ₁ = −Ψ₀[h], σ₁ = 0 at v₂. (θ = σ = Ψ₀ = Ψ₁ = 0 on the background.) By Lemma 3 σ₁ ≢ 0.
- Raychaudhuri, ∂_vθ = −½θ²−|σ|², θ(v₂) = 0. So at v = T
 **θ = −ε²F+O(ε³), F(ω) = ∫_{v₂}^{T}|σ₁|²dv ≥ 0, F ≢ 0; section area = 8πM²+O(ε²).** (2.1)

*Mass and angular momentum.* No splitting into axisymmetric and other pulses is needed. The energy that enters, relative to the horizon generator, is 𝓔 = δM−Ω_HδJ = (1/8π)∫∫|σ|² dA dv = M²ε²F̄ ≥ 0, with F̄ = mean of F over the horizon section. For an axisymmetric pulse δJ = 0 and 𝓔 = δM. For others δJ may have either sign, and only 𝓔 matters. The proof uses only the total mass.

### 2.5 The trapped surface and its area
Work in a stationary slice that contains the spheres {v_K = T, r}. For w a function on S² let S_w be the graph r = M+w, and θ_out the expansion with the normal that is K at w = 0. Facts on extremal Kerr:
1. θ_out(r = M+X) = X²/(4M³)+O(X³), the leading coefficient is constant on the sphere (check 2b).
2. d Area/dr = 8πM at r = M (check 2).
3. 𝓛g := first variation of θ_out in the direction g∂_r. 𝓛1 = 0 by 1. 𝓛 is the operator L_v of Andersson–Mars–Simon (0704.2889 [R]) up to the factor K·∂_r > 0, "discrete eigenvalues", principal eigenvalue real with a positive eigenfunction, and the adjoint "has the same principal eigenvalue". So the principal eigenvalue is 0, and ker 𝓛^† is spanned by one positive function.
4. **ker 𝓛^† = constants with respect to dA**, that is ∫𝓛g dA = 0. *Proof.* Let N be the null hypersurface from S_{sg}, s small. Orthogonality and nullity give for its normal ℓ = K+O(s) with ∂_r component O(s²). So its sections stay at r = M+sg+O(s²) (after the rotation by K), and their area is constant in v up to O(s²). But dArea/dv = ∫θ_out dA = s∫𝓛g dA+O(s²). ∎ (check 3)

For w = εx+ε²g, x > 0 constant, Taylor expansion with (2.1) gives
 **θ_out(S_w) = ε²( x²/(4M³)+q x−F+𝓛g )+O(ε³),** q smooth, linear in h. (2.2)
There is no term of order ε: 𝓛x = 0, and the metric perturbation contributes θ(𝓗_ε) = O(ε²). By item 4 there is a smooth g with bracket = constant = x²/(4M³)+q̄x−F̄. So a strictly trapped S_w exists for small ε as soon as

 **x²/(4M³)+q̄ x < F̄.** (2.3)

F̄ > 0, so all small x > 0 satisfy (2.3). Fix one. S := S_w lies outside 𝓗_ε, and by item 2 and (2.1)

 **Area(S) = 8πM²+8πM x ε+O(ε²).** (2.4)

*Consistency.* If q̄ = 0, the largest x is 2M^{3/2}F̄^{1/2}. In Kerr with excess 𝓔: M⁴−J² = 4M³𝓔+…, so r₊−M = 2(M𝓔)^{1/2} = 2M^{3/2}F̄^{1/2}ε, and A−8πM_f² = 16πM^{3/2}𝓔^{1/2}. The two agree (check 4). **The gain is first order because the area is a square root of 𝓔 at κ = 0. The first law dM = Ω dJ+(κ/8π)dA gives no information on dA there.**

### 2.6 The mass
Let u₂ > u₁. By Lemma 1, m_B(d_ε;u₂) = M+εℓ(h)+O(ε²), ℓ linear.
- *First argument ([RE] 2.4).* If ℓ(h) > 0, use −h. F is quadratic and does not change.
- *Second argument: ℓ(h) = 0.* Take a slice from S_{v₂} to the cut u₂. It lies in {v ≥ v₁, u ≥ u₁}, where the background is Kerr with the Killing field ∂_t. h satisfies the linearized constraints there. So the linear charge of ∂_t is the same on all spheres of the slice. It is 0 at S_{v₂}, since h = 0 there. At the cut it is δE_B, because the background news is zero for u ≥ u₁. In the rest frame of the background δm_B = δE_B. The earlier radiation does change at order ε, but the emitted energy does not. ∎

So m_B(d_ε;u₂)² ≤ M²+O(ε²), and
 **Area(S)−8πm_B(u₂)² ≥ 8πMxε−Cε² > 0** for small ε. (2.5)

### 2.7 The slice
In {v ≥ v₁, u ≥ u₁} take Σ_T = {v_K = T+f(r)} with f(M) = 0 and p = f′. Its spheres r = const are spheres {v_K, r = const}. (The change of v_K on S_w is O(ε) and changes θ_out only by O(ε³).) The slice is spacelike if a² sin²θ−2p(r²+a²)+p²Δ < 0. This holds for 1 ≤ p ≤ (2r²+a²)/Δ (the left side is convex in p); at p = 1 it is at most −r²−2Mr, and at the upper end the left side is at most −r(r+2M)a²/Δ (check 1). With p = (2r²+a²)/Δ for large r the slice is hyperboloidal. The value of the cut u₂ is adjusted by p in between, since p may be large near r = M. Along the slice v increases and u decreases outward, so the slice stays in the Kerr region if u₂ > u₁ and T > v₁.
The spheres r = const have mean curvature vector proportional to −∇r with ∂_r(area density) > 0 for r ≥ M ([E] step 6). So ⟨H,ν⟩ > 0 on all of Σ_T, with a positive limit at the cut. This is stable for d_ε, also up to null infinity (proof of Lemma 2). Join S_w to r = const by r = M+λ+ε²gχ(λ). So (a), (b), (c) hold for d_ε.

*End of the proof.* d_ε ∈ 𝒪_B, d_ε → d. By Lemma 2 d ∈ closure(𝒪_B)∖𝒪_B = ∂𝒪_B. The boundary of an open set is closed and has empty interior. ∎

### 2.8 Two alternatives from the task
- **A ≥ 8π|J|** (Dain–Reiris 1102.5215; Jaramillo–Reiris–Dain 1106.3743: "holds for axially symmetric closed outermost stably marginally trapped surfaces" [R, abstract]). For an axisymmetric pulse J = M² is conserved, so stable marginal surfaces have A ≥ 8πM². But m² = M²+O(ε²) can be larger. One would need a gain above O(ε²) from the case of near equality. This inequality alone does not give it. (2.4) does, and without symmetry.
- **Characteristic gluing** (Aretakis–Czimek–Rodnianski 2107.02441; Kehle–Unger 2304.08455; Czimek 2610.35836). It prescribes horizon data freely, but the result must also be close to d as Cauchy data. Lemma 4 gives this directly. Gluing is not needed.

---

## 3. Can the condition "remaining radiation ≪ ε²" be removed?

### 3.1 The exact comparison
Let d ∈ ℰ be general. At late v let η_H(v) = mean over the sections of ∫_v^∞|σ_d|²dv′ (the flux still to come through the horizon), η_∞(u) = m_B(u)−M_f. *Assume* that the metric near the horizon section differs from extremal Kerr by a term that changes (2.2), (2.4) by O(η_H) and o(ε). Then the pulse argument needs
 **η_H(v) < ε²(F̄−x²/(4M³)−q̄x), η_∞(u) < ½εx·(1−o(1)).** (3.1)
The second condition is of first order in ε, since (2.5) compares areas. So [SR] (3.1) can be weakened for the mass term. Also u and v are independent, since S need not be related to the cut.
*Control:* extremal Reissner–Nordström with remaining neutral dust μ(v) and a pulse of mass ε²: trapped spheres exist at time v exactly if μ(v) < ε² (check 5). So the first condition is sharp.

### 3.2 What is proved on extremal Kerr
| source | statement [R] | what it does not give |
|---|---|---|
| Aretakis 1110.2006 | scalar, axisymmetric: "uniform pointwise boundedness and power-law decay", \|ψ\| ≤ Cτ^{−1/2} up to the horizon; degenerate energy ≤ Cτ^{−2}. "these results do not yield decay for the derivatives transversal to the horizon" | gravity; other azimuthal modes |
| Aretakis 1206.6598; Lucietti–Reall 1208.1437 | transversal derivatives do not decay, higher ones grow; for linearized gravity a "similar instability occurs" | decay |
| Teixeira da Costa 1910.02854 | mode stability for the Teukolsky equation, a = M included: "a preliminary step towards understanding boundedness, scattering and decay" | boundedness or decay |
| Gajic 2302.06636, Theorems on tails | scalar, each fixed \|m\| ≥ 2, **assuming** integrated decay for φ_m: φ_m ~ v^{−1/2} on the horizon, rφ_m ~ u^{−1}e^{−imω₊u} at null infinity; Y^kφ_m grows like τ^{1/2+k} | the assumption; the sum over m; gravity |
| Fang–Giorgi–Wan 2606.29956 | scalar, no symmetry, extremal Kerr–**Newman** with \|a\|/M ≪ 1: ≲ r^{−1}τ^{−(1−δ)/2} | extremal Kerr |
| Angelopoulos–Aretakis–Gajic 1807.03802 | extremal Reissner–Nordström: horizon ~ H₀v^{−1}, null infinity ~ u^{−2} | rotation |

**No boundedness or decay statement for linearized gravity on extremal Kerr was found in the refereed or arXiv literature, and nothing nonlinear.** ([RE] lists an unrefereed claim that I did not open.)

*Expected fluxes (HEURISTIC, scalar rates used for the shear).* Non-axisymmetric: ∂_vφ_m ~ v^{−3/2} in co-rotating coordinates, so η_H ~ v^{−2}. At infinity the phase e^{−imω₊u} costs no decay, so η_∞ ~ ∫u^{−2} = u^{−1}. Axisymmetric: η_H ~ v^{−3}.

### 3.3 Is a late pulse small in the data topology?
A pulse that arrives at time v ≈ R starts on Σ at r ≈ R. Let its amplitude be A and its wavelength λ, 1 ≤ λ ≤ R (M = 1). In 𝒟 the seminorm with j derivatives is A·R·(R/λ)^j.
- *Fixed wavelength, fixed energy ε².* A R ~ ε, so the seminorms are ε R^j. **They are not small for j ≥ 1.** For smallness δ in k derivatives, ε ≲ δR^{−k}. This is the obstruction in [SR] 3.2. It gets worse for each k, and 𝒟 uses all k.
- *Long pulse, λ ~ R.* All seminorms are ~ AR = δ, uniformly in R. This cost disappears. But a long wave is mostly not absorbed. By the Starobinsky formula in the extremal limit, the absorption for ℓ = 2 is ~ ω⁵ for m ≠ 0 and ~ ω^{10} for m = 0 (check 7; HEURISTIC). The incident energy is A²R²/λ, and 𝓔 = δM−ΩδJ ~ (energy absorbed)·λ. So

 **𝓔 ~ δ²λ^{2k−5}R^{−2k}; the maximum over λ is R^{−2} (k = 1), R^{−4} (k = 2), and R^{−5} for all k ≥ 3.** (3.2)

| | condition 𝓔 ≫ η_H |
|---|---|
| expected non-axisymmetric tail, η_H ~ v^{−2} | fails for k ≥ 2; borderline for k = 1 |
| axisymmetric tail, η_H ~ v^{−3} | fails for k ≥ 2 |
| η_H = O(v^{−p}), p > 5 | holds at this level of counting |

**So a late pulse does not remove the restriction, even if decay on extremal Kerr were proved at the expected rate.** Better: [E] 4.1 needed decay faster than every power. Long pulses reduce this to one fixed power (p > 5), at the heuristic level. To make this a theorem one needs (i) a lower bound for absorption of long waves, and (ii) control of the difference d_ε−d near extremal Kerr over a time ~ R.

### 3.4 (W) in the space 𝒟
Available: Shen 2405.00735 [R]: for data with borderline decay "there exists a unique future development" of Σ₀∖K whose outgoing cones are complete for u ≤ u₀, under a smallness condition outside K. I expect that large K gives the smallness for data in 𝒟, not checked. His data are posed on a maximal hypersurface. Li–Zhu 1406.0048 [R]: for data on a complete outgoing cone, not small, "the solution of vacuum Einstein equations exists in a uniform neighbourhood" of the cone, and defines a segment of null infinity. The step depends only on norms of the data.
Missing: (i) that the cones of the first theorem satisfy the decay hypotheses of the second for r^{−1} tails (Li–Zhu use the rates of Christodoulou–Klainerman); (ii) continuous dependence with weights up to null infinity, so that finitely many steps reach u₂ with uniform size. I found neither. **CONDITIONAL.** The method exists.
Given (W) in 𝒟 at the data d_ε, 𝒪_B is a neighborhood of each d_ε in 𝒟, and Theorem 1 holds in 𝒟 for d ∈ ℰ′_ex∩X_∞. For ℰ′_ex data with r^{−1} tails one also needs Lemma 4 without a Kerr end (no Killing data that decay at infinity, so no projection) and Lemma 3 on a non-Kerr region. Not written.

### 3.5 The route that remains
Do not wait with the pulse. Perturb d at a fixed place by ε, and follow the solution until a time T(ε) at which the hole of d is quiet enough.
- *Second-order version:* η_H(T) ≪ ε², and the horizon flux of d_ε must exceed that of d by ≥ cε² up to time T.
- *First-order version.* The flux of d_ε contains 2ε∫σ_d·σ₁. For a radiating d this can be nonzero, and the sign of the perturbation can be chosen. Then the excess is of order ε, not ε², and one needs only η_H(T) ≪ ε and errors ε²T^C ≪ ε. With η_H ~ T^{−p} this asks C < p. For data in ℰ′_ex the cross term is zero (2.6), so they are the degenerate case.
- This is the picture of the neutral scalar model, where the final ratio is a C¹ submersion (2603.10378, through [Deg]).
- **Named missing statement (OPEN):** *for one d in each open set of settled extremal data, one perturbation d_ε, and one time T(ε): the metric of d_ε near the horizon up to T(ε) equals that of d plus εh₁, up to errors smaller than the excess, and the excess is larger than η_H(T(ε)).* It contains linear stability of extremal Kerr with a growth exponent, for gravity and for all azimuthal modes. The growth of transversal derivatives enters: (2.2) is a Taylor expansion in r−M ~ εx, and derivatives that grow like v^{1/2+k} limit it to εv ≲ 1, while η_H ~ v^{−2} ≪ ε² asks εv ≫ 1 (HEURISTIC). So a Taylor expansion at the horizon is not sufficient. One must use the solution at distance ≫ 1/v from the horizon.

---

## 4. Result and effect on the reduction

| item | status |
|---|---|
| first theorem for M7, data with exact Kerr ends, arbitrary earlier radiation | **closes** (Theorem 1), one author, not reviewed |
| (W) for one finite u | closes for exact Kerr ends; conditional in 𝒟 |
| late pulse removes "remaining radiation ≪ ε²" | **no** |
| M7″ | OPEN. Settled for an open set U ⊂ X_∞ that contains one datum of ℰ′_ex. No open set of bad data is known to contain one |
| several final holes | not treated; the criterion does not see a small extremal hole ([RE] 1.4) |
| count, strong censorship, class X | **5, unchanged** ((C_σ), M4, M6°, M7″, M8\*) |

**One line: does not close M7″; closes its first theorem for data with exact Kerr ends.**

## 5. Three places where an error is most likely

1. **First-order term in θ_out and the solvability condition (2.2), (2.3).** An error in the adjoint kernel would change the condition. *Checked:* analytic proof (item 4 in 2.5), and numerically for three functions g: ∫𝓛g dA is below 2·10^{−6} of ∫|𝓛g|dA. The coefficient X²/(4M³) is confirmed: ratio 0.988 to 0.990 at X = 0.01, and it tends to 1. The threshold agrees with exact near-extremal Kerr: ratio 1.00000 (check 4). Existence for small x uses only F̄ > 0.
2. **The mass at first order (2.6).** Radiation of finite size in u < u₁ interferes with the pulse at order ε. *Checked* by two independent arguments: the sign choice, and conservation of the linear charge on a slice in the Kerr region. The second needs zero background news at the cut, so u₂ > u₁ is essential.
3. **Lemma 1, step 3, and the choice of space.** Cauchy stability up to null infinity is used on a region with large data. *Checked:* only a compact region of the conformal spacetime is used, the background is smooth there by definition, and the equations are symmetric hyperbolic. Not checked: a printed statement for this case. The result is in X_∞ with R′ > R, and not in 𝒟.

*Further weak point:* Lemma 3 (iii) uses standard beam transport for the linearized Einstein equations. For data without earlier radiation the background is Kerr along the whole path, and Ψ₀ satisfies the Teukolsky equation directly.

## 6. Sources
[R] at the source for this file: gr-qc/0301073 (theorems, proofs in part), 1709.07709 (hyperboloidal sections), 1406.0048, 2405.00735, 2302.06636, 2606.29956, 1110.2006 (theorems), 0704.2889 (stability operator), 2610.35836 (regularity and Theorem 13.3 in part). Abstracts only: 1102.5215, 1106.3743, 1206.6598, 1208.1437, 1311.2477, 1807.03802, 1908.09095, 1910.02854, 2107.02441, 2304.08455, 1311.3156. Through other files: gr-qc/0001003, 2603.10378. Named from general knowledge, not opened: Friedrich 1983 and 1986 (quoted through his review), Kato, Ralston, Wald, the Starobinsky formula.
Prior work: the mechanism is that of Reiris 1311.3156 ([RE] 6). No new search for priority was made. **No priority claim.**

**Changes proposed for other files (not made):** ledger 6.5: "extended to data with earlier radiation and exact Kerr ends (EXTREMAL_FIRST), after review"; [SR] 3.2: "Longer pulses" gives R^{−5} by power counting, below the expected tail.
