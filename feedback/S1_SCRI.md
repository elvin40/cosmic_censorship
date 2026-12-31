# S1: loss of null infinity without a visible singularity (2026-12-30)

One author, no second reader. Scripts and logs: `s1_scri/`.
Labels: **PROVED** (argument here, from named theorems); **PROVED, OUTLINE** (all steps stated, routine parts not written in full); **CONDITIONAL**; **NUMERICAL**; **HEURISTIC**; **OPEN**.
Notation of FULL_WCC_REDUCTION.md. C_u = outgoing cones, T_v = incoming cones, Ξ = rχ̲̂ (limit at null infinity: the news, up to a constant), ω ∈ S².

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1 = (8.2).** Weighted thin-strip theorem up to null infinity. Smallness of the incoming shear is needed only in L²_u with 5 angular derivatives | PROVED, OUTLINE (Section 2) |
| 0.2 | **Theorem 2.** Local form in angle, from a boost. S1 can fail only if, on every late incoming cone, in some angular patch of radius ~v^{−1/2}, either the energy is ≥ ε²v, or ‖∇⁵Ξ‖_{L²} ≥ ε v³. The report had v^{1/2} for the same norm | PROVED, OUTLINE (Section 3) |
| 0.3 | **Theorem 3. S1 is false for general matter with the dominant energy condition.** An explicit complete, globally hyperbolic, asymptotically flat spacetime with finite mass loses null infinity at a finite retarded time. No singular boundary point with compact trace exists | PROVED (Section 4). The metric is C^{1,1}, with bounded curvature, on one worldline, and smooth elsewhere. No evolution equation for the matter is given |
| 0.4 | **Consequence.** Bondi mass loss, positivity of mass, energy conditions, causal structure, and Raychaudhuri's equation cannot prove S1. The vacuum equations must be used to exclude a self-accelerating object | follows from 0.3 |
| 0.5 | The Gronwall argument on a compact u-interval does **not** simply work | Section 5 |
| 0.6 | S1 in vacuum | OPEN. First unproved line: (6.1) |

**Implication:** the technical gap (8.2) is closed in outline. The remaining gap is real, and it has a concrete physical form.
**Verdict: mixed.** Good: 0.1 and 0.2. Bad for the plan: 0.3 removes the soft routes to S1.

---

## 1. Sources

**1.1 Luk–Rodnianski, arXiv:1301.1072, Theorem 3, as restated for smooth data in arXiv:2009.08968 [both read in TeX].** Data on two null hypersurfaces with
- ‖(γ, log det γ)‖_{L^∞W^{3,2}}, ‖(η,η̲,trχ,trχ̲)‖_{L^∞W^{3,2}}, ‖K‖_{L^∞W^{2,2}} ≤ D₀;
- ‖(χ̲̂,ω̲)‖_{L²_uW^{3,2}} + ‖(χ̂,ω)‖_{L²_vW^{3,2}} ≤ D₀.

Then there is ε depending "only on D₀ and I" such that the solution exists for one variable in [0,I] and the other in [0,ε]. If the free data are prescribed, their Lemma asks for W^{5,2} of the shears and W^{6,2} of the metric.

**1.2 Structure of their proof that I use.**
- Renormalized curvature: ρ̌ = ρ − ½χ̂·χ̲̂, σ̌ = σ + ½χ̲̂∧χ̂. Then α and α̲ do not occur in the equations for (β,ρ̌,σ̌,β̲).
- Mixed norms: χ̲̂ in L²_uL^∞_v, χ̂ in L²_vL^∞_u, the others in L^∞.
- Energy pairs (β;ρ̌,σ̌) and (ρ̌,σ̌;β̲) with two angular derivatives. Third derivatives of the connection coefficients come from elliptic systems.

**1.3 Li–Zhu, arXiv:1406.0048, main theorem [read].** C₀ is complete, with the weighted norms 𝒪₀, 𝓡₀. The incoming cone has the finite norm 𝓡̲₀, which contains α̲ and two D̲-derivatives. Then the solution exists for 0 ≤ u ≤ ε, v < ∞, with Ω → 1 at infinity. ε depends on the three norms. Their decay rates are r⁻² for χ̂, η, η̲, r⁻¹ for χ̲̂, and r⁻⁴, r⁻³, r⁻², r⁻¹ for β, (ρ,σ), β̲, α̲. A commented-out passage of the TeX file notes that the renormalization keeps the coefficient 3/2 trχ, and that it works at infinity.

**1.4 Why neither theorem gives (8.2).** In 1.1 the long direction is finite. In 1.3 the constant depends on α̲. In units of v_j, ‖α̲‖_{L²_u} ~ v_j^{1/2}. So ε has no lower bound in these units.

---

## 2. Theorem 1 (statement (8.2))

**Setting.** Double null coordinates, Ω = 1 on C₀ and on T₁. C₀ = {u=0, v ≥ 1}, T₁ = {v=1, 0 ≤ u ≤ ũ}. r = r(u,v) is the area radius. (r∇)^{≤k} means all angular derivatives up to order k. All norms are of the *difference* from Minkowski space.

**Theorem 1.** There are universal ε₀, C. Let the vacuum data be smooth, ũ ≤ ε₀, and δ ≤ ε₀, where
- (2.1) on C₀: r²(χ̂, η, η̲), r²∇(Ωtrχ)·r, r(trχ−2/r), r(trχ̲+2/r), and r^{−2}γ in L^∞_vW^{3,2}, and r³(β,ρ̌,σ̌) in L^∞_vW^{2,2} ∩ L²_vW^{2,2}, all ≤ δ;
- (2.2) on T₁: ‖χ̲̂‖_{L²_uW^{5,2}} ≤ δ.

Then the solution is regular on [0,ũ]×[1,∞)×S², u = ũ included, and all quantities in 2.2 below are ≤ C(δ+ũ^{1/2}δ) ≤ 2Cδ. The limits of rχ̲̂, r³ρ̌, and log Ω for v → ∞ exist for each u. No bound on α̲ or on ω̲ is assumed.

(The other data on T₁ solve ordinary differential equations in u with data on S_{0,1}. η needs one more derivative of χ̲̂, and trχ, χ̂ need two. So 5 derivatives in (2.2) give 3 for all of them.)

**2.1 Choice of unknowns.** The gauge Ω = 1 on T₁ does not give Ω → 1 at infinity. So log Ω has a limit f(u,ω) of size O(δ), and η ~ 2∇f decays only like r⁻¹. I remove the terms that would then give logarithms.
- ω and ω̲ are eliminated: use Ωχ̲̂, Ωtrχ̲ in ∂_v-equations, Ω^{-1}-weights in the others, and log Ω itself. log Ω is found from ∇logΩ = ½(η+η̲) and the equation for ∂_u∂_v logΩ. Its source is Ω²(ρ̌, χ̂·χ̲̂, η·η̲, |η|²) = O(r⁻²). This removes the third-derivative estimates of ω, ω̲ in 1301.1072.
- X := Ω⁻¹trχ and **Y := ∇X + Xη**. In Lie form, with L = Ω∇₄,
 (2.3) LX = −½Ω²X² − |χ̂|²,
 (2.4) **LY + Ω²X·Y = −∇|χ̂|² − |χ̂|²η + ΩX(χ̂·η̲ − β).**
 *Derivation.* L∇X = −Ω²X∇X − ½Ω²X²(η+η̲) − ∇|χ̂|², and Lη = ½Ω²Xη̲ + Ωχ̂·η̲ − Ωβ. The terms with X²η̲ cancel in the sum. There is no second derivative and no ω. So Y = O(r⁻³), and it loses no derivative against β.
- Two identities make this sufficient: ∇(Ωtrχ) = Ω²(Y + Xη̲) = O(r⁻³), so the oscillation of Ωtrχ is O(r⁻²). And Codazzi: div(Ω⁻¹χ̂) = ½Y − η·Ω⁻¹χ̂ − Ω⁻¹β.

**2.2 Weights.**

| quantity | η | η̲ | χ̂ | χ̲̂ | trχ, trχ̲ | Y | ρ̌,σ̌ | β | β̲ |
|---|---|---|---|---|---|---|---|---|---|
| power of r | 1 | 2 | 2 | 1 | 1 | 3 | 3 | 3 | 2 |
| space besides angles | L^∞ | L^∞ | L^∞ | L²_uL^∞_v | L^∞ | L^∞ | see 2.3 | L^∞_uL²_v | L^∞_vL²_u |

Up to two angular derivatives (Y: two; trχ̲: three) in L²(S²). Third derivatives of χ̂, χ̲̂, η, η̲: in L² of the cones.

**2.3 Energies.** With i ≤ 2,
 E_A = sup_u∫_{C_u} r⁴|(r∇)^iβ|² + sup_v∫_{T_v} r⁴|(r∇)^i(ρ̌,σ̌)|²,
 E_B = sup_u∫_{C_u} r²|(r∇)^i(ρ̌,σ̌)|² + sup_v∫_{T_v} r²|(r∇)^iβ̲|².
- *Linear bulk terms.* For ρ̌ with weight r⁴ and for β̲ with weight r² the coefficient is a multiple of (mean of Ωtrχ) − Ωtrχ = O(r⁻²). So it is integrable in v. For the terms on C_u the coefficient is O(r⁻¹), integrated over 0 ≤ u ≤ ũ.
- *Error terms, d_uβ (weight 3):* χ̂β̲, ηρ̌, ∇(χ̂χ̲̂), ηχ̂χ̲̂ all have total weight 4. The extra r⁻¹ is in L²_v. The second factor is in L²_u, so L¹_u gives ũ^{1/2}.
- *d_vρ̌ (weight 3):* ζβ, η̲β have weight ≥ 4 with β in L²_v. χ̂∇η̲ and trχ̲|χ̂|² have weight 5.
- *d_uρ̌ (weight 2):* ζβ̲, ηβ̲, χ̲̂∇η, trχ|χ̲̂|² have weight 3. The last is only in L¹_u, and it is quadratic in δ.
- *d_vβ̲ (weight 2):* χ̲̂β, η̲ρ̌, ∇(χ̂χ̲̂), ηχ̂χ̲̂ have weight 4 or more.
- *Commutators.* [L,r∇] gives χ̂ and ∇(Ωtrχ), with the extra weight 2 or more. [L̲,r∇] gives χ̲̂ and ∇(Ωtrχ̲), bounded in L²_u. Gauss curvature terms are of lower order.
Every error term is therefore ≤ C(δ + 𝒩 + ũ^{1/2})𝒩², or ≤ Cũ^{1/2}𝒩², with 𝒩 the total norm.

**2.4 Transport equations.** Rule: a ∂_v-equation for a quantity of weight p needs sources of weight ≥ p+2, or p+1 with a factor β, since r⁻¹·L²_v ⊂ L¹_v. A ∂_u-equation needs sources of weight ≥ p. `s1_scri/weights.py` checks this rule for every term listed here.
- ∂_v: Ωχ̲̂, Ωtrχ̲ (source 2ρ̌ + 2div η̲ + 2|η̲|², after 2ρ − χ̂·χ̲̂ = 2ρ̌), η, Y.
- ∂_u: η̲, χ̂, X.
- *Third derivatives.* χ̂ from Codazzi with ∇²Y, ∇²β. χ̲̂ from Codazzi with ∇²β̲, ∇³trχ̲. ∇³trχ̲ from Raychaudhuri in u, source |χ̲̂||∇³χ̲̂| ∈ L¹_u. η from μ = −div η − ρ̌ and curl η = σ̌; η̲ from μ̲ = −div η̲ − ρ̌ and curl η̲ = −σ̌.
- *μ has no term of size r⁻³.* L(div η) = −Ωtrχ div η − 2Ωχ̂·∇η + div(½Ωtrχη̲ + Ωχ̂·η̲ − Ωβ) − 2div(Ωχ̂)·η. The dangerous product trχ|η|² does not occur. In L(div η + ρ̌) the terms div β cancel. The rest has weight ≥ 4. So r²μ is bounded.

**2.5 Closing.** The linear terms without a small factor form a triangular system:
 energies → η̲, μ̲, χ̂, trχ̲ (∂_u-equations, factor ũ^{1/2}) → Y, η, μ, χ̲̂ (∂_v-equations, integrable weights).
Hence 𝒩 ≤ C(δ + ũ^{1/2}𝒩 + 𝒩²), and 𝒩 ≤ 2Cδ by continuity. On a finite interval 1 ≤ v ≤ V the solution continues in u, because the bound is uniform, and Theorem 1.1 with persistence of regularity (1209.1130, 1301.1072) gives existence with a thickness that may depend on V. The bound does not depend on V. Let V → ∞. The limits exist because ∂_v(rΩχ̲̂) = O(r⁻²). ∎
A dyadic iteration of 1.1 loses a derivative at each step. Here the energy is taken once on the whole half-line, so nothing is lost.

**2.6 Corollary.** *Let x ∈ X_R, no visible singular boundary point with compact trace, u* < ∞. If liminf_{v→∞} v^{−1/2}‖Ξ‖_{L²_u([0,u*);W^{5,2})}(T_v) < ε₀, contradiction.* So (8.3) with k = 5 implies S1.
*Proof.* Scale by v_j. By 8.1 of the report T_{v_j} is regular up to and beyond u*. The data on C₀ are Kerr data of scaled size O(1/v_j). Theorem 1 gives finite weighted norms on C_{u*}. The Li–Zhu theorem on C_{u*}, together with T_{v_j}, extends null infinity beyond u*, and supplies the gauge Ω → 1. ∎

**What a second reader should check first.** (2.4); the formula for L(div η); the commuted energy identity at i = 2, where ∇³η, ∇³η̲ occur multiplied by χ̂, χ̲̂.

---

## 3. Theorem 2: the local criterion

**3.1 Idea.** Near null infinity, a causal curve in a u-interval of length d turns at most by an angle ~(d/v)^{1/2}. So directions decouple beyond this angle. A Lorentz boost toward ω₀, combined with a scaling, maps the patch to size 1:
 u′ = λu/s, v′ = v/(λs), λ² = ε₀v_j/d, s = v_j/λ.
Then u′ ∈ [0,ε₀], v′ ≥ 1, and the angular radius (d/(ε₀v_j))^{1/2} becomes ~1.

**Theorem 2 [PROVED, OUTLINE, from Theorem 1].** Let x ∈ X_R with no visible singular boundary point with compact trace, and u* < ∞. There is a universal ε₁ > 0. For every u₁ < u* there is V(u₁) such that, for every v ≥ V(u₁), there is a patch P ⊂ S² of radius C((u*−u₁)/v)^{1/2} with

 (3.1) **∫_{u₁}^{u*}∫_P |Ξ|² dω du ≥ ε₁²·v, or ‖∇⁵_ωΞ‖_{L²([u₁,u*)×P)} ≥ ε₁·(u*−u₁)^{−5/2}·v³.**

*Proof.*
1. *Scaling of the shear.* With h the metric of the sections divided by r², ∫|∂_{u′}h|²du′ = (s/λ)∫|∂_uh|²du, s/λ = d/ε₀, and ∂_uh ~ Ξ/v. A derivative ∇_{ω′} is λ^{−1}∇_ω. Averages over P are v/d times integrals. So condition (2.2) for the scaled data is, up to constants depending on ε₀,
 v^{−1/2}(d/v)^{i/2}‖∇^i_ωΞ‖_{L²([u₁,u*)×P)} ≤ c, 0 ≤ i ≤ 5.
 On a unit patch the cases 0 < i < 5 follow from i = 0 and i = 5 by interpolation. i = 5 gives v³d^{−5/2}.
2. *The cone C_{u₁}.* u₁ < u*, so C_{u₁} has finite norms, and null infinity is conformally smooth there (Kerr near spatial infinity). A component of the curvature gets the factor s²λ^b, b its boost weight. For v → ∞ the scaled sizes are: ρ: v⁻²; β: v⁻²; χ̂, χ̲̂, α̲: v⁻¹; β̲: v^{−3/2} (`weights.py`). So the data on C_{u₁} are small in the patch for v ≥ V(u₁).
3. *Localization.* Suppose (3.1) fails for some v ≥ V(u₁), for all patches. In each patch cut off the free data (conformal metrics on the two cones, and the data on their intersection) to Minkowski data outside the unit patch. The constraints are ordinary differential equations along generators, so the full data are unchanged in the inner patch. Theorem 1 gives the solution for all v′ ≥ 1. (The initial section is a graph over the standard one, of bounded size. This is a finite change of the starting sphere.) Theorem 1 bounds the change of angle of causal curves by Cε₀^{1/2}. So on half of the patch this is the original solution, by uniqueness.
4. Finitely many patches cover S². So C_{u*} has finite norms, and 2.6 gives the contradiction. ∎

**3.2 Meaning.**
- A failure of S1 requires angular structure of size ≲ v^{−1/2}, that is transverse size ≲ (dv)^{1/2} at distance v, unless the energy through T_v grows like v.
- The set of bad directions at u* is where the patch condition fails for all u₁ < u*. Null infinity extends regularly through every other direction, by the same proof.
- *The energy alternative.* At null infinity, for u₂ < u*, the energy is ≤ CM, by mass loss and positivity. For finite v and u up to u* the limits v → ∞ and u₂ → u* need not commute. I did not exclude the first alternative.

---

## 4. Theorem 3: S1 fails for matter with the dominant energy condition

**4.1 The metric.** Let y(τ) be a timelike worldline in Minkowski space along the z-axis, with rapidity n(τ) and proper acceleration a = n′ ≥ 0. Let a = 0 for τ ≤ 0 and a = 1 for τ ≥ 1, smooth. At x let τ be the retarded time, k = (x−y(τ))/r the outgoing null vector, and r the distance in the rest frame at τ. Put
 g = η + (2M/r)k⊗k, **M(τ,r) = m₀e^{−3n(τ)}·F(re^{n(τ)}/R₀)**, F(s) = (2/π)(arctan s − s/(1+s²)), m₀ ≪ R₀.
So the body has rest mass m₀e^{−3n} and radius R₀e^{−n}. It is a photon rocket: outside the body this is Kinnersley's solution (see arXiv:0806.2966 for the class). I found no use of it for this question.

**4.2 Einstein tensor [exact, `rocket_einstein.py`].** ϑ = angle from the direction of acceleration. In the null frame K = ∂_r, N, e₂, e₃:
 8πT(K,N) = 2M_r/r², 8πT(e₂,e₂) = 8πT(e₃,e₃) = −M_rr/r, 8πT(N,N) = (2/r²)[−M_τ − a cosϑ(3M − rM_r)],
and all other components are 0. For the function M in 4.1, with m = m₀e^{−3n}, s = re^n/R₀,
 (4.1) −M_τ − a cosϑ(3M − rM_r) = a·m·(3F − sF′)·(1 − cosϑ) ≥ 0.

**4.3 Dominant energy condition [PROVED].** The tensor is an anisotropic fluid plus outgoing null radiation. The condition is: radiation ≥ 0, M_r ≥ 0, r|M_rr| ≤ 2M_r. F′ = (4/π)s²/(1+s²)², so sF″/F′ = 2 − 4s²/(1+s²) ∈ (−2,2]. And F ≥ sF′/3, since F′/s² decreases. ∎

**4.4 Theorem 3 [PROVED].** For m₀/R₀ small, (ℝ⁴,g) satisfies:
- (i) it is globally hyperbolic, and every {t = const} is a Cauchy hypersurface. For t ≤ 0 near the body it is static and spherical, with mass m₀. The slice t = 0 is asymptotically flat;
- (ii) no terminal indecomposable past set has a trace with compact closure. So there is no singularity, visible or not;
- (iii) null infinity is regular for u < u* := ∫e^{−n}dτ < ∞ (+ the constant from τ ≤ 0), and it is not regular at u*. No regular segment in the sense of 1.4 of the report reaches u*. The Bondi energy radiated is ≤ m₀.

*Proof.*
- (i) M ≥ 0, so g(X,X) = η(X,X) + (2M/r)(k·X)² ≥ η(X,X). A g-causal vector is η-causal. So g-causal inextendible curves meet each {t = c} exactly once.
- (ii) Let p_j → end of an inextendible curve, t(p_j) → ∞. *Case τ(p_j) → ∞.* Go to the past along k to the worldline at τ_j. Then go to the past and outward on ϑ = 0. There g_ττ = −(1+2ar) + 2M/r, so dr/d(−τ) = ½(1+2ar−2M/r) ≥ ¼. At τ = 0 this gives r ≥ τ_j/4. From there one continues outward to t = 0. *Case τ(p_j) bounded.* Then r(p_j) → ∞, the coefficient 2M/r tends to 0 with k bounded, and the straight past curve with outward velocity ½ is timelike. In both cases the past of the curve meets {t = 0} at points that tend to infinity.
- (iii) On points with u ≤ u₁ < u*, τ is bounded, because t − n̂·z ≥ t − z along the body and t−z = ∫e^{−n}. For bounded τ, g is flat plus (2M/r)k⊗k, with M smooth in 1/r. So the segment is regular. The body itself has u < u*, and v → ∞ on it as u → u*. On the body T ≠ 0: at the center the energy density is ρ_c = m₀/(π²R₀³), **independent of τ**, and the pressure is −ρ_c. So the scalar curvature is 32πρ_c. In a regular segment curvature scalars tend to 0 as v → ∞. ∎

**4.5 Regularity.** Away from the worldline g is smooth. Near it M/r = r²·(even smooth function of r), and rk_i has a term r·x_i. So g is C^{1,1} there. The curvature is bounded, and the frame components above are Lipschitz. I did not smooth this point. The condition is saturated at the center (pressure = −density), so smoothing needs a small change of the core.

**4.6 Focusing of the standard incoming cones [NUMERICAL, `rocket_rays.py`, `rocket_rays2.py`].** Let T_c start from the ball |x| < c at t = 0. Generators that pass the body are deflected onto the axis. With m₀/R₀ = 0.05 and a = 1 for τ > 0, the first focal crossing on the axis occurs at retarded time

| c | 50 | 100 | 200 | 400 | 800 | 1600 |
|---|---|---|---|---|---|---|
| u at the crossing | 32.2 | 46.9 | 60.7 | 71.2 | 77.3 | 81.1 |

In flat space the value is c. An independent estimate gives a finite limit: linear deflection by the body at rest, boosted to the lab frame (`lens_static.py`), gives a focal length that does not depend on c, with minimum u ≈ 86. The scaling is exact: focal length = s·R₀²/(m₀D(s)), with impact parameter sR and deflection D. A run at c = 3200 did not keep its accuracy (109 on a coarse grid, then no crossing found), and I do not use it. So these cones have a bounded affine length after C₀⁺ (HEURISTIC plus NUMERICAL).
**Caution.** Christodoulou allows any domain B. The report's Λ also takes a supremum over B. A ball shifted so that the body leaves D⁺(B) near a grazing generator gives weak focusing. So Λ = ∞ is possible in this example. I did not decide it.

**4.7 What the example has (HEURISTIC orders).** Energy through T_v is bounded. Transverse size is ~1/v, angular size ~v⁻². So ∇⁵Ξ grows much faster than v³, in agreement with Theorem 2. The object approaches a single point (u*,ω₀) of null infinity.

---

## 5. The three proposed tools

**5.1 (a) Higher-order quantities at null infinity.**
- Bondi energy: positive, but only k = 0.
- Fluxes for rotations and supertranslations (∫N·𝓛_ξN and similar): no sign, at most one derivative.
- Newman–Penrose constants: a finite number of numbers. They do not control a function.
- Bel–Robinson flux: positive, but the bulk term contains χ̲̂·(curvature)². In a region where Theorem 1 does not apply, this term is not small. No monotone version is known to me.
- Theorem 3 gives a test: **any argument that uses only mass, momentum, their fluxes, and an energy condition is wrong.**

**5.2 (b) Continuity on the slab.** The question was whether Gronwall on a compact u-interval is sufficient.
- *In v:* all sources are integrable (2.4). If T_V satisfies v^{−1/2}N₅(V) ≤ ε₀, with N₅ the norm in 2.6, then N₅(v) ≤ C·N₅(V) + C for v ≥ V.
- *In u:* the growth factor is exp(C v^{−1/2}N₅). It is harmless where v ≥ C·N₅².
- *The term that is not controlled:* the starting condition v ≥ C·N₅(v)². For u₁ < u* it holds for v ≥ V(u₁). The hypothesis "no visible singularity" gives compactness of {v ≤ V} up to u*, for each fixed V. It gives no bound of V(u₁) as u₁ → u*. The slab minus a neighborhood of infinity is compact only if the neighborhood does not depend on u₁, and this is the conclusion one wants.
- Theorem 3 shows that this is not a defect of the method: there V(u₁) → ∞, because the body leaves every compact set as u₁ → u*.

**5.3 (c) Weaker completeness.**
- S1 defines the loss by *regular* null infinity. In Theorem 3 null infinity loses one point (u*,ω₀). By 3.2 the loss in general is confined to the bad directions.
- With Definition 2.2 of TRAPPED_TO_SCRI.md (single ingoing geodesics), the example may be complete: the geodesics cross the body and continue. Not proved.
- So there are three different notions: regular null infinity up to u; standard incoming cones long; Λ = ∞ with free choice of B. S1 as stated uses the first and is the strongest.
- **Proposal.** Replace S1 by S1′: *if u* < ∞ and there is no visible singularity with compact trace, then Λ = ∞.* A proof of Theorem B from S1′ needs a new version of step 2, because u*(x′_k) must there exceed Λ(x)+δ. I have not done this.

---

## 6. Strongest theorem, first unproved line, and what must be true

**6.1 Strongest statement for S1.** Theorem 2.

**6.2 First unproved line.**
 (6.1) *For smooth vacuum data with u* < ∞ and no visible singularity with compact trace, there are u₁ < u* and arbitrarily large v such that both alternatives in (3.1) fail in every patch.*

**6.3 What must be true in vacuum.** After the boost of Section 3, a failure gives a sequence of vacuum solutions on a unit region. If the first alternative in (3.1) is excluded, their energy tends to 0, but a norm with 5 derivatives stays ≥ ε. So S1 requires: *small scale-invariant energy, for solutions that come from fixed smooth data, excludes concentration at smaller scales.* This is the same open question as EPS_REGULARITY.md 6.4, now in boosted frames. S1 is therefore not easier in kind than the local problem.

**6.4 The vacuum scenario [HEURISTIC].** A gravitational-wave object that accelerates by its own beamed radiation, with
- finite u*: ∫e^{−n}dτ < ∞;
- rest mass → 0 at least like e^{−n}, since total energy is bounded;
- infinite proper time. If the mass vanishes in finite proper time at a finite place, this would be a visible singularity.

*Black holes cannot do this:* horizon area does not decrease, so the rest mass is bounded below, and the energy bound gives bounded γ for a fixed number of black holes. An infinite sequence of new, smaller black holes is not excluded by this. The object must be a regular concentration of waves that lives forever. I know no example and no proof of absence.
A useful smaller problem: *exclude vacuum solutions that are self-similar about a point of null infinity (invariant under a boost combined with a scaling), with bounded energy.* They are the natural limits at (u*,ω₀).

**6.5 Consequences for the reduction.**
- S1 should be stated for vacuum only, and its proof must use the vacuum equations at the critical level.
- For the main theorem it is sufficient to have S1 near points of F, or generically. A self-accelerating solution is expected to be unstable, but this is not proved.
- In Theorem 6 of TRAPPED_TO_SCRI.md, condition (L) has the same content. Its Conjecture 8.2 (growth slower than v^δ is sufficient) is confirmed for δ < 1/2 by 2.6, with N(v) = the L²_uW^{5,2} norm.

---

## 7. Prior work

| channel | found |
|---|---|
| Li–Zhu 1406.0048, forward citations (INSPIRE, 14 titles) and 1502.06257 (1) | no version with only L²_u shear on the incoming cone. The nearest: 2104.14948 (conformal equations, abstract only) |
| Kommemi 1107.0949, forward citations (64 titles) | extension principles only in symmetry |
| Luk–Rodnianski 1301.1072, forward citations (34 titles) | no version up to null infinity. 1308.4170 (Bondi energy bounded by a curvature flux) and 1303.1260 (null cones to infinity) treat one cone, not existence of a strip (titles; not read) |
| arXiv abstracts (5 queries), web (5 searches) | no extension principle at null infinity without symmetry; no counterexample of the type of Section 4. Photon rockets: 0806.2966, 1006.1583, 2606.22531, 2608.31129, 2612.29547 (titles or search extracts) |
| Zenodo (2), GitHub and Physics Commons (6) | nothing on this question. Several AI pull requests on local vacuum continuation (titles only) |

"Hexagon" had no direct access. It is known that uniformly accelerated particles reach null infinity at a finite retarded time, and that null infinity of boost-rotation symmetric spacetimes is irregular there (from memory, not re-read). Section 4 uses this fact with a regular body and a finite mass. **No claim of novelty.**

## 8. Hostile pass
- 8.1 Theorem 1 is an outline. It lists every type of term but does not write the commuted estimates with all constants. The weight check is bookkeeping and not a proof.
- 8.2 Theorem 2, step 3: cutoff of free data at the level of W^{5,2}, and the graph change of the initial section, are standard but not written.
- 8.3 Theorem 3 satisfies an energy condition, but the matter has no field equations. A referee can say that S1 is a statement about developments. The example still refutes every proof that uses only 5.1-type inputs.
- 8.4 X in S1 is vacuum or Einstein–scalar. Theorem 3 does not refute S1 there.
- 8.5 `rocket_rays.py` uses an abrupt start of the acceleration. This affects only the cone τ = 0.

**Plain meaning.** Null infinity can be lost without any singularity: a body that accelerates forever by its own beamed radiation, and loses mass while it does so, reaches infinity in finite retarded time. Ordinary energy arguments cannot forbid this. For pure gravity one must show that waves cannot build such a body.
