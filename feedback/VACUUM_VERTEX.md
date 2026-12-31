# Vacuum naked singularities with a vertex: rigidity, a counterexample to rigidity, and what remains (2026-12-30)

One author (AI), no second reader. Script and log: `vacuum_vertex/check.py`, `vacuum_vertex/check.log`.
Labels: **PROVED** (argument here, from the named theorems; not refereed); **CONDITIONAL** (on a named statement); **FORMAL**; **CITED** (statement read at the source, proof not checked); **NUMERICAL** (published simulations); **OPEN**.
[Bk] = SCC_BACKWARD.md, [Vac] = VACUUM.md, [Nos] = NOSYM_INSTABILITY.md, [Eps] = EPS_REGULARITY.md, [Red] = FULL_WCC_REDUCTION.md, [A44] = `../astra/ROUND4_VACUUM.md`.
RSR = arXiv:1912.08478, SR = arXiv:2204.09891, TW = arXiv:2205.11715.

## 0. Results

| no. | statement | label |
|---|---|---|
| 0.1 | **Theorem 1.** Let O be a vertex with a regular past cone N and a regular interior. If N is shear-free near O, and the curvature on N is o(r⁻³) (one component o(r⁻⁴)), then the interior is flat and O is a regular point. No symmetry is assumed | PROVED (Section 2) |
| 0.2 | **Corollary.** A homothetic or discretely self-similar vacuum solution with a regular past cone is flat, or N has nonzero shear in every scale period. In particular it is flat if the homothety is null on N, or timelike inside N. This completes the argument of [A44], 44.4 | PROVED |
| 0.3 | **Theorem 2. The general rigidity statement is false.** The Kasner metric with exponents (−1/3, 2/3, 2/3) is vacuum, not flat, exactly homothetic, and real-analytic on and inside the past cone of a vertex. This past cone is itself a real-analytic cone with spherical sections. The homothety is spacelike on part of it | PROVED (Section 3) |
| 0.4 | That vertex is not naked: trapped spheres enclose it at every scale. This persists for every solution whose rescalings converge to this one on compact sets | PROVED (3.3) |
| 0.5 | **Every nonflat vacuum Kasner vertex has a smooth growing mode that is not a symmetry.** It is a twist mode. Its rate is 2\|p₁\| per unit of −log(scale), at most 2/3 | PROVED (3.4) |
| 0.6 | On every regular past cone, the blueshift exponent is at least ½ of the scale-invariant shear flux, with an exact formula | PROVED (4.1); the formula restates [Nos] 3.1 |
| 0.7 | With uniformly bounded rescaled geometry: if the interior does not become flat, the shear on N does not tend to zero on long intervals of scales | CONDITIONAL on (B) (4.2) |
| 0.8 | "Every smooth naked vacuum vertex is unstable" | **OPEN.** First unproved line in Section 7 |

**Plain meaning.** We asked whether an exactly repeating collapse of pure gravity with a perfectly smooth interior must be trivial. The answer is no: a well-known solution (Kasner) is a counterexample. But the point where it collapses is hidden behind trapped surfaces, not visible. So "smooth inside" is not enough for a contradiction. A proof must use that the point is visible. We also proved that a collapse point is trivial if no gravitational wave shear crosses its past cone.

**Implication:** the smooth case has the same structure as the scalar field, where homogeneous collapse (k² = 1/3) is the smooth hidden solution. An interior argument alone cannot exclude smooth naked vertices. **Verdict: neutral** for the conjecture: one hoped-for route is refuted, and the target is now precise.

---

## 1. Setting

**Vertex.** P is the past of a future-inextendible timelike curve in a smooth vacuum development. N is the null boundary of P. I assume, near the ideal endpoint O:
- (N1) the metric is C³ on P∪N, and N is a C³ null hypersurface ruled by an S² of generators that do not cross;
- (N2) each section S of N bounds a compact spacelike ball Ω_S in P∪N, and P near O is in the future domain of dependence of Ω_S;
- (N3) the area of the sections tends to 0 at O.

**Notation.** L = future affine tangent of a generator, 𝒟 = (area density)^{1/2}. Raychaudhuri: 𝒟″ = −½|σ|²𝒟 ≤ 0. So 𝒟 is concave. If 𝒟′ < 0 somewhere, each generator has finite affine length. Let λ → 0⁻ at its end. If 𝒟 → 0 there, 𝒟/(−λ) does not decrease.

**Canonical vector.** P_L := (−λ)∂_λ does not depend on the scaling of λ. So every isometry and every homothety that preserves N preserves P_L. Put σ_P = shear along P_L, m := −½tr χ(P_L) = −P_L log 𝒟. Then
 (1.1) 0 < m ≤ 1, P_L m = m² − m + ½|σ_P|².
In a self-similar solution P_L is the generator field, and in general it differs from the homothety K by a field that is not tangent to the generators.

---

## 2. Theorem 1: a shear-free past cone

**Theorem 1 [PROVED].** *Assume (N1) to (N3), 𝒟 → 0 on each generator, and σ = 0 on N near O. Let r = −λ, and let β_A = ½R(e_A,L,L̲,L), ρ = ¼R(L̲,L,L̲,L), ρ\* = its dual, with g(L,L̲) = −2. If |β| = o(r⁻⁴) and |ρ|+|ρ\*| = o(r⁻³) on N as r → 0, then P is flat near O, and its closure is a solid past light cone of Minkowski space. So O is a regular point.*

*Proof.*
1. *Cone metric.* σ = 0 gives 𝒟″ = 0, so 𝒟 = c(ϑ)(−λ). The induced metric on N is r²γ̂ with a fixed metric γ̂ on S². By uniformization, a rescaling of λ on each generator makes γ̂ round. The factor is bounded, so the decay hypotheses remain. Then S_r is a round sphere of radius r, and tr χ = −2/r.
2. *Curvature on N.* The traceless Riccati equation gives α = R(L,·,L,·) = 0. So β does not depend on the choice of L̲. The Bianchi equation ∇_Lβ + 2tr χ β = div α + (terms with α) = 0 gives |β| = b(ϑ)r⁻⁴. By hypothesis b = 0. Now ρ and ρ\* do not depend on L̲. ∇_Lρ + (3/2)tr χ ρ = div β + (terms with α, β) = 0 gives ρ = c(ϑ)r⁻³. So ρ = 0. The same holds for ρ\*.
3. *Gauss equation.* 1/r² = −ρ − ¼tr χ tr χ̲ + ½χ̂·χ̲̂ = −¼tr χ tr χ̲. So the mean curvature vector H of S_r is spacelike and |H| = (−tr χ tr χ̲)^{1/2} = 2/r. This is the mean curvature H₀ of the round sphere of radius r in ℝ³.
4. *Positivity of quasi-local mass.* Liu–Yau (math/0412292, Theorem 1, statement read): for a compact spacelike Ω in a spacetime with the local energy condition, with boundary of positive Gauss curvature and spacelike mean curvature vector, ∫(H₀−|H|) ≥ 0. Equality implies that the spacetime is flat along Ω and ∂Ω embeds in ℝ³. Here the integral is 0. So Ω is flat, and its data are those of a spacelike ball in Minkowski space with boundary a round sphere of a light cone.
5. *Domain of dependence.* By uniqueness of the vacuum development, the future domain of dependence of Ω is flat, and it is the solid cone with vertex O. ∎

**Remarks.**
- *Sharpness.* The radial incoming cone to r = 0 in Schwarzschild is shear-free with ρ = −2M/r³. So o(r⁻³) cannot be replaced by O(r⁻³) in step 2. (There the interior is not a regular ball.)
- *The scale-invariant bound* |Rm| ≤ Cr⁻² in the frame (L, L̲, e_A), L affine, is sufficient. It holds automatically for self-similar solutions in case (ii) below.
- *Prior work.* The light-cone theorem of Choquet-Bruhat–Chruściel–Martín-Moruno (0905.2133) proves flatness from maximal area for the cone of a **regular** vertex. Theorem 1 differs in one point: the vertex can be singular, so the initial condition at the vertex is replaced by the rate condition, and Liu–Yau replaces the characteristic uniqueness argument. I found no earlier statement for singular vertices. The proof is short, and an expert can regard it as known.

**Corollary 1 (self-similar solutions) [PROVED].** *Let Φ, Φ\*g = μ²g, 0 < μ < 1, be a homothety, or let K generate a homothety group, on P∪N, contracting to O, with (N1), (N2), and N/Φ compact. Then P is flat if and only if σ = 0 on N.*

*Proof.* Areas of sections scale like μ², so (N3) holds. N/Φ is compact and tr χ < 0 somewhere, so 𝒟 is a concave function with total area → 0. This gives 𝒟 → 0 and a finite λ on almost every generator, and step 1 extends it to all of them by continuity. Suppose σ = 0. After step 1, Φ acts on N as a homothety of a round cone, so as μ times a Lorentz transformation A.
- (i) *A is a rotation.* Then r∘Φ = μr, and the bound |Rm| ≤ Cr⁻² holds. Theorem 1 applies.
- (ii) *A contains a boost.* Let ϱ be a positive function on N with ϱ∘Φ = μϱ. In frames bounded with respect to the period, ϱ|β(P_L,·)| and ϱ²|ρ| are bounded. On a generator, |β(P_L,·)| = b r⁻³ and ρ = c r⁻³. For every generator except one, the iterates of Φ⁻¹ move it toward the repelling direction, where r scales with the factor μe^{−a}, a > 0. So ϱ ~ r^{q}, q = |log μ|/(|log μ|+a) < 1 as r → 0. Then ϱr⁻³ → ∞ and ϱ²r⁻³ → ∞. So b = c = 0 there, and by continuity everywhere. If A is a null rotation, r and ϱ differ by powers of log r only, and the same conclusion holds.
Steps 3 to 5 apply. The converse is clear for a light cone in Minkowski space. ∎

**Corollary 2 [PROVED].** *A homothetic vacuum solution with (N1), (N2) is flat in each of these cases: K is null on N; K is timelike in P.*
*Proof.* K is tangent to N. If K is timelike inside, it is causal on N by continuity. A causal vector tangent to a null hypersurface is a multiple of L. So K = fL, and L_Kg = −2g (K toward O) gives χ(K) = −g, so σ = 0. ∎

**Comparison with [A44].** The argument there uses the Bel–Robinson flux. It needs K timelike for positivity and K tangent to the generators for zero side flux. Corollary 2 shows that the second property follows from the first and that neither positivity is necessary. The correct dividing line is the shear, not the causal character of K. The hoped-for first step "K is timelike in the whole interior of the past cone" is **false** in general: the homothety can rotate the generators, and then K is spacelike near N. Minkowski space with K = scaling + rotation already shows this.

---

## 3. Theorem 2: smooth homothetic vacuum solutions that are not flat

### 3.1 The solution
g = −dt² + Σt^{2p_i}dx_i², t > 0, Σp_i = Σp_i² = 1, all p_i < 1 (this excludes only the flat triple). The direction of collapse is t → 0. The field
 K = t∂_t + Σ(1−p_i)x_i∂_i
satisfies L_Kg = 2g. Kretschmann scalar = const·t⁻⁴ ≠ 0 (for (−1,2,2)/3: 64/(27t⁴)). Let O be the ideal endpoint of the curve x = 0, t → 0. That Kasner metrics are self-similar is classical. TW, footnote 2, notes that in a Kasner metric {|K| = 0} is not a null hypersurface. This agrees with 3.2: K is tangent to N but not null on it.

### 3.2 The past cone
**Theorem 2 [PROVED].** *(i) The past of O is {x ∈ int K_t}, where K_t is the compact convex body with support function E_t(c) = ∫₀^t(Σc_i²s^{−2p_i})^{1/2}ds. (ii) For (p_i) = (−1,2,2)/3 the boundary N = ∪∂K_t is a real-analytic null hypersurface for t > 0, with spherical sections. So the solution is real-analytic on and inside the regular past cone of O, exactly homothetic, and not flat.*

*Proof.* (i) If x(s) is causal with x(0) = 0, then x(t)·c ≤ ∫(Σc_i²s^{−2p_i})^{1/2}ds by Cauchy–Schwarz, with equality exactly on the null geodesic with momentum c. E_t is finite since p_i < 1. K acts linearly and maps N to N.
(ii) Write c = (c₁,c_⊥). The integrand is s^{−2/3}(|c_⊥|²+c₁²s²)^{1/2}. For c_⊥ ≠ 0 it is s^{−2/3} times an analytic function of (c,s) near the real domain. So E_t is analytic there, and strictly convex transversally to c, as an integral of norms. The boundary points x = ∇E_t(c) form an embedded analytic surface.
 *At the poles c_⊥ = 0:* put c₁ = 1, |c_⊥| = b³. Then
 |x_⊥| = b∫₀^{t/b³}w^{−2/3}(1+w²)^{−1/2}dw = b[C₀ − (3/2)b²t^{−2/3}(1+analytic(b⁶/t²))],
 x₁ = ¾t^{4/3} + b⁴C₁ + b⁶t^{−2/3}(analytic(b⁶/t²)), C₀ > 0.
 So |x_⊥| is an odd analytic function of b with nonzero derivative, and x₁ is even in b. Hence x₁ is an analytic function of |x_⊥|² and t: x₁ = ¾t^{4/3} − C|x_⊥|⁴ + … . ∎
 (Check: (¾−x₁)/|x_⊥|⁴ → 0.003359 at t = 1, numerically stable over four decades of b.)

- *Other triples.* With the usual parameter u ≥ 1, the weights satisfy (1−p₁):(1−p₂):(1−p₃) = (1+u)²:u²:1. The metric is analytic for every triple. The cone has near its axes terms |x₃|^{u²}, |x₃|^{(1+u)²}, |x₂|^{(1+u)²/u²} [FORMAL: coefficients not computed]. These are not all smooth for u ≠ 1. The last exponent tends to 1 as u → ∞. So N is then only slightly better than C¹.
- *The mechanism.* K = −fL + Y with Y ≠ 0 tangent to the sections. Y moves the generators from the two poles toward the equator. This motion is not conformal, so the shear is not zero. On the equator m = 9/10 and ½|σ_P|² = 9/100, which satisfies (1.1).

**Consequences.**
1. **"A smooth vacuum solution, homothetic or discretely self-similar about a vertex with a regular past cone, is flat" is false.** Every μ gives a discrete homothety of the same example.
2. No interior identity can prove such a statement: not for currents built from the Bel–Robinson tensor, the 2-form dK, or the Hawking mass. All their hypotheses hold in this example. ([A44] requires a mean strain of at least 1 per unit of log scale. Kasner satisfies this requirement, as it must.)
3. This closes one open entry of [Vac] 6.1 ("smooth self-similar interior: unknown for large twist"). Such an interior exists.
4. *Where RSR and SR stand.* SR Theorem 1.1 gives an interior with an exact homothety u∂_u+v∂_v, where the shift b makes K spacelike on parts of N. RSR state that no exactly self-similar solution is produced in their exterior construction, and that 𝓛_Sg − 2g → 0 at the cone; an exact one can be built. They state that their cone, unlike the Fefferman–Graham cones, is not shear-free. So Theorem 1 and Corollary 2 do not apply, for two separate reasons: the shear is not zero, and the metric is only C^{1,s} across N. Corollary 1 explains why the twist was necessary.

### 3.3 The vertex is hidden
**Proposition 3 [PROVED].** *In 3.1, for each t the round coordinate sphere |x|_{g_t} = R with R > 2t/(1−p₃) is trapped and encloses the part of the past of O at time t, for R/t large. If a vacuum solution has rescalings at an ideal point O that converge in C² to this one on the balls {|x|_{g_t} ≤ Ct} for one C large enough, then trapped spheres enclose O at arbitrarily small scales.*
*Proof.* For a surface in {t = const} with normal ν, the expansion toward t → 0 is −(1/t)(1−p(ν,ν)) ± H_S ≤ −(1−p₃)/t + 2/R < 0. The condition is open in C². ∎
By [Red] Proposition 3, such a point O is not visible from a regular part of null infinity.

### 3.4 A growing twist mode
**Proposition 4 [PROVED].** *Let h = 2n t^{2p₁}y dx dz, with x the direction of the negative exponent p₁. Then h solves the linearized vacuum equations on the Kasner background. L_Kh = (2+2p₁)h. So its size relative to g grows like t^{−2|p₁|} toward O. It is not of the form L_Xg.*
*Proof.* h is the first-order part in n of the homogeneous vacuum solutions of Bianchi type II, with t^{p₁}(dx+ny dz) as first coframe element. The script checks that the linearized Ricci tensor is 0. The scalar \*R·R vanishes on the background, so its first variation is gauge invariant. The variation is −(64/3)n t^{−4−2/3} for (−1,2,2)/3, and −(5760/343)n t^{−4−4/7} for (−2,3,6)/7. It is not 0. ∎
- The homothety and the shift of the singular time have rates 0 and 1. So the mode is separate, with 0 < 2|p₁| ≤ 2/3.
- This is the first step of the known oscillation of Belinskii–Khalatnikov–Lifshitz. It has no analog in the scalar field: there all p_i can be positive, and homogeneous collapse k² = 1/3 has no growing smooth spherical mode.
- **It has nothing to do with nakedness.** After the growth, the solution passes to another Kasner state, and by Proposition 3 it stays hidden as long as it is near Kasner states.

---

## 4. The past cone without exact self-similarity

### 4.1 Blueshift and shear flux [PROVED]
Let τ = −log(−λ), so ∂_τ = P_L. Let B be the blueshift exponent of [Nos] (3.2): |𝒟′| = β₀e^B. From (1.1),
 (4.1) **B = ½∫m⁻¹|σ_P|²dτ ≥ ½∫|σ_P|²dτ** on each generator,
 (4.2) 1−m(τ) = ∫_τ^∞e^{−(s−τ)}[(1−m)²+½|σ_P|²]ds.
*Proof.* d log|𝒟′|/dτ = −λ·|𝒟″/𝒟′| = ½|σ_P|²/m. For (4.2), n = 1−m satisfies dn/dτ = n − n² − ½|σ_P|². The bounded solution is (4.2). ∎
So the blueshift is bounded below by the shear flux, with no error term. There is also an average form: for each probability measure ν on N/Φ that is invariant under P_L,
 (4.3) ∫(1−m)dν = ∫[(1−m)²+½|σ_P|²]dν.
In Kasner (−1,2,2)/3 the limit value is 1−m = 1/10 on all generators except the two poles, where it is 0.

### 4.2 Is the flux bounded below by concentration?
**(B)** Along s → 0 the metrics s⁻²g on P∪N, on the part of scales between e^{−L} and e^{L} times s, are uniformly bounded in C^{3,α} in charts of uniform size (up to N), with uniform control of N as in Section 1, for every L.

**Theorem 5 [CONDITIONAL on (B)].** *For each ε > 0 there are L and c > 0: if the normalized curvature s²|Rm| exceeds ε somewhere at scale s in P∪N, then |σ_P| ≥ c somewhere on N at scales between e^{−L}s and e^{L}s. So if ∫sup_{S_τ}|σ_P|²dτ < ∞, the rescaled interior becomes flat, s²|Rm| → 0 on P∪N.*
*Proof.* Otherwise there are s_j with |σ_P| → 0 on windows of length L_j → ∞. A subsequence of s_j⁻²g converges in C³ on compact sets to a vacuum solution on a complete solid cone with |Rm| ≤ Cr⁻², nonflat at scale 1, with σ = 0 on its cone. Areas tend to 0 by (B), and 𝒟 is linear. Theorem 1 gives flatness, a contradiction. If the integral is finite, interpolation with (B) gives sup|σ_P| → 0. ∎

- *Not implied by [Eps].* Theorem 1 of [Eps] gives concentration on balls that are larger than the past of O. The curvature could lie outside N. So "flux bounded below at every scale" does not follow without (B) and an additional argument on the collar outside N.
- *First failing line without (B):* extraction of the limit. (B) contains three separate bounds that are not known: (a) type-I curvature, |Rm| ≤ Cs⁻², with one or more derivatives; (b) no volume collapse; (c) regularity of N in units of the scale, up to N. [Eps] gives lower bounds only.
- *Blueshift on one generator.* Theorem 5 gives shear somewhere at each scale. It does not give one generator with unbounded B: generators can move away from the shear, as the poles in Kasner show. In [Nos] the trapping threshold needs all directions.

### 4.3 Must blow-up limits be self-similar?
- *Existence:* under (B), yes, for a subsequence. Without (B), unknown.
- *Self-similarity:* no reason is known, even under (B). A monotone scale-invariant quantity with rigidity is missing. In critical wave maps this is the energy flux with the scaling field. For vacuum, candidates based on K-flux are excluded as proofs of flatness by Theorem 2, but not as monotone quantities.
- *An example where the limit exists [PROVED, direct computation]:* each point of r = 0 in Schwarzschild. With proper time t ∝ r^{3/2} the metric is −dt²+at^{−2/3}dx²+bt^{4/3}dω²+(lower order), and the limit is the solution of Theorem 2. So this homothetic interior occurs at singularities of standard black holes. For generic spacelike singularities one expects oscillation between Kasner states, so no single limit (CONJECTURE of Belinskii–Khalatnikov–Lifshitz).

---

## 5. What is known numerically

| source | statement | read |
|---|---|---|
| Ledvinka–Khirnov, [2102.09579](https://arxiv.org/abs/2102.09579) | several families: irregularly repeating, approximate, scaled copies of the same piece of spacetime | abstract, passages |
| Baumgarte et al., [2305.17171](https://arxiv.org/abs/2305.17171) | three independent codes agree; no universality; approximate self-similarity for some families only | abstract, passages |
| Baumgarte–Gundlach–Hilditch, [2303.05530](https://arxiv.org/abs/2303.05530) | quadrupolar and hexadecapolar threshold solutions differ | abstract |
| Baumgarte–Gundlach–Hilditch, [2606.27431](https://arxiv.org/abs/2606.27431) | one more echo; self-similarity "is not exact", "no evidence for a unique critical solution"; maxima alternate between poles and equator | abstract, passages |
| **Pretorius, [2612.21206](https://arxiv.org/abs/2612.21206)** (13 December 2026) | twist-free threshold solutions are unstable to cross-polarized perturbations; the generic threshold state has about equal energy in both polarizations; it becomes more prolate and then splits in two | abstract, passages. The author calls these statements speculation based on the numerics; the splitting can be an effect of the initial data |
| Bizoń–Chmaj–Schmidt, [gr-qc/0608102](https://arxiv.org/abs/gr-qc/0608102); Dias et al., [2610.22475](https://arxiv.org/abs/2610.22475) | 4+1 vacuum with symmetry: exact echoing solutions; the critical one does not rotate; two different exponents for angular momentum | abstract |
| Baumgarte–Gundlach, [1608.00491](https://arxiv.org/abs/1608.00491), with 1603.04373 and gr-qc/0110049 | rotating fluids: scaling with a separate angular-momentum mode. Whether that mode grows depends on the equation of state (from my memory of the 1603/0110049 papers, not re-read) | passages |

- **No published 3+1 vacuum simulation shows an exactly echoing smooth solution.** So smooth homothetic or echoing vacuum vertices that are naked have no numerical candidate at present. The threshold data themselves are candidates for smooth naked vertices of a more general type.
- *Angular momentum.* In axisymmetric vacuum the Komar angular momentum of a regular ball is zero. So rotation in the sense of a centrifugal barrier needs non-axisymmetric waves. I found no 3+1 vacuum simulation of this at the threshold. Pretorius expects by analogy that such modes decay.
- *Twist.* The numerical twist instability and Proposition 4 have the same type: a cross-polarized perturbation of a polarized background. The mode of Proposition 4 can be taken axisymmetric, h = n t^{2p₁}dx(y dz − z dy). In the polarized U(1) class, Kasner is stable toward the singularity (Fournodavlos–Rodnianski–Speck 2012.05888; 2601.06957, abstracts). **This supports, but does not prove, that twist is the vacuum-specific unstable direction.**

---

## 6. Instability mechanisms in vacuum

6.1 **Blueshift on N.** (4.1) gives the lower bound. For nonflat self-similar vertices the shear is nonzero in each period (Corollary 1). This drives instability in rough classes ([Nos]). For smooth perturbations it gives no growing mode: Kasner has positive blueshift on almost all generators, and its growing mode comes from p₁ < 0, not from the blueshift.

6.2 **Visibility.** It forces that no trapped sphere encloses O ([Red] Proposition 3). I found no identity that connects this with a growing mode. Kasner is a test: a growing mode, positive shear flux, and a smooth cone, but no visibility. The scalar field at k² = 1/3 is hidden without a growing mode. So growing modes and visibility are logically independent in the known smooth examples. Only the implication "visible ⇒ growing" remains possible.

6.3 **A vacuum analog of the stable sigma-model solution.**
- The stable solution there is held by a potential λ sin²F/r² above the Hardy constant (STABLE_NAKED.md). It comes from a target with positive curvature and a hedgehog symmetry.
- Vacuum with one spacelike Killing field reduces, away from the axis, to 2+1 gravity with a wave map into the hyperbolic plane, which has negative curvature. The stabilizing potential has the opposite type there. **This is a reason, not a proof**, and it says nothing at the axis or without symmetry.
- I constructed no vacuum naked solution without a growing mode, neither numerically nor formally. The boundary value problem has two free functions on S² (cone data) and two conditions on S² (regular center), by [Vac] 7.1. Kasner shows that it has strong-field solutions. Whether it has further solutions, with a regular future cone, was not computed here.

6.4 **Perturbations without scalar analog.** Twist: growing at each Kasner vertex, and numerically at the twist-free threshold. Angular momentum: no vacuum 3+1 data. Anisotropic drift of the generators (the field Y of 3.2): necessary for each nonflat self-similar vertex, by Corollary 1.

---

## 7. What remains

### 7.1 Smooth naked vertices that are still possible
Each one must have **all** of these properties:
1. Nonzero shear on N arbitrarily near O, or curvature on N that is not o(r⁻³) (Theorem 1).
2. Rescaled geometry far from Minkowski space on slices slightly larger than the past of O ([Bk] 3.4, [Eps] Theorem 1).
3. No trapped enclosure at small scales. So no blow-up limit is Kasner in the sense of Proposition 3.
4. If homothetic: K is spacelike on an open part of N, and it moves the generators by a field that is not conformal. No outgoing-shear coefficient G on either side for κ < 1/4 ([Vac], Corollary 2).

Types:
| type | smooth example known? |
|---|---|
| (a) exactly homothetic, with drift of the generators, regular future cone | none. The hidden one exists (Kasner) |
| (b) discretely self-similar, same conditions | none, also no numerical candidate in 3+1 |
| (c) bounded rescaled geometry, no exact symmetry (approximately echoing) | numerical threshold solutions may be of this type |
| (d) unbounded rescaled curvature, collapse of volume, or repeated splitting | not excluded; the splitting in 2612.21206 would be of this type |

### 7.2 First unproved line
> **(U)** *Let g be a smooth homothetic or discretely self-similar vacuum solution about O with regular past cone, regular center, and regular future cone. Then the linearized vacuum equations have a smooth solution on P∪N that grows relative to g and is not a symmetry or a shift of O.*

**What must be true for (U).**
- It must use the regular future cone. Theorem 2 does not contradict a version without this hypothesis, but in the scalar field that version is false.
- It must use the vacuum equations, by the sigma-model example.
- The candidate direction is twist. On a polarized background with Killing field X the linear twist equation is ∇·(|X|^{−4}∇ω) = 0, with metric effect of size ω/|X|². Growth follows if |X|², in units of the scale, grows toward O along the relevant region, as |∂_x|² = t^{2p₁} does. **A naked polarized self-similar solution could have such a direction, but I have no proof that it must.** On a background that already has both polarizations this argument has no starting point. By the numerics this is the generic case.
- Even with (U), types (c) and (d) remain, and a growing linear mode must still lead to a hidden or a regular outcome ([Red] S3, or (E) of LOCAL_DENSITY.md).

**Smallest useful next problems.**
1. (U) for axisymmetric polarized homothetic backgrounds: the sign of the lowest rate of ∇·(|X|^{−4}∇ω) = 0 with a regular axis. Test at Kasner, where the answer is 2/3.
2. Numerical solution of the homothetic boundary value problem with K spacelike on N, started at Kasner (−1,2,2)/3. The first question is whether Kasner is isolated modulo symmetry.

---

## 8. Prior work searched
- arXiv listing API, 15 abstract queries (critical collapse of gravitational waves, Brill waves, self-similar vacuum, homothetic vacuum rigidity, naked singularities in vacuum, discrete self-similarity, angular momentum, shear-free cones, light-cone theorem). Several returned nothing.
- INSPIRE forward citations of 1912.08478, 2204.09891, 2205.11715 (all), and 0905.2133 (60 newest).
- Full text searched: 2205.11715, 2204.09891, 1912.08478, 0905.2133, math/0412292, 2612.21206, 2606.27431, 2305.17171, 2102.09579.
- Zenodo (3 queries, only unrelated records), GitHub repositories (3, none), four web queries, one of them aimed at Hexagon and Physics Commons (nothing there). These last channels were not searched directly.
- **Not found:** the remark that a Kasner metric gives a smooth nonflat homothetic interior with a regular past cone; Theorem 1 for singular vertices. All ingredients are classical. **No claim of novelty.**

## 9. Points for a second reader
1. Theorem 1, step 4: Liu–Yau with boundary data that are exactly those of a round sphere; the smoothness of Ω up to S_r.
2. Corollary 1 (ii): the exponent of ϱ against r for boosts, and the claim 𝒟 → 0 on every generator.
3. Theorem 2 (ii): the pole expansion. It was derived by hand and the leading coefficient was checked numerically.
4. Proposition 3 assumes convergence on balls that extend beyond N. Convergence inside N alone is not sufficient.
5. Theorem 5 uses convergence up to N in C³. With C^{1,s} regularity, as in RSR and SR, it does not apply.
6. The general exponents in 3.2 for u ≠ 1 are formal.
