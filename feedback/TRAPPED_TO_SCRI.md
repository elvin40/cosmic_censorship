# From trapped surfaces to complete null infinity, without symmetry (2026-12-30)

One author, no second reader. Labels: PROVED (argument here, from the named inputs), CONDITIONAL (on a named statement), CITED, OPEN.
"Read" after a citation means that I read the statement in the source text. Every other citation is from an abstract, a search result, or our older notes.

## 1. Result in short

1.1 **"One trapped surface implies complete null infinity" is false without symmetry** (Section 4, for Einstein–scalar field data of the regularity of Christodoulou's examples). Control of the exterior of a far cone does not repair it. The example is not expected to be generic.

1.2 **Correct replacement (Theorem 6, conditional).** Null infinity is complete if both statements hold:
- **(T) Enclosure.** Every ideal point with compact trace is enclosed by a closed trapped surface (2.4).
- **(L) Bound on finite retarded-time intervals.** If the retarded time of null infinity ended at u_* < ∞, then the weighted norms of the outgoing cones C_u, outside one ingoing cone, would stay bounded as u → u_*.

1.3 **(L) does not mention late times.** It allows any growth in u, for example exponential growth. It needs no decay, no stationarity, and no final state. So the final state conjecture is not the natural hypothesis for this step.

1.4 **Second form (Corollary 6.2, conditional).** (L) can be replaced by a gap condition: seen along ingoing light rays from radius r, the horizon has area radius at most r − f(r) with f → ∞. Dafermos uses r ≤ 2M_f here, which is much stronger. With bounded focusing, the gap condition is equivalent to infinite affine length inside the past of null infinity.

1.5 **Christodoulou's 1999 remark.** He states that his trapped surface conjecture "would imply weak cosmic censorship" (read). The paper gives no proof, and I found none. My derivation needs two additions: the trapped surface must *enclose* the ideal point, and (L) or the gap condition must hold. In spherical symmetry both additions are automatic (Section 7).

1.6 **First failing lines.** (T) is open. For (L): Bondi mass loss bounds the L² norm of the news. No known argument bounds its angular derivatives as u → u_* (Section 8).

## 2. Definitions

2.1 **Completeness, Christodoulou 1999, p. A26 (read).** B₀ ⊂ H has compact closure and C₀⁺ = ∂J⁺(B₀) has complete generators. Null infinity is complete if for every A > 0 there is a domain B ⊃ B₀ such that every generator of C⁻ = ∂D⁺(B) has affine length at least A, measured from C⁻ ∩ C₀⁺. The normalization is L⁻ = T − N on ∂B, and every generator of C⁻ must meet C₀⁺.

2.2 **Completeness, Shlapentokh-Rothman, C. R. Mécanique 353 (2025), Definition 1.2 (read).** Take an outgoing null hypersurface C with complete generators that approaches a Minkowski cone. Take a transversal null field L̲ on C, parallel along the generators. A(p) is the maximal affine length of the null geodesic η_p from p with tangent L̲. Null infinity is complete if A(p) → ∞ along every generator of C. *This file uses 2.2.* I do not prove that 2.1 and 2.2 are equivalent.

2.3 **Setting.** (M,g) is the maximal globally hyperbolic development of asymptotically flat data on Σ, future part only, with Ric(X,X) ≥ 0 for null X. It has a partial null infinity 𝓘 = {u < u_*} × S², u_* ∈ (−∞, ∞], u = Bondi time, with u_* maximal. W = J⁻(𝓘) ∩ M, and H = ∂W in M. I assume:
- (A1) W is open. M ∪ 𝓘 is causally simple: J⁺(K) is closed for compact K ⊂ M, and boundary points q of J⁺(K) are joined to K by a null geodesic that lies in ∂J⁺(K).
- (A2) An outgoing null geodesic of M that ends on 𝓘 has infinite affine length. For compact K ⊂ M, early cuts of 𝓘 do not meet J⁺(K).
- (A3) The past of each q ∈ 𝓘 has noncompact trace on Σ. Points of M near q lie in W.
- (A4) For each u′ < u_*, η_p stays in W and has affine length at least c(u′ − u₀) before it reaches {u = u′}, for all p far out on C = C_{u₀}. The constant c > 0 does not depend on u′.

For small u − u₀ such a 𝓘 exists for general data (5.1). These assumptions say nothing about u near u_*.

2.4 **Ideal points and enclosure.** A TIP is P = I⁻(γ), with γ a future-inextendible timelike curve. Its trace is P ∩ Σ.
**(T)** For every TIP P = I⁻(γ) whose trace has compact closure there are a point x ∈ γ, a closed trapped surface S, and a compact K ⊂ Σ, such that every y ∈ J⁺(x) \ J⁺(S) has J⁻(y) ∩ Σ ⊂ K.
In words: a signal from x can leave a bounded region only if it enters the future of a trapped surface.

## 3. Three lemmas

**Lemma 1 (trapped surfaces are invisible, also if null infinity is incomplete). PROVED from 2.3; standard argument.** If S is a closed trapped surface, then S ∩ W = ∅.
*Proof.* Suppose S ∩ W ≠ ∅. Then J⁺(S) ∩ 𝓘 is closed and nonempty, and by (A2) it is not all of 𝓘. So it has a boundary point q. By (A1) there is a null geodesic in ∂J⁺(S) from S to q. If it ends with a piece on 𝓘, keep the part up to its first point on 𝓘. This part is normal to S, has no focal point, and has infinite affine length by (A2). Its initial expansion is at most −c < 0. By Raychaudhuri it has a focal point within affine length 2/c. Contradiction. ∎
The same statement for partial null infinities is Theorem 5 of a posted AI submission (Physics Commons issue 8425, read in summary). I claim no novelty.

**Lemma 2 (compact traces). PROVED.** Let K ⊂ Σ be compact and suppose W contains no TIP with compact trace closure. Then E_K = {x ∈ closure(W) : J⁻(x) ∩ Σ ⊂ K} has compact closure in M.
*Proof.* Otherwise there are x_n ∈ E_K that leave every compact set. Causal curves from K to x_n have a limit curve λ from a point of K, and λ is future inextendible by global hyperbolicity. closure(W) is a past set, so λ ⊂ closure(W), and I⁻(λ) ⊂ W because W is an open past set. If z ∈ I⁻(λ), then z ∈ I⁻(x_n) for large n. So I⁻(λ) ∩ Σ ⊂ K. An inextendible causal curve λ defines a TIP. Contradiction. ∎

**Lemma 3 (minimal ideal points). PROVED.** Every TIP with compact trace closure contains a minimal TIP.
*Proof.* By Zorn's lemma it is sufficient to treat a chain P_α.
- The compact sets closure(P_α) ∩ Σ decrease, so they have a common point x.
- For each α, a limit of curves in P_α that start near x is an inextendible causal curve from x in closure(P_α). So closure(P_α) ∩ J⁺(x) is not compact.
- Put F = ∩ closure(P_α) ∩ J⁺(x). Suppose F is compact, and let O be a relatively compact open neighborhood of F. Each closure(P_α) ∩ J⁺(x) contains a curve from x that leaves O, so it meets ∂O. By compactness F meets ∂O. Contradiction. So F is not compact.
- Points of F that leave every compact set, joined to x by causal curves, give an inextendible limit curve λ ⊂ F. Then I⁻(λ) ⊂ P_α for every α. ∎

For compact Cauchy surfaces this is Theorem 1.2 of García-Heveling, arXiv:2403.07782 (read). So (T) is needed only at first singularities, that is, at minimal TIPs.

**Proposition 4 (visible singularities are excluded). PROVED from (T) and 2.3.** W contains no TIP with compact trace closure.
*Proof.* Let P = I⁻(γ) ⊂ W be one. Take x, S, K from (T). Since x ∈ I⁻(γ) ⊂ W, there is q ∈ 𝓘 in the chronological future of x. Take z_n → q with z_n ∈ I⁺(x) ∩ W. If J⁻(z_n) ∩ Σ ⊂ K for all n, then the past of q has trace in K, against (A3). So for some n, z_n ∈ J⁺(S). Then S meets J⁻(z_n) ⊂ W, against Lemma 1. ∎

3.1 **Why enclosure is necessary in this proof.** Christodoulou's conjecture gives a closed trapped surface in D(U) for each neighborhood U of the closed trace. Lemma 1 puts that surface in the black hole region. This does not contradict visibility of P. The surface can lie beside the ideal point, and a signal can leave on the other side. In spherical symmetry a trapped sphere encloses the center, so this cannot occur. I have no example that satisfies the conjecture and violates (T).

## 4. One trapped surface is not sufficient

**Proposition 5. PROVED from two cited inputs.** There are asymptotically flat data for the Einstein–scalar field system, vacuum outside a compact set, whose development contains a closed trapped surface and has incomplete null infinity: A(p) stays bounded along one generator of C. The regularity in the core is that of Christodoulou's 1994 examples.

*Inputs.*
- (a) Christodoulou, Ann. of Math. 140 (1994): spherically symmetric asymptotically flat data with a naked singularity O. The scalar field can be cut off, so the data are exactly Schwarzschild, of mass m, for isotropic radius ≥ R₁.
- (b) Carlotto–Schoen, arXiv:1407.4766, Theorems 2.3 and 6.1 (read): vacuum data can be localized in cones of any angle in (0,π), and localized data can be combined. Each data set is unchanged inside its cone. The result decays like r^{−p} with p < 1. The gluing takes place in the vacuum region, so the scalar field in the core has no effect.

*Construction.* Let e be a unit vector. Keep the data (a) outside a cone N with vertex −De, axis −e, and half-angle θ′ < π/2. Put data with a trapped surface inside N. On N we have −x·e ≥ max(D, |x| cos θ′).

*Step 1: signals from N in the Schwarzschild region.* Let u₁ be the retarded time of the sphere R = R₁. For u ≤ u₁ the solution (a) is Schwarzschild. In isotropic coordinates causal curves satisfy dt ≥ n|dx|, where n = (1+μ)³/(1−μ) and μ = m/2R. Put f = −x·e − 2m log R. Then

|∇f|² = 1 + 4m(x·e)/R² + 4m²/R² ≤ 1 + 8μ + 16μ² ≤ n²,

because n² = 1 + 8μ + 30μ² + … has positive coefficients. So t + f does not decrease along future causal curves. A curve from q ∈ N that reaches {u = u₁} at radius R = s and angle ϑ from e satisfies t ≥ f(q) + s cos ϑ + 2m log s. There t ≤ s + 2m log s + u₁ + C. So s(1 − cos ϑ) ≥ Y, with Y = min_N f − u₁ − C, and Y → ∞ as D → ∞. In particular ϑ² ≥ 2Y/s and s ≥ Y/2.

*Step 2: signals in the strip u₁ ≤ u < u_*.* Here u_* < ∞ is the retarded time of O. At large r the metric is −Ω²du dv + r²dσ², with Ω², |∂_u r|, and 1/∂_v r bounded, by equations (9) and (10) of Dafermos gr-qc/0403032. A causal curve satisfies r|dϑ| ≤ Ω(du dv)^{1/2}. By Cauchy–Schwarz its change of angle satisfies

(Δϑ)² ≤ (u_* − u₁) ∫Ω² r^{−2} dv ≤ C′(u_* − u₁)/s.

If D is large, then 2Y > 4C′(u_* − u₁), and no such curve reaches ϑ = 0.

*Step 3.* So the ray ϑ = 0 at large r, for all u < u_*, lies in the domain of dependence of the unchanged data. There the new solution equals (a). The radial ingoing geodesics η_p with ϑ = 0 are the same as in (a), up to the outgoing cone of O. They have bounded affine length as p → ∞. In the new development they end there: an extension of η_p would put a point y in M whose past contains the past of O. This past contains an inextendible causal curve that starts in a compact subset of Σ, against global hyperbolicity. ∎

4.1 The cone C of 2.2 is the outer part of ∂J⁺(B_R) with R ≫ D. Its generator in the direction e is unchanged. Completeness of its other generators uses stability of the exterior for small data with decay r^{−p}, p > 1/2 (known results, not checked here). The bounded length in the direction e does not use it.
4.2 **Consequence for idea (4).** The data are small outside a large ball, so the exterior of a far cone is controlled, and a trapped surface exists. Null infinity is still incomplete. These two facts are therefore not sufficient under 2.2.
4.3 In vacuum the same construction should apply to the Rodnianski–Shlapentokh-Rothman solutions. I did not check Steps 1 and 2 for their asymptotics.
4.4 The example violates (T), as it must. It does not show that the generic statement "a trapped surface implies completeness" is false.

## 5. The main conditional theorem

5.1 **Input: Li–Zhu, arXiv:1406.0048, Theorem 2 (read). Vacuum.** Let C₀ be a complete outgoing cone with finite weighted norms (𝒪₀, 𝓡₀), and let C̲₀ be an ingoing cone with finite norm 𝓡̲₀, with C₀ ∩ C̲₀ = S₀. The data need not be small. Then the solution exists for 0 ≤ u ≤ ε and all advanced times, with Ω → 1 at infinity. ε depends only on the three norms.

5.2 **(L)** If u_* < ∞, there is an ingoing cone C̲, on which J⁻(·) ∩ Σ stays in a compact set, such that the norms (𝒪₀, 𝓡₀) of C_u outside C̲ are bounded uniformly for u₀ ≤ u < u_*. C̲ ∩ closure(W) is smooth, without focal points.

**Theorem 6 (completeness). CONDITIONAL on (T) and (L); the implication is PROVED from 2.3 and 5.1.** In vacuum, u_* = ∞, and null infinity is complete in the sense of 2.2.
*Proof.* Suppose u_* < ∞. By Proposition 4, W contains no TIP with compact trace. By Lemma 2, C̲ ∩ closure(W) has compact closure in M. So C̲ continues in M up to and through u = u_*, and its norm 𝓡̲₀ is finite there. By (L) the constant ε of 5.1 has a positive lower bound ε₀ for all cones C_u, u < u_*. Apply 5.1 at u = u_* − ε₀/2. The solution then has a null infinity up to u_* + ε₀/2. By uniqueness this region lies in M. This contradicts the maximality of u_*. So u_* = ∞, and (A4) gives A(p) ≥ c(u′ − u₀) for every u′ and all p far out. ∎

5.3 **What (T) provides and what (L) provides.** (T) makes every fixed ingoing cone regular up to u_*. (L) makes the estimate uniform as the advanced time tends to infinity. Without (L), the horizon could contain outgoing rays that never reach a complete cone, although the Bondi time is finite.

5.4 **Comparison with convergence to Kerr.** A solution that converges to Kerr in weighted norms has bounded norms on every finite u-interval, so it satisfies (L). (L) also allows mergers, any number of black holes, and norms that grow without bound as u → ∞. It is therefore strictly weaker as a condition on the norms.

5.5 (T) is needed only for TIPs contained in W. A singularity inside a black hole needs no hypothesis.

## 6. The gap condition

6.1 Let S_p be a spacelike surface element through p ∈ C, orthogonal to L̲. Along its ingoing null congruence write the area element as (a/r(p))² times its initial value, so a(0) = r(p). Put κ = −a′(0) = −½ r trχ̲(p), and Q(t) = ½∫₀ᵗ(|χ̲̂|² + Ric(L̲,L̲)) a ds. Q has no dimension.

**Theorem 7. PROVED.** While a > 0:  (r(p) − a(t))/(κ + Q(t)) ≤ t ≤ (r(p) − a(t))/κ, where κ > 0.
*Proof.* Raychaudhuri gives a″ = −½(|χ̲̂|² + Ric(L̲,L̲)) a ≤ 0. So κ ≤ −a′(s) = κ + Q(s) ≤ κ + Q(t) for s ≤ t. Integrate. ∎

6.2 **Corollary (gap criterion). PROVED.** Let ℓ_W(p) be the affine length at which η_p leaves W or ends. If a reaches 0 earlier, use that parameter in its place. Let a_exit be the value of a there. Suppose κ ∈ [κ₁, κ₂] and Q ≤ Q₀, with κ₁ > 0. Then ℓ_W → ∞ if and only if r(p) − a_exit(p) → ∞. If ℓ_W → ∞ along every generator, null infinity is complete in the sense of 2.2. Bounded Q can be weakened to (r − a_exit)/(κ + Q) → ∞.
(If a reaches 0 before the exit, the lower bound for the length still holds. The "only if" part assumes that this does not occur.)

6.3 **Meaning.** Incomplete null infinity requires one of two events, for a sequence of rays from r → ∞. Either the ray leaves W or ends while its area radius is still within a bounded distance of r, or the focusing Q is unbounded. The trivial bound is a_exit ≤ r. Any gain that tends to infinity is sufficient. No bound by the mass is needed.

6.4 **Theorem 8 (use of marginally trapped surfaces). PROVED.** Let ingoing cones start at spheres S_v ⊂ C of area 4πr_v², r_v → ∞, and stay smooth until they meet a cross-section Σ_v, for example a marginally outer trapped surface. Suppose κ ≤ κ₂, and let ⟨Q⟩ be the mean of Q over S_v. If |Σ_v| = o(r_v²) and ⟨Q⟩ = o(r_v), then for each A the fraction of S_v whose generators are shorter than A tends to 0.
*Proof.* The mean of a² on Σ_v is |Σ_v|/4π. By Chebyshev, a ≤ r_v/2 except on a fraction |Σ_v|/(πr_v²). By Markov, Q ≤ λ except on a fraction ⟨Q⟩/λ. Outside both sets the length is at least r_v/(2(κ₂+λ)). Choose λ_v with ⟨Q⟩ = o(λ_v) and λ_v = o(r_v). ∎

6.5 **Relation to the Penrose inequality, idea (3).** |Σ_v| ≤ 16πM² is much more than Theorem 8 needs. So a Penrose inequality for the marginal surfaces Σ_v, *plus existence of the ingoing cones up to Σ_v*, plus the focusing bound, gives completeness for almost all directions. A strict inequality or a gap adds nothing. The inequality does not give existence of the cones. In the example of Section 4, cones in the direction e reach the singular cone of O before they reach any marginal surface. Definition 2.2 needs all directions, so it needs a pointwise bound on a.

6.6 Ellithy, arXiv:2605.18730 (read: introduction and hypothesis) proves the spacetime Penrose inequality under a late-time hypothesis that is weaker than convergence to Kerr. That hypothesis assumes a regular exterior chart for all late times. So it assumes the existence that is needed here.

## 7. Check: spherical symmetry gives Dafermos's theorem

7.1 **(T) follows from one trapped sphere. PROVED for the scalar field, from Dafermos's extension principle Σ_T′.** Let S = (u_S, v_S) be trapped, and let P = I⁻(γ) have compact trace. Let b = (u_b, v_b) be the limit of γ in the quotient, with v_b finite.
- If u_b > u_S: take x ∈ γ with u(x) > u_S. A point y ∈ J⁺(x) outside J⁺(S) has v(y) < v_S. So its trace is in a fixed compact set.
- If u_b ≤ u_S: the outgoing ray through S starts at a regular point of the center, so no boundary point with u ≤ u_S is on the center. Let b′ ≤ b be a causally minimal boundary point in the closed rectangle J⁻(b) ∩ J⁺(q), with q near b. By Σ_T′ there is a trapped sphere in J⁻(b′). The trapped set is open, so one also exists in I⁻(b′). (The marginal set has empty interior for the scalar field.) Late points x ∈ γ lie in its future, so J⁺(x) \ J⁺(S′) is empty.

7.2 The gap condition is Dafermos's Lemma 3: r ≤ 2M_f on the horizon. The bound on the focusing is his inequality (10).

7.3 So the step works in symmetry because there is one center, and because the Hawking mass bounds both a_exit and Q. Without symmetry each of these facts must be replaced.

## 8. What is published toward (T) and (L), and the first failing line

| item | status |
|---|---|
| Exterior of a far cone, small exterior data (Christodoulou–Klainerman; Klainerman–Nicolò; Shen) | Known. It gives C and a 𝓘 for early retarded times. It gives no information at later retarded times |
| Extension of 𝓘 by a short retarded time, large data (Li–Zhu 1406.0048, 1502.06257; conformal version 2104.14948) | Known. ε depends on the norms. This is the continuation criterion in 5.1 |
| Completeness for all retarded time | Known near Minkowski, near some large dispersive solutions (Luk–Oh 2108.13379), and near Kerr (Dafermos–Holzegel–Rodnianski–Taylor 2104.08222; Klainerman–Szeftel; Hintz 2606.28253 and Szeftel 2609.40068, recent claims) |
| Several collapse regions: Shen–Wan 2506.16117 (read in part) | They *assume* weak censorship to conclude that black holes form |
| "Trapped surface plus conditions implies completeness", no symmetry | Not found |
| (T), or Christodoulou's conjecture, in vacuum | Open. Luk's ICM article, Conjecture 4.8 (read): "far out of reach" |

8.1 **First failing line for (L).** By Proposition 4 and Lemma 2, for each fixed v the cone C̲_v is smooth up to u_*. Let N(v) be a scale-invariant norm of C̲_v ∩ {u₀ ≤ u ≤ u_*}, with two or three angular derivatives of rχ̲̂. N(v) is finite for each v. Is sup_v N(v) finite?
- Known: ∫∫ |news|² du dω ≤ C·M for u < u_*, by mass loss and positivity of the Bondi mass.
- Missing: a bound on angular derivatives of the news as u → u_*. The commuted estimates contain terms (curvature × derivative of shear) that the mass does not control at large r, unless N(v) is already small compared with a power of v.

8.2 **A smaller target (CONJECTURE, not proved here).** There is δ > 0 such that liminf v^{−δ}N(v) = 0 implies sup_v N(v) < ∞. Reason: on [u₀,u_*] × [v,∞) the u-length is v^{−1} in units of the radius, and the data on C_{u₀} have size M/v there. The transport equations in v then have integrable coefficients. This is the regime of the short-pulse method, with an amplitude below the trapping threshold. A proof would reduce (L) to one sequence of cones on which N grows slower than v^δ. It uses known techniques, and I consider it the best next step.

8.3 **First failing line for (T).** A breakdown criterion in scale-invariant norms for a TIP in vacuum. The monotone quantities that I know do not replace it: Hawking mass along inverse mean curvature flow, and Bondi energy on null cones near Schwarzschild. They bound integrals over spheres. They do not prevent concentration in small angular regions.

## 9. The five ideas

9.1 **Exterior theorems:** they give C and early retarded times only (Section 8).
9.2 **Extension principle:** the correct analog is (T) with (L), and (T) is needed only at minimal TIPs in W.
9.3 **Penrose inequality:** it bounds a_exit, more strongly than necessary. It does not give existence of the ingoing cones (6.5).
9.4 **Weaker completeness:** Definition 2.2 does not make a trapped surface plus exterior control sufficient (4.2). I did not decide this for Definition 2.1.
9.5 **Counterexample to the naive form:** yes, by a second body (Section 4).

## 10. Search record and limits

10.1 arXiv: 8 abstract queries. INSPIRE: full forward list of gr-qc/0403032 (91 entries, titles read). Zenodo: 3 phrase queries, no relevant proof. GitHub and Physics Commons: 5 queries; issues 8425, 11843, and 12532 read in part. Web: 8 searches. Hexagon was covered only by web search. The INSPIRE query for forward citations of Christodoulou 1999 failed, so that list is not checked. The Dafermos–Rodnianski Price's law paper was seen only in a search summary.
10.2 Proposition 5 and Theorem 6 need a second reader. Check first: Step 2 of Section 4, assumption (A1), and the use of Li–Zhu with their regularity classes.
10.3 Assumptions (A1) to (A4) are natural, but I did not derive them from the published exterior theorems.

**Implication:** the trapped-surface step does not need the final state of collapse. It needs an enclosing trapped surface at each visible first singularity, and estimates on finite retarded-time intervals. Both are open.
**Verdict: good** for the plan, because the required statement is much weaker than convergence to Kerr. **Neutral** for the conjecture itself, because no open part of it is closed.
