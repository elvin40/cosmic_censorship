# Entropy, the second law, and weak cosmic censorship: a critical test (2026-12-30)

Model for all computations: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, units G = c = ħ = 1. One author, no second reader. Scripts and logs: `entropy/`.

Labels: PROVED (short argument here), CITED (source named; [R] = I read the relevant source text, [A] = abstract only, [M] = memory, not opened), NUMERICAL (double precision), FORMAL (argument with a gap), SPECULATIVE. "Campaign" results are cited by file name and have no outside referee.

Notation of RAYMEAN.md. V = start radius of an ingoing ray that ends at the regular center. ζ = rφ_r on the ray. A(r) = ∫₀^rζ²dr′/r′. e^K = mean of e^A over dr/V. T = relative entropy of the density e^A/∫e^A with respect to dr/V. μ = 2m/r, a = μ/(1−μ), μ₀ = μ at the start of the ray. κ = s∂_sK for data s·h. C = past cone of a first singular point O, t = −log r on C.

## 0. Results

| no. | statement | label |
|---|---|---|
| 0.1 | "Second law implies censorship" fails as a general principle, for five independent reasons (B1). The strongest: a time-reversal-symmetric state function that never decreases is constant on regular solutions; and in D = 5 the horizon area grows by 37 % while censorship fails. | PROVED / CITED [R] |
| 0.2 | The light-sheet entropy bound holds on the past cone of **every** first singular point, naked or not, with a margin. So it cannot force trapping. | PROVED (B1.6) |
| 0.3 | Sharper form in spherical symmetry: the largest entropy flux that the Flanagan–Marolf–Wald hypothesis allows is at most **μ₀·(Area/4) = 2πmr**. It reaches Area/4 only for a marginally trapped sphere. | PROVED, checked numerically (B1.6); not found in the searches |
| 0.4 | **Exact geometric meaning of K and T.** e^K = (affine length Λ of the ray)/V, with dr/dλ = −1 at the center. So e^{−2K} = Area/(area of the flat light cone with the same affine length). T = relative entropy of the affine measure dλ/Λ with respect to dr/V. | PROVED, checked to 5 digits (B2.1) |
| 0.5 | So K ≥ 0 is the spherical case of the known light-cone theorem. The *fixed-profile* part of our inequality is an identity for this measure. | PROVED; theorem CITED [A] |
| 0.6 | The feedback term has **no** counterpart in the entropy bound, in the Sorce–Wald inequality, or in quantum focusing. All of these compare quantities inside one spacetime (or at second order around a stationary black hole). Ours compares nearby spacetimes at fourth order and higher. | PROVED for the entropy bound (B2.3); by inspection for the others |
| 0.7 | At second order the quantity with a true second law has the dimension of area, and the scale-invariant quantity K₂ is not monotone. This is the usual obstacle of a non-critical monotone quantity. | PROVED and NUMERICAL (B2.6) |
| 0.8 | Of seven candidates for an entropy production toward a singular point, five fail. One survives in part: the window variance of ζ on C has a positive lower bound for smooth naked points with ε ≤ a ≤ 1−ε. | PROVED, given DRIFT.md Theorem 5 (B3.3) |
| 0.9 | A version without ε is a precise conjecture (B3.5). It agrees with echoing solutions 1 to 5. It would not prove censorship, because the echoing solutions satisfy it. | SPECULATIVE; NUMERICAL support |

0.10 **Plain meaning.** Entropy does not explain why naked singularities should be unstable. The entropy bounds follow from the focusing of light rays, and naked solutions also obey this focusing. Our inequality uses the same geometry of a light cone, and this gives a clean interpretation. But the open part of our inequality is about how the field responds when it is made stronger. No entropy argument that I found contains information on this.

---

# Part A. Literature

**Search effort.** 21 web searches; 21 arXiv keyword queries; 12 INSPIRE citation-list queries; 4 Zenodo and 3 GitHub queries. Physics Commons, Zenodo, GitHub, and preprints.org also through one web search limited to these domains. Hexagon only through two general web searches: I did not query its own search page. This is not a complete search.

## A1. The area theorem and its hypothesis

- A1.1 Hawking–Ellis, Proposition 9.2.7 (read as quoted in gr-qc/0001003, Appendix B [R]): area increase for *regular predictable spaces* with the null energy condition. This contains **strong future asymptotic predictability**: J⁺(S) ∩ closure of J⁻(𝓘⁺) lies in the domain of dependence of S. In words, everything outside and on the horizon is determined by the data. This is the hypothesis of cosmic censorship type.
- A1.2 Chruściel–Delay–Galloway–Howard, gr-qc/0001003 [R]. Theorem 1.1: area is nondecreasing if one of these holds:
 - (a) the spacetime is globally hyperbolic, with a conformal completion whose 𝓘⁺ is "H-regular", and the null energy condition holds on the past of 𝓘⁺;
 - (b) **the generators of the horizon are future complete**, and the null energy condition holds on the horizon;
 - (c) there is a globally hyperbolic conformal completion, with the same energy condition.
 No differentiability of the horizon is assumed.
- A1.3 They state that the Hawking–Ellis justification of one step (Proposition 9.2.1) is wrong as written. They do not know if the theorem holds under the original hypotheses.
- A1.4 **Consequence.** Censorship is an input of the original theorem. Version (b) replaces it by completeness of the horizon generators. This is also a global regularity hypothesis, but only on the horizon. In no version is censorship an output. Minguzzi 1406.5919 [A] continues this line.

## A2. Attempts to destroy a horizon

- A2.1 Wald 1974 [M]: an extremal Kerr–Newman black hole cannot be overcharged or overspun by test matter. Hubeny gr-qc/9808043 [A]: a slightly non-extremal one can, if back-reaction is neglected. Jacobson–Sotiriou 0907.4146 [A]: the same with spin; radiative and self-force effects neglected.
- A2.2 **Sorce–Wald, 1707.05862 [R].** Background: a Kerr–Newman black hole. Matter with the null energy condition falls in completely. Assumed: no perturbation near the bifurcation surface at early times; the non-extremal hole is linearly stable; the first-order process is optimal, δM = Ω_HδJ + Φ_HδQ. Proved:
  δ²M − Ω_Hδ²J − Φ_Hδ²Q ≥ −(κ_H/8π) δ²A^{KN}.
 Then M² − Q² − J²/M² is at least a perfect square, up to O(λ³) and mixed higher orders. So no violation at **second order**. This is a statement on perturbations of a black hole. It is not a theorem on collapse.
- A2.3 *Origin of the sign.* Canonical energy flux through the horizon is ≥ 0 (squared shear, electromagnetic flux, matter flux).
- A2.4 *Relation to the Penrose inequality.* The paper does not mention the Penrose inequality (text search of the source). Hollands–Wald 1201.0463 [R, introduction] prove 𝓔 = δ²M − ΣΩ_Aδ²J_A − (κ_H/8π)δ²A, and that positivity of 𝓔 on suitable perturbations is equivalent to a **local Penrose inequality** δ²𝒜 ≤ δ²Ā, where Ā is the area of the stationary hole with the same M, J. *One-line link [PROVED, algebra]:* for the final parameters, (κ_H/8π)δ²Ā = δ²M − Ω_Hδ²J − Φ_Hδ²Q + (κ_H/8π)δ²A^{KN}, and δ²A_B = 0. So the Sorce–Wald inequality is δ²A_B ≤ δ²Ā, the same statement with charge and infalling matter.
- A2.5 *Later work* [title or abstract]: BTZ 1902.00949; higher-dimensional 1712.07342; higher order 2004.12120 and 2108.03454; many papers for other black holes. A second group (about 25 papers, 2017–2024) tests "second law and censorship" for test particles in a phase space with pressure. They are perturbations of a black hole and are not relevant to collapse.
- A2.6 Lin–Ning–Chen 2211.17225 [R in part]: "the second law implies weak censorship" for near-extremal holes in higher-derivative gravity. The input is δS = 0, δ²S ≥ 0 for Wald entropy, and that the final state is in the black hole family. They say that a horizon exists for sufficiently small perturbations. So the claim is again local around a black hole.
- A2.7 2502.10133 [A]: a neutrino field can overspin an extremal hole exactly when the second law is violated. This gives equivalence in one setting, and shows that the energy condition is the real input.

## A3. Entropy increases and censorship fails

- A3.1 **Lehner–Pretorius 1006.5960 [R in part].** Five-dimensional black string. The horizon area rises to (1.369 ± 0.005) times the initial value, close to 1.374 for the final black hole. During this the string pinches off at finite time, with no fine tuning. So the second law holds and *drives* the process to a naked singularity.
- A3.2 The same type: black rings, D = 5 (Figueras–Kunesch–Tunyasuvunakool 1512.04532 [A]); black hole collisions, D = 6, 7 (Andrade–Figueras–Sperhake 2011.03049 [A], "open set of initial conditions"), and large D (Andrade–Emparan–Licht–Luna 1812.05017 [A]). Entropy production in these processes: 2005.14498 [A].
- A3.3 D = 4 with negative cosmological constant: Crisford–Santos 1702.05490 [A]; Crisford–Horowitz–Santos 1709.07880 [A] (the counterexamples disappear if charged particles obey the weak gravity bound); vacuum version 1805.06469 [A]. de Sitter: 2405.07728 [title].

## A4. Gravitational entropy and light-sheet bounds

- A4.1 Penrose's Weyl curvature hypothesis [M]. Clifton–Ellis–Tavakol 1303.5612 [A]: an entropy from the Bel–Robinson tensor. In spherical symmetry with a scalar field the Weyl tensor is not free. It is fixed by m and the field, so these proposals add no independent quantity.
- A4.2 **Flanagan–Marolf–Wald (FMW), hep-th/9908070 [R].** Bousso's bound S ≤ Area/4 on a light-sheet follows from the Raychaudhuri equation and one of two hypotheses on an entropy flux s^a. (i) abs(s·k) ≤ π(λ_∞−λ)T_{ab}k^ak^b, with λ_∞ the end of the generator; this also gives S ≤ (A−A′)/4 and the generalized second law. (ii) (s·k)² ≤ T_{kk}/16π and abs(k^ak^b∇_as_b) ≤ πT_{kk}/4; this gives only S ≤ A/4. A footnote permits the squared shear in place of matter energy.
- A4.3 Bousso–Flanagan–Marolf hep-th/0305149 [R in part]: simpler conditions; Bousso hep-th/0210295 [A]: S ≤ πMx for weakly gravitating systems.
- A4.4 **Husain gr-qc/0307070 [R in part], "Probing entropy bounds with scalar field spacetimes".** The closest paper to our model. An explicit massless scalar field solution with a naked timelike singularity. Entropy flux defined as √(2σ)∂_aφ. Result: the bound S ≤ A/4 holds in all cases tested, the bound S ≤ (A−A′)/4 is violated near the apparent horizon, and the FMW conditions (ii) are not necessary. **So the entropy bound was found to hold next to a naked singularity.** Six citing papers, none on censorship for this model.
- A4.5 Quantum bounds: Bousso–Casini–Fisher–Maldacena 1404.5635 [A]; quantum focusing 1506.02669 [A]; quantum null energy condition 1512.06109 [A]. **The quantum focusing conjecture in its general form is now reported to fail**, also in the Minkowski vacuum of brane-world gravity (Shahbazi-Moghaddam–Tran, 2612.39793, December 2026 [A]). A restricted form survives.
- A4.6 Cavalletti–Manini–Mondino 2408.08986 [R, introduction]: the null energy condition is equivalent to concavity of the Shannon entropy power along optimal transport of measures inside null hypersurfaces. Applications: a sharp light-cone theorem and the area theorem. Earlier: Ketterer (cited there). This is the closest rigorous theory of "entropy and focusing".
- A4.7 Light-cone theorem: Choquet-Bruhat–Chruściel–Martín-García 0905.2133 [A]; Grant 1008.0524 [A].
- A4.8 Hollands–Ishibashi 1904.00007 [R in part]: for a coherent state around a stationary black hole, d/dt(S + A/4) = 2πF at second order, S = relative entropy, F = radiated flux. D'Angelo 2105.04303 [R in part]: the same type of formula for a scalar field on a dynamical spherical black hole. These are the only rigorous formulas found that relate the entropy of a *classical wave* to focusing. Both start from a black hole.

## A5. Censorship derived from entropy; entropy of critical collapse

- A5.1 Barve–Singh gr-qc/9705057 [R] (essay, 1997): naked singularities are initial singularities with divergent Weyl curvature, so the Weyl curvature hypothesis forbids them. This is a postulate added to general relativity, not a derivation. 14 citing papers; follow-up 2211.11017 [R in part], heuristic.
- A5.2 **Kumar 2603.13957 [R], "A Quantum Weak Cosmic Censorship and Its Proof"** (one author; I found no referee record). It does not prove censorship. Assumption (A3) says that the generalized entropy has *no finite limit* at the singularity. Assumption (A1) is focusing on each generator. Then a surface with zero quantum expansion exists by the intermediate value theorem. On a light ray that ends at a central naked singularity the area tends to 0, so the area term has a finite limit, and (A3) fails. The relevant case is excluded by hypothesis. (A1) is also stronger than the restricted focusing that survives A4.5.
- A5.3 Bousso–Shahbazi-Moghaddam 2201.11132 [R in part]: a region with more entropy than Area/4 and contracting light rays contains an incomplete light ray. It predicts a singularity. It says nothing about visibility.
- A5.4 Bousso–Shahbazi-Moghaddam–Tomašević 1909.02001 [R in part]: quantum Penrose inequality. They count fine-tuned scalar collapse among the known violations of classical censorship, and they say that a quantum version is *still to be formulated*.
- A5.5 Engelhardt et al. 2402.03425 [A], "Cryptographic censorship": pseudorandom boundary time evolution implies a horizon. Anti-de Sitter holography only. 2404.10810 [A] is on strong censorship.
- A5.6 2509.03584 [R in part]: one-loop quantum corrections of self-similar critical solutions produce a horizon and a mass gap. The mechanism is violation of the energy condition by quantum effects. It is not an entropy argument.
- A5.7 Yang 2010.07756 [A]: censorship implies an entropy bound for stationary black holes at fixed temperature; proved for static holes. The direction is censorship ⇒ entropy.
- A5.8 **Not found:** any paper on entropy or thermodynamics of the Choptuik solution in the sense needed here; any proof of instability of naked singularities from entropy; our identity for K and T; inequality (G). arXiv "critical collapse" + "entropy" gives four papers, none relevant.
- A5.9 *AI-written or self-published items* seen by title only: Zenodo 16181570, 4084454, 21876795; GitHub richardsondx/lean-cosmic-censorship (states the conjectures, no proof). None is useful.

---

# Part B. Analysis

## B1. Why "second law ⇒ censorship" fails

- B1.1 **Time reversal [PROVED].** *Lemma.* Let S be a function of Cauchy data with S(x) = S(x̄), where x̄ is the time-reversed datum. Suppose S(x_τ) ≥ S(x₀) for every regular development from x₀ to x_τ. Then S is constant on every regular development. *Proof.* The development of x̄_τ is regular and reaches x̄₀. So S(x₀) = S(x̄₀) ≥ S(x̄_τ) = S(x_τ). ∎
 The solution is regular up to the first singular point. So before the singularity a second law has content only for quantities that contain an arrow of time by definition: a future horizon, future trapped surfaces, or a flux through a boundary. A future horizon is what must be proved to exist.
- B1.2 **Circularity [CITED, A1].** The area theorem needs predictability, or completeness of the horizon generators.
- B1.3 **No entropy at the threshold [CITED/PROVED].** At the threshold of collapse there is no black hole. Slightly above it M ~ (p−p*)^γ with γ ≈ 0.374, so the horizon area ~ (p−p*)^{2γ} tends to 0. The entropy gained by forming a black hole tends to zero, so there is no entropy barrier between collapse and a naked singular point.
- B1.4 **A counterexample to the implication [CITED, A3.1].** In D = 5 all hypotheses that are local (energy condition, area increase along the evolution) hold and censorship fails. So a proof in D = 4 must use something that is special to D = 4 or to the matter model. The second law is not such a property.
- B1.5 **A classical field has no entropy [CITED].** A classical wave is a coherent state. It is obtained from the vacuum by a unitary operator that factorizes between a region and its complement, so its vacuum-subtracted entropy is zero (this is the basis of the coherent-state results in A4.8). So for this model "matter entropy" is zero, and a bound S ≤ A/4 says 0 ≤ A. Every nonzero entropy flux is a choice, for example A4.4. The *relative* entropy is not zero, and it is used in B2.6.

B1.6 **"A light-sheet bound on the past cone forces trapping": FAILS.**
- *Proposition 1 [PROVED].* Let an ingoing light cone start at radius V with μ₀ < 1 and end at r = 0 (regular or singular). Let S_max be the largest entropy flux allowed by FMW hypothesis (i). Then
  (1) S_max = π∫ℓr²φ_ℓ²dℓ ≤ μ₀·πV² = μ₀·Area/4 = 2πmV,
 where ℓ is the affine distance to the end point.
 *Proof.* 4πT_{kk} = φ_ℓ², and the Raychaudhuri equation is r″ = −rφ_ℓ². So r is concave, and ℓr′ ≤ r → 0 at the end. The sphere area is 4πr², so S_max = −π∫ℓ r r″dℓ ≤ πV·(−∫ℓr″dℓ) = πV(V − Λr′(Λ)). Here r ≤ V because r′ > 0. From (2.1) and (2.2) of RAYMEAN.md, Λr′(Λ) = V(1−μ₀) for a regular center. For a singular end, put q = 1−μ, E = ℓr′/r. On the cone, with t = −log r, q′ = (1+ζ²)q − 1 and E obeys the same linear equation. Both are bounded, and bounded solutions are unique because the homogeneous solution grows at least like e^t. So E = q. ∎
- For a smooth naked point the bound is far from saturated. On the self-similar cones of Christodoulou's family with parameter K_* = k²: μ = K_*/(1+K_*), and exactly S_max = (μ/2)·Area/4 [PROVED]. The naked range k² < 1/3 gives at most 1/8 of Area/4.
- *Reason.* The bound uses only the Raychaudhuri equation and the energy condition. All solutions of the model obey both. So no contradiction with nakedness can appear. **This applies to every entropy bound that is a theorem of FMW type.**
- (1) is Bekenstein's bound 2πER with E the Hawking mass, at any field strength. "Entropy near Area/4 implies almost trapped" is true, but it needs a hypothesis on the entropy that singular points do not satisfy.

B1.7 **What survives in D = 4.**
- (i) *With a black hole present:* area theorem plus final state gives the Penrose inequality, and at second order the local Penrose inequality (A2.4), which is equivalent to linear stability. This is rigorous, but it needs a horizon with nonzero surface gravity. The threshold solution has none.
- (ii) *An inequality on data implied by censorship that is not the Penrose inequality.* From the literature: the version with angular momentum (PENROSE.md 1.3), and Yang's bound (A5.7), which concerns stationary holes. For the spherical scalar field angular momentum is zero, the Penrose inequality is a theorem, and I found no further inequality. Bondi mass and horizon radius give only M_final ≥ r_horizon/2.

## B2. Is ½s∂_sK ≥ K + T an entropy bound?

B2.1 **Proposition 2: exact dictionary [PROVED].** On the ray let λ be affine, with dr/dλ = −1 at the center, and Λ the affine length from the start sphere to the center. Then
- e^{A(r)} = abs(dλ/dr), (2)
- e^K = Λ/V, so K = ½log(Area of the flat cone of affine length Λ / Area), (3)
- T = D(dλ/Λ ‖ dr/V), and K + T = affine mean of log abs(dλ/dr), (4)
- A(V) = log of the ratio of abs(dr/dλ) at the center and at the start. (5)

*Proof.* With b = abs(dr/dλ), the Raychaudhuri equation is b_r = −rφ_r²b, so (log b)_r = −ζ²/r. This is (2). Integrate over r for (3). (4) is the definition of relative entropy. ∎
- *Check* (`sheet.py`): four data, 0.3 to 0.99 of threshold, 401 and 1601 rays. K and log(Λ/V) agree to 5 digits, and so do the two forms of T. Example "one pulse", 0.99: 0.49578, 0.49578; T = 0.02625, 0.02625.
- Hence **K ≥ 0 is the light-cone theorem**, and (G) reads:
  (6) ½ s∂_s log Λ ≥ (1/Λ)∫log abs(dλ/dr) dλ.
 In words: the affine length of the light cone of fixed radius V grows with the amplitude at least at the rate given by the mean logarithm of its own stretching.

B2.2 **The model equations next to the entropy-bound proof.**

| | FMW proof | our problem |
|---|---|---|
| equation | G″ = −4πT_{kk}G, G = √(area factor) | r″ = −φ_ℓ²r. The same equation, G = r/V |
| monotone quantity | area decreases, slope increases | same |
| weight of the energy flux | (λ_∞−λ)·area: S_max = π∫ℓr²φ_ℓ²dℓ | at second order K₂ = ∫(1−r/V)ζ²dr/r |
| conclusion | an upper bound for **one** weighted flux by the area, in **one** spacetime | a lower bound for the **amplitude derivative** of log Λ |
| input beyond NEC | hypothesis on s^a | the wave equation |

 For the modular weight ℓ(1−ℓ/Λ) of A4.5, put Q = 2π∫ℓ(1−ℓ/Λ)r²φ_ℓ²dℓ.
- *Proposition 3 [PROVED].* At any amplitude with μ₀ ≤ 1: Q ≤ ½·Area·(1 − e^{−K}). *Proof.* Two integrations by parts give −∫ℓ(1−ℓ/Λ)r″dℓ = (2/Λ)∫r dℓ − V. Use r ≤ min(ℓ,V), so ∫r ≤ VΛ − V²/2. Multiply by the bound r ≤ V. ∎ Checked in `sheet.py`.
- At second order dK₂ = dQ/(2πr²): K₂ is the weighted flux Q in units of the *local* area. This is a real relation, but it goes from flux to focusing. It gives a lower bound for K, and nothing for s∂_sK.

B2.3 **(i) Covariant entropy bound: analog in the kinematic part, unrelated in the feedback part.**
- For a fixed profile ζ(r) scaled by s, (4) and the quadratic exponent give ½s∂_sK = K + T *exactly*. This is the thermodynamic identity β∂_βlog Z = log Z + D with β = s². So the "plain-scaling part" on one ray is an identity, not an inequality. On cones it is RAYMEAN.md Theorem 6.
- In general ½κ − K − T = affine mean of ∫₀^r ζ(s∂_sζ − ζ)dr′/r′. The response s∂_sζ − ζ at fixed r is the feedback.
- *Proposition 4 [PROVED].* No argument that uses only the Raychaudhuri equation on the ray, the energy condition, and regularity at the center can prove (G). *Proof.* These conditions put no constraint on s∂_sζ: for each smooth ζ and each smooth η vanishing at the center there is a one-parameter family of profiles with s∂_sζ − ζ = η. The choice η = −ζ makes ½κ = 0, while K + T > 0. ∎
- So the FMW argument, applied to our problem, gives (1), Proposition 3, and the identity above, and **nothing on the feedback term**. The same applies to the optimal transport theory of A4.6: it varies the measure on one null hypersurface, and we vary the spacetime.

B2.4 **(ii) Sorce–Wald / canonical energy: analog of form only.**
- Common structure: a second variation of an area-type quantity is bounded by a positive quadratic flux.
- Differences. (a) Their background is a stationary black hole with a Killing field, and the sign comes from the horizon flux of a conserved current. Our background at lowest order is flat space, and K₂ = ∫(1−r/V)ζ²dr/r. Its weight 1/r relative to the energy flux is singular at the center. I found no Killing or conformal Killing field that has this flux. (b) At second order (G) is the identity ½κ₂ = K₂. **Its first content is at fourth order** (RAYMEAN.md Theorem 1). Canonical energy is quadratic and stops before this order.
- A useful parallel would be a canonical energy around the threshold solution. It has no Killing field, only a homothety, or a discrete one. A flux with a sign is not known there. This is the known obstacle of the campaign and not a new route.

B2.5 **(iii) Quantum focusing: unrelated.** For a coherent state the entropy variation vanishes (B1.5), so quantum focusing reduces to the Raychaudhuri inequality b_r ≤ 0. It is again a statement on one ray in one spacetime.

B2.6 **Why the quantities with a real second law do not help [PROVED at second order].**
- For flat space, ψ = rφ, h = ∂_vψ. With the improved stress tensor, the relative entropy of the coherent state in the diamond of the ray V is S_rel(V) = 2π∫₀^Vu(1−u/V)h(u)²du (standard modular flow of the diamond; FORMAL at the level of the choice of stress tensor). It is monotone: dS_rel/dV = 2π∫(u/V)²h²du ≥ 0. This is the second law of this problem.
- S_rel has the dimension of area. S_rel/V² and K₂ are scale-invariant, and both decrease for some data. In 60 random data (`mono2.py`), the most negative relative step in V was: S_rel none; Q −1.6 %; K₂ −11 %; S_rel/V² −13 %.
- As V moves to a singular point at small scales, S_rel relative to that scale has no bound from its monotonicity. So the monotone quantity does not control blow-up, and the critical quantity is not monotone. This agrees with REFLECT.md 1.3 and WCC.md 2.1.

## B3. Entropy production toward a singular point

B3.1 **Requirements.** (a) Finite for regular solutions. (b) A positive lower bound of the rate for smooth naked points. Rough self-similar and slowly drifting examples must have rate 0 or arbitrarily small, since no bound can hold for them. On C put q = 1−μ. Then q′ = (1+ζ²)q − 1, and ζ = dφ/dt up to sign.

B3.2 **Candidates.**

| candidate | rate on the k-family (rough, naked for k² < 1/3) | smooth points | verdict |
|---|---|---|---|
| T at arrival | does not accumulate: 0 ≤ T ≤ log(1+a₀) | bounded | **fails** as production |
| ∫ψ(a)dt, ψ = (1+a)log(1+a) − a | ψ(k²) > 0 | bounded below only if a is | **fails**: not selective; needs the open lower bound of MINIMAL.md 4.2.1 |
| ∫ζ²dt, or ∫a dt | k² | the same total: mean ζ² = mean a | **fails**: this is the blueshift γ. It is known to diverge at every singular point, and a rate bound is the open step itself |
| flux weighted with μ | k⁴/(1+k²) | – | **fails**, same reason |
| accumulated S_max or Q | decreases like r² | – | **fails**: total is finite because the area tends to 0 |
| relative entropy J of ζ²dt in a window with respect to dt | 0 | J > 0 on solutions 1 to 5 | does not see a sign change of ζ with constant ζ²; replaced by the next line |
| **variance of ζ in windows of t** | 0 | positive lower bound, B3.3 | **survives in part** |

B3.3 **Proposition 5 [PROVED, given DRIFT.md Theorem 5].** For each ε > 0 there are L, δ > 0 that depend only on ε. Let O be a smooth *naked* first singular point (with the hypotheses of that theorem) and ε ≤ a_C ≤ 1−ε at late times. Then for all late t
 (7) min over c of ∫_t^{t+L}(ζ_C − c)²dt′ ≥ δ.
*Proof.* Suppose the minimum is < δ, with minimizer c. Unit-window integrals of ζ_C² are at most 1 + log 2, so c is bounded. Let q_* = 1/(1+c²). Then (q−q_*)′ = (1+ζ²)(q−q_*) + (ζ²−c²)q_*. Integrate backward from the end t₁ = t+L: abs(q−q_*)(t′) ≤ e^{−(t₁−t′)} + ∫_{t′}^{t₁}e^{−(s−t′)}abs(ζ²−c²)ds ≤ e^{−(t₁−t′)} + Cδ^{1/2}. So on [t,t+L−L₁] a_C is within η of c², if L₁ is large and δ is small. Also ε/2 ≤ c² ≤ 1−ε/2, and the unit means of ζ_C ∓ abs(c) are at most δ^{1/2}. Theorem 5 gives a trapped sphere at late times. So O is not naked. ∎
- So P(t) = ∫(windowed variance of ζ)dt satisfies (a), because ζ = O(r) at a regular center, and it satisfies (b) in the range ε ≤ a ≤ 1−ε.
- It **sees smoothness**: it is 0 on rough self-similar cones, and tends to 0 per unit t on the slow drifts of DRIFT.md 2.2.
- It also sees nakedness: homogeneous collapse (k² = 1/3, smooth, trapped) has variance 0.

B3.4 **The bound is not uniform in t [NUMERICAL].** Cone data of the echoing solutions (`cone_rate.py`; solution 1 from the published table of gr-qc/0304070; 5 is only a candidate). By the symmetry φ → −φ the mean of ζ is 0. Clocks: b = ∫(1−a)dt, τ = ∫a(1−a)dt. u = ζ/√a equals ±1 on every self-similar cone. The integral of (1−a)ζ² over a period equals that of a(1−a) exactly, because (a−ζ²)(1−a) = a′(1−a)/(1+a).

| solution | P | mean of a | J | b per period | τ per period | ∫(1−a)ζ²dt per unit t | smallest window variance of u, τ-length 0.5 / 1 / 2 |
|---|---|---|---|---|---|---|---|
| 1 | 3.4455 | 0.3861 | 0.239 | 2.115 | 0.793 | 0.230 | 0.399 / 0.890 / 0.958 |
| 2 | 7.6963 | 0.6610 | 0.152 | 2.609 | 1.404 | 0.182 | 0.0075 / 0.644 / 0.931 |
| 3 | 11.3250 | 0.7677 | 0.112 | 2.631 | 1.426 | 0.126 | 0.0064 / 0.619 / 0.931 |
| 4 | 15.0115 | 0.8245 | 0.086 | 2.634 | 1.430 | 0.095 | 0.0065 / 0.612 / 0.930 |
| 5 (candidate) | 18.7316 | 0.8594 | 0.069 | 2.634 | 1.431 | 0.076 | 0.0065 / 0.611 / 0.930 |

- J and the production per unit t decrease like 1/P. If the sequence continues, no bound that is uniform in t exists. The dependence on ε at a → 1 is therefore necessary.
- In the clock τ the numbers converge to positive limits. τ stands still both on the long intervals with a ≈ 1 and at a ≈ 0.

B3.5 **Conjecture [SPECULATIVE].** There are universal L₀, δ₀ > 0 such that for every smooth naked first singular point, at late times, each window I on C with ∫_Ia(1−a)dt ≥ L₀ satisfies
 (8) min over c of ∫_I(ζ/√a − c)²a(1−a)dt ≥ δ₀.
- *In words:* a smooth naked point cannot look self-similar for long, where "long" is measured by ∫a(1−a)dt.
- *Status.* For ε ≤ a ≤ 1−ε it follows from DRIFT.md Theorem 5 by the argument of B3.3. The new content is the uniformity as a → 0 and a → 1. The table is consistent with L₀ = 1, δ₀ = 0.6. The clock is also natural in DRIFT.md: the field on C relaxes at rate a for small a, and the smooth collar grows at rate 1−a for a near 1.
- *First failing lines.* a → 1: the collar estimate loses control because the needed window is D/(1−K−c). a → 0: no lower bound of a is known (MINIMAL.md 4.2.1), and the time scale 1/a is longer than each fixed window. It is also not proved that ∫a(1−a)dt = ∞ on C.
- *Easy ways to refute it:* a sixth or higher echoing solution with a different transition; or smooth naked data with a slow passage near one self-similar cone with a near 0.

B3.6 **What production does not give.** Echoing solutions satisfy (7) and (8), and they are smooth and naked. So divergent production is a *property* of naked points and not a contradiction. To exclude or destabilize them one needs an upper budget, or a link from production to a growing mode. I have neither. The word "entropy" also adds nothing: (7) is a quantitative form of "no self-similar limit".

B3.7 **An entropy that is useful in this campaign.** The topological entropy of the limit histories (NOLIMIT.md Theorem 2) bounds the dimension of the naked amplitudes by h/β. This is information of the scale evolution, not thermodynamic entropy. It is the only entropy statement here that leads toward genericity.

---

# Part C. Verdicts

| idea | verdict | probability | reason |
|---|---|---|---|
| 1. General second-law argument | **Dead end** | about 1 % that it gives any rigorous censorship statement for this model | B1.1 to B1.6. All theorems found start from a black hole or assume the conclusion |
| 2. (G) as an entropy bound | **Dead end as a proof method.** The dictionary (2) to (6) is correct and useful for exposition | about 3 % that these techniques bound the feedback term | Proposition 4: focusing on one ray cannot contain the feedback |
| 3. Entropy production rate | **Worth one focused effort**, only as an extension of DRIFT.md Theorem 5 and not as thermodynamics | conjecture (8) true: about 55 %. One effort removes the condition at a → 1: about 15 %; at a → 0: about 7 %. Leads to censorship: about 2 % | it extends the exclusion of long self-similar stretches; it does not address echoing solutions |

The probabilities are my judgment.

**Statements to test, in order.**
- C.1 Conjecture (8) for a → 1: replace the collar window D/(1−K−c) by a window in the clock τ. First test: L₀ = 1 on solution 6, if it can be computed.
- C.2 Form (6) of (G). Its cheap use: a proof for lines through zero may be sought as a lower bound of the affine length. By Proposition 4 it must use the wave equation.
- C.3 Do not spend more time on general entropy bounds, quantum focusing, or Weyl curvature entropy for this model.

**Not checked.** The campaign inputs (DRIFT.md Theorem 5, RAYMEAN.md) were taken as stated. The choice of stress tensor in B2.6 was not derived from the modular theory. Items marked [A] were not read beyond the abstract. "Not found" in 0.3 and A5.8 refers only to the searches listed.

**Files** (`entropy/`, run inside after `. ../refcode/env.sh` with `$PY`): `sheet.py` (B1.6, B2.1, B2.2), `cone_rate.py` (B3.4), `mono2.py` (B2.6), with logs.
