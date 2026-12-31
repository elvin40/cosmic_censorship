# S1° in vacuum: what a finite Λ° requires (2026-12-31)

One author (AI), no second reader. Script: `s1_weak/checks.py`, `checks.log`.
Levels: **PROVED** (here, from named theorems); **CITED** (published, identifier); **OUTLINE**; **HEURISTIC**; **OPEN**.
[V] = S1_VACUUM.md, [W] = FULL_WCC_REDUCTION.md, [R] = REVIEW_WCC_REDUCTIONS.md, [S] = S1_SCRI.md, [C] = S1_CONFORMAL.md. TIP = terminal indecomposable past set.

**Definitions of completeness used here** (the results depend on the choice, so each statement names one):
- **Λ** ([W] 1.2, Christodoulou 1999): one domain B ⊃ B_R for each length; a generator counts until it leaves ∂D⁺(B).
- **Λ°** ([V] 7.1): the same domains; the whole affine lifetime counts. Λ ≤ Λ°.
- **Λ°_sph**: as Λ°, but B only a coordinate ball. This, and not Λ°, is version 1.2.2 of [R], which uses the fixed spheres of one cone. Λ°_sph ≤ Λ°.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | Theorem 5 of [V] holds, for Λ° and for Λ°_sph. Proposition 6 holds as a dichotomy, but its interpretation in [V] 7.3–7.5 has four errors (Section 2) | PROVED |
| 0.2 | **Theorem 1.** If null infinity is lost by retarded time U only in directions that lie in one hemisphere, then Λ ≥ U. So Λ and Λ° do not see such a loss at all | PROVED (Section 3) |
| 0.3 | **Corollary.** Λ°(x) < ∞ requires loss of null infinity in at least four directions that are not in one closed hemisphere, within bounded retarded time | PROVED |
| 0.4 | The photon rocket has Λ = Λ° = ∞. A single rocket that drops collapsing clumps is also harmless for Λ°. So [V] 7.5 is not a counterexample to S1° | first: PROVED from 0.2; second: PROVED if its loss is only at one direction |
| 0.5 | **Theorem 2 (energy on finite cones up to u\*).** Outside a set of directions of solid angle ≤ CM/v, the energy through each generator of T_v up to u\* is bounded by an integrable density with total ≤ CM. C does not depend on v or on the distance to u\* | PROVED from two cited theorems (Section 4) |
| 0.6 | **Corollary.** If ‖∇^kΞ‖_{L²}(T_v) ≤ c·v^{k/2} for one k ≥ 2, the full energy is ≤ CM. So the energy assumption (Lemma E of [V]) can be removed: S1 fails only if ‖∇^kΞ‖ ≥ c·v^{k/2} on all late cones, for every k ≥ 5 | first: PROVED; second: OUTLINE (uses Theorem 2 of [S]) |
| 0.7 | Hidden ends far out lie only near the lost directions (Prop. 4). No lower bound for the size of a late black hole is available | PROVED; OPEN |
| 0.8 | An incomplete ray that runs to infinity must gain energy faster than linearly in the distance travelled (Prop. 5). The shear bound "≤ 8" of [V] cannot give this | PROVED |

**(i): does not close. (ii): does not close. S1°: does not close.** S1° for Λ° is reduced to one estimate, (N) in Section 7.

**Implication:** for the working definition Λ°, the open case is much smaller than before. The reason is partly a weakness of the definition: Λ° = ∞ is compatible with the loss of null infinity in a whole open hemisphere.
**Verdict: mixed.** Good: 0.2, 0.3, 0.5, 0.6. Bad: neither case is excluded, and the definition is weaker than the project assumed. A decision is needed (Section 7.4).

---

## 1. Prior work

| channel | result |
|---|---|
| Szabados, Living Rev. Relativity 2009-4, Sections 8.1.3, 8.2.3 (text read) | the monotone spinor energy on ingoing null hypersurfaces and its positivity. Used in Section 4 |
| Rodnianski–Shlapentokh-Rothman 1912.08478, Definition 1.1 (read) | "does not posses a complete future null infinity if there exists a constant A > 0, a sequence {v_i} with v_i → ∞, and a sequence {p_i} with p_i ∈ S_{v_i}, such that [the null geodesic] has affine length less than A". Here fixed spheres are used, so loss in one direction counts |
| Chruściel–Mazzeo gr-qc/0210103 (abstract, search extract) | outermost apparent horizons with several components, small data; finitely many, present at the initial time. Nothing on infinitely many late black holes |
| Shen–Wan 2506.16117 (search extract, and TRAPPED_TO_SCRI) | several black holes from Cauchy data, given weak censorship |
| finiteness of horizon components at late times: web (2 queries), arXiv (4 queries) | no theorem found; it is part of the final state conjecture |
| choice of the domain B in Christodoulou's definition: web (1) | no discussion found |
| Zenodo (1 query worked, one failed), GitHub (issues, repositories), one web query naming Physics Commons and Hexagon | nothing relevant by title. Physics Commons and Hexagon were not opened |

Weak coverage. **No novelty claim**, also not for Theorem 1.

Statement used in Section 4 (Szabados, p. 75–77), quoted: "A similar monotonicity property ('mass-loss') can be proven on ingoing null hypersurfaces, but then the propagation equations … should be replaced by þ′λ₁ = 0 and … ðλ₁+ρ′λ₀ = 0." Positivity: "if 𝒮 is the boundary of some compact spacelike hypersurface Σ on which the dominant energy condition holds … the antiholomorphic energy-momentum is future pointing and nonspacelike if ρ′ ≥ 0", and "Dougan and Mason used only the … Δ⁻λ = 0 half of the 'propagation law' in their positivity proof."

---

## 2. Independent check of [V], Theorem 5 and Proposition 6

**2.1 Theorem 5: holds.**
- *Openness.* L_B(x₀) > A′ gives compact segments of length A′. Cauchy stability and transversality at C₀⁺ give length > A for near data. Holds. The proof of Theorem A must use the repair of [R] 2.3 (arctan Λ°_{R′}) and local B₀ ([R] 2.4).
- *u\* ≤ Λ°.* (R4) of [W] gives ℓ_B ≥ u₁ − o(1) for B = B_c, u₁ < u\*, and ℓ_B ≤ L_B. Holds. The B_c are nearly round, so u\* ≤ Λ°_sph also holds if B may be the B_c.
- *Proposition 3.2 of [W].* It uses only a regular segment W(u₁), Raychaudhuri, and completeness of rays that stay in J⁻(W). No definition of completeness enters. Holds.
- *Visible* means P ⊂ 𝓘(x) = ∪_{u₁<u\*}I⁻(W(u₁)), with segments regular in **all** directions. This is consistent between S1°, S\*, and Proposition 3.2.
- With Λ° the statement S\* covers TIPs up to min(u\*, Λ°(x)+δ), which is more than with Λ.

**2.2 Proposition 6: holds, and the dichotomy (trace closure compact or not) is exhaustive.** Its proof gives more than [V] states: for each j there is R_j such that **every** B ⊃ B_{R_j} has a ray of length ≤ A+1/j. ("L_B ≤ A" in the proof must be A+1/j.) Section 3 uses this.

**2.3 Discrepancies in the interpretation.**
1. *Infinitely many different P_j are not infinitely many black holes.* One black hole has a continuum of singular TIPs. A single hidden region that reaches null infinity at finite retarded time also gives case (i). So (i) = (i-a) infinitely many hidden regions, or (i-b) one hidden region that runs to infinity. [V] 7.3 is correct for TIPs, not for black holes.
2. *Case (ii) is not only "rays that run to infinity".* A ray that ends on a Cauchy horizon inside a rotating black hole can have a noncompact trace. So (ii) = (ii-a) such rays inside black holes, or (ii-b) rays that stay in the exterior strip.
3. *Definition.* Λ° is not version 1.2.2 of [R], because B is free. The two differ (Section 3).
4. *[V] 7.5 (rocket with clumps)* is not a counterexample to S1° with Λ° (3.6).

---

## 3. The freedom of B: loss in a hemisphere is harmless

**3.1 Directional lifetime.** Normalize u so that u ≈ (t−r)/2 near spatial infinity and u = 0 on C₀⁺. This is the affine normalization T−N for radial incoming rays. For open O ⊂ S² a *regular segment over O up to U* is a part W = {v ≥ V, u ≤ U, ω ∈ O} of J⁺(H), early part included, with |g−η|, |∂g|, |∂²g| ≤ C/r in asymptotically Minkowskian coordinates. (Radiation has this order.)
 u\*(ω) := sup{U : there is a regular segment up to U over a neighborhood of ω}, Z_U := {ω : u\*(ω) ≤ U}.
Z_U is closed and grows with U. For U < u\* it is empty.

**(ℋ)** *A closed set Z ⊂ S² satisfies (ℋ) if for some unit vectors e ⊥ e₂: ω·e ≤ 0 on Z, and e₂, −e₂ ∉ Z.*
Every closed set in an open hemisphere satisfies (ℋ). Every finite set in a closed hemisphere satisfies (ℋ).

> **Theorem 1 [PROVED].** *Let x ∈ X_R. If Z_U satisfies (ℋ), then Λ(x) ≥ U. So Λ° ≥ Λ ≥ sup{U : Z_U satisfies (ℋ)} ≥ u\*.*

**3.2 Domains and convex bodies.** Let 𝒞 be a smooth, strictly convex body with 0 in its interior and support function ρ(θ). Put B = {sθ : 0 ≤ s ≤ ρ(θ)} (the pedal domain of 𝒞). Let X(θ) = ρθ+∇ρ ∈ ∂𝒞 be the point with normal θ.

> **Lemma 3.1 (Minkowski space) [PROVED].** *The inward null normal from ρθ ∈ ∂B, normalized T−N, meets the cone t = |x| at x = ½X(θ), after affine length ½|X(θ)|. There du/ds = cos²α, where α is the angle between X(θ) and θ. No generator leaves ∂D⁺(B) before or at the cone.*

*Proof.* The outward normal of ∂B at ρθ is ν ∝ θ − ∇ρ/ρ. The identity |½X − ρθ|² = ¼|X|² follows from X·θ = ρ. Also ½X − ρθ = −½(ρθ − ∇ρ) ∥ −ν. So the ray is at ½X at time ½|X|. The angle between ν and X is 2α, and the spatial direction of the ray is k = −ν. So for u = ½(t−r), du/ds = ½(1−k·x̂) = ½(1+cos 2α) = cos²α. No earlier crossing: |½X−ρ(θ′)θ′| ≥ ½|X| for all θ′ is equivalent to ρ(θ′) ≥ θ′·X, which is the definition of the support function. Strict convexity gives strict inequality for θ′ ≠ θ. ∎ (`checks.py`, part 1.)

So a ray that meets the cone obliquely stays longer near it: its affine length per unit of u is **1/cos²α**.

> **Lemma 3.2 (the body) [PROVED].** *Let Z satisfy (ℋ) and K ≥ 1. There is a smooth strictly convex body 𝒞 with 0 in its interior such that cos²α ≤ 2/(1+K²) at each X ∈ ∂𝒞 with direction in a neighborhood of Z.*

*Proof.* Let e₁ = the third axis. In the plane (e₁,e) take the arc r = e^{Kφ}, −π−ε ≤ φ ≤ ε, φ the angle from e₁ toward e. It contains all directions of the closed lower half plane. Its tangent makes the angle ψ = arctan(1/K) with the radius. For ε ≤ ψ/2 the arc and its chord bound a convex region D, and the chord passes above 0, so 0 ∈ int D. Let 𝒞₀ = D×[−L,L]e₂. Z is compact and does not contain ±e₂, so for large L the directions near Z meet ∂𝒞₀ only in arc×(−L,L). There the normal θ lies in the plane, and θ·ω ≤ θ·x̂_D = (1+K²)^{−1/2}. Smooth strictly convex bodies converge to 𝒞₀, and their normals converge at C¹ points. ∎

**3.3 Proof of Theorem 1.** Let U′ < U and choose u₁ > 0 with [0,u₁] in the region where x is exactly Kerr. Choose K with u₁(1+K²)/2 > U. Take 𝒞 from Lemma 3.2 for Z_U, and B_c = the pedal domain of c𝒞, c → ∞.
1. *Up to u₁.* Scale lengths by c. In Kerr the metric tends to Minkowski space in C^k at distance ≥ ε from the origin. The cones u = const, 0 ≤ u ≤ u₁, tend to one light cone, since M log c/c → 0. So the rays reach this region at the position c·½X(θ)+o(c) and with the angles of Lemma 3.1 up to o(1). All of this is uniform in θ.
2. *Directions near Z_U.* These rays have affine length ≥ u₁(1+K²)/2 − o(1) > U′ before u = u₁.
3. *Other directions.* They form a compact set Q ⊂ S²∖Z_U. Finitely many regular segments up to U cover a neighborhood of Q. Along a ray |k̇| ≤ C|k|²/r with r ≥ εc. So on an affine interval of length ≤ 2U, k changes by O(1/c), and ω changes by O(1/c). Since du/ds ≤ 1+o(1), the ray lives at least for affine length U′ after C₀⁺.
4. *Generators stay on ∂D⁺(B_c).* Focal and crossing points of the rays have distance ≥ η(𝒞)·c after the cone in the scaled flat picture. The perturbation is C¹-small in units of c, by step 3 and the linearized equation (|Riem| = O(1/r) in a segment, Jacobi fields over length 2U change by O(1/c) relative). So no such point occurs in length U′ ≪ c.
So ℓ_{B_c} ≥ U′ for all large c, and Λ ≥ U′. ∎

**3.4 The condition is nearly sharp.**
> **Lemma 3.3 [PROVED, Minkowski space].** *Let B be any smooth domain that contains 0, z₀ ∈ ∂B a nearest point to 0, θ₀ = z₀/|z₀|. For each ω with ω·θ₀ > 0 there is an inward null normal of ∂B that meets the cone in the direction ω with cos α ≥ ω·θ₀.*
*Proof.* Let s be minimal such that the sphere |z−sω| = s touches ∂B, at z. The normal ray from z reaches sω at time s. And cos α = z·ω/|z| = |z|/(2s). By minimality s ≤ |z₀|²/(2z₀·ω) = |z₀|/(2θ₀·ω), and |z| ≥ |z₀|. ∎
So if Z is not contained in a closed hemisphere, min_θ max_{ω∈Z}θ·ω > 0, and **every** B has a ray that enters u > 0 in a direction of Z with bounded obliqueness. If all such rays are short, Λ° < ∞. Not decided: Z in a closed hemisphere that meets every antipodal pair of its boundary circle.

**3.5 Corollary [PROVED].** *If Λ°(x) < ∞ (or Λ(x) < ∞), then for each U > Λ°(x) the set Z_U violates (ℋ). It contains at least four directions.*
*Proof.* Three points always lie in a closed hemisphere. A finite set there satisfies (ℋ). ∎

**3.6 Matter examples.**
- *Photon rocket.* For ω ≠ ω₀ the retarded time of the body in the direction ω is ∫(γ−(γ²−1)^{1/2}cosϑ)dτ = ∞. For bounded τ the metric is η+(2M/r)k⊗k with M smooth. So Z_U ⊂ {ω₀}, and **Λ = Λ° = ∞ [PROVED].** This replaces the outline in [V] 7.4 and decides the open point in [S] 4.6.
- *Rocket with collapsing clumps.* If all clumps are emitted toward ω₀, then again Z_U ⊂ {ω₀} and Λ° = ∞. A counterexample to S1° for matter now needs at least four such rockets, for example in tetrahedral directions [HEURISTIC].

---

## 4. Energy on finite cones up to u\*

**4.1 Setting.** T_v as in [W] 8.1, sections S_u, u = affine parameter with rate 1. It starts at S_{u₁} in the Kerr region. On u < u\* there are no focal or crossing points, since T_v lies in ∂D⁺(B). Along each generator let
- a² = area element per solid angle ω (a = v at u₁), p = −a′ ≥ 0, p(u₁) = 1+O(M/v);
- σ = shear in a parallel frame, 2|σ|² = |χ̲̂|². Raychaudhuri: p′ = a|σ|². So p increases;
- J = (α,β): the linear map of the congruence, z ↦ αz+βz̄, with
 (4.1) α′ = −(p/a)α − σβ̄, β′ = −(p/a)β − σᾱ, |α|²−|β|² = a², β(u₁) = O(M).
- *density* f(ω) := ∫_{u₁}^{u₂}|β′|²p^{−2}du, *energy* F(ω) := ∫_{u₁}^{u₂}a²|σ|²du (this is ½∫|Ξ|²du).

> **Theorem 2 [PROVED from the cited monotonicity and positivity].** *There are C, v₀, which depend on the Kerr parameters and u₁, u\*, such that for all v ≥ v₀ and u₂ < u\*:*
> *(a) ∫_{S²}f dω ≤ CM. (b) If f(ω) ≤ v/50, then p ≤ 2 up to u₂ and F(ω) ≤ 9f(ω)+C/v. (c) The set where f > v/50 has solid angle ≤ CM/v.*

*Proof of (a).* Let ψ = λ₁ be a spinor component with þ′ψ = 0, and φ = λ₀ := −ðψ/ρ′, ρ′ = p/a > 0. Put I(u) = ∮(ρ′|φ|²+ρ|ψ|²).
1. *Flux:* I′ = −∮|𝒮|², 𝒮 = ð′ψ+σ′φ. This is the "mass-loss" statement quoted in Section 1. I re-derived it: þ′φ = −(σ̄′/ρ′)𝒮−τψ; insert the equations for þ′ρ, þ′ρ′ and the commutator [ð,ð′]ψ; all τ- and Ψ₂-terms cancel.
2. *Positivity:* I(u₂) ≥ 0, by Dougan–Mason. S_{u₂} is an acausal sphere, so it bounds a compact region of a Cauchy hypersurface. ρ′ > 0 holds. Vacuum has no source. This region is regular also if black holes are inside it, since it lies in M.
3. *Start:* take for ψ the two components ψ₁,ψ₂ of constant spinors, |ψ₁|²+|ψ₂|² = 1. In flat space I = 0, and each term has size v. The Kerr correction is O(M/v) relative. So I₁+I₂ ≤ CM at u₁. Hence ∫∮(|𝒮₁|²+|𝒮₂|²)dμdu ≤ CM for all u₂ < u\*.
4. *Pointwise form.* ζ = ψ₂/ψ₁ is constant along generators, so it is the stereographic coordinate ω. Let 𝒟 = ψ₁φ₂−ψ₂φ₁. Then ðζ·ψ₁² = −ρ′𝒟 and ð′ζ·ψ₁² = ψ₁ð′ψ₂−ψ₂ð′ψ₁. The area element gives |ρ′𝒟|²(1−|μ|²) = a^{−2}, with μ = ð′ζ/ðζ the distortion, |μ| = |β/α|. So |𝒟| = |α|/(ap). And ψ₁𝒮₂−ψ₂𝒮₁ = 𝒟(σ′−ρ′μ), whose modulus is |β′|/(ap) by (4.1). By Cauchy–Schwarz |β′|²/p² ≤ a²(|𝒮₁|²+|𝒮₂|²). Integrate. (The initial distortion O(M/v) changes only C.) ∎

*Proof of (b), (c).* While p ≤ 2: a ≥ v−2(u\*−u₁) ≥ v/2, and |β| ≤ CM+2((u₂−u₁)f)^{1/2}. From (4.1), a|σ| ≤ |α||σ| ≤ |β′|+(p/a)|β|. So F ≤ 2·4f+C(1+f)/v² ≤ 9f+C/v. And p−p(u₁) = ∫a|σ|² ≤ (2/v)F ≤ 18f/v+o(1) < ½. So p ≤ 2 persists. (c) is Chebyshev. ∎ (`checks.py`, part 3: 56 random generators with p ≤ 2 had F/f ≤ 1.78; the 64 others had f ≥ 0.51v.)

**4.2 Meaning.**
- The two limits v → ∞ and u₂ → u\* no longer interfere outside solid angle CM/v. That area, ~Mv, is the area where a mass M focuses light within distance v. So the exceptional set is natural.
- On the exceptional set only the bound of [V] Proposition 1 is known: F ≤ Cv²/d on the first half of an interval of length d. So the total energy there is ≤ CMv/d. Hence "∫F ≤ E on all late cones" is **not** proved without a further assumption.

> **Corollary 4.1 [PROVED].** *For k ≥ 2 there is c = c(M,k) > 0: if ‖∇^k_ωΞ‖_{L²([u₁,u\*)×S²)}(T_v) ≤ c·v^{k/2} and v is large, then p ≤ 2 everywhere up to u\*, and ∫F dω ≤ CM.*

*Proof.* Let u₂ be maximal with p ≤ 2 on [u₁,u₂]. Then all metrics are comparable to v² times the round metric. By (a), (b), |Ξ|_{L²_u} ≤ L off a set of measure ≤ CM/L². Take L² = κv with κ small, and discs of radius r₀ = C′(M/κv)^{1/2}, so that the bound L holds on half of each disc. Subtract a polynomial P of degree < k with values in L²_u: |Ξ−P| ≤ Cr₀^{k−1}‖∇^kΞ‖ ≤ C(M,κ)·c·v^{1/2} on the disc. So |P| ≤ 2L on a part of definite proportion, hence |P| ≤ C_kL on the disc. For κ, then c small, F ≤ v/200 everywhere. Then p ≤ 3/2, and u₂ = u\*. Now use (b). ∎

> **Corollary 4.2 [OUTLINE, from Theorem 2 of [S]].** *x ∈ X_R, u\* < ∞, no visible TIP with compact trace. Then for each k ≥ 5 and u₁ as above, ‖∇^kΞ‖_{L²}(T_v) ≥ c·v^{k/2} for all large v.*
So Lemma E of [V] is no longer an assumption. The price is the exponent k/2 instead of 3k/5. For k = 5 the energy alternative in (3.1) of [S] is not needed.

---

## 5. Case (i): hidden ends far out

**5.1 The exterior [PROVED for X_R; CITED for slow decay].** Enlarge the core so that D⁺(H∖B_{R′}) is a regular exterior Kerr region. It has no trapped surface, and an incoming ray from far out leaves it only by entering J⁺(B_{R′}). For data with g−δ = o(1) small in weighted norms, Shen 2405.00735 gives the same. So every hidden end lies in J⁺(core). The mean-convex barrier argument of the task gives no more than this.

**5.2 Directional version of the hiding theorem.**
> **Proposition 4 [PROVED].** *Let W be a regular segment over O up to U, O′ ⋐ O. If V′ is large: (a) an outer trapped enclosure Ω satisfies Ω∩I⁻(W′) = ∅ for W′ = W∩{ω ∈ O′, v ≥ V′}; (b) no TIP with compact trace closure is contained in I⁻(W′).*
*Proof.* A causal curve in W changes ω by at most C∫(du dv)^{1/2}/r ≤ C(U/V′)^{1/2} in v ≥ V′. So a past curve from W′ cannot leave W through the sides ω ∈ ∂O while v ≥ V″, with V″ ≪ V′ fixed. So a future inextendible curve in J⁻(W′) either enters W through the compact set {v = V″}, or lies in W. With this, the proofs of Lemma 3.1 and Proposition 3.2 of [W] apply without change: the outgoing generators and the incoming generators used there keep ω up to the same small error. ∎
**Consequence.** *For each U and each neighborhood 𝒩 of Z_U there is V such that every outer trapped enclosure that reaches v ≥ V, u ≤ U does so only in directions of 𝒩.* So black holes far out within bounded retarded time are confined to the lost directions. By 3.5 there must be at least four such directions.

**5.3 Is an infinite sequence excluded?** No. What can be said:
- *(i-b) one hidden region that runs to infinity.* Energy ≤ M and nondecreasing horizon area give a bounded Lorentz factor, so it cannot reach null infinity at finite u [HEURISTIC: it needs a mass–area inequality for one component in a dynamical spacetime].
- *(i-a) infinitely many.* Energies m_jγ_j with Σm_jγ_j ≤ M permit m_j → 0. A black hole with u_j < u\* stays in the strip only for v ≲ v_j+4γ_j²(u\*−u_j).
- Small black holes from small energy are possible in vacuum: Christodoulou 0805.3880; An–Luk 1409.6270 (energy m at scale m). So **no lower bound of m_j can follow from energy**. It would have to follow from the finite regularity of the data, propagated to late times at the critical level.
- A black hole of mass m, at v, seen by the strip of length d has size ratio m/(vd)^{1/2}. The concentration needed is far below the angular scale v^{−1/2} of 4.2 if m ≪ v^{1/2}. So 4.2 does not exclude it.

**First failing line:** "the masses of the hidden regions formed at v_j → ∞ have a positive lower bound." **(i): does not close.** It is excluded under the hypothesis that Z_U satisfies (ℋ) for all U.

---

## 6. Case (ii): incomplete rays that run to infinity

**6.1 Why the shear bound is not sufficient.** [V] Proposition 1 assumes that the generator exists on [u₁,u₂] and bounds its shear flux there. Shear moves the first focal point. It does not end the ray, and Λ° ignores focal points. So no shear bound on T_v gives a lower bound for the lifetime.

> **Proposition 5 [PROVED].** *Let T be a unit timelike field, γ a future inextendible null geodesic, E = −g(T,k), ds the affine parameter, dℓ = E ds the length measured by T. Suppose ∫dℓ = ∞. If the affine length is finite, then E/(1+ℓ) is unbounded. In particular γ is complete if ⟨∇_{T+n}T,n⟩ ≥ −1/(1+ℓ) − q(ℓ) with q integrable, k = E(T+n).*
*Proof.* Affine length = ∫dℓ/E. If E ≤ C(1+ℓ), this is ≥ C^{−1}∫dℓ/(1+ℓ) = ∞. And d log E/dℓ = −⟨∇_{T+n}T,n⟩ along a geodesic. ∎

**6.2 Meaning.**
- An incomplete ray that travels an infinite distance must gain, on average, more than a factor 2 of energy for each doubling of the distance, infinitely often. The critical coefficient is the number 1, not a small constant. So a scale-invariant bound with constant < 1 on the deformation of one time field is sufficient.
- In a regular segment log E is bounded ([W], Lemma 3.1), also over O. So by Proposition 4 such a ray must finally stay in directions near Z_U.
- *Not covered:* ∫dℓ < ∞. If the Riemannian metric g+2T⊗T is complete on the region, this cannot occur. In [V]'s rocket both hold.
- *(ii-a)* (a ray that ends on a Cauchy horizon inside a black hole) belongs to case (i-b) for this question: the black hole must reach the ray within bounded affine length from far out.

**First failing line:** a bound E ≤ C(1+ℓ) for rays in directions near Z_U. Bounded total energy does not give it. **(ii): does not close.** Same conditional exclusion as in (i).

---

## 7. Assembly

**7.1 Statements.** Let 𝓘^dir(x) = the union of I⁻(W′) over all directional segments with u ≤ u_ℋ(x), where u_ℋ(x) := sup{U : Z_U satisfies (ℋ)}. So u\* ≤ u_ℋ ≤ Λ ≤ Λ°. TIPs in 𝓘^dir are called *visible in some direction*.

> **(N)** *Vacuum, x ∈ X_R: if u_ℋ(x) < ∞, there is a TIP with compact trace closure that is visible in some direction.*

> **Theorem 3 [PROVED].** *(X1)–(X3), (N), and S\*_dir imply Λ = ∞ (hence Λ° = ∞) on a residual subset of X_R. Here S\*_dir is S\* of [W] for TIPs that are visible in some direction at u < min(u_ℋ, Λ(x)+δ).*
*Proof.* As Theorem B of [W]. If u_ℋ(x′_k) < Λ(x)+δ, (N) gives a TIP Q ⊂ 𝓘^dir(x′_k). It meets an outer trapped enclosure by S\*_dir. Q is covered by the open past sets I⁻(W′), so this contradicts Proposition 4(a). So Λ(x′_k) ≥ u_ℋ(x′_k) ≥ Λ(x)+δ, against Corollary 2.2 of [W]. ∎
This works for Christodoulou's Λ itself. The change to Λ° is not needed for this route.

**7.2 "S1° holds in vacuum".** With "visible" read as "visible in some direction": *S1° holds for x ∈ X_R if (N) holds for x* [PROVED: Λ° < ∞ gives u_ℋ < ∞]. With the narrower notion of [V] a loss that starts after u\* is not covered. Data class: smooth vacuum data on ℝ³ that agree with a slice of some Kerr metric outside B_R.

**7.3 What (N) requires, and the replacement of L1 of TOP_DOWN.md.** L1 ("null infinity is lost through a visible TIP with compact trace") is replaced by (N), needed only for nonmeagre x. If (N) fails, then all of the following hold:
- at least four lost directions, not in a closed hemisphere, each at retarded time ≤ u_ℋ [PROVED];
- all finite cones, in the past of directional segments, are regular [PROVED, as [W] 8.1];
- in each lost direction ω the patch criterion (3.1) of [S] fails to give extension: energy ≥ ε²v or ‖∇⁵Ξ‖ ≥ εd^{−5/2}v³ in patches near ω for all late v [OUTLINE; Theorem 2 of [S] is local in angle]. For the first loss, at u\*, the energy alternative is replaced by 4.2.
**The named estimate:** *no transfer to angular scales ≲ v^{−1/2} on one sequence of late cones, for all directions outside one hemisphere.* It is still the scale-critical bound of ESTABLISHED 5.2.

**Chain for weak censorship (Λ or Λ°):** {(N), S\*_dir} → residual completeness. S\*_dir contains the vertex lemmas L2 to L4 as before.

**7.4 Decision needed.** Λ and Λ° accept a solution in which null infinity is lost at finite retarded time in almost a hemisphere of directions. Observers there see their null infinity end. This is a property of the 1999 wording ("we can find a domain B"), not of vacuum.
- *Keep Λ°:* the statement is Christodoulou's in form, and the open case needs four directions.
- *Use Λ°_sph, or version 1.2.3 of [R] (each direction has rays with lifetimes → ∞ along a sequence of radii):* loss in one direction counts, density still implies genericity, Theorem 5 of [V] still holds for Λ°_sph, and the rocket is again only covered by the outline in [V] 7.4. S1° in this version stays open without the gain of Section 3. Section 4 helps in both versions.
I recommend to state results for both. The per-direction version is closer to the intended meaning.

---

## 8. Three places where an error is most likely

1. **Lemma 3.1 and its use for oblique rays (3.3).** The gain 1/cos²α comes only from the interval 0 ≤ u ≤ u₁ in the exact exterior. Checked: exact flat formula, affine length between two cones = (u₁−u₀)(1+b²/((h−u₁)(h−u₀))) with h = ρcosα_z, b = the impact parameter (own calculation, units t−r halved), and the script (K = 1, 3, 8: length per unit u = 1+K²). C₀⁺ is met transversally, with rate cos²α > 0, for each fixed K. *Holds.* Condition: Christodoulou's text puts no condition on the shape of B. If a reader requires nearly round B, Theorem 1 does not apply.
2. **Theorem 2, sign and use of positivity.** The condition is ρ′ ≥ 0 for the inner surface S_{u₂} (θ̲ < 0), which Raychaudhuri gives; θ > 0 is not needed. Check of the flux by a second route: from (4.1), 𝒟′ = −(σ̄′/ρ′)·𝒟(σ′−ρ′μ) follows both from the spinor equations and from |𝒟| = |α|/(ap) (real case by hand). In flat space with nonround sections β′ = 0, so no false flux. *Holds.* Second reader: O(M) at the start in boosted Kerr frames; smoothness class for Dougan–Mason.
3. **Proposition 4 and the directional segments.** The proof needs that past curves from W′ do not leave through the sides before v = V″. The bound on the angle needs v ≥ V″ with V″ large, and r ≥ cv. *Holds* for bounded U. The covering in 7.1 needs segments that include the early part u ≤ u₁, which the definition requires.

*Other limits.* 4.2 and one item of 7.3 depend on [S], an outline. Lemma 3.3 is for Minkowski space; its transfer to the converse of Theorem 1 is a remark.

**(i): does not close. (ii): does not close. S1°: does not close; reduced to (N).**

**Plain meaning.** The definition of complete null infinity lets one choose the shape of the initial region. With a suitable shape, light rays avoid any trouble that lies in one half of the sky. So trouble must come from at least four directions around the source. Also, the energy that crosses a far light cone is now bounded up to the last moment, except in a tiny set of directions. It is still not excluded that vacuum gravity makes infinitely many small black holes far out in many directions.
