# Referee report: weak censorship in low Hölder classes, spherically symmetric scalar field (2027-01-01)

**Link to WCC/SCC.** Weak cosmic censorship in the spherically symmetric Einstein-scalar model is a theorem of Christodoulou for data of bounded variation, with genericity in BV; An-Tan treat the absolutely continuous class. For smooth data it is open. The campaign's files contain a claimed theorem in between: for scalar fields in the C^{1,β} closure of smooth data, 0 < β < β₀, generic data have complete future null infinity. If correct and not in the literature, it is the campaign's first new theorem about weak censorship itself (in a symmetric model). This review decides whether it may be stated in the public README.

**Overall result.** The theorem **holds with corrections of the statement** (Section 1). I found no gap in the proof. I read and checked every campaign step from the field equations to the conclusion. The published inputs are three theorems of Christodoulou (1991, 1993, 1999), used within their hypotheses. TRANSFER_2P1 Theorem A is correct, and it is not needed for the existence of some β₀ > 0. Link 1.1 (null infinity) now has a direct proof (Section 3.6). No earlier publication of the statement was found.

**Implication:** In this symmetric model, naked singularities are non-generic in a class of data that is smoother than BV and AC by a small, unspecified Hölder order. The theorem says nothing about genericity in C^∞ or in any C^k topology of the datum, k ≥ 1.

**Verdict: good** (the statement may be public in the corrected form, with the words "AI-refereed" and "no expert has checked it").

One referee (AI), one session. This is the same kind of author as the writers. It is weaker evidence than a reading by a human specialist. Marks: **[R]** checked by reading and derivation by hand; **[C]** checked by computation (`review_scalar_wcc/check.py`, `check.log`); **[Q]** published theorem, statement read in the source, proof not checked; **[N]** not checked.

---

## 1. The exact statement

### 1.1 Setting
- Equations: Ric = 2dφ⊗dφ, spherical symmetry, regular center. Data on an outgoing cone with r = v/2.
- Datum: f = rφ_v = ½r∂_rφ. Equivalent variable: α = ∂_r(rφ), which is called h in the campaign files. f and α have the same Hölder order.
- X = absolutely continuous f, f(0) = 0, with norm ‖f′‖₁+‖f/v‖₁+‖f‖₂. The last term gives finite mass.
- 𝒴_β = {f ∈ X : f is in the closure of smooth functions in C^{0,β}([0,L]) for each L}, with the X norm **and** the local C^{0,β} norms.
- Complete future null infinity (Christodoulou): the affine length of the ingoing rays, normalized on the first cone, tends to infinity as the rays go out.

### 1.2 Corrected theorem
> **Theorem.** *There is a universal β₀ > 0 with this property. Let 0 < β < β₀. The data in 𝒴_β with complete future null infinity contain a countable intersection of open dense subsets of 𝒴_β. In particular they are dense. More precisely, for each R the set P_R of data that have a first singularity with label at most R, and no trapped or marginal sphere on the cones before it, is closed with empty interior in 𝒴_β.*
>
> *Addition for smooth data. Each smooth f in ∪P_R is a limit, in the topology of 𝒴_β, of smooth data that have a trapped sphere on a cone before their first singularity.*

### 1.3 Corrections to SCALAR_WCC and GROWTH_A

| no. | place | correction |
|---|---|---|
| 1 | SCALAR_WCC, result 3, 3.2, table in 6: "φ ∈ C^{1,β}" | **False at the center.** f ∈ C^{0,β} gives rφ ∈ C^{1,β} as a function of r. It gives φ ∈ C^{1,β} only for r > 0. Example: α = r^β near 0 gives φ = r^β/(1+β), which is not C¹ [C]. Write "∂_r(rφ) in the closure of smooth functions in C^{0,β}". (The theorem is also true in the smaller space in which φ itself is in the C^{1,β} closure: that space is complete, contains smooth data densely, and the perturbations vanish near the center. I checked this variant only in this form.) |
| 2 | same | The class has the AC norm too. "The C^{1,β} closure of smooth data" alone is a different space: a little Hölder function need not have bounded variation |
| 3 | "generic" | Residual, so dense. Not shown: open dense, positive codimension, measure zero |
| 4 | β₀ | Write "there is a universal β₀ > 0". Not explicit. By the example K = 1/3, this method gives no β₀ above ½ |
| 5 | SCALAR_WCC Corollary 2, "equivalent to one lower bound for the blueshift" | **Too strong as a description.** (K_β) is a condition on data in open subsets of P_R. If P_R has empty interior there are no such subsets, and (K_β) is true with no content. So the equivalence is a logical restatement. Write: "a lower bound liminf γ/t > β/(1+β) for a dense set of the smooth data in P implies the theorem at order β" |
| 6 | same | The equivalence concerns the sets P_R, not null infinity. A datum in P_R can have complete null infinity. So genericity of complete null infinity is not shown to imply (K_β) |
| 7 | SCALAR_WCC 1.1 and 8.5 | The marks "not reviewed" for [RS] Theorem 1 and [TR] Theorem A can be replaced by this report |

### 1.4 What it says about smooth data
- **Nothing** about genericity in C^∞ or in C^k for f, k ≥ 1. There the perturbations used are large: a bump of width h and amplitude h^β has C^k size h^{β−k}.
- **Something** in the coarse topology. Smooth data with complete null infinity are dense in 𝒴_β. Smooth data with a trapped sphere accumulate at each smooth datum in ∪P_R. Smooth good data exist in each open set, since each open set contains smooth data and the addition in 1.2 applies to them.
- It does not say that a given smooth datum is good. It does not exclude an open set, in C^∞, of smooth naked data. Such a set would have empty interior in the topology of 𝒴_β.
- The exceptional set is not empty. Christodoulou's naked solutions with β < k²/(1−k²) < ½, after the cut-off at large r, are in 𝒴_β and in P.

---

## 2. Chain and status

| no. | link | status | mark |
|---|---|---|---|
| 1 | 1−μ ≥ g_\* > 0, universal, for v ≤ V (NOLIMIT 3.1) | project proof; also An-Chen-He, arXiv:2612.33501, uniform gap for 1−μ | [R], constants [C] |
| 2 | outflow law (NOLIMIT 3.2); flux law along cones | project proof | [R] |
| 3 | trapping criterion | Christodoulou 1991, as Theorem\* in the 1999 paper, p. 192; direct proof in WCC.md 3.2 | [Q] and [R] |
| 4 | smooth bounds near C with universal constants when D(t) = 0 (DRIFT Theorem 1, LIMITS 3.1, 3.2) | project proof | [R], first commutator [C] |
| 5 | no concentration at the center (EXIT_ECHO Theorem 1) | project proof, reviewed in REVIEW_EXIT | [R] |
| 6 | smallness on one cone implies regularity (GROWTH_A Lemma 1) | project proof; input: small variation theorem of 1993 | [R]; input [Q] |
| 7 | quiet phases have bounded length (GROWTH_A Theorem 1) | reviewed | [R], with the repairs of REVIEW_GROWTH_A |
| 8 | liminf γ/t ≥ m₀ > 0, universal, smooth data (GROWTH_A Theorem 2) | reviewed | [R] |
| 9 | trapped spheres after a small exterior change | two proofs: (a) Christodoulou 1999, Theorems 2.1, 3.1; (b) TRANSFER_2P1 Theorem A | (a) [Q], hypotheses compared; (b) [R], **first review** |
| 10 | P_R is closed | project; proof in 3.5 | [R] |
| 11 | not in ∪P_R implies complete null infinity | ROUND_SMOOTH Theorem 1 through Dafermos gr-qc/0403032; direct proof in 3.6 | [R] |
| 12 | category argument | project | [R] |

Not used by the theorem: arXiv:2612.33501, arXiv:2402.16250, arXiv:2508.07655, NODUST, (Min), (R2\*\*), any echoing solution, and any numerical result.

---

## 3. Check of the proof

### 3.1 The lower bound for the rate (the essential step)
This is the only place where a positive Hölder order enters. Christodoulou 1999 assumes only that γ is unbounded, and it gives no rate. **The rate comes from GROWTH_A Theorem 2, and only for smooth data.** I derived the chain again.

1. *Gap for 1−μ.* All five steps hold. Largest value of log(r₂/r₁): 0.154, less than ¼. The exponent is 34.2, less than 35 [C].
2. *Lag.* D(s) = 0 and a_C ≤ ½ keep D = 0, since D′ = a_C−½ where D > 0.
3. *Collar.* The weighted propagator exp(τ−Δb−mcτ) of ∂_σ^mθ decays for mc ≥ A+3, because a_C ≤ A. The data enter only through an exponentially decaying term. So the width and the bounds are universal after a time that depends on the datum. m is fixed once.
4. *Limit for a_C → 0 on windows of length n.* θ, θ_σ → 0 in the collar by interpolation, since ∫θ² = [log(1+a)]+∫a. Each ray with r ≥ ηr_C was in the collar a bounded time earlier. The equations dh/dρ = −aθ and dw/dρ = (1−2a)w−θ((1+a)θ²−3a), ρ = log r, are correct [C]. First fix η, then take a diagonal sequence η_n → 0.
5. *Center.* I checked the seven steps of EXIT_ECHO Theorem 1:
   - The backward selection ends, because the radii double and are bounded. The total displacement is a geometric sum, and it is o(r_C).
   - The rescaled solutions converge. w converges also, since its value at the far end of the ray is damped by (r/s)^{1−2ε}.
   - Decay for r ≥ 2 closes in the order r^{−3/4}, r^{−3/2}, 1/r, r^{−2}. So the mass is finite, and it does not increase in u.
   - After a second limit u → −∞ the mass is constant, and the outgoing flux is zero. So rφ_u = O(1/r).
   - Comparison with the static solution from r = ∞ gives a contraction with factor ½+C/r.
   - A static solution with 0 ≤ a ≤ A for all r > 0 is trivial: a nonzero θ is at least c/r, so ∫(θ²−a)dρ diverges, but it equals a bounded difference of logarithms.
   No constant depends on the datum.
6. *End.* The 1993 theorem is used in this form: small total variation of α on an outgoing cone implies a regular solution. This is its published form, as quoted in the 1999 paper and in arXiv:2508.07655. It is not the criterion "μ → 0 on the cone", for which the literature notes a missing published step (arXiv:2605.19143, 1.4.1).
7. *Integration (Theorem 2).* The covering argument is correct. m₀ = (2+(L+δ₀)/g₁)^{−1}, with ω₁, L, A universal. So **β₀ > 0 is universal, and GROWTH_A Theorems 1 and 2 are the source.** ω₁ and L come from a compactness argument, so no value is available.

### 3.2 From the rate to perturbations that are small in C^{0,β}: the route with published theorems
Christodoulou 1999 works in BV∩L¹ with ϑ(s) = r∂_rφ on the first cone, s = log(r/r_C). Theorem 3.1 reads: if γ is unbounded, I(t) → θ₀(0), and limsup h/g = ∞, where h(s) is the root mean square of e^{s′}ϑ(s′)−ϑ(0) on (0,s), g = e^{−γ/4}, s = e^{−t−5γ}, then trapped spheres issue from O. The comparison with the use:

| hypothesis | reason here |
|---|---|
| BV∩L¹ data | f ∈ X; (v−V)₊^pχ is monotone near V |
| γ unbounded | Theorem 2 |
| I(t) → ϑ(0) | otherwise his Theorem 2.1 gives trapped spheres for f, against f ∈ P_R. The value at the foot does not change, since p > 0 |
| limsup h/g = ∞ | h ≥ c·abs(λ)s^p and log(s^p/g) = γ/4−p(t+5γ) ≥ γ(¼−5p−p/m) for late t and m < m₀ [C] |

So each 0 < p < m₀/(4(1+5m₀)) is permitted, and **for β < m₀/(4(1+5m₀)) the theorem needs neither TRANSFER_2P1 Theorem A nor any preprint.** Since β₀ is not explicit, the public statement does not change. I recommend this as the main proof.

### 3.3 TRANSFER_2P1 Theorem A: first review
**Correct as written.** Line by line:
1. *Width.* σ ≤ 2ve^{b(t)} under the assumption ∂_vr ≤ 2e^{−γ}. With v_T = c₀e^{−M(T)}T^{−4} this is at most CT^{−4} for all t ≤ T. The criterion is applied to spheres on C and on a ray v ≤ v_T. Both solutions have no trapped sphere there: f by f ∈ P, f_λ by assumption. It gives ∫θ² ≤ Cℓ(σ), ℓ(σ) = σlog(e/σ). Then a−a_C, W−1, ζ−ζ_C have the stated bounds. The integral of ℓ over [0,T] is O(T^{−3}log T), so the assumption closes. Only a_C ≤ A is used. No gap for b is used.
2. *Differences.* The bound in terms of e^γY+Λ\* holds also for smaller v, because σ^{1/2}log(e/σ) is increasing up to a constant. Gronwall's inequality needs γ nondecreasing. This holds, since a_C ≥ 0.
3. *Transport.* ∂_tw = λζW is correct. ∫₀^T(1+abs(ζ_C)) ≤ CT follows from ∫ζ_C² = ∫a_C−[log(1+a_C)]. The total change is O(T²·T^{−4}log T), so Y(T) ≥ ½Y(0).
4. *End.* log(e/σ) ≤ CT, since b ≥ −AT and M ≤ T. So Y(0,v_T) ≤ CT^{1/2}e^{−γ(T)}.
5. *Contradiction.* Y(0,v) = abs(λ)v^n/(2n+1)^{1/2} for small v. So γ ≤ nM+(4n+½)log T+C. Correct for all real n > 0 and both signs of λ.
6. The solution exists in the region, since r > 0 and ∂_vr > 0 there.

The trapping criterion is proved for this use in WCC.md 3.2. I checked that proof: the minimum over ψ₁, the factor e/(e−1), and the integral d·log(1/δ) are correct.
*Consequence:* the theorem holds for all β < m₀/(1−m₀).

### 3.4 The scaling computation (SCALAR_WCC 3.1)
- Variables: f on the first cone as a function of v. A change that acts at time t has relative width v·e^{b(t)} = 1, so v = e^{−b}. θ is multiplied by e^{γ}, so its amplitude in f is e^{−γ}. Its C^k norm is e^{−γ+kb}, and the same with Hölder orders. **Correct** [R, C].
- If b is not monotone, replace b by its running maximum M. Then the condition is γ−nM → ∞ along a sequence.
- For f ∈ C^{0,β} the condition is β < κ/(1−κ), κ = mean of a_C. All entries of the table in SCALAR_WCC 3.1 are correct [C], except for the word "φ" at the center (1.3, no. 1).
- For a **general** smooth datum the available exponent is m₀, from 3.1. For a general BV or AC datum no exponent is available. Li says the same of his Theorem 1.3.
- *Rough members of 𝒴_β* can have a small rate. This does no harm: if P_R contained a ball, the ball would contain a smooth f ∈ P_R, and Theorem 2 applies to that f.

### 3.5 Closed sets and the category argument
- 𝒴_β is a complete metric space: X is a Banach space, and the local little Hölder spaces form a Fréchet space. Smooth data are dense: cut off at 0 (f = o(v^β) and ∫abs(f)/v < ∞), then mollify.
- *Continuous dependence in this class* has a direct proof. In the labels (u,v) the system is h_u = aνθ/r, (log ∂_vr)_u = −aν/r. With s = v−u: abs(θ) ≤ Cs^β, a ≤ Cs^{2β}. So the right sides and their differences are bounded by s^{2β−1} and s^{β−1} times the C^{0,β} distance. These are integrable in u, and no derivative is lost. So it is an ordinary differential equation in C^{0,β} with an integrable Lipschitz constant. No preprint is needed for β > 0.
- *P_R is closed.* Let f ∉ P_R. If V(f) > R, a regular triangle beyond R persists. If ∂_vr ≤ 0 at a sphere on a cone u₀ < V, then ∂_vr < 0 on a slightly later cone, because ∂_u(r∂_vr) < 0. This is a strict inequality in a compact regular region, so it persists.
- *Empty interior.* If P_R contains a ball, it contains a smooth f. f+λ(v−V)₊^nχ, β < n, is in the ball for small λ ≠ 0, and it has a trapped sphere before O. So it is not in P_R. Contradiction.
- So 𝒴_β∖∪P_R is a countable intersection of open dense sets. Baire's theorem is used only for "residual implies dense".
- *(K_β).* The proof of Theorem 3 (a), (c) and Corollary 2 is correct. See 1.3, no. 5 and 6, for the description.

### 3.6 Null infinity: direct proof
Dafermos's paper states his assumptions as: r and Ω in C¹, bounded components of T, a spacelike curve S, nonempty null infinity, and the extension principle away from the center. Two of them do not hold literally here: S is a cone, and for f in C^{0,β} the component φ_v² is not bounded at the center. His proof does not use the center. The following direct proof removes the question. It extends ROUND_SMOOTH 2.2, step 3, to all cases.

> **Lemma [PROVED HERE].** *Let f ∈ X and f ∉ ∪P_R. Then future null infinity is complete.*

*Proof.* λ = ∂_vr, ν = −∂_ur, E = ν/(1−μ). Here Ω² = 4λE for the metric −Ω²dudv+r²dω². Let U be the supremum of the labels u such that r → ∞ on all cones before u. Finite mass gives U > 0.
1. *If U < ∞, then r is bounded on the cone u = U.* Since f ∉ ∪P_R, either V = ∞, or a sphere with λ ≤ 0 exists on a cone u₀ < V, and then U ≤ u₀ < V. In both cases a regular triangle extends beyond U. On cones u < U, λ > 0. So λ ≥ 0 on u = U, and the cone continues at r > 0 for all v. Suppose that r → ∞ on it. Choose v₁ with r(U,v₁) much larger than the total mass m₀₀. For u close to U, r(u,v₁) is still large. For v ≥ v₁, as long as r ≥ r(u,v₁)/2, 1−μ ≥ ½, and E changes by a factor of at most e^{Cm₀₀/r₁}. So ν is bounded, and r(u,v) ≥ r(U,v)−C(u−U) → ∞. This contradicts the choice of U. So r ≤ R_H on u = U.
2. *Divergence.* E increases in v. On u < U its limit E_∞(u) is finite, because ∫θ²λ/r dv is finite where 1−μ ≥ ½. Case U < ∞: ∫₀^Uν(u,v)du = r(0,v)−r(U,v) ≥ v/2−R_H for every v, and ν ≤ E_∞. So ∫₀^UE_∞du = ∞. Case U = ∞: each ray v arrives at the center or at a regular sphere for arbitrarily large u, and ∫₀^vE_∞du ≥ ∫₀^vν du = v/2. So again ∫₀^∞E_∞du = ∞.
3. *Affine length.* On the ray v, from u = 0 to u₁ < U, it is ∫₀^{u₁}(λE)(u,v)/(λE)(0,v)du. For v → ∞, λ(u,v)/λ(0,v) → 1, since ∫aν/r du ≤ Cm₀₀/r(u₁,v). So the limit is at least ∫₀^{u₁}E_∞du/E_∞(0). Let u₁ → U. ∎

The extension at r > 0 while λ ≥ 0 is the standard one for this field (Christodoulou 1993; also proved for AC data in arXiv:2402.16250) [Q]. If U = ∞ then V = ∞: for V < ∞ and f ∉ ∪P_R, step 1 gives U < V.

---

## 4. Attempts to refute

1. **Self-similar family.** On the past cone a_C = k². Data: f of Hölder order exactly e_k = k²/(1−k²) at C. f ∈ 𝒴_β if and only if β < e_k. The mechanism acts if and only if the order is below e_k. This is Li, arXiv:2508.07655, Theorems 1.1 and 1.2, with exponent p/(1−p), p < k². **So for each β each member in the class is unstable in the class.** Small k does not help a refutation: that member leaves the class when k²/(1−k²) ≤ β.
2. **A member of 𝒴_β with a smaller rate.** A rough f ∈ P could have liminf γ/t < β/(1+β). Then (v−V)₊^n, n > β, need not trap. This does not contradict density: near f there are smooth data, and they are either outside ∪P_R or treated by Theorem 2. I found no rough example. If one exists, the theorem still holds.
3. **A smooth datum with an arbitrarily small rate** would refute Theorem 2. A limit of quiet windows would give a small solution on a whole cone, which disperses by the 1993 theorem. I tried a small dense core at r ≪ r_C. It is excluded by step 5 of 3.1, and the regular static solution φ = ct does not fit: a tends to 1 at large r, and not to 0.
4. **K = 1/3.** a_C = 1/3, e = ½ [C]. It attracts an open set of smooth data, but trapped spheres accumulate at O. So these data are not in P. It gives m₀ ≤ 1/3 and the limit ½ of the method. Consistent.
5. **Solution 1.** κ = 0.386, e = 0.629 [C]. It is above ½. Consistent with β₀ ≤ ½, and it stops every exterior argument at order 0.629.
6. **Zheng, arXiv:2605.16235.** Identifier and content confirmed: title "Nonlinear stability of continuously self-similar naked singularities for the Einstein-scalar field equations I: main results". It claims stability for 0 < k² ≪ 1 in a localized Hölder class of order k²/(1−k²), which is finer than C^{0,k²/(1−k²)}∩BV. Those data are not in the closure of smooth functions at that order. At lower order β the neighborhood in his topology is smaller than each neighborhood in 𝒴_β. **No conflict**, whether his theorem is correct or not. It also shows that the words "closure of smooth functions" are essential.
7. **Flat space.** With γ bounded the mechanism gives no order k ≥ 0. The theorem uses γ ≥ m₀t at singular points only. Consistent.

---

## 5. Literature

### 5.1 Hypotheses of the cited texts
- *Christodoulou 1999* (math/9901147): space BV∩L¹ for ϑ; γ unbounded is part of the definition of the exceptional set; conclusion: for each exceptional ϑ a 2-plane meets the exceptional set only at ϑ. f₁ has a jump at C. f₂ is absolutely continuous, depends on γ, and has no stated Hölder order.
- *Liu-Li*: the identifier is **arXiv:1710.02922**. The number 1710.02422 is Li-Liu on gravitational perturbations. Data: ∂_r(rφ) in BV. No Hölder order.
- *An-Tan*, arXiv:2402.16250v2, Theorem 1.1: AC data, exceptional set of complex codimension at least one, density in the AC norm. No Hölder or smoother class (text search).
- *Li*, arXiv:2508.07655: Theorems 1.1, 1.2 concern one background. Theorem 1.3 concerns general singular data and smallness in BV only. His Remark 1.7 has the same category argument in AC.
- *Zheng*: "The validity of the Weak Cosmic Censorship conjecture … for initial data with derivatives in C^{0,k²/(1−k²)}∩BV remains open at this time."
- *Cicortas*, arXiv:2605.19143v2: open and dense in C^k, k ≥ 2, in dimension 2+1 with Λ < 0. It states that a smoother topology is open in 3+1. It is the model of the scheme "linear blueshift at each first singularity implies genericity", and it must be cited.

### 5.2 Search (2027-01-01)
- *arXiv interface, 8 queries, newest first:* (naked singularities, scalar field, spherically), (cosmic censorship and Hölder or regularity), (weak cosmic censorship, scalar field, math.AP), (blueshift, scalar field, math.AP or math.DG), (blue-shift instability), (trapped surface, generic, scalar field), (author Cicortas), (naked singularity, instability, math.AP). Titles read.
- *INSPIRE citation lists:* math/9901147 (264 items, the newest 45 read, back to April 2025), 2402.16250 (12), 2508.07655 (11), 2605.16235 (7), 1710.02922 (31), 2605.19143 (6), 2612.33501 (0).
- *Web tool, 4 queries:* generic Hölder C^{1,β} data; the announced blueshift criterion by seven authors; lower bound of the blueshift for smooth data; little Hölder, W^{1,p}, or Sobolev classes.
- *Zenodo, 3 queries* (one returned an error). *GitHub, 3 queries:* no result.
- *Text search* for Hölder, generic, smoother topology, and rate in 2402.16250, 2605.19143, 2609.33168, and the two public manuscripts on the author page of Cicortas. arXiv:2610.20469 was opened by the same search, without a result.
- **Not found:** a density, genericity, or codimension theorem for a whole Hölder or Sobolev class strictly between AC and smooth in 3+1, or a universal linear lower bound of the blueshift for smooth data in 3+1. One of the two manuscripts says that it does not assert "genericity in a C¹ or smooth-data topology".
- *Limits:* MathSciNet and Google Scholar were not used. The paper "A blueshift criterion for continuation …" (seven authors, in preparation) was not found. It can overlap with GROWTH_A Theorems 1 and 2. So "not found" is permitted, and "new" or "first" is not.

---

## 6. Wording for the public README

**Permitted text:**
> Spherically symmetric Einstein–massless scalar field, 3+1 dimensions, characteristic data. There is a universal β₀ > 0, not computed, with this property: for 0 < β < β₀, consider absolutely continuous data for which ∂_r(rφ) is locally in the closure of smooth functions in C^{0,β}, with the corresponding norm. Data with complete future null infinity form a residual, hence dense, set in this space. The new step in the proof is a universal linear lower bound for the blueshift on the past light cone of a first singularity of smooth data. The perturbation argument is that of Christodoulou (1999), and the scheme follows Cicortas (2+1 dimensions, arXiv:2605.19143). The proof is written by AI and was read by two AI referees. No human expert has checked it. We did not find the statement in the literature; an announced paper by other authors could overlap. The theorem gives no genericity statement in C^∞ or C^k topologies. Weak censorship for generic smooth data remains open in this model.

Sources to link: GROWTH_A, REVIEW_GROWTH_A, TRANSFER_2P1, this report.

**It must not say:**
- "weak censorship for smooth data", "for almost all smooth data", or "for C^{1,β} data" without "closure of smooth functions";
- "φ ∈ C^{1,β}" without "away from the center";
- a value of β₀, or "β < ½";
- "open dense", "codimension", or "probability one";
- "first", "new theorem", or "proved" without the note on AI authors and AI referees;
- that density is *equivalent* to a blueshift bound (1.3, no. 5);
- any consequence for vacuum or for data without symmetry.

The README row "Naked data are meager in the closure of smooth functions in a Hölder class of small positive order … reviewed" is correct, if "naked" means the sets P_R and "class" includes the AC norm.

---

## 7. Not checked
- Proofs of the theorems of 1991, 1993, and 1999. The 1991 and 1993 papers were not opened. Their statements were read in the 1999 paper and in arXiv:2508.07655. The 1991 criterion has a second proof in WCC.md, checked here.
- DRIFT Theorem 1: the structure of the source term for general m was checked by the induction argument, and by computation for m = 1 only.
- SCALAR_WCC Theorems 0, 1, 2, and Corollary 1. They are not part of this claim.
- TRANSFER_2P1 Theorem B, in detail. I read its proof and saw no error. The theorem reviewed here does not use it.
- The numerical rates of the echoing solutions.

**Files:** `review_scalar_wcc/check.py`, `review_scalar_wcc/check.log` (run inside with `../.venv/bin/python check.py`). Copies of papers were deleted. No existing file was changed. No git command was run.
