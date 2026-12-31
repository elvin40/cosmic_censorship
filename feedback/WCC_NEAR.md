# Weak cosmic censorship without symmetry near the round threshold: what can be proved now (2026-12-30)

> **Referee note (2026-12-30, REVIEW_WCC_NEAR.md).** Theorem 1 (new parts): correct with repair — Lemma 1.3 step 4 fails as written (the gauge field does not vanish on the late ball; repair in the review: solve the reduced linear system backward and build the variation of lapse and shift into the definition of the set); part (iv) needs its smallness condition. Theorem 2: correct as literally stated; "every datum that disperses" must read "every datum that reaches a cone of small variation"; Kilgore's slice is not a standard static slice (explicit change of coordinates needed); the open set of large dispersing data is already a published corollary of Luk–Oh and Kilgore. Theorem 3: correct given the cited theorems; add the citation Shen arXiv:2303.12758; the scalar field is nonzero in the exterior before a finite advanced time; the class has infinite dimension and infinite codimension (special data, not open or generic). Theorem 4(a): correct as an implication. Theorem 4(b): GAP — the output of (F) (Luk–Oh norms, r^{−1−γ}) does not meet the hypothesis of the layer form of (S) (r^{−3/2−δ}); item 4.3.2 and the collapse part of Section 5 inherit this.

One author, one session, no second reader. Files: `wcc_near/check.py`, `wcc_near/check.log` (7 seconds; symbolic part and floating-point illustrations).
System: Ric = 2dφ⊗dφ, □φ = 0, massless real φ, Λ = 0 unless stated.

**Labels.** PROVED: the argument is written here, given the inputs named in the statement. OUTLINED: steps are missing, but I name them. CONDITIONAL: also needs a named unproved hypothesis. FORMAL: heuristic. "Quoted" means copied from the arXiv TeX today. I did not referee any cited proof.

"IP" = INTERIOR_PROOF.md, "RN" = REVIEW_NEXT_INTERIOR.md.

## 0. Results

| no. | statement | status |
|---|---|---|
| 0.1 | **Theorem 1.** Asymptotically flat data without symmetry, near any spherical datum that enters the neighborhood of solution 1. The data that keep a solution-1 singularity form a closed set that each line in one fixed direction meets at most once. So it is nowhere dense, shy, and of probability zero for Gaussian noise | PROVED, given RT, IP, and (Y) |
| 0.2 | **Theorem 2.** There is an open set of asymptotically flat data without symmetry that contains every smooth spherical datum that disperses. All its solutions are future geodesically complete with complete null infinity. The sizes tend to zero at the threshold | PROVED, given Luk–Oh and Kilgore. The link to the threshold needs (U) |
| 0.3 | **Theorem 3.** Collapse side. There is an infinite-dimensional class of regular data without symmetry, with nonzero scalar field and no trapped surface at the start, that form a black hole with **complete future null infinity**. The class is open among data with the same inner ball and with φ = 0 outside it. It is **not** open among all data | PROVED, given Klainerman–Szeftel (vacuum) and the Kehle–Unger method |
| 0.4 | **Theorem 4.** One theorem is missing for a truly open set on the collapse side: black hole stability for the Einstein–scalar system on one space-like slice (statement (S), 4.3). Given (S), an open set exists. Given (S) in a second form, also a neighborhood of each spherical collapse datum | CONDITIONAL on (S) |
| 0.5 | (S) was not found in the literature in about 50 queries. I found no step in the vacuum proofs that must fail with a scalar field | search result; the second part is FORMAL |

- 0.6 **No theorem here is weak cosmic censorship for a full neighborhood of threshold data.** Theorem 1 removes one type of singularity. Theorem 2 concerns data that make no singularity. Theorem 3 concerns a thin class.
- 0.7 **Plain meaning.** On the "no black hole" side the answer is known for an open set. On the "black hole" side it is known for a special class of data where the matter falls in completely, and only gravitational waves disturb the outside. The general case waits for one theorem that experts would expect to be true.

---

# 1. Thinness for asymptotically flat data

## 1.1 The base datum: direct construction [PROVED, given RT]
The referee's idea (RN 6.2) is correct. A better choice of free functions removes Birkhoff's theorem from the argument.

Slice metric ds²+r(s)²dσ², second fundamental form k_s ds²+k_T r²dσ² (k = ½𝓛_n g), π = nφ, ′ = d/ds, E = π²+φ′². The constraints are
- (1.1) r″ = (1−r′²)/(2r)+r k_s k_T+½r k_T²−½rE,
- (1.2) k_T′ = (r′/r)(k_s−k_T)−πφ′.

With 2m/r = 1−r′²+r²k_T²:
- (1.3) m′ = ½r²(r′E−2r k_T πφ′).

(All three are checked symbolically, `check.py`, part 1.)

**Lemma 1.1.** *Let r, k_s, k_T, φ, π be the smooth data of solution 1 on a slice, up to s = s₁, where the sphere has r′ > 0 and 1−2m/r > 0. They extend to smooth data on ℝ³ that are exactly the static slice of a Schwarzschild metric (φ constant) outside a compact set, with 1−2m/r > 0 for s ≥ s₁.*
*Proof.* Take φ′, π, k_T as free functions for s > s₁, smooth at s₁. Equation (1.2) gives k_s = k_T+(r/r′)(k_T′+πφ′), if r′ ≠ 0. Insert in (1.1): a second-order equation for r with smooth right side. Let φ′ and π go to zero on [s₁,s₁+ℓ], with bounds that do not depend on ℓ, and k_T on [s₁,s₁+1].
1. On [s₁,s₁+ℓ] the functions r, r′, m change by O(ℓ). So for small ℓ, r′ > 0 and 1−2m/r > 0 there.
2. Afterwards E = 0, so m is constant by (1.3). As long as r does not decrease, r′² = 1−2m/r+r²k_T² ≥ 1−2m/r > 0. So r increases, 1−2m/r increases, and this continues for all s.
3. When k_T = 0, also k_s = 0, and r′² = 1−2m/r. This is the static slice. ∎

- 1.1.1 For solution 1 the hypothesis holds slightly outside the past cone: 1−2m/r ≥ 0.567 on it (IP 6.1.1), and r′ > r·abs(k_T) there because the spheres are not trapped and come from a regular center.
- 1.1.2 φ tends to a constant c. All equations contain only dφ. From here "solution 1" means (g₁,φ₁−c).
- 1.1.3 Numerical illustration (`check.py`, part 2): after the cut-off, m is constant to 10⁻¹³.
- 1.1.4 The slice contains the ball B′ of IP 7.2. The development contains solution 1 up to its past cone, and so the singular point.
- 1.1.5 I do not claim that this datum is a naked singularity seen from infinity. Neko2333OWO and Kuang claim such statements for other data.

**Datum class.** Call a smooth spherical asymptotically flat datum x₀, Schwarzschild outside a ball, a *critical datum of tolerance ε* if its development contains a space-like ball on which the data are ε-close in X^{k+2}(B′) to solution 1 after a constant scaling, a shift of φ, and possibly φ → −φ, in coordinates with V = 0. The datum of Lemma 1.1 has tolerance 0. By Kuang's Theorem 6(c) and Corollary 8 (claimed, not refereed), all spherical threshold data in an open set have this property for every ε > 0.

## 1.2 The space of perturbations
Fix k ≥ 6, s = k+4 (so s = 10 for k = 6), and a decay exponent δ ∈ (−1,−½).
- 𝓜 = set of data (γ,𝐤,φ,π) on ℝ³ with γ−Euclid, φ−c ∈ H^s_δ, 𝐤, π ∈ H^{s−1}_{δ−1}, that satisfy the constraints. (H^s_δ: weighted Sobolev space, functions like r^δ.)

**Lemma 1.2 [PROVED].** *Near x₀, 𝓜 is a smooth Banach manifold with a chart Ψ₀: Z₀ → 𝓜, Z₀ = kernel of the linearized constraint map 𝓛₀, DΨ₀(0) = 1.*
*Proof.* As in IP Lemma 4.1. The variations γ′ = vγ, 𝐤′ = 𝕃W give an elliptic system with principal part (−2Δ, div 𝕃), which is Fredholm on these weighted spaces (δ is not exceptional). So ran 𝓛₀ is closed with finite codimension. Let λ = (ν,X) be a functional that vanishes on ran 𝓛₀. It lies in the dual weighted space, so it is o(1) at infinity in the mean-square sense, and it solves 𝓛₀*λ = 0. By IP 4.2 step 4 this system expresses all second derivatives of λ by λ and ∇λ, with coefficients O(r^{−3}) and O(r^{−2}) outside a ball, because x₀ is Schwarzschild there. So λ is smooth. Elliptic estimates on dyadic shells give decay for ∇λ. Integrate from infinity twice: sup_{r≥R}(abs(λ)+r·abs(∇λ)) ≤ (C/R)·sup_{r≥R}(the same). So λ = 0 for r ≥ R. The system is an ordinary differential equation along curves, so λ = 0 everywhere. So 𝓛₀ is surjective. Its kernel splits (these are Hilbert spaces). Use the implicit function theorem. ∎

(With this decay class the dual elements vanish at infinity. So no Killing field, also none of an exact Schwarzschild exterior, obstructs the argument.)

## 1.3 Localization
For x ∈ 𝓜 near x₀, solve the reduced equations of IP Section 2 relative to the development of x₀. On the compact region between Σ and the late ball the solution exists, depends on x in a C¹ way as a map H^s → H^{s−1}, and on the late ball only the data in its past matter. Take the induced data there, complete them with the background lapse and shift and with the ∂_τ-derivatives of lapse and shift for which V = 0 (algebraic, IP 4.2 step 1). This gives
- (1.4) ℛ: 𝓜 ⊃ U → {𝒞 = 0} ⊂ X^{k+2}(B′), of class C¹, with ℛ(x₀) ε-close to 0.

For the datum of Lemma 1.1 the late ball is B′ itself, ℛ is a restriction, and the loss of one derivative does not occur.

**Definition.** 𝒮\*(ε) ⊂ X^{k+2}(B′) is the set in RN 1.3: some change of coordinates, scaling, and shift from the finite family of IP 7.2, all of size ≤ C′ε, makes the solution stay C′ε-close to solution 1 in X^k(B) on all later slices. No rate is assumed.

**Definition (singularity of this type).** x ∈ U has a *singularity of type solution 1* if ℛ(x) ∈ 𝒮\*(ε). The name is justified: the center reaches a point O′ in finite proper time, and the scalar curvature e^{2Λτ}(R̂₁+O(ε)) is unbounded, because the periodic function R̂₁ is not zero.

## 1.4 The transversal direction
Write E_u for the finite-dimensional spectral space of S in Z with abs(z) > 1, P_u for its projection, G_u for the residual gauge modes in E_u. (Y) gives Y ∈ E_u, Y ∉ G_u, spherical and smooth.

**Lemma 1.3 [PROVED].** *There is a smooth spherical W ∈ Z₀ such that V := Dℛ(x₀)W satisfies ‖V−Y^♭‖ ≤ Cε, where Y^♭ = Y+(residual gauge element). So dist(P_uΠV,G_u) ≥ c₁ > 0, with c₁ independent of x₀.*
*Proof.*
1. *Gauge.* Let Y^♭ be the element with the geometric data of Y and zero variation of lapse and shift. Y and Y^♭ have the same geometric Cauchy data and V = 0. So they differ by a Lie derivative along a field W with W = 0 on the slice, a residual gauge element g. The space of these elements is closed and S-invariant, so P_ug ∈ G_u.
2. *Late data.* The spherical tangent vector DΨ(Πℛ(x₀))Y at ℛ(x₀) is Y+O(ε). Take its geometric data (γ′_ss,r̃,k̃_s,k̃_T,φ̃,π̃) on B′.
3. *Extension.* Choose a spherical Cauchy hypersurface Σ′ of the development of x₀ that contains the late ball and agrees with Σ near infinity. Extend γ′_ss, φ̃′, π̃, k̃_s with compact support. The linearized (1.1), (1.2) are linear ordinary differential equations for r̃, k̃_T with no obstruction. In the static region change k̃_s: choose k̃_T there freely, equal to zero near infinity, and define k̃_s by the linearized (1.2). Near infinity what remains is a change of the mass and of the radial coordinate, r̃ = O(log r). This is in H_δ for δ > −1.
4. *Backward evolution.* The linearized Einstein–scalar system is well posed backward in time on the compact globally hyperbolic region between Σ and Σ′, and it is spherical. Its data on Σ are W. By uniqueness Dℛ(x₀)W is V, up to a residual gauge element, treated as in step 1. ∎

- 1.4.1 This removes the reservation in RN 6.4. The theorem holds for data that approach solution 1 late.

## 1.5 Theorem 1
**Theorem 1 [PROVED, given RT, the estimates of IP Section 5 for k ≥ 6, and (Y)].** *There is ε₀ > 0 such that the following holds for each critical datum x₀ of tolerance ε ≤ ε₀. Let W be as in Lemma 1.3. There is a neighborhood U of x₀ in 𝓜 such that the set 𝒩(x₀) ⊂ U of data with a singularity of type solution 1 has these properties.*
- *(i) 𝒩(x₀) is closed in U.*
- *(ii) In the chart Ψ₀, each line z+ℝW meets it in at most one point (inside the ball U).*
- *(iii) It is nowhere dense, and it is a shy subset of the ball, with a one-dimensional probe.*
- *(iv) Let ζ be a centered Gaussian variable in the separable space Z₀, such that P_uΠDℛ(x₀)ζ is not almost surely in G_u. There is a neighborhood U_ζ such that for each fixed z₀ and t > 0: P(Ψ₀(z₀+tζ) ∈ U_ζ∩𝒩(x₀)) = 0.*

*No symmetry of the perturbation is assumed, and no information on non-spherical modes.*

*Proof.*
1. *(1.1) of RN.* If the orbits of u, u′ stay C′ε-close to 0, then abs(P_uΠ(u−u′)) ≤ Cε‖u−u′‖_{X^{k−1}}.
2. *(ii).* Let x = Ψ₀(z+pW), x′ = Ψ₀(z+p′W) ∈ 𝒩(x₀), with parameters θ, θ′ (the components in the scaling and shift directions can be set to zero, RN 1.3 step 3). Put h = p−p′, M = abs(h)+abs(θ−θ′). By (1.4), ℛ(x)−ℛ(x′) = h(V+o(1)), where o(1) → 0 as U shrinks. By Lemma 1 of NEXT_INTERIOR.md, d₀ = u₀(θ;ℛ(x))−u₀(θ′;ℛ(x′)) = hV+Σ(θ−θ′)_iG_i+(O(ε)+o(1))M in X^{k−1}, with G_i a basis of G_u. By Lemma 1.3, V and the G_i are independent modulo ker P_uΠ, with a uniform constant. So c₂M ≤ abs(P_uΠd₀)+(Cε+o(1))M ≤ (C″ε+o(1))M. So M = 0 for small ε₀ and small U.
3. *(i).* 𝒮\*(ε) is closed (RN Section 3), and ℛ is continuous.
4. *(iii).* A closed set with an interior point contains a segment parallel to W. Lebesgue measure on a segment in direction W gives measure zero to each translate.
5. *(iv).* Choose a functional ℓ on E_u with ℓ = 0 on G_u and σ² = Var ℓ(P_uΠDℛ(x₀)ζ) > 0. Let W_ζ ∈ Z₀ be the covariance of this number with ζ. Then ζ−(ℓ(…)/σ²)W_ζ is independent of ℓ(…), and ℓ(P_uΠDℛ(x₀)W_ζ) = σ² ≠ 0. Step 2 holds with W_ζ in place of W, on a neighborhood that depends on W_ζ (the tolerance ε must be small relative to the angle of W_ζ to G_u). A normal variable has no atoms. Use Fubini. ∎

For (iv) the required smallness of ε depends on the shape of ζ. For the datum of Lemma 1.1 the tolerance is 0, so this is no restriction.

**Corollary 1.4 [PROVED].** *Let 𝒪 be the union of the neighborhoods U(x₀) over any family of critical data. 𝒪 is open, and by separability a countable subfamily covers it. The corresponding union of the sets 𝒩(x₀) is meager in 𝒪.* (Shyness is stated only in each chart; see RN 4.4.)

## 1.6 What Theorem 1 does not exclude
1. Singularities of another type. A solution can leave the neighborhood of solution 1 and later form another singularity, or return.
2. Data far from all critical data x₀.
3. Solutions near solution 1 in other coordinates only. The finite family of coordinates is part of the definition (RN 1.4; I expect that this can be removed, 85 %).
4. Singular points at a place that is not covered by ℛ, for example at a large distance from the center.
5. It does not say what happens instead.
6. If (Y) fails, nothing is proved. (Y) is accepted here on the basis of five computer-assisted works.

**Plain meaning.** For complete, realistic initial data, the known critical singularity is lost under almost every small disturbance, round or not. The proof needs only one unstable direction.

---

# 2. The dispersal side

## 2.1 External theorems (quoted)
**Luk–Oh 2108.13379, "Main theorem, second version" (Section 3).** "Let N≥11 and 0<γ,γ₀≤1/8. For every dispersive spacetime solution (𝓜,g_B,φ_B) of size (C,γ₀,N), there exists ε=ε(C,γ,γ₀,N)>0 sufficiently small such that for all (ε,γ,N)-admissible perturbations of (𝓜₀,g_B,φ_B), the maximal globally hyperbolic future development is future causally geodesically complete and the spacetime remains close to (𝓜₀,g_B,φ_B) in a suitable sense."
- *Dispersive solution of size (C,γ₀,N)*: global coordinates on [0,∞)×ℝ³ with h_B = g_B−m, and for abs(I) ≤ N+1, s = t+r, q = r−t, Γ = Minkowski commuting fields: abs(Γ^Ih_B) ≤ C log(2+s)/(1+s); abs(∂Γ^Ih_B), abs(∂Γ^Iφ_B) ≤ C/((1+s)(1+abs(q))^{γ₀}); good derivatives ≤ C/(1+s)^{1+γ₀}; good components ≤ C/(1+s)^{1+γ₀}; g_B uniformly Lorentzian; abs(Γ^I□x^μ) ≤ C log(2+s)/(1+s)².
- *(ε,γ,N)-admissible perturbation*: data on ℝ³ with ĝ = g_B+h_S+ĥ, h_S = explicit mass term with abs(M) ≤ ε, and Σ_{abs(I)≤N}‖(1+r)^{½+γ+abs(I)}∇∇^Iĥ‖_{L²} ≤ ε, the same for φ, and with N−1 for the second fundamental form and ψ. **No symmetry. The scalar field is perturbed also.**

**Kilgore 2108.13377, the two theorems of the section "Main Results".** "Let (φ,r,m) be a locally scattering solution to (SSESF) with initial data asymptotically flat of order ω′≥2 in C^k (k≥1) towards 𝓘⁺ and 𝓘⁻." Then derivative bounds hold. "Let (φ,r,m) be as above, and suppose k≥11. Let 0<γ≤1/8. Then the corresponding (3+1) dimensional solution … is a dispersive spacetime solution of size (C,γ₀,k)."
- *Asymptotically flat of order ω′*: sup v^{ω′+l}·abs(∂_v^{l+1}(rφ)) < ∞ on the outgoing cone C₁, l ≤ k, and the same on an ingoing cone toward the past.
- *Locally scattering*: "(1) The full (3+1) dimensional solution is future causally geodesically complete. (2) There exists r₀>0 such that ∫_{C_u∩{r≤r₀}}abs(∂_v²(rφ)) → 0, ∫_{C_u∩{r≤r₀}}abs(λ^{−1}∂_vλ) → 0 as u→∞", λ = ∂_vr.
- Kilgore writes that he does not check that such data give a global solution to the past; he refers to Dafermos 2003. For data with compactly supported scalar field this is immediate (2.2 step 1).

**Christodoulou 1993, Theorem 6.2** (as quoted in Luk–Oh 1402.2984): if λ = ½ on C₁ and ∫_{C₁}abs(∂_v²(rφ)) < ε, ε < ε₀ universal, then radial null geodesics are complete and the variation bounds stay ≤ C₀ε.

**Not automatic.** Completeness alone is not known to imply (2). Luk–Oh 1402.2984: "We do not prove in the paper the existence or non-existence of solutions that blow up at infinity." So "every subcritical solution" is not covered without a further argument. The argument near the threshold is Lemma 2.1.

## 2.2 Lemma 2.1 (which spherical data qualify) [PROVED, given the quoted theorems]
*Let x be a smooth spherical asymptotically flat datum, φ constant outside a ball. Suppose that on some outgoing cone from a regular center point the scale-invariant variation ∫abs(∂_v²(rφ)) is below ε₀, in the gauge λ = ½ on that cone. Then x satisfies the hypotheses of Kilgore's theorem for every k, and so those of Luk–Oh.*
*Proof.*
1. *Decay of data.* Let φ be constant for r ≥ R₀ on Σ (subtract the constant). On an ingoing cone v = R that starts outside the support, φ = 0 to the past of Σ, by domain of dependence. On an outgoing cone, for large v, ∂_u∂_v(rφ) = (2mλν/((1−μ)r²))φ = O(r^{−3}), and it is integrated over a bounded range of u from the region φ = 0. So ∂_v(rφ) = O(v^{−3}), and each derivative gains one power. So ω′ ≥ 2 on both cones.
2. *Completeness and scattering.* Christodoulou's theorem from the small cone gives completeness. The dichotomy theorem of Luk–Oh 1402.2984 (or its proof) gives (2), with final Bondi mass 0. The change from the gauge λ = ½ on the late cone to the gauge on C₁ adds a term d log(dṽ/dv), whose integral over {r ≤ r₀} tends to 0, since ∂_v log λ on C₁ is integrable. ∎

- 2.2.1 *Near the threshold.* Kuang, Theorem 6(a) (claimed): for data in his class with d(h) > 0, "the solution exists for all u≥−1, r≥0 and disperses: sup_r(r+u+2)²|h_r| is bounded". So ∫abs(h_r)dr ≤ C/(u+2) on late cones. This is the smallness of Lemma 2.1. So **his subcritical data qualify, up to the threshold.** His Corollary 8 gives Cauchy data that are Schwarzschild outside a ball.
- 2.2.2 *Large data far from the threshold.* The solutions of Luk–Oh–Yang 1605.03893 with arbitrarily large variation and arbitrarily large mass qualify if their data decay.

## 2.3 Theorem 2
Let 𝒢 be the set of smooth spherical data as in Lemma 2.1, taken on the slice {t = 0} of Kilgore's coordinates.

**Theorem 2 [PROVED, given Luk–Oh 2108.13379, Kilgore 2108.13377, Christodoulou 1993].** *There is a set 𝒪₋ of asymptotically flat Einstein–scalar data, open in the weighted norm of the admissible perturbations (N = 11), that contains 𝒢 and data without any symmetry, such that the maximal development of each element of 𝒪₋ is future causally geodesically complete, approaches Minkowski space, and has a complete future null infinity. It contains data of arbitrarily large mass and arbitrarily large scale-invariant variation.*
*Proof.* 𝒪₋ = union over x ∈ 𝒢 of the balls of Luk–Oh. It is open, since the norm of a perturbation relative to a nearby background is comparable, and one can shrink the balls. *Null infinity:* in Christodoulou's formulation one needs that ingoing null geodesics from far out on an outgoing cone, normalized at the start, have affine length that tends to ∞. In a future complete spacetime they are complete. ∎

**Corollary 2.2 [PROVED, given (U) in Kuang's form].** *Let x_p be a smooth family of spherical data as in 2.2.1 that crosses the threshold at p = p\*. For each p < p\* there is ε(p) > 0 such that all data within ε(p) of x_p, without symmetry, have complete developments and complete null infinity.*
- 2.3.1 ε(p) → 0 as p → p\* cannot be avoided: there are threshold data at distance O(p\*−p).
- 2.3.2 *How fast?* FORMAL. The solution needs about (1/K)·γ·log(1/(p\*−p)) half periods to leave solution 1. Each one costs a bounded factor. So a power law ε(p) ≥ c(p\*−p)^b should hold for the part up to the exit. For the part after the exit, Luk–Oh give ε(C) by no explicit formula.
- 2.3.3 This is weak cosmic censorship for an open set of large data. It is the easy half: no singularity forms.

## 2.4 The largest set near the threshold with known outcome
For a family as in Corollary 2.2, and small perturbations f without symmetry:

| region | what is known | inputs |
|---|---|---|
| p < p\*, norm of f < ε(p) | complete, complete null infinity | Theorem 2, (U) |
| p > p\*, norm of f < ε(p) | a closed trapped surface forms, so the development is future incomplete (Penrose). Null infinity: open | Cauchy stability, (U). No hypothesis on modes |
| p > p\*, uniform neighborhood | trapped surface, radius ~ abs(p−p\*(f))^{0.374} | Statement 2 of RN: also (M′), (G) |
| p < p\*, uniform neighborhood | regular only on a ball with shrinking margin | the same |
| threshold set | closed, one point per line, probability zero | Theorem 1, (Y) |

---

# 3. The trapped side: a class where the last step is a theorem

## 3.1 External theorems (quoted)
**Klainerman–Szeftel 2104.11857, main theorem, first version.** "The future globally hyperbolic development of a general, asymptotically flat, initial data set, sufficiently close (in a suitable topology) to a Kerr(a₀,m₀) initial data set, for sufficiently small a₀/m₀, has a complete future null infinity 𝓘⁺ and converges in its causal past 𝓙^{−1}(𝓘⁺) to another nearby Kerr spacetime". It uses Giorgi–Klainerman–Szeftel 2205.14808 and Shen. **Vacuum only.** a₀ = 0 is permitted.
- *What it needs of the data.* The precise version takes an "initial data layer": a space-time region that contains an outgoing part {0 ≤ u ≤ 3} **up to null infinity**, an ingoing part, and an inner space-like boundary r = r₊(1−2δ_H). The weighted curvature norm on the layer is ≤ ε₀². It is called admissible "if it lies in the future of an asymptotically flat initial data set". Szeftel 2609.40068 states the decay on the slice: g = g_{a₀,m₀}+O(ε₀r^{−3/2−δ}).
- *Remark in An–He 2505.11399*: "The existence of the full spacetime region is guaranteed by combining a standard interior local existence result and an exterior global existence result for the external region".

**Kehle–Unger 2211.15742, Theorem 2A.** "For any k∈ℕ and 0<R_i<2M_f, the Minkowski sphere of radius R_i … can be characteristically glued to the Schwarzschild event horizon sphere with mass M_f … to order C^k within the Einstein-scalar field model in spherical symmetry." It gives (their Remark after Corollary 1) one-ended regular data whose exterior is exactly Schwarzschild after a finite advanced time.

## 3.2 Lemma 3.1: gluing to a slightly trapped sphere [PROVED, method of Kehle–Unger]
I need φ = 0 also slightly inside the horizon, because a perturbation can move the horizon.

*For each k there are regular spherical one-ended data x₀ on Σ ≅ ℝ³, of class C^k, Schwarzschild of mass M with φ = 0 for r ≥ R₁ > 2M, with φ ≠ 0 inside, without trapped surfaces on Σ, and null coordinates (u,v) on the development, with numbers v₁, u_H < u_\*, such that: Σ∩{r = R₁} lies on v = v₁; the region {v ≥ v₁, u ≤ u_\*} is exactly Schwarzschild with φ = 0; its event horizon is u = u_H; and the spheres with u > u_H, v ≤ v₁ next to it have r < 2M.*
*Proof.*
1. On an outgoing cone, v ∈ [0,1], Ω² = 1, φ_α = Σ_{j≤k+1}α_jχ_j with disjoint bumps, abs(α) = δ₀. Solve r_vv = −r(∂_vφ_α)² backward from r(1) = R_f, r_v(1) = −η, η ≥ 0.
2. For η = 0 and δ₀ small, r_v(0;α) = ∫₀¹r(∂_vφ_α)² > 0 on the sphere abs(α) = δ₀. By compactness it is ≥ c(δ₀) > 0. So it stays positive for all η ≤ η₀(δ₀).
3. Start with Minkowski sphere data at v = 0: r_u(0) = −1/(4r_v(0)). (r r_u)_v = −¼ gives r_u < 0 on the cone.
4. r and Ω and all their derivatives are even in α, φ and its derivatives are odd. By Borsuk–Ulam there is α_\* with ∂_u^iφ(1;α_\*) = 0, 1 ≤ i ≤ k. This step does not use η = 0.
5. So the last sphere has φ = 0 to order k, and 1−2m/r = −4r_ur_v = 4r_u(1)η < 0. It is a round sphere of Schwarzschild, slightly inside the horizon. (Illustration for k = 1 in `check.py`, part 3: η = 0.01 gives 1−2m/r = −0.019.)
6. Attach exact Schwarzschild for v ≥ 1, u ≤ u_\*, Minkowski space for v ≤ 0, u ≥ u_\*, and solve toward the past in the thin strip {u_\*−e < u < u_\*} up to the center, as in Kehle–Unger, proof of Corollary 1. The width e does not depend on η ≤ η₀, by compactness of the parameter set. But u_\*−u_H = O(η). So for small η the horizon cone lies in the strip. Choose Σ in the past of it, close to it, and equal to the static slice for large r. Then Σ is in J⁻(𝓘⁺) and contains no trapped surface. ∎

## 3.3 Theorem 3
Let x₀ be as in Lemma 3.1, k large. Let 𝒱_ε(x₀) be the set of data x on Σ with
- x = x₀ on the ball {r ≤ R₁},
- φ = π = 0 for r ≥ R₁, and the vacuum constraints hold there,
- (γ,𝐤) is ε-close, for r ≥ R₁, to the static slice of Schwarzschild of mass M+μ, abs(μ) ≤ ε, with differences O(ε r^{−3/2−δ}) and O(ε r^{−5/2−δ}) with many derivatives.

**Theorem 3 [PROVED, given Klainerman–Szeftel with Giorgi–Klainerman–Szeftel and Shen, and the exterior stability result that they use].** *There is ε > 0 such that for each x ∈ 𝒱_ε(x₀) the maximal development of the Einstein–scalar system has*
- *a complete future null infinity 𝓘⁺,*
- *a nonempty black hole region that contains a closed trapped surface, while Σ ⊂ J⁻(𝓘⁺) contains none, so it is future geodesically incomplete,*
- *an exterior J⁻(𝓘⁺)∩{v ≥ v₁} that is vacuum and converges to a slowly rotating Kerr solution.*

*The scalar field is not zero. 𝒱_ε(x₀) is an infinite-dimensional manifold, and it contains data without continuous symmetry.*

*Proof.*
1. *An auxiliary vacuum datum.* Let x^f be the vacuum datum that is equal to x for r ≥ R₁, and for r ≤ R₁ is an exact Schwarzschild slice of mass M that continues through the horizon to r = 2M(1−2δ_H). It is smooth, because x = x₀ is exactly Schwarzschild near r = R₁. It is O(ε)-close to Schwarzschild. The Klainerman–Szeftel theorem applies. So its development 𝓜^f has a complete 𝓘⁺.
2. *The unchanged region.* By domain of dependence, x and x₀ have the same solution on {v ≤ v₁}, u ≤ u_\*, and 𝓜^f is exactly Schwarzschild on {v ≤ v₁}. So both 𝓜(x) and 𝓜^f induce the same data on 𝖭 = {v = v₁, u ≤ u_\*}∪(Σ∩{r ≥ R₁}): exact Schwarzschild on the null part, x on the other part, and φ = 0. By uniqueness, D⁺(𝖭) is the same vacuum space-time in both, and φ = 0 there.
3. *The exterior of 𝓜^f is in this region.* In 𝓜^f each round sphere in {v ≤ v₁, r < 2M} is strictly trapped. In a space-time with complete 𝓘⁺ and regular exterior, a closed trapped surface does not meet J⁻(𝓘⁺): otherwise a null generator of its future boundary would reach 𝓘⁺ with infinite affine length, against the Raychaudhuri equation. The points of {v = v₁} with u > u_H have r < 2M. So a past causal curve from J⁻(𝓘⁺)∩{v ≥ v₁} cannot cross {v = v₁} at u ≥ u_\*. So this set is in D⁺(𝖭).
4. So 𝓜(x) contains the same exterior and the same 𝓘⁺. It is complete. The sphere u = u_\*, v = v₁ belongs to 𝓜(x) and is trapped. For Σ: the ball {r ≤ R₁} is compact and in the open set I⁻ of the region r ≥ 3M of x₀. By Cauchy stability it stays in J⁻(𝓘⁺). So Σ contains no trapped surface.
5. *Size of the class.* The linearized vacuum constraint map on tensors on {r ≥ R₁} that vanish to infinite order at r = R₁ and decay like r^{−3/2−δ} has a range whose annihilator consists of solutions of the adjoint system on the static exterior with growth below r. The only one is the static lapse (1−2M/r)^{1/2}. The variation of the mass parameter μ near infinity spans the missing direction. So the map with μ is surjective in the weighted spaces of Chruściel–Delay gr-qc/0301073, and the implicit function theorem gives a manifold modeled on its infinite-dimensional kernel. The kernel contains elements with all angular numbers l ≥ 2. ∎

- 3.3.1 **What the theorem is.** A verified case of weak cosmic censorship for the Einstein–scalar system without symmetry, with formation of a black hole from regular data that contain no trapped surface.
- 3.3.2 **What it is not.** The inner ball is fixed, and φ = 0 outside. If one changes the scalar field, or the metric in the inner ball, the exterior is in general not vacuum. So 𝒱_ε has infinite codimension in all data. The gravitational perturbation meets the scalar field only inside the black hole. So the coupled exterior problem is avoided, and not solved.
- 3.3.3 x₀ is not near the round threshold. It is a strong-pulse datum.
- 3.3.4 A simpler version: data whose scalar field already lies inside a trapped surface at the start. Then the statement is vacuum stability and finite speed of propagation. Theorem 3 has the additional content that no trapped surface exists at the start.
- 3.3.5 *Points that a referee should check first:* step 6 of Lemma 3.1 (uniform strip), and step 5 above (weights at both ends).
- 3.3.6 The vacuum theorem of An–He 2505.11399 is the closest item in the literature. I make no statement on novelty.

## 3.4 Why the scheme fails for general spherical collapse data
Take a spherical datum with a trapped surface and compactly supported φ. Known:
- Dafermos gr-qc/0403032: "If 𝒜 is non-empty, then 𝓘⁺ is future complete" (𝒜 = marginally trapped region; spherical symmetry, suitable matter).
- Dafermos–Rodnianski gr-qc/0309115, main theorem: abs(φ)+abs(∂_vφ) ≤ C_εv^{−3+ε} on the horizon, abs(rφ) ≤ C_εu^{−2} and abs(∂_u(rφ)) ≤ C_εu^{−3+ε} on 𝓘⁺, if φ has compact support initially and a trapped surface exists.

Perturb it, use Cauchy stability up to a late slice, then a stability theorem. Three problems:
1. **The system is not vacuum.** At late time φ is small but not zero. No vacuum theorem applies, for any size of φ. This is the decisive problem.
2. **A late asymptotically flat slice is not close to Schwarzschild.** It crosses the outgoing radiation. Between the inner and the outer region the mass changes from the final to the initial Bondi mass, which is a change of order one. So the stability theorem must start from a late outgoing layer that reaches 𝓘⁺, as in the precise version of Klainerman–Szeftel, and not from a slice to spatial infinity.
3. **Cauchy stability on compact sets does not reach 𝓘⁺.** One needs stability up to 𝓘⁺ for a bounded range of retarded time.

*On 3.* **(F)** *Let x₀ be a spherical datum with compactly supported φ, and U finite. Perturbations of x₀ of size ε in the norm of Luk–Oh stay O_U(ε)-close, in their weighted norms, on {u ≤ U} up to 𝓘⁺.* OUTLINED. Luk–Oh split space-time in {t ≤ T}, {t ≥ T, u ≤ U₂}, {U₂ ≤ u ≤ U₃}, {u ≥ U₃}, separated by space-like hypersurfaces, and prove the estimates "sequentially in the regions". The estimates in the second and third region use the background only there. On {u ≤ U} a collapse background satisfies their decay conditions with a constant C(U). What must be checked: the bootstrap assumptions and the gauge term with the mass, restricted to u ≤ U₃. For vacuum, Li–Zhu 1406.0048 treats a uniform neighborhood of a complete null cone with large data.

Lemma 3.1 avoids problems 2 and 3: for x₀ the scalar field does not cross the exterior after v = v₁, and no radiation reaches 𝓘⁺.

---

# 4. The missing theorem

## 4.1 Search for black hole stability with a scalar field
**Result: not found**, published or as a preprint, human or AI-written.

| item | content |
|---|---|
| DHRT 2104.08222, Section on symmetry [text read] | The scalar field is mentioned only in spherical symmetry: "For the case of the Einstein-scalar field system under spherical symmetry, the non-linear asymptotic stability … follows" from Christodoulou and Dafermos–Rodnianski |
| Klainerman–Szeftel 2104.11857, Szeftel 2609.40068, Hintz 2606.28253 [text searched] | No remark on an extension to scalar matter in any of them |
| **Hintz 1612.04489, remark after the main theorem [quoted]** | Λ > 0: "Using the techniques developed in this paper, one can couple a massless neutral scalar field into the Einstein–Maxwell system and prove the global non-linear stability of the slowly rotating KNdS family with constant scalar field." A remark, no proof |
| Fang–Giorgi–Wan 2612.34877 | Kerr–Newman, nonlinear, asymptotic region only |
| Ma–Szeftel 2410.02341 | energy and Morawetz estimates for **the scalar wave equation on perturbations of Kerr**, full subextremal range, under control of low frequencies. This is the equation of φ |
| DHRT 2212.14093 and "Quasilinear wave equations on Kerr black holes in the full subextremal range" 2410.03639 | small-data theory for quasilinear scalar waves on Kerr; no coupled metric |
| Tresoldi 2611.03708 | Einstein–massless Dirac, spherical |
| Physics Commons 7057, 8180, 12537 | massive scalar near Kerr (a different problem; growing modes are expected); no theorem on the massless case |
| Zenodo 24146364, GitHub kerr-de-sitter-stability | AI-assisted, Λ > 0, vacuum |
| richardsondx/lean-kerr-stability | Lean statement of vacuum Kerr stability only. "The stability proof stays open" |
| black string × circle with U(1) symmetry (equivalent by Kaluza–Klein reduction) | no nonlinear theorem found |

*Count:* about 50 queries: web 10 (3 extended), INSPIRE citation lists 9 (2104.08222: 146 entries; 2104.11857: 109; 2205.14808: 85; 2108.13379: 6; 2108.13377: 1; 2505.11399: 4; 2606.28253: 20; 2609.40068: 8; 2212.14093: 29; filtered by title and abstract), INSPIRE keywords 7, GitHub 9, Physics Commons 8, arXiv interface 12 (most returned nothing, probably a rate limit). Zenodo's own search refused automated queries (6), so Zenodo was covered by web search only. Hexagon only through the web search. An unindexed preprint can be missed.

## 4.2 Where the vacuum proofs use Ric = 0 [FORMAL]
Three facts make the scalar case easier than the electromagnetic one.
1. **Decoupling.** The background has φ = 0. The stress tensor is quadratic in dφ. So the linearized system is linearized vacuum gravity plus □φ = 0 on Kerr. Both are understood. There is no linear coupling as in Kerr–Newman. No new zero mode with decay exists; the constant φ is removed by the shift.
2. **The same decay classes.** In the notation of Klainerman–Szeftel, Γ_b ~ εr^{−1}u^{−1−δ}, Γ_g ~ ε·min(r^{−2}u^{−1/2−δ}, r^{−1}u^{−1−δ}). The expected decay is e₃φ ∈ Γ_b and e₄φ, ∇φ ∈ Γ_g. So
 - Ric₃₃ = 2(e₃φ)² ~ Γ_b·Γ_b, like the term abs(χ̲̂)² in the same Raychaudhuri equation,
 - Ric₃₄, Ric₃A ~ Γ_b·Γ_g, Ric₄₄, Ric₄A ~ Γ_g·Γ_g, like abs(χ̂)².

 Each new term has the size of a quadratic term that the vacuum proof already controls.
3. **The null structure near 𝓘⁺** is that of Lindblad–Rodnianski and Luk–Oh, who include the scalar field.

| step of the vacuum proof | use of Ric = 0 | change |
|---|---|---|
| Bianchi equations | div of the Weyl tensor is 0 | source ∇Ric ~ ∂φ·∂²φ |
| nonlinear Teukolsky and Regge–Wheeler equations for α, α̲ | derived from Bianchi | sources with two derivatives of Ric, so three derivatives of φ. **φ must be estimated with one more derivative than α.** This is the first line to check |
| null structure, Codazzi, Raychaudhuri | Ric = 0 | quadratic sources as above |
| construction of the special spheres and the last slice | the same equations on spheres | quadratic sources; the elliptic theory does not change |
| choice of mass and angular momentum | their transport equations | Bondi mass loss gets the term (∂_u(rφ))², which is integrable in u |
| new unknown φ | – | □_gφ = 0 on the dynamical metric: Ma–Szeftel, r^p-method, red-shift |
| Hintz's proof (wave gauge) | the linearized operator on symmetric 2-tensors | block diagonal: add □ on Kerr. The mode analysis of the scalar block is classical |

- 4.2.1 I found no step that must fail. This is a reading of the structure, not a proof. The proofs have about 1000 pages.
- 4.2.2 For the finite-codimension method of DHRT the same table applies. But codimension 3 in the data would give no open set. The Klainerman–Szeftel or Hintz framework is the one to extend.

## 4.3 The exact missing statement
**(S)** *There are k, δ > 0 and, for each M > 0, an ε_S > 0 such that the following holds. Let (γ,𝐤,φ,π) satisfy the Einstein–scalar constraints on Σ′ ≅ [r₁,∞)×S², with r₁ < 2M close to 2M, inner boundary strictly trapped, and let (γ,𝐤) differ from a horizon-penetrating slice of Schwarzschild of mass M+μ, and φ−const, π from 0, by at most ε_S in weighted C^k norms with decay r^{−3/2−δ} for γ, φ and r^{−5/2−δ} for 𝐤, π, abs(μ) ≤ ε_S. Then the maximal development has a complete future null infinity, and the inner boundary is not in its causal past.*

(Convergence to Kerr is not needed for weak cosmic censorship. I know no proof of completeness without it.)

**(S-layer)** *The same with data on an initial layer as in Klainerman–Szeftel, {U ≤ u ≤ U+3} up to 𝓘⁺ and its ingoing part, instead of Σ′.* The vacuum theorem is proved in this form.

**Theorem 4.**
- *(a) [PROVED, CONDITIONAL on (S)]* *Let x₀ be a datum of Lemma 3.1. There is a neighborhood of x₀ in the space of **all** asymptotically flat Einstein–scalar data (decay as in (S), no symmetry, scalar field perturbed also), such that every datum in it forms a black hole and has a complete future null infinity. So weak cosmic censorship holds on an open set with collapse.*
- *(b) [OUTLINED, CONDITIONAL on (S-layer), (F), and (D)]* *Let x₀ be any smooth spherical datum with φ compactly supported (up to a constant) whose development contains a trapped surface. The same conclusion holds in a neighborhood of x₀. So for a family as in Corollary 2.2 it holds near x_p for every p > p\*.*
 (D): the scalar field and the metric of x₀ converge on late layers to 0 and Schwarzschild with the k derivatives of (S-layer). Dafermos–Rodnianski give the rates for φ and first derivatives.

*Proof of (a).* The development of x₀ contains a space-like hypersurface Σ′ that starts at a strictly trapped sphere in {v ≥ v₁, r < 2M}, lies in {v ≥ v₁}, and agrees with Σ for r ≥ R₂. On Σ′ the data are exactly Schwarzschild and φ = 0. The region between Σ and Σ′ is compact. By Cauchy stability, data ε-close to x₀ induce data on Σ′ that are Cε-close to Schwarzschild with φ small, and for r ≥ R₂ they are the given data. The inner boundary stays trapped. Apply (S). J⁻(𝓘⁺) near 𝓘⁺ is in the domain of dependence of Σ′. ∎
*Outline of (b).* Choose U so late that the layer of x₀ is ε₀/2-close to Schwarzschild (D). By Cauchy stability near the horizon, and (F) near 𝓘⁺, a small perturbation is ε₀-close on the layer. Apply (S-layer). 𝓘⁺ for u ≤ U is given by (F).

- 4.3.1 (a) needs the weakest form of black hole stability with a scalar field: perturbations of **exact** Schwarzschild data on one slice. No Price law and no radiation field enter.
- 4.3.2 *Consequence for the threshold.* Theorem 2 and Theorem 4(b) together: **weak cosmic censorship would hold in an open neighborhood, in the space of all data, of every spherical datum near the threshold that is not on it.** Theorem 1 covers the threshold data themselves, for the known type of singularity. What stays open is the region near the threshold hypersurface where the perturbation is larger than ε(p).

## 4.4 A variant with Λ > 0 [CONDITIONAL, OUTLINED]
With a positive cosmological constant the region between the horizons is spatially compact and decay is exponential. Hintz–Vasy 1606.04014 (main theorem, precise version) prove stability of slowly rotating Kerr–de Sitter in vacuum for H²¹×H²⁰-close data. Hintz's remark (4.1) says that the massless scalar field can be coupled. *If this remark is made a theorem, then the argument of Theorem 4(a) gives an open set of Einstein–scalar data, without symmetry, that form a black hole and have a complete stationary region up to and slightly beyond the cosmological horizon.* The gluing step with Λ > 0 exists in spherical symmetry (2611.34542: regular data, scalar field mass ≥ 0, exact Schwarzschild–de Sitter horizon). There is no null infinity in this setting. The analog of its completeness is the completeness of the region outside the black hole. **This is probably the shortest way to a truly open set with collapse and a scalar field.** One has to write: Hintz–Vasy with one more scalar equation, whose resonances in the closed upper half plane are only the constants.

---

# 5. Assembly

**(A) Dispersal side.** Open set 𝒪₋ of Theorem 2. *Complete, complete 𝓘⁺.* PROVED, given Luk–Oh, Kilgore, Christodoulou. That it reaches the threshold: also (U) (Kuang).

**(B) Collapse side.**
- Without new theorems: the class of Theorem 3. *Black hole, complete 𝓘⁺.* PROVED, given vacuum Kerr stability. Not open in all data.
- Open set in all data, near spherical supercritical data: *trapped surface, incomplete.* PROVED, given (U). Completeness of 𝓘⁺: CONDITIONAL on (S-layer), (F), (D).
- Open set in all data, near x₀ of Lemma 3.1: complete 𝓘⁺. CONDITIONAL on (S) only.

**(C) Threshold.** Theorem 1: the data with a singularity of type solution 1 are closed, nowhere dense, shy, and of Gaussian measure zero in a neighborhood of each critical datum. PROVED, given RT, IP, (Y).

**Combined statement.** *Let 𝒜 be the union of 𝒪₋ and, given (S-layer), (F), (D), the collapse neighborhoods 𝒪₊. 𝒜 is an open set of asymptotically flat data without symmetry. Its closure contains the spherical threshold data near solution 1. All data in 𝒜 satisfy weak cosmic censorship. In a neighborhood of each threshold datum, a singularity of type solution 1 occurs only on a closed set that is met at most once by each line in a fixed direction.*
Not claimed: that 𝒜 is dense near the threshold data.

# 6. Two questions for each missing step

| step | what must be true for it to hold? | if it held, what would it imply? |
|---|---|---|
| (S) | φ decays on the perturbed metric like e₃φ ∈ Γ_b, e₄φ ∈ Γ_g, with one derivative more than the curvature. No growing or zero mode of □ on Kerr except constants (known) | Theorem 4(a): the first open set with collapse and complete 𝓘⁺ for the Einstein–scalar system |
| (F) | the estimates of Luk–Oh localize to u ≤ U with background constants that depend on U | with (S-layer): neighborhoods of all spherical collapse data |
| (D) | Price-law decay for k derivatives in spherical collapse. For low order known | the same |
| uniform size near the threshold | (M′), (G), (U), and a stability theorem for the exterior of solution 1 between its past and future light cones and for the solution after the exit, uniform over all scales | with (S): **weak cosmic censorship in a full neighborhood of the threshold data except one Lipschitz hypersurface.** On the hypersurface the singular data are then exactly the exceptional set |
| (M′) | no non-spherical growing physical mode; the least damped one is polar l = 2, modulus 0.970 (numerical) | the exceptional set is exactly a hypersurface, and data off it leave as round solutions |
| other singularity types | a classification of first singular points near the threshold | not needed if the uniform statement holds, because then each datum off the hypersurface has a known fate |
| independence of coordinates | each small wave map that keeps the metric near g₁ is, up to the finite family, close to the identity for all time | Theorem 1 for every notion of closeness to solution 1 |

A contradiction test for (S): it would imply that small scalar perturbations of Schwarzschild never form a naked singularity in the exterior. This agrees with spherical symmetry, where it is a theorem.

# 7. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1 survives a specialist, given RT, IP, (Y) | 87 % |
| Theorem 2, given the cited theorems | 95 % |
| Corollary 2.2, given Kuang's Theorem 6(a) | 90 % |
| Lemma 3.1 | 92 % |
| Theorem 3, given the cited theorems | 88 % |
| Theorem 4(a) as an implication | 93 % |
| Theorem 4(b) as an implication | 80 %, not written in full |
| (S) is true | 98 % |
| the vacuum proofs extend to (S) without a new idea | 88 % |
| (F) holds and follows from the proof of Luk–Oh | 88 % |
| somebody has a complete proof of (S) within two years | 45 % |
| an AI-assisted campaign gives a proof of (S) that a specialist accepts, one year | 10 % |
| the Λ > 0 variant (4.4), written on top of Hintz–Vasy, one focused campaign | 35 % |
| weak cosmic censorship in a full neighborhood of the threshold data except a hypersurface, ten years | 12 % |

The confidence in IP Theorem 3 (75 to 90 % in the three reviews) multiplies Theorem 1 only. Theorems 2, 3, 4 do not use IP.

# 8. Next steps, ranked
1. **Λ > 0 variant (4.4).** Read Hintz–Vasy with the scalar equation added. The linear part is block diagonal. This can give a truly open set with collapse. Most value per effort.
2. **Referee Theorem 3**, especially Lemma 3.1 step 6 and step 5 of the proof.
3. **(F)**: write the localized Luk–Oh estimate. It is of independent use.
4. **(S)** by the Hintz framework (wave gauge): list each place where the bundle S²T\* is used, and add a scalar component.
5. Coordinates in Theorem 1 (RN 1.4).

# 9. Not checked
1. The proofs of all cited theorems. Klainerman–Szeftel, Luk–Oh, Kilgore, Kehle–Unger, Hintz–Vasy, and Dafermos–Rodnianski: statements read in TeX, proofs not. Kuang's Theorems 5 and 6: statements read, unrefereed and AI-written.
2. The exact weights of Chruściel–Delay at the two ends of {r ≥ R₁} (Theorem 3, step 5). Only "infinite-dimensional" depends on this.
3. That Kilgore's count of derivatives (k ≥ 11, bounds for N+1) is consistent. For smooth data it does not matter.
4. Christodoulou 1993 was read only as quoted by Luk–Oh. Giorgi–Klainerman–Szeftel and Shen were not opened today.
5. The decay classes of Γ_b and Γ_g in 4.2 were read in 2104.11857 (definition of the norm 𝔇_k). Their use for φ is my own comparison.

# 10. Sources
arXiv: 1203.3766, 2108.13379, 2108.13377, 1402.2984, 1605.03893, 2104.11857, 2205.14808, 2609.40068, 2606.28253, 2104.08222, 2505.11399, 2211.15742, 2611.34542, gr-qc/0403032, gr-qc/0309115, gr-qc/0301073, 1612.04489, 1606.04014, 2410.02341, 2410.03639, 2212.14093, 2612.34877, 2611.03708, 2609.23357, 1406.0048. Kuang: github OpenRSI-Foundation/physics-commons, issue 8444, `proof.md`.
