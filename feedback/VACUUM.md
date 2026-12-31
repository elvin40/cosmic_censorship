# Regularity of vacuum naked singularities of Rodnianski–Shlapentokh-Rothman type (2026-12-30)

One author (an AI system), no second reader. Script and log: `vacuum/checks.py`, `vacuum/checks.log`.
Labels: **PROVED** (argument given here), **FORMAL** (expansion or argument with a stated gap), **FAILS** (attempt with its first failing line), **CITED** (statement read in the source, proof not checked).
Sources: RSR = arXiv:1912.08478 (TeX read: Section 3; parts of 4, 5, and the appendices). SR = arXiv:2204.09891 (TeX read: theorems, 1.4). TW = arXiv:2205.11715 (TeX read: 1.2, 4.2, 5).

## 0. Verdict

0.1 **The question stays open.** I have neither a smooth example nor a general nonexistence theorem.

0.2 What is new relative to the sweep:

| no. | statement | label |
|---|---|---|
| 1 | The only non-integer transversal exponent comes from the outgoing shear Ω⁻¹χ̂. In L² on the sphere it is exactly 2κ/(1−2κ), for every κ < 1/4, without smallness. | PROVED (Prop. 1) |
| 2 | The bound (3.2) of RSR holds if and only if a certain tensor G on the sphere, the coefficient of the homogeneous shear solution, is not zero. If G = 0, then the shear is Lipschitz in v̂ in L², for every κ < 1/4. | PROVED (Prop. 1) |
| 3 | So "C² needs κ ≥ 1/4" is **not proved** for the whole class. It holds for solutions with G ≠ 0. | PROVED (Cor. 2) |
| 4 | Interior, linear level: a nonzero self-similar vacuum perturbation of Minkowski space that is regular at the axis always has curvature of size (−v)⁻¹ at the cone. | PROVED (Prop. 3) |
| 5 | Interior, nonlinear: near Minkowski space there is no nonflat κ-self-similar interior whose Weyl tensor has a bounded ratio sup abs(∇W) / sup abs(W) up to the cone. The bound on the ratio can be any fixed number. | PROVED (Thm. 4) |
| 6 | Exterior: if G = 0, the outgoing shear does not decay away from the cone. If its rescaled limit is not zero, then trapped surfaces form at every scale. | FORMAL (Section 5), and it is not known that this case is nonempty |
| 7 | Special values κ = n/(2(n+1)) give integer exponents, but not smoothness by themselves. | PROVED at the level of exponents |

0.3 **Plain meaning.** The roughness of the known examples is not forced by the equations at the cone alone. It is forced by the regular center, at least for weak fields. A smooth example must therefore be a strong-field interior, or not be self-similar.

## 1. What the papers state

1.1 **Ansatz** (RSR Def. 3.1). In the double-null form with shift b,
g = −2Ω²(du dv + dv du) + g̸_AB(dθ^A − b^A du)(dθ^B − b^B du),
"Ω(u,v,θ) = Ω̌(v/u,θ), b_A = u b̌_A(v/u,θ), g̸_AB = u² ǧ_AB(v/u,θ)", and there is 0 < κ ≪ 1 such that, with v̂ = v^{1−2κ}, all derivatives in u and θ of the metric extend to v̂ = 0 as C^{1,γ(|j|)} tensors. The scaling field is K = u∂_u + v∂_v, and v^κΩ has a limit at v = 0.

1.2 **Relation (3.2)** (RSR Remark 3.3): "While, **for the solutions we consider**, we will not establish sharp estimates for γ(|j|) for general j, it will follow from our analysis that we have the estimate γ(0) ≤ 2κ/(1−2κ)." The words in bold matter. No proof for all κ-self-similar solutions is given there.

1.3 **Source of the exponent.** RSR (3.3 of that paper) and TW 1.2.1 derive it from the ∇₃ equation for the outgoing shear, restricted by self-similarity. RSR footnote: "this loss of regularity appears to be a genuine feature associated to the construction of κ-self-similar solutions which become small away from the cone {v̂=0}. Thus, to construct more regular naked singularities, one must either deviate from solutions based on κ-self-similarity or give up on obtaining smallness away from {v̂=0}." So the authors tie the loss to smallness away from the cone, and not to the ansatz alone. Statement 0.2.2 makes this precise.

1.4 **Interior** (SR Thm. 1 and Section 1.4.1): the metric is C^{1,s} in v̂ for some s > 0. "[E]ven in the event that Ω⁻¹χ̂ extends continuously to {v=0}, generically it will be at most O(ε)-Hölder continuous."

1.5 **Coefficients.** Zhou, Appendix A.1.1–A.1.2, states that two coefficients in RSR Section 3.3 are wrong by a factor 2: the source term must be −¼ trχ ∇̸⊗̂b, and the divergence term in the equation for η must be ½ div(∇̸⊗̂b). TW and SR print the corrected coefficients. I use the corrected ones. I checked that this agrees with Ωχ̲̂ = ½∇̸⊗̂b at v = 0.

## 2. The shear equation and the exponents

2.1 **Equation.** Put u = −1, f = Ω⁻¹χ̂, S = ∇̸⊗̂b at v = 0, Ω̌ = lim v^κΩ, and
𝓛f_AB = L_b f_AB − S^C_(A f_B)C − ½ div b f_AB (all coefficients at v = 0).
The ∇₃ equation for χ̂ gives (RSR Section 3.3; TW, introduction, regularity as v → 0)
(2.1) v∂_v f + 𝓛f + 2(L_b log Ω̌) f − 2κ f = H₀ + R(v),
H₀ = ∇̸⊗̂η + η⊗̂η − ¼(Ω⁻¹trχ)S at v = 0.
For h = Ω̌²f the term with L_b log Ω̌ cancels: v∂_v h + 𝓛h − 2κh = Ω̌²(H₀ + R).

2.2 **Skew symmetry** [CITED: RSR, Section on the "κ-singular equation", lemma "𝓛 is anti-symmetric"; rechecked]. ∇_b h + ½ div b h is skew in L²(S², ǧ). The remaining terms of 𝓛 are a point-wise rotation. A first-order operator with smooth coefficients on a compact manifold that is formally skew is essentially skew-adjoint. So U(s) = e^{−s𝓛} is unitary on L², and spec 𝓛 ⊂ iℝ.

2.3 **Exponent table.** A homogeneous solution v^λ in v is v̂^{λ/(1−2κ)} in v̂. "Free" means that the coefficient is not fixed by the values on the cone.

| quantity | equation | homogeneous exponent in v | in v̂ | free? | effect |
|---|---|---|---|---|---|
| g̸, b, Ωω̲, Ωtrχ̲, Ωχ̲̂ | ∇₄ | 0 | 0 | value on the cone, restricted by the constraint | integer powers of v̂ if f is regular |
| η | ∇₄, and a ∇₃ relation with exponent 2 + spec | 0 (the second relation is then a constraint) | 0 | no | none: the exponent 2/(1−2κ) does not appear |
| Ω⁻¹trχ | ∇₄, and a ∇₃ relation with exponent 1+2κ + spec | 0 | 0 | no | none |
| log(v^κΩ) | v∂_v + L_b | iℝ | iℝ | functions invariant under b | no obstruction once the limit exists |
| **Ω⁻¹χ̂, in L²** | (2.1) | **2κ + iℝ** | **2κ/(1−2κ) + iℝ** | **one tensor G on each side** | **limits the regularity** |
| Ω⁻¹χ̂, jet of order m at a shear-free zero of b with Ω̌ = 1 | (2.1) | 2κ + (m+1)(√(1+8κ) − 1)/2 + iℝ; for m = 0: 4κ + O(κ²) | divide by 1−2κ | part of G | better than L² at the poles |
| Ω⁻¹χ̂ on an invariant circle where div b = D | (2.1) | 2κ − D/2 + iℝ | divide by 1−2κ | part of G | worse than L² if D > 0 [FORMAL] |
| α | −∂_v̂ f | 2κ/(1−2κ) − 1 | | | the rate v̂^{−1+cε²} of RSR |

- The pole row uses the constraint at a zero of b: D − D²/2 = −4κ. It agrees with the rate |u|^{−4κ} in Physics Commons 11840, to first order in κ (check 3).
- The angular profile does not change the L² exponent. It changes the point-wise exponents.

2.4 **Integer exponents and logarithms.** Order j in v̂ solves (j(1−2κ) − 2κ + 𝓛)h_j = known terms.
- This is uniquely solvable in L² if j(1−2κ) ≠ 2κ, because 𝓛 is skew-adjoint. The inverse has norm at most 1/abs(j(1−2κ) − 2κ). [PROVED]
- The resonant values are κ_j = j/(2(j+1)): 1/4, 1/3, 3/8, … → 1/2. At κ_j the kernel exponent is the integer j. A factor log v̂ is absent only if the source is orthogonal to ker 𝓛 (and lies in the range, since 0 can be in the continuous spectrum).
- With G ≠ 0, the solution contains v̂^{2κ/(1−2κ)} U(log v)G. This is C^k at v̂ = 0 only if 2κ/(1−2κ) ≥ k (for f). It is smooth only if κ = κ_j **and** 𝓛G = 0. Otherwise the factor U(log v)G oscillates in log v. [PROVED]
- Special κ are thus neither necessary nor sufficient for smoothness. The necessary condition for κ not in {κ_j} is G = 0.
- A formal expansion of finite order in all C^k(S²) norms needs in addition that ∇̸b is small compared with j(1−2κ) − 2κ, and a separate argument at j = 0. TW Theorem 5.1 (CITED) does this for small data only. Physics Commons 11840 gives a loss of angular regularity already for η at a repelling circle.

## 3. The dichotomy at the cone

**Proposition 1 [PROVED].** Let g be a κ-self-similar vacuum solution in the sense of RSR Def. 3.1, on one side of the cone, with 0 < κ < 1/4 (no other smallness). Let f₀ = lim_{v→0} f. Then (𝓛 + 2L_b log Ω̌ − 2κ)f₀ = H₀, and there is a unique G in L²(S²) with
(3.1) ‖Ω̌²(f − f₀) − v^{2κ}U(log v)G‖_{L²} ≤ C v^{1−2κ} = C v̂.
- If G ≠ 0, then ‖Ω̌²(f − f₀)‖_{L²} = v^{2κ}(‖G‖ + o(1)). So γ(0) ≤ 2κ/(1−2κ).
- If G = 0, then ‖f − f₀‖_{L²} ≤ C v̂, and f − f₀ = O(v̂^{1−δ}) in C^k(S²) for all k and all δ > 0.

If 1/4 < κ < 1/2, then ‖f − f₀‖_{L²} ≤ Cv̂ always. If κ = 1/4, the bound is Cv̂ log(1/v̂).

*Proof.* (i) R = O(v̂) in L². The equation has the terms 𝓛(v) − 𝓛(0), Ωω̲(v) − Ωω̲(0), vΩ²(Ω⁻¹trχ)f, and H(v) − H₀. By the ∇₄ equations, ∂_v̂ of g̸, b, η, Ω⁻¹trχ, Ωω̲, and of their angular derivatives is a contraction of quantities that are bounded by Def. 3.1. One angular derivative of f appears in R; it is bounded because all angular derivatives of the metric are C^{1,γ}. The operator 𝓛 is taken with the metric at v = 0. The trace of f with respect to ǧ(0) is O(v̂), and so is its v∂_v derivative. The function log(v^κΩ) minus its limit is O(v̂) by the same argument with λ = 0.
(ii) The average of (2.1) over [v,2v] in log v, tested with smooth tensors, gives the equation for f₀ as v → 0.
(iii) Put w = Ω̌²(f − f₀) and W = v^{−2κ}U(−log v)w. Then ‖v∂_vW‖ ≤ C v^{−2κ}v^{1−2κ} = Cv^{1−4κ}. This is integrable in dv/v if κ < 1/4. So W → G with ‖W − G‖ ≤ Cv^{1−4κ}, which is (3.1).
(iv) If G ≠ 0, the sup norm is bounded below by the L² norm. The trace-free part of ∂_v̂g̸ is a nonzero smooth-in-θ factor times f. So the Hölder exponent of ∂_v̂g is at most 2κ/(1−2κ).
(v) If G = 0, interpolate between the L² bound Cv̂ and the bounds of all H^k norms from Def. 3.1.
(vi) If κ ≥ 1/4, integrate (iii) from a fixed v₁. ∎

**Corollary 2 [PROVED for (a)–(c); the C³ statement is FORMAL].** Let κ < 1/4 in (a).
- (a) If the metric is C² up to the cone in some regular gauge, then α in a regular frame is bounded, so f − f₀ = O(v̂), so G = 0.
- (b) So if κ < 1/4 and G ≠ 0, then C² fails. In the class G ≠ 0, C² needs κ ≥ 1/4. With the homogeneous coefficient defined through the expansion of 2.4, C³ needs κ ≥ 1/3 [FORMAL].
- (c) (3.2) is not a consequence of Def. 3.1 alone, as far as the published argument goes. The sweep's inference "C² needs κ ≥ 1/4", and the same sentence in Physics Commons 11840, need the hypothesis G ≠ 0.
- *What is not shown.* I do not exhibit an exact solution with κ > 0 and G = 0. Finite-order formal expansions with G = 0 are allowed by TW Theorem 5.1, but only if f₀ is small in C^N. See 5.5.

**The RSR solutions have G ≠ 0** [FORMAL, from their construction]. They impose f = 0 at v = v̲. The leading equation gives f = f₀ − (v/v̲)^{2κ}U(log(v/v̲))f₀, so G = −(rotated) f₀ to leading order, and f₀ ≠ 0 because H₀ ≠ 0.

## 4. Interior: nonexistence near Minkowski space

**Proposition 3 [PROVED; mode formula checked for ℓ ≤ 4].** Let φ solve □φ = 0 in the open past cone of the origin in Minkowski space, smooth at the axis r = 0, and homogeneous of degree −2 + iμ with μ real. If φ = o(1/abs(v)) at the cone v = t + r = 0, uniformly on t = −1, then φ = 0.

*Proof.* Project on Y_{ℓm}. The solution that is regular at r = 0 is unique up to a constant (regular singular point with exponents ℓ and −ℓ−1). It is
φ_ℓ = r^ℓ (r⁻¹∂_r)^ℓ [ (h(t+r) − h(t−r))/r ], h(s) = (−s)^{ℓ−1+iμ} (for μ = 0 and ℓ ≥ 1: h = (−s)^{ℓ−1}log(−s)).
Near v = 0 the leading singular term is r⁻¹h^{(ℓ)}(v). Its coefficient is ±∏_{j=0}^{ℓ−1}(iμ + j) times (−v)^{−1+iμ}. It is not zero if μ ≠ 0 or ℓ = 0. For μ = 0 and ℓ ≥ 1 the logarithm gives ±(ℓ−1)!(−v)^{−1}. So every mode vanishes. ∎

- *Use.* Each Cartesian component of a linear Weyl field solves □W = 0. Self-similarity with respect to S + (rotation) gives degree −2 + iμ after a decomposition into weights of the rotation. So a linear self-similar interior with bounded curvature at the cone is zero.
- The rate (−v)^{−1+iμ} of curvature is the case κ → 0 of the rate in 2.3. The real shift 2κ is of second order in the field.

**Theorem 4 [PROVED].** Fix A < ∞. Let g_n be vacuum metrics on the closed solid past cone without its vertex, axis and cone included, with L_{K_n}g_n = 2g_n, where K_n is tangent to the axis and to the cone. Assume, on a compact slab that meets every orbit of K_n,
(a) g_n → Minkowski in C² and K_n → K_∞ in C¹, up to the cone;
(b) sup abs(∇W_n) ≤ A sup abs(W_n), up to the cone, where W_n is the Weyl tensor.
Then W_n = 0 for all large n.

*Proof.* Otherwise normalize w_n = W_n/sup abs(W_n). By (b) and Arzelà–Ascoli a subsequence converges uniformly on the closed slab, and by scaling on compact sets, to w_∞ ≠ 0. The Bianchi identity div_{g_n}W_n = 0, with its cyclic part, is linear in W_n with coefficients that converge. So w_∞ is a weak, hence smooth, linear Weyl field on Minkowski space, and each component solves the wave equation. K_∞ is a homothetic field of Minkowski space, tangent to the axis and to the cone. So K_∞ = S + L with a rotation L. By the weight decomposition and Prop. 3, the bounded field w_∞ is zero. Contradiction. ∎

4.1 **Consequence.** Take a sequence of regular κ-self-similar interiors with ε → 0. Then κ → 0. If they converge to Minkowski space in C² up to the cone and are uniformly smooth there relative to their size, they are flat for small ε. So the roughness of the weak interiors of SR is necessary in this sense. This holds for the interior alone and uses no exterior.

4.2 **What is missing to remove hypothesis (b).** One needs the estimate sup abs(∇W) ≤ A sup abs(W) for all solutions that are C^k at the cone, with A independent of the solution. *First failing line:* the reduced equation for W is elliptic inside the cone and degenerate at it; both exponents 0 and −1 + 2κ occur there. An estimate in Sobolev spaces above the threshold regularity (radial-point estimates) should select the exponent 0 and give (b). I did not prove this for the quasilinear, tensorial system.

4.3 **What does not follow.** Theorem 4 does not cover large twist, κ bounded away from 0, or singularities that are not exactly self-similar.

## 5. Exterior: does regularity at the cone force trapping?

5.1 **Shear does not decay if G = 0.** Let b = εb₁ + O(ε²) with b₁ divergence-free, ǧ round to leading order, κ = ε²κ₁, and κ₁ = (1/64π)∫abs(S₁)². Then
(5.1) f₀ = (ε𝓛₁ + O(ε²) − 2ε²κ₁)⁻¹(εH₁ + O(ε²)), H₁ = ¼∇⊗̂div S₁ − ½S₁.
On the curl part of b₁ with spherical harmonics of degree ℓ, H₁ = −(ℓ(ℓ+1)/4)S₁ (check 2). So H₁ ≠ 0 whenever S₁ ≠ 0. If the O(ε²) part of the operator is only −2κ, then εf₀ → F₀ = −(2κ₁)⁻¹P₀H₁ in L², where P₀ is the projection on ker 𝓛₁. [PROVED for this model operator, by the spectral theorem]

5.2 **Trapping if F₀ ≠ 0 is smooth [FORMAL].** Rescale v̂ = ε²y. For y = O(1) the changes of g̸, b, η, and f are lower order, but
Ω⁻¹trχ = 2/(−u) − y abs(F₀)²(θ)/(−u)² + o(1).
F₀ is a trace-free symmetric tensor on S², so it has zeros. The spheres v = const, u = const are then not trapped. Take instead u = −e^{−ψ(θ)} on the incoming cone. To leading order the outgoing expansion has the sign of
1 + Δψ − ½y e^{ψ}abs(F₀)².
Solve Δψ − ½y e^{ψ}abs(F₀)² = −1 − δ with δ > 0. A solution exists, because abs(F₀)² ≥ 0 is not identically zero (Kazdan–Warner, negative case). The expression is then −δ < 0 everywhere. The incoming expansion stays near −2. So there is a trapped surface, and by scaling there is one at every scale. The exterior is then not naked.
- *Gap 1:* the o(1) terms are formal. *Gap 2:* see 5.3.

5.3 **FAILS as a general statement.** *First failing line:* "F₀ ≠ 0 and smooth". For axisymmetric twist b₁ = β(θ)∂_φ, 𝓛₁ acts on axisymmetric tensors as multiplication by m = β′ sin θ times a rotation by 90 degrees (check 1). It has no L² kernel where m ≠ 0, so F₀ = 0 there. In the leading-order model, f₀ is of order 1 where m ≠ 0, and of order ε⁻¹ only in a layer of width ε around simple zeros of m (check 5). There the angular derivatives are of order ε⁻². The shear spreads by the wave operator when v̂ ~ ε², before it focuses. So the approximation of 5.2 is not valid. I know no b₁ for which 5.2 applies.
- For the seeds of RSR, the same model gives ε‖f₀‖_{L²} → 0 slowly, and not the size ‖f₀‖_{L²} ~ ε⁻¹ stated in a remark after RSR Lemma 5.3 without proof. The model drops the gradient part of b, which is of order ε² like κ. So this is an unresolved difference and not an established error. Their upper bounds and theorems do not depend on it.

5.4 **What 5.1 does give [FORMAL].** With G = 0, f stays near f₀ of order at least 1 for v̂ ≪ 1, while the RSR solution has f = O(ε) there. So a small-twist exterior with S₁ ≠ 0 that is regular at the cone is not a small perturbation of Minkowski space. This agrees with the RSR footnote in 1.3.

5.5 **A class that evades trapping at first order.** Let b = εR + O(εδ), with R a rotation and f₀ = O(δ) smooth. Then S = O(εδ), and at linear order (2.1) with G = 0 determines the curl part of S from ε𝓛_R f₀. The exterior is small and regular at linear order, so no trapped surface is expected.
- *First failing line at second order:* in the zero mode of 𝓛_R the operator is only −2κ = O(ε²δ²), and the source is quadratic, of order εδ². The formal quotient is of order ε⁻¹, which contradicts f₀ = O(δ) unless the averaged source cancels. I did not compute whether it cancels.
- So "a regular exterior always traps" is **not** established even formally. By Theorem 4 such an exterior has no uniformly regular weak interior.

## 6. Vacuum analog of the scalar-field mechanism

6.1 **Dictionary.**

| spherical scalar field (LIMITS.md, DRIFT.md) | vacuum |
|---|---|
| K = mean of the mass ratio terms on the cone, K = k² | 2κ, with 4κ = weighted mean of ½abs(∇̸⊗̂b)²/(2 − div b) (Physics Commons 11840, (1.4)) |
| incoming flux ζ² | incoming shear abs(Ωχ̲̂)² |
| outgoing derivative of φ | Ω⁻¹χ̂ |
| exponent e = K/(1−K) | 2κ/(1−2κ), the same formula |
| scalar coefficient of v^e | tensor G in L²(S²), carried by the flow of b |
| smooth self-similar interior exists for special K | none near Minkowski space (Theorem 4); unknown for large twist |
| no trapped sphere bounds the field on short intervals next to the cone | no such bound known |

6.2 **Precise analog (conjecture, not proved).** *Let a vacuum solution with a regular center be asymptotic, at a first singular point, to a κ-self-similar solution with κ > 0. Then either G ≠ 0 on the interior or on the exterior side, and the metric is not C^{1,γ} for γ > 2κ/(1−2κ), κ < 1/4; or trapped surfaces accumulate at the singular point.*

6.3 **What is proved and what is missing.**
- Proved: the first alternative is exactly "G ≠ 0" (Prop. 1). For weak fields the interior side always has it, under hypothesis (b) (Theorem 4).
- Missing 1: a bound on outgoing shear near the cone from the absence of trapped surfaces. In spherical symmetry this is Christodoulou's 1991 criterion. In vacuum, the shear can be concentrated in few directions, and the available criteria need a lower bound on flux with control of angular derivatives.
- Missing 2: a collar theorem, that is, smooth data stay uniformly smooth at the cone at all scales. The scalar proof integrates along ingoing rays. In vacuum the equation has angular derivatives on the right side, and the loss is not controlled.
- Missing 3: the exterior statement for G = 0 (5.3 and 5.5).

## 7. What a smooth example would need

7.1 For an exactly κ-self-similar solution with κ < 1/4: G = 0 on both sides. On the interior side this is an equation for two functions on the sphere. The free data on the cone are at most two functions as well. So the count alone does not exclude solutions. [FORMAL]
7.2 The interior must be far from Minkowski space, or its relative smoothness constant must be unbounded (Theorem 4).
7.3 If G = 0, the exterior is the continuation with no free tensor left. One must then check that no trapped surfaces occur. No construction for large f₀ is available.
7.4 For κ ≥ 1/4, C^{1,1} type regularity of f is automatic in L² (Prop. 1), but C^∞ still needs G = 0, or κ = κ_j with 𝓛G = 0 and no logarithms. No spacetime with such κ is known. Physics Commons 11840 has only cone data.
7.5 Discretely self-similar or non-self-similar smooth examples are untouched by this file.

**First failing line of the attempt to build a formal smooth example:** at κ = 1/4 take G with 𝓛G = 0. The interior determines G from the cone data. No interior solution at κ = 1/4 is known, so neither 𝓛G = 0 nor the matching G₋ ↔ G₊ can be tested.

## 8. Prior work, re-checked on 2026-12-30

| item | state | regularity statement |
|---|---|---|
| Zhou, Zenodo 24355964, GitHub OctopusTide | last push 2026-11-13, unchanged | none on smooth examples (word search of introduction, scope, and errata). Scope: smoothness from the vertex is propagated "only for cone data that agree near the vertex with a smooth vacuum solution, not for general smooth cone data" |
| Physics Commons 11840 | closed 2026-12-29 as accepted, "AI-checked" | "Because the κ-SS metric Hölder exponent obeys γ(0) ≤ 2κ/(1−2κ), achieving C² vacuum naked singularities within the κ-SS class requires leaving the perturbative regime κ ≪ 1 and reaching κ ≥ 1/4." Lists as open the "[e]xistence of full 3+1D vacuum interior+exterior evolutions" from its cones with κ ≥ 1/4 |
| arhamzahid235711 | last push 2026-12-27 | smooth cone data converge to the rough data; the smooth developments are complete. Convergence in C^{1,β}, β < ε²/64. Not a smooth singular example |

- **Overlap.** The exact transport law and the L² rate |u|^{−2κ} for the *difference* of two solutions with the same cone (Physics Commons, Theorem 3) use the same skew operator as Prop. 1. The rate 4κ at shear-free zeros is theirs. Cite them for both. Not found there by word search: the splitting f₀ + v^{2κ}U(log v)G, the condition G = 0, Prop. 3, Theorem 4, and Section 5.
- **Searches in this task:** 4 web searches; 5 arXiv queries that returned relevant lists (5 earlier ones were malformed); 1 Zenodo query; 2 GitHub repository and 4 issue queries. Newest arXiv item on self-similar vacuum solutions found: TW (2022). No newer claim of a smooth vacuum example or of nonexistence was found in these searches.
- Prop. 3 is elementary and may be known in other words. I did not search for it separately.

## 9. Checks (`checks.py`)
1. 𝓛 on axisymmetric tensors is m times a rotation. 2. H₁ = −ℓ(ℓ+1)/4 · S₁ for ℓ = 2, 3, 4. 3. Pole exponent 4κ − 4κ² + O(κ³). 4. Wave equation and singular coefficient for ℓ = 0 to 4. 5. Size of f₀ in the leading-order model (double precision, differentiated twice on a grid; the trend is reliable, the third digit is not).
