# Vacuum form of the bridge from rough to smooth instability (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `vacuum_bridge/`.
Levels: **PROVED** (argument here, not refereed, from the named inputs); **CITED**; **SYMBOLIC**; **NUMERICAL** (no enclosure); **OUTLINE**; **OPEN**; **REFUTED**.
[CL] = CSIGMA_LINEAR, [RC] = REVIEW_CLAIMED, [OE] = ONE_EXIT, [ROE] = REVIEW_ONE_EXIT, [KM] = KASNER_MODE, [RAD] = RADIATED, [BR] = BRIDGE, [NM] = NO_MODE.
Conventions: L_Kg = 2g, s = scale, τ = −log s, P = past of the vertex O, N = past cone. A rate λ means size s^{−λ} relative to g. κ_μ = mean blueshift rate of an invariant measure μ of the trapped null flow 𝒯, κ̄ = the maximum.

**Link to WCC/SCC.** Both chains (TOP_DOWN_4) need M4′: each collapse whose tip is not enclosed is unstable under smooth perturbations. At one vertex or orbit M4′ follows from N > m. This file asks if a rough perturbation can supply N > m in vacuum. It cannot by the known mechanisms. It supplies the exact threshold above which rough and smooth growth are the same statement.

## 0. Results

**One line: the essential growth rate modulo gauge is 1−(k−½)(1−κ̄) in H^k, so it is below 1 for each k > ½, the energy norm included. The rough part of the bridge fails in vacuum for the same reason as in the round model. No smooth growing mode is forced.**

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** Modulo gauge the essential growth rate on H^k×H^{k−1} is ω(k) = sup_μ{1−(k−½)(1−κ_μ)}, for every real k. The term 2\|κ_μ\| of [CL] (2.1) is a gauge effect. This closes the first missing step of [BR] 3 and [RAD] 7 | upper bound PROVED (1.2); equality PROVED given [RC] 2.4 |
| 0.2 | Consequence: the orders between σ_c and k\*−2, "undecided" in ledger 5.9 (a), are decided. Modulo gauge and finitely many modes, boundedness in H^{2+σ} holds for σ > σ_c and fails for σ < σ_c | PROVED, same inputs (1.4) |
| 0.3 | The hypothesis "coordinate modes have rates ≤ 1" ([NM] 7) is **REFUTED**. In wave gauge t^{−4/3}∂_z has rate 5/3 at Kasner (−1,2,2)/3. The linear field z∂_x has rate (u²+2u)/(1+u+u²) > 1 for each u > 1 | SYMBOLIC (2) |
| 0.4 | **Theorem 2.** A perturbation that vanishes in P excites no mode with rate above ω(k). This covers the perturbations used by Christodoulou, Li–Liu, and An | PROVED (3.1) |
| 0.5 | A solution supported in P̄ (a "partner") of rate ρ that is singular on N modulo gauge lies in H^k only if ω(k) ≥ ρ. So such a partner is never above the essential rate, for any k | PROVED (3.2) |
| 0.6 | **Theorem 3.** N(ρ), the number of smooth physical modes with rate ≥ ρ > ω(k), equals the codimension of the slower perturbations in H^k modulo gauge. So d independent rough perturbations, all of whose combinations grow at rate ≥ ρ, give N ≥ d, and conversely | PROVED (3.4) |
| 0.7 | "(H1), (H2), regular center, metric smooth at N, vacuum ⇒ some finite-energy perturbation grows faster than ω(1)" is **REFUTED** by Kasner (−1,2,2)/3: 2/3 < 5/6 | PROVED given [KM] (4) |

**Plain meaning.** A rough ripple at the last light ray grows on every background, stable or not. Its growth rate is bounded by a number that depends only on the light rays. A special smooth disturbance is seen only if something grows faster than this number. The known rough instabilities never do so.
**Implication:** the analytic part of the bridge is now available in vacuum. The input that would make it useful is equivalent to the wanted conclusion. **Verdict: good for the linear theory, bad for this route to M4′, neutral for the conjectures.**

---

## 1. Essential growth rate

### 1.1 Setting
**Background.** A homothetic or echoing vacuum vertex, regular center, with (H1) and (H2) of [CL]. In the echoing case use (H1_Λ), (H2_Λ) of CSIGMA_NEAR 2A, and read S(T) for T in multiples of the period. D, Σ are as in [CL] 1.
**Unknown.** h in wave gauge, □h+2Rm·h = 0. S(T) = evolution over T, then homothety, then the factor e^{2T}. E_k = H^k×H^{k−1}(Σ) (restrictions to Σ of distributions on a larger set), k ∈ ℝ.
**Spaces.** V_k ⊂ E_k: solutions of the linear constraints and of the gauge condition. 𝒢_k ⊂ V_k: solutions L_Yg, □Y = 0. 𝒢_k is closed ([RC] 2.3). **X_k = V_k/𝒢_k**, S̄(T) = induced map.

### 1.2 Theorem
> **Theorem 1.** *For each k ∈ ℝ*
>  (1.1) **ω_ess(X_k) = ω(k) := sup_μ{1−(k−½)(1−κ_μ)}.**
> *For k ≥ ½ this is 1−(k−½)(1−κ̄). It decreases in k, is 1 at k = ½, (1+κ̄)/2 at k = 1, and 0 at k = ½+1/(1−κ̄) = 2+σ_c.*

*Proof of ≤ [PROVED].*
1. *Symbol bundles.* Let p be a null covector. Put E = Sym², V_p = {h : p^ah_ab = ½p_b tr h}, G_p = {p⊙ξ}. Then G_p ⊂ V_p, since p is null. dim V_p = 6, dim G_p = 4. Q_p = V_p/G_p is the space of trace-free tensors on the screen space p^⊥/p. It carries the Euclidean norm |·|_Q.
2. *Transport.* The leading amplitude satisfies ∇_ph+½(div p)h = 0. Parallel transport along the ray preserves V_p, G_p, and |·|_Q. **So boosts and null rotations of the frame act trivially on Q_p.** Only the density factor remains. By [CL] (2.2) the squared norm in H^k has the factor s^{−2}(sω)^{2k−1}. This gives the rate 1−(k−½)(1−κ_μ).
3. *Weight.* Let A(y,η): E → Q be the orthogonal projection to V_p (invariant frame) followed by the quotient map. Let C be the symbol of h ↦ div h−½d tr h. For δ > 0 choose T₁ and a positive smooth symbol m of degree k−½ (in terms of ∂h: k−1) by the finite-time average of [RC] 1.1, Lemma 1, steps 1 to 3, such that along the flow
  (1.2) d/dτ(m²A\*A)+(terms of the transport matrix) ≤ 2(ω(k)+δ)m²A\*A+R\*C+C\*R.
 Here only an additive cocycle occurs. So weak limits of time averages are sufficient, and no subadditive ergodic theorem is needed.
4. *Energy inequality.* Let 𝒜(τ) = Σ_±‖Op(χmA)U_±‖², U_± = half-waves, χ = the outward moving cutoff of [RC] 2.2. For h ∈ V_k the gauge vector is zero. So Op(C)U is of lower order. The excess in (1.2) is a positive scalar times A\*A, that is, a square. Then
  (1.3) d𝒜/dτ ≤ 2(ω(k)+δ)𝒜+C‖h‖²_{E_{k−½}}.
5. *𝒜 controls the quotient norm.* Split U microlocally into the part seen by A, the part in G_p, and the part normal to V_p. The last part is of lower order. The second part is p⊙ξ with ξ = Op(degree −1)U. Take the Cauchy data of Y from ξ₊+ξ₋ and solve □Y = 0. So
  (1.4) ‖[h]‖_{X_k} ≤ C₁𝒜^{½}+C₁‖h‖_{E_{k−½}}, C₁ independent of T.
6. *Conclusion.* X_k is a quotient of Hilbert spaces. So there is a bounded linear choice of a representative h of [h] with ‖h‖_{E_k} = ‖[h]‖. By (1.3), (1.4)
  (1.5) ‖S̄(T)[h]‖ ≤ C₂e^{(ω(k)+δ)T}‖[h]‖+C(T)‖h‖_{E_{k−½}}, C₂ independent of T.
 E_k ⊂ E_{k−½} is compact. Nussbaum's formula for S̄(nT) gives the bound. ∎

*Equality [PROVED given [RC] 2.4].* The packets of [RC] 2.4 are transverse and trace-free, concentrate at a point of the support of μ, and converge weakly to 0. They are corrected to satisfy the constraints with error O(1/frequency). Their class in X_k grows at the rate in (1.1), and a compact operator maps them to 0 in the limit. The computation there does not use k ≥ 2.

- **Why [CL] had 2|κ|.** In wave gauge the part p⊙ξ is amplified by the boost. *Check [NUMERICAL]* (`quotient.py`): 12 exact null geodesics on three backgrounds, integrated to t = e^{−12}. The full norm has rates up to +1.60. The norm modulo gauge has the rate 0.0000 in all 12 cases, before the density factor.
- **L^p scale.** The round model used L^p with p → 1. In 3+1 dimensions the wave flow is not bounded on L^p, p ≠ 2, without loss of derivatives. The scale k ↓ ½ replaces it: ω(k) ↑ 1.
- *Consistency.* The formula agrees with the model value ρ₂ = (1+κ)/2 at k = 1. It has the same zero as the threshold σ_c.

### 1.3 Discrete spectrum
> **Corollary 1 [PROVED; inputs Theorem 1, [RC] Theorem B].** *For each ρ > ω(k) the part of the spectrum of S̄(T) with rate ≥ ρ consists of finitely many eigenvalues of finite multiplicity. The generalized eigenspaces do not depend on k as long as ω(k) < ρ. Their classes have smooth representatives.*

*Proof.* Smooth elements of V_k are dense: approximate, then correct with the bounded right inverse of the constraint map ([RC] 2.4, item 3). So X_{k′} → X_k has dense image for k′ > k, and it is injective because L_Y is of finite type. The resolvents agree on X_{k′} for large |z|, thus on the connected set {rate > ω(k)} without the poles. A projection of finite rank maps a dense space onto its range. For k′ so large that the wave gauge bound [CL] (2.1) is negative, [RC] Theorem B gives smooth tensors. ∎

### 1.4 The undecided orders
Let k > 2+σ_c. Then ω(k) < 0. So each solution with data in H^k is, modulo gauge, a finite sum of smooth modes plus a part that decays in X_k. [CL] needed k > ½+sup(1+2|κ|)/(1−κ), which is 7.5 at κ̄ = 2/3. The value is now 3.5. *This holds for the linear equation only.* The nonlinear theorem (ledger 5.9 (b)) works in wave gauge and keeps its order k₀ = 8.

---

## 2. Non-physical modes and their rates
A gauge mode is h = L_Xg. If [K,X] = −λX modulo Killing fields, h has rate λ.

| field X | rate | remark |
|---|---|---|
| shift of O in time or space, not an isometry | 1 | leading term constant near O |
| boost, rotation | 0 | not an isometry in general |
| scaling, X = K | 0 | h = 2g; the phase in the echoing case |
| special conformal | −1 | [KM] 3 |
| Killing field Z, [K,Z] = −cZ | c | h = 0. It moves O. It counts in m, not in N |
| z∂_x on Kasner with parameter u | c₁−c₃ = (u²+2u)/(1+u+u²) | **1 at u = 1, 8/7 at u = 2, maximum 2/√3 at u = 1+√3**. Satisfies the wave gauge condition |
| y∂_x; z∂_y; x∂_z | (2u+1)/(1+u+u²); (u²−1)/(1+u+u²); −(u²+2u)/(1+u+u²) | wave gauge |
| t^{−2p₃}∂_z on Kasner | **1+p₃: 5/3 at u = 1, 13/7 at u = 2** | wave gauge, smooth on D |
| t^{−2p₁}∂_x | 1+p₁ | wave gauge |

[SYMBOLIC, `gauge_rates.py`: □X = 0 and the rate for each Kasner line.]
- **So the list "translations 1, all others ≤ 0" is wrong in wave gauge, and "rates ≤ 1" is false already at Kasner (−1,2,2)/3.** Without a gauge condition the rates are arbitrary, since f(t)∂_z is a gauge field for every f.
- *Repair of (V′) in [NM] 7 and (V_E) in [RAD] 7.* Do not compare with a number. Measure growth in X_k. There all gauge modes are 0, and the threshold is ω(k), not 1.
- A response functional must be gauge invariant. Examples: ω(h,z) with z a smooth constraint solution, compact support in int P; or the linearized curvature on Kasner. *The change of a Hawking or Bondi type mass on a section of N is not gauge invariant.* It changes under a move of the section, so its growth can be a gauge mode.

---

## 3. The rough response

### 3.1 Perturbations outside the past cone
> **Theorem 2 [PROVED; inputs Theorem 1, and N a C² hypersurface with κ̄ < 1 on N].** *Let h ∈ V_k vanish in P. Then the class of h has growth rate ≤ ω(k), and its component on every mode with rate > ω(k) is zero.*

*Proof.*
1. V⁰ = {h ∈ V_k : h = 0 in P} is closed and invariant under S. Its smooth elements are dense in it: shift outward, then correct the constraints with support in w ≥ 0. (This is possible because the adjoint problem in the collar has zero Cauchy data at the free outer boundary, thus no kernel.)
2. Let h be smooth in V⁰. Take K so large that the wave gauge bound is negative on E_K, and let Π be the projection of E_K to the modes with rate ≥ ρ > ω(k). For large |z| the resolvent is a Neumann series, so it preserves V⁰. By continuation in z the projection Π preserves V⁰. So Πh is a finite sum of smooth generalized modes that vanish in P, thus to infinite order at N.
3. Such a sum is 0. Let w be the function of [CL] Lemma 1: w = 0 on N, ĝ^{−1}(dw,dw) = 2aw+O(w²), a < 0. Use the energy with weight w^{−2M} on 0 < w < w₀. The outer boundary is spacelike and outgoing. The gradient of w gives the term −2Mw^{−1}T(−∇w,·) ≤ −2Mc·e, because −∇w is timelike with square of size w. So the weighted energy grows at rate ≤ C−Mc, with C independent of M. It is finite for every M. A mode of fixed rate must then be 0.
4. Πh = 0 on a dense set, and Π is continuous on X_k. ∎

- *Scope.* For Kasner with u > 1 and F(ε,c), c ≠ 0, N has finite regularity. C² is stated for F(ε,c) in CSIGMA_NEAR 3.2, numerically in part. For Kasner u > 1 step 3 needs C² of N, which was not checked here.
- This is the vacuum form of [BR] Proposition A. [BR] had it as an outline.

**Published theorems, text read, and their rates.** Order of the perturbation y₊^α of the metric (or of φ) at N ⇒ rate 1−α(1−κ).

| theorem | quoted | perturbation | rate, position against ω(k) |
|---|---|---|---|
| Christodoulou 1999 | as in [BR] 2.1 | jump of ∂_vφ outside N, α = 1 | κ. It is in H^k for k < 3/2, where ω(k) > κ |
| Li–Liu [1710.02422](https://arxiv.org/abs/1710.02422), "Main result" | 𝓘 = conformal metrics in C¹ in u̲ with values in H^{10} of the sphere, equal to the round one at N. 𝓔 = those "such that the future maximal development does not have any sequences of closed trapped surfaces approaching the singularity. Then 𝓔 is of first category in 𝓘" | shear on the outgoing cone, continuous, zero at N. The incoming cone is spherical and unchanged | the class C¹ has α ≥ 1: rate ≤ κ |
| An [2401.02003](https://arxiv.org/abs/2401.02003), codimension theorem of the introduction | "for any k ∈ ℤ⁺, Christodoulou's naked-singularity solution has at least co-dimension 2k nonlinear instability subject to outgoing continuous characteristic perturbations at (−1,0,ω)" | the same, support in angular discs, u̲ ≥ 0 | rate ≤ κ |
| Li [2508.07655](https://arxiv.org/abs/2508.07655) (preprint), interior | "unstable to black hole formation under C^{p/(1−p)} perturbations *totally supported in the original interior region*", p ∈ (0,k²) | bumps whose position tends to N and whose size tends to 0 | packets. Border order κ/(1−κ), where the packet rate is 0 |

- **All four use the scalar field and a spherical singular cone. None is a theorem for a vacuum vertex.** I found no published instability theorem for the Rodnianski–Shlapentokh-Rothman solutions. Their exterior paper [1912.08478](https://arxiv.org/abs/1912.08478) states only an expectation: "one expects a generic sufficiently regular asymptotically flat perturbation to create an instability and result in trapped surface formation".
- In these theorems trapping is a nonlinear effect of a perturbation with positive linear rate. "Codimension 2k for each k" agrees with Theorem 1: the essential part has infinite dimension. It says nothing on N.
- Interior packets near N (Li's type) have a component on the modes in general. They first grow at packet rates ≤ ω(k). The later growth is that of the modes, if modes exist.

### 3.2 Partners
Ledger 2.2 pairs a *physical* smooth mode of rate λ₀ with a solution supported in P̄ of rate 2−λ₀.
1. **Symmetry modes have no partner.** L_Xg pairs to zero with every constraint solution supported in P̄ (IDEA_DYNAMICS Theorem 2 (i), [KM] 3.3). So the entries "0 ↔ 2" and "1 ↔ 1" of the task do not exist for time shifts, rotations, boosts, and scaling. Rate 2 occurs only for partners of *physical* neutral modes.
2. What exists is a corner functional M_X(h) = ∫_{Σ∩P}W[h,L_Xg], bounded on E_k for k > ½, with
  (3.1) dM_X/dτ = (2−λ_X)M_X−(flux through N).
 The homogeneous rates are 1 for translations, and 2 for rotations, boosts, and scaling. The flux term is not small. **So (3.1) gives no growth of M_X.** This is [BR] 2.2, items 1 to 4. In addition M_X is not gauge invariant (Section 2).
3. **Corollary 2 [PROVED, from Corollary 1].** *Let q ∈ V_k be a solution of rate ρ supported in P̄, not 0 in X_k. Then ρ ≤ ω(k), or q is, modulo gauge, a smooth mode.*
 - *Proof.* If ρ > ω(k), the class of q is in the discrete part, so it has a smooth representative. ∎
 - *Consequence.* A partner that is singular on N modulo gauge has ρ ≤ ω(k) for **every** k for which it is in H^k. This is the case in the ledger.
 - *The second alternative* is a smooth mode that is gauge outside P. I do not exclude it for a general vertex. The weight of Theorem 2, step 3 does not work inside P, because the levels w = −ε are timelike there and waves cross them in both directions. No example is known. It is no contradiction: with ρ > 0 it would itself be a smooth growing mode, and nothing in the pairing forces it.
4. *Local form of the same fact.* A partner of rate 2−λ₀ with the leading term y^α at a generator of rate κ has α = −(1−λ₀)/(1−κ). It is in H^k only for k < ½+α. There 1−(k−½)(1−κ) > 2−λ₀. The two conditions exclude each other for every k.

 | partner of | rate | α at κ = 2/3 | in H^k for | ω(k) there |
 |---|---|---|---|---|
 | mode 2/3 of Kasner (localized) | 4/3 | −1 | k < −½ | > 4/3 |
 | modes 1/3 | 5/3 | −2 | k < −3/2 | > 5/3 |
 | neutral physical modes | 2 | −3 | k < −5/2 | > 2 |

 For k < ½ the supremum in (1.1) is attained at the smallest κ_μ (−1/3 at the poles of Kasner), which makes ω(k) larger. The conclusion does not change.

### 3.3 Decision for Step 3
**Case (ii).** The partners lie in the essential part for each k for which they are admissible. **Nothing is forced.** There is no contradiction with the ledger: a rate-2 eigenvalue above the essential rate would have a smooth eigenfunction, and a partner that is singular on N is never above it. **The vacuum bridge fails for the same reason as the model bridge.** Three lines fail: the exterior perturbations excite no mode; the corner functional has a flux term; the partner is inside the essential part.

### 3.4 What a rough perturbation must do
> **Theorem 3 [PROVED, from Corollary 1].** *Let ρ > ω(k). Let X_k^{<ρ} be the classes with growth rate < ρ. It is closed, and codim X_k^{<ρ} = N(ρ), the number of smooth physical modes with rate ≥ ρ (real dimension, with multiplicity). In particular:*
> *(i) if the nonzero elements of a d-dimensional subspace of X_k all have growth rate ≥ ρ > max(0,ω(k)), then N ≥ d;*
> *(ii) one class with such a rate gives N ≥ 1; N > m needs d ≥ m+1;*
> *(iii) the smooth data have the same property: X_k contains such a subspace if and only if the smooth classes contain one.*

*Proof.* X_k = ΠX_k⊕(1−Π)X_k. On the second part the rate is < ρ. On the first part each nonzero element has rate ≥ ρ. Its dimension is N(ρ), and it is the image of smooth classes. ∎

- So the reduction is an *equivalence*, as in [BR] Theorem C. Roughness makes a test easier. It does not make the statement weaker.
- *Which support is possible.* If ρ > 1, one can choose k < ½ with ω(k) < ρ. In H^k, k < ½, cutoffs at N cost nothing. So if a mode of rate ρ > 1 is nonzero in P modulo gauge (Theorem 2, step 3), smooth data with compact support in int P detect it. The constraint correction in an annulus needs that local Killing fields there extend to P; then their charges vanish [OUTLINE]. For ρ ≤ 1 this argument does not apply. At Kasner (−1,2,2)/3 the partner is positive in the interior, so it holds there.
- *Consequence for tests:* perturbations near N see a mode with rate > 1 least, since its functional is bounded in H^k with k < ½. This agrees with [BR] Proposition B.

> **Proposition 4 [OUTLINE].** *If no physical mode has rate ≥ 1, then for each class in X_k, k > ½, and each z of compact support in int P, ω(h,z) equals the total symplectic flux through N. So a finite-energy perturbation that is not gauge in P and has no flux data on N (at fixed area) forces a smooth physical mode of rate ≥ 1.*

*Reason.* d/dτ of the rescaled form is 2ω−flux. If both solutions grow slower than e^{τ}, e^{−2τ}ω → 0. Theorem 1 with k > ½ makes this valid in the energy norm. *Not written:* corner terms at the section of N. This is the vacuum form of [RAD] (4.2). It is a criterion and gives no example. At Kasner everything is radiated, since all rates are ≤ 2/3.

**What would be needed.** A family of dimension m+1 of finite-energy interior perturbations with growth rate above ω(k), modulo gauge. The lower bound must be for the evolved perturbation. Li–Liu, An, and Li do not give it. No vacuum analog is known.

---

## 4. Tests

The formula in dimension D: ω(k) = (D−2)/2−(k−½)(1−κ̄) for k ≥ ½ (`table.py`). "Visible" = the mode rate is above ω(k).

| background | κ̄ | ω(1) | ω(k) = 0 at k | growing modes: visible for | N, m | result |
|---|---|---|---|---|---|---|
| Kasner (−1,2,2)/3 | 2/3 | 5/6 | 3.5 | 2/3: k > 1.5; 1/3, 1/3: k > 2.5 | 3, 3 | Theorem 3 gives N = 3 for k > 2.5. Not N > m. **The energy norm sees none** |
| Kasner u = 2 | 6/7 | 13/14 | 7.5 | 4/7: k > 3.5 | ≥ 4, 3 | N > m, only with k large |
| F(2,0.5) | 0.6962 | 0.848 | 3.79 | 2/3: k > 1.60; 0.0543 (pair): k > 3.61 | ≥ 3, 1 | N > m for k > 3.61 |
| F(5,0.8) | 0.7552 | 0.878 | 4.59 | 2/3: k > 1.86; 0.140 (pair): k > 4.01 | ≥ 3, 1 | N > m for k > 4.01 |
| scalar Kasner (7,1,1)/9 | 7/9 | 8/9 | 5 | none; largest algebra rate −2/9 | 0 | nothing forced |
| vacuum Kasner D = 5, (−1,1,1,1)/2 | 1/2 | 5/4 | 3.5 | 1/2: k > 2.5 | ≥ 1 | reproduced |
| vacuum Kasner D = 50 | 1/7 | 23.6 | 28.5 | none | 0 | nothing forced |

(For F(ε,c) I used Re μ = (1+k_F)/2, so κ̄ = 1/3+2/(3(1+k_F)), k_F = the parameter k of FAMILY. It agrees with CSIGMA_NEAR (3.2) at (2,0.5).)

1. **Kasner refutes a forced mode in the energy norm (0.7).** It satisfies (H1), (H2), regular center, and smoothness at N. Its largest physical rate is 2/3 ([KM] Theorem 1). For fixed k and u → ∞ the rate 2u/(1+u+u²) tends to 0 and ω(k) → 1. So for no fixed k do these hypotheses force growth above ω(k).
2. **(7,1,1)/9: failing step.** Theorem 1 holds with the scalar field: its coupling to the metric is of the form p⊙∂φ at leading order, thus gauge [OUTLINE]. ω(k) > 0 for k < 5, so rough perturbations grow there. Partners: a neutral mode has the partner rate 2, α = −4.5, k < −4, inside the essential part. *The step that fails is the hypothesis of Theorem 3: no class grows faster than max(0,ω(k)).* A bridge that used "rough growth" or "partner rate 2" alone would give a false mode here.
3. **D = 50** and the round solution K = 1/3 ([BR] 2.5) fail at the same line. For the stable sigma-model vertex I expect the same; not checked.
4. *Direct test* (`twist.py`) [NUMERICAL]: rough data in the twist sector of Kasner (−1,2,2)/3, two grids. The coefficient from the explicit partner predicts the late amplitude of the 2/3 mode.

| data (first derivative with a jump, or a kink) | predicted | late amplitude, η = 0.1 | extrapolated in η² from 0.2 and 0.1 |
|---|---|---|---|
| jump at ρ = 0.4 | −0.07360 | −0.0744 | −0.0735 |
| kink at ρ = 0.6 | −0.05645 | −0.0580 | −0.0561 |
| shell 0.8 < ρ < 0.9 | −0.02338 | −0.028 (still changing) | not used |
| shell 0.98 < ρ < 0.99 | −0.00029 | 0: the signal has not reached the center in the run | not used |
| **exterior, 1.05 < ρ < 1.3** | **0** | **0** (six digits) | 0 |

 "Not hidden" is not a hypothesis anywhere in Sections 1 to 3. All vacuum examples are hidden.

---

## 5. Assembly

> **Theorem 4 (vacuum statement obtained) [PROVED given Theorem 1, and [ROE] Theorem 2.4].** *Let g₀ be a nonflat vacuum vertex with regular center, homothetic with (H1), (H2), (H3′), or echoing with (H1_Λ), (H2_Λ), (H3′). Let m = the real dimension of the Killing fields that move the vertex. Suppose:*
> **(G)** *there are k ∈ ℝ, ρ > max(0,ω(k)), and an (m+1)-dimensional space of linearized vacuum data in H^k×H^{k−1}, modulo gauge, whose nonzero elements all have growth rate ≥ ρ.*
> *Then N > m, and the data with an end that finally stays near g₀ are meagre (data spaces and tower orders as in [ROE] 2.4). Conversely, N > m implies (G) for all large k.*

- For m = 0, (G) asks for one perturbation. With k = 1 its rate must exceed (1+κ̄)/2 < 1.
- *For M4′:* (G) at an unenclosed limit vertex or orbit gives alternative (a) of M4′ there. It gives nothing for limit sets that are not one orbit.

| hypothesis or gap | status |
|---|---|
| (G) for every unenclosed vertex | **OPEN**; equivalent to N > m. A proof must use "not enclosed" or another property that Kasner, (7,1,1)/9, and D = 50 do not have together |
| (H1), (H2) for unenclosed vertices | OPEN (ledger 5.9 (c)) |
| existence of an unenclosed smooth vacuum vertex | none known (ledger 3.5 (a)) |
| limit sets beyond one orbit | OPEN |
| solutions of finite regularity at N (Rodnianski–Shlapentokh-Rothman) | outside the theorem: the coefficients must be smooth |

---

## 6. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 6.1 Theorem 1, steps 2 and 5: is the 2\|κ\| growth pure gauge, and is the gauge field one order smoother? | the essential rate could be larger | `quotient.py`: rate 0.0000 modulo gauge on 12 geodesics, constraint defect ≤ 10^{−13}. Order: ξ = U/\|p\|, so Y ∈ H^{k+1}. The equality agrees with the packets of [RC] 2.4 |
| 6.2 Gauge rates | a rate above 1 could come from a field that violates the gauge condition or is an isometry | `gauge_rates.py`: □X = 0 and L_Xg ≠ 0 for z∂_x and t^{−2p₃}∂_z, for symbolic u |
| 6.3 Theorem 2: exterior data do not reach a mode | sign of the weight, density of smooth exterior data | `twist.py`: coefficient and late amplitude are 0 for exterior data and agree with the partner formula for interior data |

**Other weak points.** (a) Theorem 1 for k < 1 uses constraint and gauge operators on extendible distributions of negative order; it is standard, but not written. (b) Corollary 2 leaves the case of a smooth mode that is gauge outside P. (b′) Theorem 1, step 5: the microlocal splitting near the boundary of Σ uses the outward moving cutoff and is short. (c) Theorem 2, step 1 (right inverse with one-sided support) is short. (d) Eigenvalue data at F(ε,c) come from FAMILY (symbolic and numerical). (e) No second reader.

## 7. Sources and limits
- *Read in this session:* ESTABLISHED_2, RADIATED, BRIDGE, NO_MODE, REVIEW_RETURN_MAP, CSIGMA_LINEAR, CSIGMA_NEAR, REVIEW_CLAIMED, ONE_EXIT, REVIEW_ONE_EXIT, IDEA_DYNAMICS, TWO_PLUS_TWO, KASNER_MODE; TOP_DOWN_4 Sections 0 to 3; FAMILY and TWIST_STABILITY in part.
- *External texts:* the statements quoted in 3.1, from the arXiv sources. The proofs were not read. Nussbaum's formula: as quoted in [BR] 1.1. L^p loss for the wave equation: from memory; it is not used in a proof.
- *Search:* three web searches and one arXiv query on instability of vacuum naked singularities. Zenodo was not used. No search was made for Theorem 1. **No claim of novelty.**
- Memory at most 0.08 GB, each script under 3 s, one process at a time. No existing file was changed. No git command was run.

**Forced smooth growing mode at unenclosed vacuum vertices: reduced to (G) [m+1 independent perturbations in H^k, modulo gauge, with growth rate above max(0, 1−(k−½)(1−κ̄))], under (H1), (H2), (H3′); (G) is equivalent to N > m and is OPEN. The rough-instability route to (G) is refuted.**
