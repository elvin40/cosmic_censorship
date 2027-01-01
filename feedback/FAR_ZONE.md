# The far-zone hypothesis (R) of the horizon form of weak censorship (2027-01-01)

**Link to WCC/SCC:** Theorem 5.1 of [HW] says that (EX) plus the far-zone condition (R) imply complete future null infinity. It is the campaign's candidate for a true form of weak cosmic censorship (WCC). This file attacks (R). There is no consequence for SCC.

**Result:** does not close "(EX) implies (R)". It closes a weaker form (claimed, not reviewed).
- *Theorem 3.1.* (R1) and (R2) are replaced by one condition (R′) on one tensor on one far incoming front for each T. The tensor is y⁻¹α̲, the rescaled extreme curvature component along the front. It may grow as the front goes to infinity, up to a rate fixed by [II] Theorem 13.1. Focal and crossing points are then excluded by proof.
- *Corollary 3.3.* Under (EX), (R′) is also necessary for a smooth null infinity up to time T. So y⁻¹α̲ stays bounded or grows at least at a fixed rate. Nothing between is possible.
- *Step 4 of Theorem 5.1:* correct after two repairs. Theorem 3.1 avoids both.
- *No vacuum counterexample.* News that is exactly self-similar at a point of null infinity has infinite energy (Proposition 5.3). Linear and matter models show that (EX) without the Einstein vacuum equations does not give (R).
- *Cause 2 of Corollary 5.4* occurs in a Lorentzian model without field equations (Example 6.1). In vacuum it is open.

**Implication:** the conditional theorem is now "no visible singular end at finite advanced time, plus a growth bound for y⁻¹α̲ on one far front for each T, imply complete null infinity". The missing step is that growth bound. It is a large-data estimate at the critical scaling. I found no theorem that gives it.

**Verdict: good** for the reduction: the hypothesis is smaller, explicit, and sharp. **Bad** for the main question: (R) is not removed.

One author (AI), one session, no second reader, no Lean. Each "[P]" means claimed and unreviewed.

Marks: **[P]** proved here. **[C]** cited, source opened in this run unless noted. **[S]** read in the external papers, commit a2bbc6fd79; the papers are taken as true. **[R]** from an internal report. **[I]** inference.
[HW] = HORIZON_WCC.md, [TC] = TRAPPED_COMPLETENESS.md, [EC] = EXTERIOR_CENSORSHIP.md, [M1] = M1_ATTACK.md, [SW] = S1_WEAK.md. [II], [VI] = external Papers II and VI, `build/main.tex`. I do not know whether [II] Theorem 13.1 has a Lean proof, and I did not check.

---

## 1. Hostile check of Theorem 5.1, step 4

### 1.1 Li–Zhu, arXiv:1406.0048, Main Theorem: exact hypotheses [C, TeX source]
C₀ is a complete outgoing null cone, C̲₀ an incoming one, S₀ their intersection. Both have **affine** sections, with parameters s and s̲. Decay numbers p: p(χ̂, Ωtrχ−mean, η, η̲) = 2, p(χ̲̂, trχ, trχ̲, ω̲) = 1, p(ω) = 3, p(β) = 4, p(ρ,σ) = 3, p(β̲) = 2, p(α̲) = 1.
- *Geometry:* C_r⁻¹(1+s) ≤ r(s) ≤ C_r(1+s). The eigenvalues of the rescaled section metric lie in [C⁻¹, C].
- *𝒪₀:* sup over s of r^pΓ_p in L^∞, r^{p−1/2}(r∇̸)^{≤1}Γ_p in L⁴(S), and r^{p−1}(r∇̸)^{≤2}Γ_p in L²(S), for all Γ_p except ω̲. Also (r∇̸)³(η̲,χ̂) in L²(C₀), (r∇̸)³trχ̲ in L²(S), and the constants C_r and C.
- *ℛ₀:* r^{p−2}(r∇̸)^{≤2}R_p in L²(C₀) for β, ρ, σ, β̲. Also D̲β̲ with one angular derivative, D̲²β̲, and sup bounds on sections, including r^{1/2}α̲ and r^{1/2}D̲α̲ in L⁴(S).
- *ℛ̲₀:* r^{p−1}(r∇̸)^{≤2}R̲_p in L²(C̲₀) for ρ, σ, β̲, α̲. Also D̲α̲ with one angular derivative, and D̲²α̲.
- *Conclusion:* ε > 0 depends on 𝒪₀, ℛ₀, ℛ̲₀. The solution exists for 0 ≤ u ≤ ε and all u̲ ≥ 0, with Ω → 1 on each outgoing cone. No smallness is required.

### 1.2 Comparison with the use
| point | finding |
|---|---|
| Uniqueness and maximality | **Holds.** The solution is vacuum and is induced near both faces by M. If a part of it were not in M, gluing it to M would give a larger globally hyperbolic development of the same data. Pasts of its points meet M only in compact parts of the front and in the region below S_j |
| Comparison of u with s | **Holds, source of the constant named.** On C̲₀, ∂s/∂u = Ω_new²Ω⁻². Their bounds for log Ω depend only on the three norms. So e^{−C} ≤ ds/du ≤ e^{C} |
| Common bound K′ for the incoming data | **Gap.** The proof takes K′ from compactness of the front. But ℛ̲₀ is computed in the affine foliation that starts at S_j. ρ and β̲ on C̲₀ change with the section: ρ_new = ρ+2(∇̸W,β̲)+α̲(∇̸W,∇̸W). So K′ also needs bounds for S_j as a graph. Condition (R2) gives only s → t\* uniformly |
| Dependence on c | C_r ≥ r(0) ~ c/2 at s = 0. So the norm is at least of order c. This is harmless at one fixed c, as in (R2). **A bound uniform in c is impossible in these norms.** The unit of length must first be scaled |
| Attachment of 𝓘⁺ | The theorem gives limits at infinity in the norms above. [EC] 1.2 requires a C³ collar and a C¹ conformal metric. This is not in the statement of Li–Zhu |

**Repairs [P].**
1. Add to (R2): the sections S_j are graphs s = W_j(z) with W_j bounded in C⁵. Then K′ is uniform, and step 4 holds as written.
2. Define "visible" in step 1 by these outgoing cones, or assume smooth conformal regularity of the cones.

Theorem 3.1 below replaces step 4. It needs neither repair.

---

## 2. Paper II, Theorem 13.1, for a front close to infinity

### 2.1 Statement [S, II Section 13.1, theorem and proof read]
- h = y²g is the conformal metric. y is optical, with N = grad_h y and L = −∂_y. d is the Weyl tensor divided by y, and S is the Schouten tensor of h.
- The domain is a rectangle [0,P\*]×[0,Q\*]×S², with p = ±(u−u₀) and q = ±(y₀−y).
- Free data on the incoming face: d₄, F, b, ω_N. Free data on the outgoing face: d₀, S_LL. There is one optical test on each face. The incoming test is D_N S_AB = d_NANB+yS_ACS_CB.
- *Conclusion:* a solution exists along the full length of the prescribed face, with width w. The width depends only on upper and lower bounds on P\*, Q\*, an upper bound for y, the corner frame, the two optical solutions, and C^k bounds of sphere and free data. "No constant requires a lower bound on y."
- Corollary 13.5 is a one-cone statement: an expanding spherical cut has *some* continuation to null infinity. It does not concern a given development.
- Theorem 14.1 is stability near a **reference** solution that is regular through the final cut. Closeness is required at level 1000. So it does not apply to large data without a reference.

### 2.2 Small depth
Let the front be {y = y₀} with y₀ small. The depth up to 𝓘⁺ is Q\* = y₀. The theorem asks for a lower bound on Q\*.

> **Lemma 2.1 [P, from the proof of 13.1].** *Let the outgoing face be smooth up to y = 0. Then no lower bound on Q\* is needed. If y₀ < w, the solution exists for all 0 < y ≤ y₀, over the full length of the incoming face. Its conformal fields extend to y = 0 with uniform C^r bounds.*

*Proof.*
1. Extend the free data of the outgoing face smoothly to −q₁ ≤ y < 0. Extend also the N-transported fields there.
2. The L-transport equations for the other fields are ordinary differential equations. They are regular through y = 0. So they have bounded solutions for some q₁ that depends only on the bounds. The transverse jets follow as in Lemma 13.2. None of these equations divides by y.
3. So there are bounded formal jets on a face of depth y₀+q₁ ≥ q₁. The construction of the background and the forced Cauchy problem use only the symmetric hyperbolic system. This system is regular through y = 0. It gives a solution V of the conformal system with a width w that does not depend on y₀.
4. On {y ≥ δ}, δ > 0, both faces are physical. The uniqueness and propagation argument of 13.1 applies on this rectangle. So V is physical for y > 0. Let δ → 0. ∎

This settles the point marked "not verified" in [HW] 4.3.

### 2.3 The gauge on the front
On an incoming front take u = affine parameter, and keep the angular labels fixed along the generators. Use a parallel screen frame. Then F = 0, b = 0, and ω_N is the fixed corner value. **The only free field is d₄.** By [II] Lemma 13.3, with physical unit vectors ê_A,

  d_NANB = y⁻¹·Weyl(N, ê_A, N, ê_B) = y⁻¹α̲_AB (α̲ normalized with N).

So d₄ is rα̲ up to a bounded factor. In regular cases it is the second derivative of the radiation field.

---

## 3. The theorem with the smaller far-zone condition

### 3.1 Setting
- Data are in X_R: smooth, vacuum, and equal to a Kerr slice outside B_R. 𝒦ₑ := D⁺(Σ∖B_R) is exact Kerr.
- Fix in 𝒦ₑ a smooth optical function u with complete cones {u = −1} and {u = 0} = C₀⁺. Let y be an incoming optical function that is smooth up to 𝓘⁺, with 𝓘⁺ = {y = 0} and h = y²g smooth. Take y = 1/(affine parameter + constant) on the cones near {u = 0}.
- **Fronts.** For small a > 0 let 𝒩_a be the incoming null hypersurface through {y = a}∩{u = 0}. Followed to the past in 𝒦ₑ it meets Σ in a smooth sphere. This sphere bounds a domain B^a. The domains exhaust Σ. 𝒩_a runs along the future boundary of D⁺(B^a) until its first focal or crossing point. Christodoulou's definition permits these domains.
- s ∈ [−1, …) is the parameter of N on 𝒩_a, with s = u in 𝒦ₑ.
- For t ≤ T such that 𝒩_a has no focal point, crossing point, or end for s < t, put 𝒦(a,t) := ‖y⁻¹α̲‖_{C^k([−1,t)×S²)}. Here k is the fixed number of 13.1 for r = 3. Derivatives are along N and along the sphere of labels.

> **(R′)** *For each T there is one a > 0 with a < W_T(𝒦(a,t)) for each t ≤ T for which 𝒦(a,t) is defined.*

W_T is a positive, nonincreasing function. It depends on T, on the Kerr region, and on the theorem [II] 13.1, and not on a. Theorem 3.1 constructs it.

### 3.2 Statement and proof
> **Theorem 3.1 (claimed) [P from S: II 13.1].** *Let M be the maximal vacuum development of data in X_R. Let (EX) hold, and let (R′) hold. Then 𝓘⁺ is complete in every direction, with a smooth conformal boundary. It is also complete in the sense of Christodoulou (1999).*

*Proof.* Fix T and a as in (R′). Write K for the value of 𝒦. Constants depend on T and on the Kerr region.

*Step 1: no focal point.* The matrix S = S_AB on 𝒩_a satisfies S′ = d₄+aS², and χ̲ = −aS is the physical null second fundamental form. Let |S| ≤ S₀ at s = −1. If 4a(T+1)(S₀+(T+1)K) ≤ 1, then |S| ≤ 2(S₀+(T+1)K) up to T. To see this, integrate |S|′ ≤ K+a|S|² and use continuity. So χ̲ is bounded, and no focal point occurs. The optical test passes.

*Step 2: the sections expand outward.* By the transport equations on the incoming face ([II] Lemma 13.2), the other conformal fields on 𝒩_a have a bound K₁(K). The outgoing physical second fundamental form is χ_h+a⁻¹·1. It is positive if aK₁ < 1.

*Step 3: no crossing point.* Suppose that generators cross before s = T.
- Points with s ≤ 0 lie in 𝒦ₑ. Past curves from them stay in 𝒦ₑ, where the front is embedded. So crossings have s > 0.
- By step 1 the front is locally embedded, uniformly. So the set of crossing pairs is closed. Take a crossing point x with the least parameter s₁ on one of the two sheets, and call this sheet 1.
- The sheets are transversal, since otherwise the generators coincide. Let W be their spacelike intersection near x. Then s₁ restricted to W has a minimum at x.
- So W is tangent at x to the section S₁ = {s = s₁} of sheet 1. The generator N₂ of sheet 2 is null, normal to S₁, and not parallel to N₁. So it is a positive multiple of the outgoing normal L₁.
- Write W over S₁ as a graph f ≥ 0 along N₁, with f(x) = 0 and df(x) = 0. With g(L₁,N₁) = −1, χ_{L₁}(W) = χ_{L₁}(S₁)+Hess f at x. So the expansion of W along L₁ is at least that of S₁. This is positive by step 2.
- W lies in sheet 2. The expansion of sheet 2 along N₂ is negative at s = −1, and it does not increase by Raychaudhuri's equation. So it is negative at x. This is a contradiction.

*Step 4: visibility.* Let t₁ ≤ T be the largest parameter up to which all generators exist. By steps 1 and 3 they stay on the front before t₁. Let t < t₁. Use the rectangle with incoming face 𝒩_a∩{−1 ≤ s ≤ t} and outgoing face {u = −1}. Its length is between ½ and T+1. By Lemma 2.1 the solution exists for 0 < y ≤ a if a < w(K). It is smooth up to y = 0. By uniqueness and maximality it lies in M, as in 1.2. So each front point with s < t is in I⁻(𝓘⁺).

*Step 5: (EX).* Put c = max r on ∂B^a. Then 𝒩_a∩{0 ≤ s < t₁} ⊂ E_c, and E_c is compact. An inextendible causal curve cannot stay in a compact set. So each generator exists at t₁ and a little beyond, with a uniform amount by compactness of S². Hence t₁ = T.

*Step 6.* Let W_T(K) be the minimum of w(K) and of the numbers in steps 1 and 2, made nonincreasing. The solution of step 4 with t → T attaches a smooth piece of 𝓘⁺ over all of S², with −1 ≤ u < T. On 𝓘⁺, N is the affine generator for the conformal metric. The section metric is constant along N, since μ = −yS = 0 there. So u is a Bondi time up to a fixed factor on each generator. T is arbitrary, and the early normalization does not depend on T or a. This gives completeness in every direction. The generators of 𝒩_a have length ≥ T after C₀⁺ and lie on ∂D⁺(B^a). This is Christodoulou's test, after the change from N to the normalization T−N on Σ. This change is bounded above and below in the Kerr region. ∎

### 3.3 What is used, and how sharp it is
> **Corollary 3.2 [P].** *(EX) is needed only for the generators of the selected fronts: no visible generator of 𝒩_a ends in a set of bounded advanced time.*

> **Corollary 3.3 (alternative) [P from S: II 13.1].** *Let (EX) hold, and fix T. Exactly one of these holds.*
> - *(1) 𝓘⁺ is smooth over all directions up to some time later than T. Then 𝒦(a,T) is bounded as a → 0.*
> - *(2) For each small a there is t ≤ T with a ≥ W_T(𝒦(a,t)). So 𝒦(a,·) grows at least as fast as the inverse function of W_T at a.*

*Proof.* If (2) fails, one a satisfies (R′) for T, and the proof of 3.1 applies. The front extends a little beyond T by step 5, and 𝒦 is continuous there, so the time is later than T. Conversely, let 𝓘⁺ be smooth up to a later time. Extend y inward from 𝓘⁺ as an optical function. The closed band {−1 ≤ u ≤ T, 0 ≤ y ≤ a₁} is then compact with smooth fields. So d₄ is bounded in C^k. ∎

- (1) says: **given (EX), one tensor on far fronts decides smooth completeness.** (R′) is weaker in form than (R). It permits growth, it has no condition on outgoing cones, and it has no condition on focal or crossing points.
- After the fact the conditions are close to equivalent. If (R) gives a 𝓘⁺ that is smooth (persistence of regularity, [I]), then (R′) holds by (1).
- *Rate.* The face transport is polynomial in K. The Cauchy step uses Gronwall's inequality over length T. So I expect W_T(K) ≥ exp(−C_T K^m), and growth of at least a power of log(1/a) in case (2). [I, not computed]
- *Compatibility with [VI].* For b < C the strip up to the last cut is regular, so 𝒦 stays bounded. But the fronts end at the Cauchy horizon, and (EX) fails. So step 5 cannot be omitted.

---

## 4. Does (EX) give (R′)?

### 4.1 Focal points: what finite energy gives
- Along a ray, f = √j satisfies f″ = −½|σ̂|²f ([HW] Lemma 6.1). On a front at radius r, a focal point within length T needs ∫|σ̂|²ds of order 1/T. This is an energy of order r²/T per solid angle.
- With total energy ≤ M, heuristically the exceptional directions have solid angle ≤ CMT/r², that is, physical area ≤ CMT. [I] [SW] Theorem 2 claims the weaker bound CM/v before u\*. [R, no referee]
- **Decision.** Finite energy bounds focusing only in measure. It does not exclude an exceptional direction. Energy E inside area ~ET focuses light within length T, with E as small as one likes.
- Such a concentrated beam is a large value of 𝒦. So (R1) is not an independent problem: step 1 derives it from a bound of 𝒦.

### 4.2 Outgoing caustics are not failures of (R)
- A caustic of outgoing wave fronts is a place where outgoing **rays** of a wave meet. The metric stays smooth if the wave has finite frequency.
- (R) concerns the geometry of **incoming** fronts. An incoming ray crosses an outgoing beam once, in a time of the order of the pulse length. It focuses by the amount ½∫|σ̂|²ds ~ E/(area).
- For a fixed pulse, the area grows like r² behind the caustic. So this amount tends to 0 on far fronts.
- Memory is a permanent change O(1/r) of the section shear. In the conformal frame it is a bounded change of a smooth field. It does not violate (R′).
- A failure needs infinitely many pulses, at retarded times with a finite limit, that concentrate at distances that tend to infinity.

### 4.3 Scaling of a concentration near infinity
Let a strong-field region have u-length d, v-length D, and transverse size ℓ. Causality at one scale gives ℓ² ~ dD. In its rest frame it has size ℓ and energy ≥ εℓ. Its boost factor is (D/d)^{1/2} if D ≥ d. So its energy in the frame of the data is ≥ εD. [I]
- So **D ≤ M/ε**: such a region occupies a bounded range of advanced time, although it lies at v → ∞.
- So energy does not exclude it. It says that the concentration forms and ends within a bounded range of advanced time.
- *Linear focusing cannot produce it under (EX).* Let pulses with lengths d_j → 0 pass a bounded region where the field is smooth through the limit time. Their energies E_j are then O(d_j^N) for each N. But D_j ≤ E_j/ε, so D_j ≪ d_j, against D_j ≥ d_j. [I]
- So the concentration must come from nonlinear transfer to short lengths between a front at bounded advanced time and infinity. The data on that front are smooth.

### 4.4 Induction in retarded time
1. Assume a smooth 𝓘⁺ for u < t₁. By (EX), for each fixed a the front 𝒩_a continues to t₁ and a little beyond, unless it has a focal or crossing point there.
2. So the fields are smooth on each region {y ≥ a}, up to and beyond t₁. The bound depends on a.
3. Propagate outward from 𝒩_a. Theorem 13.1 gives the solution on a − w < y ≤ a, with w = W_T(𝒦(a,t₁)). The induction closes if w > a for one a.
4. In differential form, the best general estimate is −d𝒦/dy ≤ 𝒫(𝒦) for a fixed function 𝒫, with loss of derivatives ignored. Its solutions can be finite for all y > 0 and blow up exactly at y = 0. So this estimate alone does not close.

> **Missing estimate (E).** *For vacuum developments in X_R with (EX), for each T: liminf_{a→0} a/W_T(𝒦(a,T)) < 1.*

(E) is (R′) in the limit form. It follows from any bound of y⁻¹α̲ in C^k on one sequence of far fronts. It is a large-data bound without smallness, uniform up to the last time.

### 4.5 Known results, compared
| source | gives | gap for (E) |
|---|---|---|
| Li–Zhu 1406.0048 [C] | extension by ε from one cone | needs the norm on the cones near the last time |
| [II] 13.1 [S] | the same from the front alone | needs 𝒦 on the front |
| [II] 14.1 [S] | uniform strip near a reference | needs a reference that is regular through the cut |
| Hilditch–Valiente Kroon–Zhao 2104.14948 [C, abstract] | local piece of 𝓘⁺ from regular conformal data | the same gap |
| Hintz–Vasy 1711.00195 [C, abstract] | global solution, expansions at 𝓘⁺, and the mass loss formula | near Minkowski data |
| Christodoulou–Klainerman, Klainerman–Nicolò, Caciotta–Nicolò [not opened; Caciotta–Nicolò through the text of Li–Zhu] | uniform decay without peeling | small data, or the far exterior before a fixed early time |
| Klainerman–Rodnianski–Szeftel 1204.1767 [C, abstract] | time of existence from the L² norm of curvature and a volume radius | the abstract says that the result is not optimal for scaling. Boosted regions have unbounded L² curvature, and energy does not control it |
| Kehrberger 2105.08079 [C, abstract] | logarithms at 𝓘⁺ caused by infalling matter from past infinity | excluded by the exact Kerr end. Logarithms are also not a breakdown |
| Bondi mass loss with positivity | ∫∫|news|² ≤ CM | one derivative level below the critical norm, and no pointwise bound |

**Answer to the main question: open.** The gap is the usual one between conserved energy and scaling. The region near infinity does not remove it, because boosts map small regions near 𝓘⁺ to regions of unit size.

---

## 5. Search for a counterexample

### 5.1 Linear theory: the exact exterior is necessary
> **Example 5.1 [P].** *There is a smooth solution φ of □φ = 0 on all of ℝ⁴ whose radiation field is smooth for u < 0 and has unbounded derivative as (u,ω) → (0,ω₀).*

*Proof.* Put G(u,ω) = Σ_j a_j χ((u−u_j)/d_j) ψ(|ω−ω₀|/ε_j), with u_j ↑ 0, disjoint u-supports, a_j → ∞, and χ, ψ cutoffs. Choose ε_j so small that a_j d_j^{−n} ε_j² is summable for each n. Let φ(t,x) = ∫_{S²}G(t−x·ω,ω)dω. Each (t,x)-derivative of order n of the j-th term is ≤ C_n a_jd_j^{−n}ε_j². So φ is smooth on ℝ⁴. By stationary phase at fixed u < 0, ∂_u of the radiation field is a constant multiple of G(u,ω), for angles near ω₀. It is a_j on the j-th pulse. ∎

- All regions of finite advanced time are regular here. So the linear form of (EX) does not imply the linear form of (R).
- The data of φ are not supported in a ball. The pulses have angular frequency/time frequency ~d_j/ε_j → ∞. This ratio is the impact parameter.

> **Lemma 5.2 [P, classical].** *If the data of φ are smooth and supported in a ball B_R, the radiation field is smooth for all u.*

*Proof.* The radiation field is a derivative of the Radon transform of the data, which is smooth. ∎

So in linear theory the exact exterior gives (R). In the nonlinear theory the exact exterior bounds the impact parameter of the radiation that leaves the ball. Scattering in the far zone can change it. This is the place where (E) must be proved.

### 5.2 Matter: a source that accelerates toward infinity
- **Scalar field with a source [P].** Take □φ = ρ. The source is a smooth body of fixed proper size on a worldline that is first at rest and then has uniform acceleration. Each region v ≤ c contains a finite proper time of the body, and φ is smooth there. The worldline reaches 𝓘⁺ at u = 0 in the direction ω₀. The radiation field is q/(γ(1−v cosϑ)) up to the finite size. At ω₀ it is q·e^η, with rapidity η → ∞ as u → 0. So (R) fails at a finite time in one direction, with a static field outside a ball in the data.
- **Kinnersley photon rocket [I; formula recalled, not opened].** The metric is η+(2m(τ)/r)k⊗k with outgoing null dust. Nonnegative energy flux requires −ṁ ≥ 3ma, where a is the acceleration. At equality m = m₀e^{−3η}. The mass aspect m/(γ(1−v cosϑ))³ at ω₀ is exactly m₀ for all u < 0. For u > 0 it tends to 0 as ω → ω₀.
- So the rescaled Weyl tensor has no continuous extension to the point (u,ω) = (0,ω₀), and its angular derivatives are unbounded. Each region of finite advanced time is regular, if the source is replaced by a regular body. I did not construct that body with an energy condition.
- So the null energy condition outside the body, exact Schwarzschild data outside a ball, and regularity at each finite advanced time do not give (R) in one direction. Christodoulou's test for lengths is not refuted by this example.

### 5.3 Vacuum: exact self-similar concentration is impossible
A concentration at the point (u,ω) = (0,ω₀) of 𝓘⁺ that repeats itself is invariant under Φ = (scaling by e^{−κ}) ∘ (boost with rapidity η toward ω₀), κ > 0, η ≥ 0. On the axis Φ maps u to e^{−κ−η}u and v to e^{η−κ}v. So:
- η < κ: the images converge to a point of finite advanced time. This is the usual self-similar collapse, boosted.
- η > κ: the images go to v = ∞ at u → 0. This is the scenario that (EX) permits.

> **Proposition 5.3 [P].** *Let the news for u < 0 be continuous, not zero in the forward hemisphere around ω₀, and invariant under Φ. If its total energy is finite, then η < κ.*

*Proof.* Let P be a fundamental domain of Φ, and let E₀ > 0 be the energy radiated in P into the forward hemisphere. The news has dimension zero. So scaling multiplies energies by e^{−κ}. Under the boost, energy radiated at angle ϑ′ in the moving frame is multiplied by γ(1+v cosϑ′) ≥ γ ≥ ½e^{nη}, for cosϑ′ ≥ 0 and the n-th image. So the n-th image radiates at least ½e^{n(η−κ)}E₀. The images are disjoint and |news|² ≥ 0. The sum is finite only if η < κ. ∎

**Consequences.**
- Positive Bondi mass and the mass loss formula give finite total flux. So **no exactly self-similar vacuum profile, discrete or continuous, can concentrate at infinity under (EX)**, if it radiates forward. In particular a boosted sequence of copies of the profile of external Paper V cannot do it.
- The borderline rocket with exactly collimated backward emission needs news that vanishes in the forward hemisphere.
- This does not exclude profiles whose radiated fraction per step tends to 0. Then the number of light-crossing times per step tends to infinity. In vacuum that needs long-lived objects with almost no radiation. Black holes are such objects, but their horizon area does not decrease. So they cannot lose mass at the needed rate. [I]
- It does not exclude a concentration without self-similarity.

### 5.4 Other attempts
| attempt | outcome |
|---|---|
| incoming radiation from past null infinity | excluded by the Kerr exterior |
| infinitely many small black holes at (u_j,v_j), u_j ↑ u\*, v_j → ∞ | compatible with (EX) and with Σ energy ≤ M. It needs 𝒦 → ∞ by nonlinear transfer. Not excluded, no construction |
| one black hole that reaches 𝓘⁺ at finite u | needs unbounded boost at nondecreasing horizon area. Excluded if each component satisfies a mass–area inequality with momentum. [I, R: SW 5.3] |
| C-metric (accelerated black holes) | reaches 𝓘⁺ at finite points, but it needs conical singularities, and it is not a development of data in X_R. [I] |
| infinite memory | excluded for each T by finite flux: |∫ news du|² ≤ T∫|news|²du in L² of the sphere |
| [VI], all phases | (EX) fails, or 𝓘⁺ is complete [S] |

**No vacuum counterexample found.** Cases 2 and "no self-similarity" stay open.

---

## 6. Cause 2 of Corollary 5.4

Cause 2: (H1) holds, and the light of a visible singular end λ reaches the horizon only at advanced times that tend to infinity, or never.

> **Example 6.1 (no field equation) [P].** *There is a globally hyperbolic, asymptotically flat Lorentzian manifold with a black region in which (H1) holds, (EX) fails, and a visible end λ never sends a signal to the horizon.*

*Construction.*
1. In Minkowski space take a worldline Γ that is at rest at x = 1/α for t ≤ 0, and has uniform acceleration α in the direction x for t ≥ 0. It stays in {t < x}.
2. In a tube of fixed proper radius < 1/(2α) around Γ replace the metric. Insert a small spherical collapse, and after it a Schwarzschild region with fixed mass ≪ 1/α. Blend it with the flat metric in the outer half of the tube. Do the blending so that the light cones stay in {t < x}. Matter and energy conditions are not prescribed.
3. Remove J⁺(e), where e = (1,0,0,0). Put M = the complement. M is a past set in a globally hyperbolic spacetime. So it is globally hyperbolic, and a slice Σ in the past of e is a Cauchy hypersurface.

*Properties.*
- J⁺(e) ⊂ {t−x ≥ 1}. So it does not meet the tube. The horizon H around Γ is unchanged.
- The advanced time ρ tends to infinity along the tube. So H∩{ρ ≤ c} is a compact part of H, and (H1) holds.
- Let λ run to e inside {t > x}. It has compact trace. It is visible before the cut that J⁺(e) makes at 𝓘⁺. So (EX) fails.
- J⁻(tube) ⊂ {t < x}: in the flat part {t ≥ x} is a future set. So λ finally lies outside J⁻(H). ∎

**What the example needs.** The horizon has its own acceleration horizon, and the visible end lies behind it. The black hole reaches null infinity at finite retarded time, in one direction.

> **Proposition 6.2 [P].** *In cause 2, for each large c a focal or crossing point of C_c lies on H.*

*Proof.* As in [TC] 3.4, F∩Σ is bounded. If the claim is false, [TC] Theorem 3.4 (b) holds for some large c with ρ ≤ c on λ. Then λ enters the black region, a contradiction. ∎

**In vacuum: open.** No proof and no example.
- *Conditional exclusion [I].* Let each late horizon component satisfy E² ≥ P²+c·Area. The area does not decrease, and E ≤ M. So the speed stays below a constant < 1. Then the black hole has no acceleration horizon, and light from each visible event reaches it at a finite advanced time. For a limit of events going to λ, one also needs this advanced time to stay bounded.
- The missing step is the inequality for one horizon component in a dynamical spacetime, together with a position estimate. The matter example shows that causal theory with (H1) alone cannot give the result.
- I do not have an example with the dominant energy condition.

---

## 7. Strongest resulting statements

> **Statement A (claimed).** *For data in X_R: (EX) and (R′) imply that 𝓘⁺ is smooth and complete in every direction (Theorem 3.1).*

> **Statement B (claimed).** *For data in X_R with (EX): 𝓘⁺ is smooth and complete in all directions if and only if the function a ↦ 𝒦(a,T) is bounded as a → 0, for each T. If it is unbounded for some T, it has at least the growth of Corollary 3.3.*

> **Statement C (open).** *(EX) implies (E). With A this would be: no visible singular end at finite advanced time implies complete null infinity.*

**Updated causes of incompleteness.** In Corollary 5.4 of [HW] cause 3 becomes: on **every** far front, before one fixed time T, ‖y⁻¹α̲‖_{C^k} exceeds the rate of Corollary 3.3. "The front focuses" is no longer a separate cause.

**Next steps.**
1. A referee for Lemma 2.1 and for Theorem 3.1, steps 3 and 4.
2. A version of W_T that uses a scale-invariant local norm, so that (E) becomes a condition on patches. Then the bound D ≤ M/ε of 4.3 can be tested as a theorem.
3. The model problem: a semilinear wave equation with null structure, compactly supported data, and regularity at each finite advanced time. Is the radiation field regular? I did not search for this problem.

---

## 8. Weak points for a referee

1. *Lemma 2.1.* It adapts the proof of 13.1 to a face that crosses y = 0. The N-transported fields on the extension are not determined by a physical solution. I use only that the forced Cauchy problem needs jets of the symmetric system, not the constraint equations.
2. *Step 2* uses [II] Lemma 13.2 on the incoming face with F = 0 and b = 0. The transport there is the physical one, as long as the front is immersed.
3. *Step 3.* The case of a crossing with equal parameters on both sheets is included. The argument needs the least parameter over all crossing pairs, and negative expansion of the sections of both sheets at s = −1. The latter holds for small a in Kerr.
4. *Step 4.* The gluing of the rectangle to M is the standard argument for maximal developments. It is not written in detail.
5. *Setting 3.1.* Smoothness of y and h up to 𝓘⁺ in the exact Kerr region, also for a boosted slice, is used as known.
6. *Order k.* k is large and is not computed. So (E) asks for many derivatives.
7. *Section 4.3* is scaling, not proof. *Section 5.2* (rocket) uses recalled formulas.
8. *Proposition 5.3* assumes exact invariance of the news on all of u < 0. It needs the mass loss formula and positivity of the Bondi mass up to the last time.
9. *Example 6.1.* The blending in step 2 is described, not computed.

## 9. Sources and search record

- **Opened:** Li–Zhu 1406.0048, TeX source: Main Theorem, norms, structure of the proof, canonical foliation, and last section. [II]: Sections 12 and 13 in full, and the statement of 14.1. Abstracts: 1204.1767, 1711.00195, 2104.14948, 2105.08079. Internal reports: [HW], [M1], and [SW] in full, [TC] Section 3, [EC] Sections 1 to 3.
- **Not opened:** Kinnersley, Christodoulou–Klainerman, Klainerman–Nicolò, Caciotta–Nicolò, external Papers V and VI (used through internal reports).
- **Search (2027-01-01):** one web query on breakdown criteria at null infinity, and three arXiv queries (two on photon rockets, one on characteristic problems; the last returned no result). No breakdown criterion at 𝓘⁺ of the form of Corollary 3.3 was found. Coverage is weak. **No novelty claim.**
- **Checks:** a small script tested the sign χ_L(W) = χ_L(S₁)+Hess f, the bound of step 1 in 27 cases (largest ratio 1.34, bound 2), and the two limits of the mass aspect. The script and all downloads were deleted.
