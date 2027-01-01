# The cone criteria in vacuum: what transfers, and where (2027-01-01)

**Link to WCC/SCC.** Both conjectures, for generic smooth vacuum data without symmetry, need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. In the spherically symmetric Einstein-scalar model the campaign has two reviewed criteria that reduce this, for a given limit set, to a strictly invariant cone field for the linearized flow, and a quadratic-cone method that checks it from the background. This run asks what of this transfers to vacuum without symmetry, which is the actual target.

**Result.**
1. **The criteria do not transfer to general vacuum data.** The first failing step is the position of the tip. Both proofs compare all data of a one-parameter family at one common central time. Without a symmetry the tip has four position parameters, and no common center exists. The infinite-dimensional gauge group is not the obstruction: in the quotient by gauge it disappears (Section 1.3).
2. **They transfer, up to one unwritten estimate, to vacuum data in 3+1 dimensions with a finite symmetry group that fixes no direction**, for example the point reflection x → −x. Such data have no continuous symmetry. They have a distinguished central geodesic. Theorem V states the criterion for tips on this geodesic. An explicit length scale for hypothesis (H2) exists for every vacuum metric, by Raychaudhuri's equation.
3. **For general vacuum data the older entropy criterion is the one that transfers** (outline): it compares only pairs of ends and needs no common center.
4. **No exact vacuum vertex in D = 4 is known to satisfy the criteria.** They force a growth rate above 1. All growth rates known at such vertices are below 1 (the largest is 0.828), and all these vertices are hidden. For most of them the full spectrum is not known.
5. **The canonical energy gives no cone field in D = 4.** Neither {𝓔 ≤ 0} nor {𝓔 ≥ 0} is invariant at any nonflat homothetic vacuum vertex, over any time.
6. **The 4+1 vacuum collapse of Bizoń, Chmaj, and Schmidt fits the scalar method.** The reduced equations are written here in the variables of the scalar model and checked symbolically. A short computation finds their echoing solution again (period 0.466, rate 6.1; published 0.4672, 6.086). On it the blueshift rate is κ ≈ 0.094, and the scale conditions (H2), along the leading mode, and (H3) hold at all sampled phases, on two grids [NUMERICAL].

**Implication:** the next statements for genuine vacuum collapse are available in 4+1 dimensions with symmetry. In 3+1 dimensions the criterion has a precise form for one class without continuous symmetry, but no limit set is known to which it can be applied. No case of either conjecture is proved, and no assumed statement of either chain is removed.
**Verdict: good for the 4+1 vacuum model, bad for the direct transfer to general 3+1 vacuum data, neutral for WCC and SCC.**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier given), **PROJECT** (statement of a project file, at the level of the ledger), **NUMERICAL** (double precision, no error bounds), **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `vacuum_cone/`.
[TT] TOPOLOGICAL_TOOLS, [D] DOMINATION, [RD] REVIEW_DOMINATION, [QC] QUADRATIC_CONES, [RQ] REVIEW_QUADRATIC_CONES, [VB] VACUUM_BRIDGE, [RVB] REVIEW_VACUUM_BRIDGE, [OE] ONE_EXIT, [ROE] REVIEW_ONE_EXIT, [GB] GROWTH_B, [2+2] TWO_PLUS_TWO, [BS] BACKREACTION_SIGN, [VV] VACUUM_VERTEX, [KM] KASNER_MODE.

---

## 1. The two criteria, hypothesis by hypothesis

### 1.1 Setting of the vacuum linear framework
[PROJECT, B] The framework of [VB], [RVB] is stated for **one** homothetic or echoing vertex. Its setting:
- D is a neighborhood of P̄∖O that is invariant under the homothety. Its sections Σ are closed balls that contain P̄∩Σ in the interior. The boundary of Σ is spacelike and outgoing.
- Gauge: wave gauge. The equation is □h+2Rm·h = 0. S(T) = evolution over T, then homothety, then the factor e^{2T}.
- V_k = solutions of the linear constraints and the gauge condition with data in H^k×H^{k−1}(Σ). 𝒢_k = {L_Yg : □Y = 0}. **X_k = V_k/𝒢_k.** By Lemma Q of [RVB] this is the space of linearized data modulo *all* gauge variations.
- Hypotheses: regular center, metric smooth across N, (H1) (spacelike outgoing collar), (H2) (negative mean of d log(sω)/dτ on trapped null rays). To avoid confusion with the cone hypotheses they are called **(N1), (N2)** below.

For compact invariant sets S, CSIGMA_NEAR 2A has the nonlinear bound at all orders under (N1), (N2) uniform on S. The linear spectral statement over S is not written. Theorem 1 of [VB] uses only an additive cocycle, so its energy estimate (1.5) extends to S with the same proof [OUTLINE].

### 1.2 Table

| ingredient of Theorem A and [D] Theorem 1 | vacuum analog | status |
|---|---|---|
| Rescaled flow near a tip with regular center | towers (TOP_DOWN_4 1.6) or centered charts ([OE] Lemma 2) | exists |
| Data space Y, Baire property | 𝒟 or X_∞; Baire ([ROE] 1.5, TOP_DOWN_4 1.1) | exists |
| Compactness of the limit set S | compactness of towers needs (C_σ), which is assumed in the chains. Here it is a hypothesis on the datum | as in the scalar model |
| Loss of smoothness is controlled (L5) | ω(k) < 0 for k > 2+σ_c | exists at one vertex; over S: outline |
| Essential-rate law | ω(k) = 1−(k−½)(1−κ̄) on X_k. *It gives:* for each k > ½ the value is below 1. So growth above rate 1 in X_k, k > ½, always comes from isolated modes with smooth eigenfunctions | exists at one vertex |
| Exact rate-1 solution E_tr | E_tr = L_Yg, Y = a shift of the tip. Four parameters. **It is 0 in X_k** | see 1.3 |
| Other gauge solutions | boosts and rotations (rate 0); wave gauge fields with rates 5/3, 2, and others; change of slice and cone | all 0 in X_k |
| "Growth above rate 1 is physical" | false in wave gauge, true in X_k | repaired by the quotient |
| Singular time u_\*(p), one number | the tip O(p), four numbers; its past set P(O(p)) | **no analog in general**; exists in the class of 1.4 |
| Monotone u_\* | no order on tip positions is given by a cone of perturbations | **no analog in general** |
| F, bounded and dilation invariant, a function of the cone data alone | a function of the metric near a point that does not use the unknown tip. This needs a canonical point for each (datum, time) | **no analog in general**; exists in the class of 1.4 |
| Scale R of (H2) | the redshift scale s_q of 1.5 | exists, given a canonical point and a unit vector there |
| (H3) | the same scale increases at some late times along each solution in S | same form; fails for homothetic members |
| Line of data h₀+pW | a smooth curve of solutions of the constraints, all differences close to one direction ([OE] Lemma 4, (2.5)) | exists |

**Other candidates.**
- *First time at which a trapped surface forms.* It is not defined on data that stay near an untrapped limit set, and these are the data of the proof.
- *Affine length of a generator of the boundary of the past of the tip.* It depends on a choice of normalization, and a change of the tip changes the generator. It does not remove the position parameters.
- *Hawking mass ratio on sections of N.* It depends on the section. Its response can be a gauge mode ([VB] 2). N depends on the unknown tip.
- *sup of s²|Rm|.* It is bounded and invariant. No sign of its response is known.

### 1.3 The gauge group is not the obstruction; the position of the tip is
> **Remark 1 [PROVED HERE].** *At one vertex with (N1), (N2), cones must be taken in X_k. There the list of gauge rates (5/3, 13/7, 2, …) plays no role. A cone in X_k is invariant modulo gauge by definition.*
> *Reason.* Each listed field L_Yg is 0 in X_k (Lemma Q of [RVB]). ∎

The time shift is different. It is 0 in X_k, but it changes the quantity that is compared. In the scalar proof F and R are compared for all data of a line **at one central time u**. This is necessary:
- A difference D in the cone grows like e^{λT}, λ > 1.
- Suppose instead that each solution is normalized by its own tip. Two solutions with difference D(T) separate to size δ₀ at a later time T₁. The relative shift of their tips, in units of the scale at T, is of order δ₀e^{−(T₁−T)}. The difference D(T) is of order δ₀e^{−λ(T₁−T)}. So the shift is much larger than D. The sign of a scalar along D is then not visible [HEURISTIC; in the scalar model this is the reason for "F is a function of the cone data alone"].
- So a comparison point is needed that does not use the tip. In spherical symmetry it is the center. **For general vacuum data there is none.** One can fix a geodesic from a point of the initial slice. Then the tip of a neighboring datum misses this geodesic by a distance that is large in units of the remaining time.

**First failing line in general vacuum:** [D] Theorem 1, step 4, "R(p′,u) < R(p,u)", because R(p,u) is not defined. Theorem A fails at the same place, step 6 (sum over consecutive differences).

### 1.4 A class of vacuum data where the proof has a center
Let Γ ⊂ O(3) be a finite group without a nonzero fixed vector. The smallest example is **Γ = {1,−1}, x → −x**. Another one is the group of rotations by π about three orthogonal axes. Let 𝒟_Γ = the smooth vacuum data on ℝ³ in 𝒟 that are invariant under Γ.
- 𝒟_Γ is closed in 𝒟, so it is a Baire space. The data have infinitely many degrees of freedom per angle and no continuous symmetry in general.
- The fixed point set of Γ in the development contains one timelike geodesic c through the origin, since the fixed vectors of Γ at the origin are the multiples of the unit normal [PROVED HERE]. Let u = proper time on c, and u_\* = its supremum.
- Invariant shifts of the tip are shifts along c. Spatial shifts and boosts are not invariant. So **E_tr has one component**, as in the scalar model. Rotations can remain; they fix c.
- m_Γ = 0 for Kasner vertices: the translations are not invariant.

*Test on Kasner (−1,2,2)/3 [PROVED HERE, given [KM] Theorem 1].* The growing modes are given by the twist potential ω = 1 (rate 2/3) and ω = x₂, x₃ (rate 1/3). Under an orthogonal map A the potential changes by det A, since dω = \*(X∧dX) is quadratic in X. So for Γ = {1,−1} the modes x₂, x₃ remain: N_Γ = 2 > 0 = m_Γ. For rotations by π only the mode ω = 1 remains: N_Γ = 1 > 0 = m_Γ. In the full space N = m = 3, and the exit theorem does not apply. *So in each of these classes the exit theorem applies to this vertex* [OUTLINE: the proof of [ROE] 2.4 with all corrections averaged over Γ]. The vertex is hidden, so this is a test and not a case of censorship.

**What a statement in 𝒟_Γ says about 𝒟.** "Meagre in 𝒟_Γ" does not imply "meagre in 𝒟". It does imply this: no open set of data in 𝒟, all with tips that approach S, contains a datum in 𝒟_Γ whose tip lies on c.
**Limits.** Tips away from c are not covered. In the axisymmetric simulations of arXiv:2612.21206 collapse splits into two centers on the axis, away from the plane of reflection [CITED]. Such tips are not on c.

### 1.5 A length scale for every vacuum metric
Let q be a point and T a unit timelike vector at q. Let C⁺(q) be its future light cone, ω ∈ S² the directions, s the affine parameter with −g(L,T) = 1, and 𝒟(s,ω)² the area density relative to dω.
> **Lemma 1 [PROVED HERE].** *Put γ = −log ∂_s𝒟 and γ̄(s) = (1/4π)∫γ dω. Before the first focal point with ∂_s𝒟 = 0, γ and γ̄ are nondecreasing in s, and γ̄(0) = 0. For a level q₀ > 0 let s_{q₀} be the first value with γ̄ = q₀. Then s_{q₀} is a length (degree 1 under scaling), depends only on (q,T) and the metric on the cone, and*
> (1.1) −δ log s_{q₀} = δγ̄(s_{q₀})/(s_{q₀}∂_sγ̄(s_{q₀})), *if ∂_sγ̄ > 0 there.*
> *Proof.* Raychaudhuri's equation in vacuum is ∂_s²𝒟 = −½|σ|²𝒟. So ∂_sγ = ½|σ|²𝒟/∂_s𝒟 ≥ 0. Regularity at q gives 𝒟 ~ s. Scaling and (1.1) are direct. ∎

- In the scalar model with areal radius r, −log dr/ds = log g. So s_q is the analog of a scale defined by log g, and not by log ḡ as R_q in [D]. In vacuum log ḡ has no fixed monotonicity (Section 4.2), while γ always has one.
- The function γ per generator is that of [BS] 3.2. The average over ω depends on T. In 𝒟_Γ the vector T = ċ is canonical.
- If one generator approaches ∂_s𝒟 = 0, the level q₀ may still be reached earlier. If γ̄ stays below q₀ on the cone inside the tube, s_{q₀} is undefined. So "q₀ is reached on S" is a hypothesis, as in (U2) of [D].

### 1.6 The criterion
**Pointed classes.** Let S be a set of Γ-invariant germs. Let X_k^•(z) be the linearized vacuum data, with the proper time of c kept as label, modulo fields L_Yg with Γ-invariant Y that vanish on c. Then X_k^•/ℝE_tr = X_k (Γ-invariant part). E_tr is the shift along c, and it has rate exactly 1. All other gauge solutions are 0. This is the structure of the scalar model, where the quotient is "modulo the shift".

> **Theorem V [PROVED HERE as an implication from (R); (R) is OUTLINE].** *Let Γ be as in 1.4. Let S be a compact invariant set of Γ-invariant smooth vacuum germs with regular center c, full orbits, metrics smooth on the closed tube D, no flat member, and (N1), (N2) uniformly on S. Assume for some large k:*
> *(V1) a strictly invariant cone field 𝒞(z) in X_k^•(z), with uniform relative margin as in [D] (H1), 𝒞(z) ≠ the whole space;*
> *(V2) a length scale R, for example s_{q₀} at (c(u),ċ(u)), that is C¹ near S and satisfies −D log R(z)[D] ≥ c₂‖D‖ on 𝒞(z);*
> *(V3) for each z ∈ S, E_tr ∉ 𝒞 at arbitrarily late times. This holds if R does not decrease at some arbitrarily late times;*
> *(R) the two-norm estimate for differences: for two data in 𝒟_Γ whose pointed germs at the same u are within ε of S in the scale of the first one, the difference D modulo gauge satisfies*
> ‖D(τ)−S_τD(0)‖_k ≤ C(τ)(ε+δ₀)‖D(0)‖_{k+2}, ‖D(τ)‖_{k+2} ≤ C₁e^{−ντ}‖D(0)‖_{k+2}+C(τ)‖D(0)‖_k.
> *Then the data in 𝒟_Γ whose rescaled germs along c are precompact with limit set in S are meagre in 𝒟_Γ. The cones grow faster than e^T. So, modulo gauge, a smooth physical perturbation with rate above 1 exists at each homothetic or echoing member of S.*

*Proof: each step of [D] with the corrections of [RD].*

| step | change in vacuum | new input? |
|---|---|---|
| E_tr ≠ 0 on S, uniformly | if E_tr(z) = 0, z is stationary along c. Its rescaled germs then tend to the flat germ at c, which would be in S. Excluded | no |
| Proposition 2 (growth above rate 1), Lemma 1 of [RD] | linear; uses only (V1), E_tr with rate 1, and R ≤ C(u_\*−u) | no |
| 1, countable cover by closed sets | Cauchy stability on compact regions; c and u depend continuously on the data | no |
| 2, cone for differences | (R) in place of [GB] Lemma 4 | **yes: (R)** |
| 3, line of data | [OE] Lemma 4 with [ROE] Lemma 4′, averaged over Γ. The linear right inverses can be averaged. The obstructions at infinity are the Γ-invariant ones, and they are removed by a change of the energy | averaging only |
| 4, R decreases in p | R is a function of the metric near (c(u),ċ(u)), so the sum over consecutive differences telescopes | no |
| 5, u_\* does not increase in p | needs cℓ ≤ R ≤ Cℓ, ℓ = u_\*−u. Compactness of S | no |
| 6, 7, Lebesgue's theorem and the contradiction | a C¹ curve of data is sufficient | no |
| last sentence | rate above 1 > ω(k) for k > ½, [VB] Corollary 1 | no |

*What is missing in (R).* For one orbit it is [OE] Lemma 3 with [CSIGMA_NEAR] Lemma 2: the gauge part is removed by finitely many normal conditions. Over a general S one needs a representative of D modulo gauge that is bounded in both norms at the same time, at each step. A candidate is an elliptic gauge on the slice ball (a Dirichlet problem for the vector field). The nonlinear change of chart loses one derivative, which the higher norm pays. I have not written this. **(R) is the analytic work for this class.**

> **Theorem V, version with a bounded scalar [same status].** *Replace (V2), (V3) by: a splitting as in (D1) of [TT] over S in X_k^•, and a bounded scale-invariant function F of the metric near (c(u),ċ(u)) that satisfies (F) of [TT] along the leading direction. The same conclusion holds.*

**Is this free of conjectures?** Yes in form: (V1) to (V3) are hypotheses on S and the linearized vacuum flow modulo gauge. It is not known that any S satisfies them.

### 1.7 The criteria exclude slow growth, and all known D = 4 vacuum examples grow slowly
> **Remark 2 [PROVED HERE from the cited project statements].** *(V1) to (V3) imply a rate above 1 on all of S. The growth rates known at nonflat homothetic vacuum vertices in D = 4 are below 1: 2u/(1+u+u²) ≤ 2/3 for Kasner; 2/3 for F(ε,c); 0.760 to 0.828 for the untwisted family g_j (EXACT_CATALOGUE, table). So Kasner (−1,2,2)/3, whose growing modes are all known, violates (V1) to (V3). For the others no mode is known that would permit them.* For F(ε,c) and g_j the catalogue gives only lower bounds for the largest rate.

- There E_tr has a higher rate than every known physical mode. A cone modulo gauge exists in the case of Kasner with Γ = rotations by π (one growing mode), but it does not lift to X_k^• without E_tr.
- For rates between 0 and 1 the monotone singular time is the wrong tool. The exit theorem covers one orbit, because it uses centered charts. Case (A) of [GB] covers E_tr inside the growing space, with an entropy condition.
- This is a statement on hidden vertices. For unenclosed ones no example is known. Simulations of 3+1 vacuum collapse give mass exponents, but no exact threshold solution is known to which a rate belongs.

### 1.8 General vacuum data: the entropy criterion
> **Theorem E [OUTLINE].** *Let S be a compact invariant set of nonflat vacuum germs with regular center, smooth metric, (N1), (N2) uniformly, without Killing fields that move the vertex. Let the linearized flow on X_k over S have a continuous dominated splitting with a growing part of dimension N and rates ≥ λ > 0. If h_top(S) < Nλ, then the data in 𝒟 with a tip whose rescaled germs are precompact with limit set in S are meagre.*

*Argument.*
1. As in [OE] 2.4 choose an N-parameter family of data y_a, with all differences close to the growing part.
2. Suppose that all y_a are good. Each has a tip near that of x. Compare two of them in centered charts. A shift of the tip is gauge and is removed by the choice of the chart. Without Killing fields there is no remaining freedom ([OE] (2.7) with m = 0).
3. By (R) for pairs, |D| grows at rate at least λ′ < λ until it has size δ₀.
4. A ball in ℝ^N contains at least ce^{Nλ′T} points with mutual distance Ce^{−λ′T}. Their ends are (T,c)-separated near S. Pass to the limit as in [GB] Theorem 1, step 4. So h_top(S) ≥ Nλ′. ∎ (outline)

- **Why this works without a center:** only pairs are compared, and the result is a count. No scalar is summed over a family.
- *Not written:* (R) over S; that a quotient difference of size δ₀ gives germs that are not isometric by another chart; the orbit direction ([GB] step 5).
- For one orbit it is the exit theorem with m = 0. For S with zero entropy, for example finitely many orbits and connections, only the splitting is needed.
- *Control:* the attracting heteroclinic cycle of REVIEW_TOPOLOGICAL_TOOLS 5.2 has no continuous splitting, so it is not covered.

---

## 2. The gauge problem for cones, and the canonical energy

### 2.1 Published statement and the differences here
[CITED, arXiv:1201.0463, text opened.] Hollands and Wald define 𝓔 = W_Σ(g;γ,£_tγ) on perturbations of a stationary black hole. For axisymmetric perturbations their Theorem 1 gives a modified energy whose change between two slices is −(1/16π)∫|δN|²−(1/4π)∫(K·∇u)|δσ|² ≤ 0. In their "Case (b)", 𝓔 < 0 contradicts the approach to a stationary perturbation. They add: "this contradiction does not prove instability". Prabhu and Wald (arXiv:1501.02522, Theorem "Variational Principle for Instability", opened) prove exponential growth if 𝓔 < 0 on a perturbation of the form £_tδg. They use a t-φ reflection and a positive kinetic energy.

Three hypotheses change at a self-similar vertex:

| Hollands–Wald | homothetic vertex, K with L_Kg = 2g |
|---|---|
| 𝓔 is conserved up to flux | d𝓔/ds = (D−2)𝓔−𝓕 in rescaled units ([2+2] Theorem 8 for D = 4; scaling of the action √g R for D > 4) |
| The horizon has no shear and no expansion, and K is normal to it (on axisymmetric perturbations £_t = £_K) | N has shear if g is not flat and D = 4 ([VV] Corollary 1). K = n+Ω with a drift Ω ≠ 0 |
| flux = ∫\|δσ\|² ≥ 0 | flux has the additional term with Ω and no sign |

### 2.2 The energy on a truncated past set
[PROJECT, [2+2] Theorems 3, 5, 7, 8.] 𝓔(s) = e^{2s}∫_{Σ_s∩P}W[h,L_Kh]. On N, 16πW = 𝒟²(ζ₁·Dζ₂−ζ₂·Dζ₁) with ζ the change of the conformal class at fixed area.
- If 𝓔(0) < 0 and 𝓕 ≥ 0 along the evolution, the solution grows at rate at least 1.
- Packets with negative energy exist at each nonflat homothetic vertex, and they can carry negative energy out through N.
- A mode with real rate has 𝓔 = 0. So the Kasner mode 2/3 is not visible.
- Changes of h at the corner Σ∩N by gauge change 𝓔. A sign has meaning only for support away from N or in a fixed gauge at N.

### 2.3 It is not a cone field
A cone needs less than 𝓕 ≥ 0 for all h: it needs 𝓕 ≥ 0 only where 𝓔 ≤ 0. This weaker form also fails.
> **Proposition 1 [PROVED HERE, given [2+2] Theorem 7, which is an outline].** *Let g be a nonflat homothetic vacuum vertex in D = 4, smooth on P∪N, regular center. For every T > 0 the rescaled flow S_T maps neither {𝓔 ≤ 0} nor {𝓔 ≥ 0} into itself.*
> *Proof.* Integrate the law: 𝓔(S_Th) = e^{2T}𝓔(h)−Φ_T(h), Φ_T a quadratic form (weighted flux). Let {𝓔 ≤ 0} be mapped into itself. 𝓔 takes both signs, so the S-lemma for two quadratic forms gives λ ≥ 0 with −𝓔(S_Th) ≥ −λ𝓔(h) for all h. So Φ_T ≥ (e^{2T}−λ)𝓔. Take wave packets that stay inside P up to time T. Their flux is O(ε^M), and their energy is ±1 after normalization. Both signs occur: the positive sign near the center; the negative sign near N, where K is spacelike, if the packet starts close enough to N and follows a generator. The sign is conserved, because k·K is constant on rays. So λ = e^{2T} and Φ_T ≥ 0. A packet of negative energy that crosses N before T has Φ_T < 0. Contradiction. For {𝓔 ≥ 0} the same steps give Φ_T ≤ 0, against packets of positive energy. ∎

There is a second, independent reason.
> **Remark 3 [PROVED HERE, from [QC] Proposition 4 and [VB] Theorem 1].** *If a quadratic form that is bounded and nondegenerate on X_k, k > ½, satisfied the law with a strict sign at rate 1, its positive index would be the number of modes with rate above 1, thus finite. 𝓔 has infinite index of both signs (packets). So no gauge-fixed version of 𝓔 on X_k can satisfy a strict law.*

So the symplectic route is worse in D = 4 vacuum than in the scalar model. There the index is finite, and a Lorentz form needs exactly one rate above 1.

### 2.4 What would have to be true of the background
> **Proposition 2 (energy criterion) [OUTLINE].** *Let g be homothetic in dimension D, smooth on P∪N, regular center, (N1), (N2), and let K be tangent to the generators of N (Ω = 0). Let h be a smooth perturbation in a gauge where the corner terms at N vanish. Then 𝓕 ≥ 0. If 𝓔(h) < 0, there is a smooth physical mode with rate ≥ (D−2)/2.*
> *Reason.* With Ω = 0, 𝓕 = ∫|L_Kζ|² up to the corner terms. So 𝓔 ≤ −|𝓔(0)|e^{(D−2)s}. The essential rate (D−2)/2−(k−½)(1−κ̄) is below (D−2)/2 for k > ½. So the growth comes from isolated modes.

- **In D = 4 the hypothesis Ω = 0 forces g to be flat** ([VV] Corollary 1 with IDEA_DYNAMICS Lemma 6). So the Hollands–Wald argument applies to no nonflat homothetic vacuum vertex in D = 4.
- It can apply in D ≥ 5: sections of N with positive-curvature symmetric orbits and no drift. The smooth naked D = 6 solutions of HIGHER_DIM have the rate 3/2 in 4-dimensional proper time, which is 3 in D = 6 units. This is above (D−2)/2 = 2, so the count is consistent. I did not compute 𝓔 for them.
- For D = 4 one would need, for **one** perturbation h: (i) 𝓔(h) < 0 in a fixed gauge at N; (ii) ∫₀^∞e^{−2s}𝓕(s)ds > 𝓔(h), along its own evolution. Then the rate is at least 1. To get a rate strictly above 1 one needs in addition that h has no component on E_tr. Statement (ii) is a statement on the evolution and not on the background.
- *Echoing background.* No homothetic field exists. The symplectic form still satisfies Ω(S_Δh₁,S_Δh₂) = e^{(D−2)Δ}Ω(h₁,h₂)−flux. The natural form is Ω(h,S_Δh). STRUCTURAL_CONE 6.3 tested it on the first scalar solution: its index grows with the resolution and its flux has both signs. So no Lorentz cone results.
- *Asymptotically self-similar background.* d𝓔/ds has the additional term W[h,L_{∂_sg-part}h] of size ‖∂_sĝ‖·‖h‖². It has no sign. It is absorbed only if |𝓔| controls ‖h‖², which fails for an indefinite form of infinite index [HEURISTIC].

**Other gauge-invariant forms.** In the quotient X_k every bounded form on gauge-invariant components (for example the linearized curvature on a background that has zero values of these components) is gauge invariant. So existence of invariant cones is not a gauge question. What is missing is an explicit axis, like h_x in the scalar model.

---

## 3. Vacuum examples

**Reading aid.** "Smooth past cone" = the metric is smooth across N, property (M) of the ledger.

| solution | untrapped tip | regular center | smooth across N | linear stability analysis | use for the criteria |
|---|---|---|---|---|---|
| **3+1, axisymmetric threshold** (Abrahams–Evans; 2305.17171, 2606.27431, 2612.21206) | at the threshold, numerically | yes numerically; collapse can split into two centers | smooth data, but **no exact solution is known** | none: no background | none yet |
| **4+1, biaxial**, first echoing solution (gr-qc/0506074) | numerically, as threshold solution | yes | numerically regular | yes: one growing mode | **best test** |
| **4+1, triaxial**, second echoing solution (gr-qc/0608102) | numerically | yes | numerically regular | two growing modes, rates fitted from evolutions | test of a limit set with two growing rates |
| **8+1, squashed S⁷** (gr-qc/0511064) | numerically | yes | numerically regular | rate from the mass exponent only | test |
| 5+1 An–Zhang family (1509.07956; HIGHER_DIM) | members 2 to 5: yes | yes | members 0 to 5 only | N ≥ 3 for members 2, 3 (project, numerical) | test for Proposition 2 |
| 4+1 Cicortas (2209.06134, abstract) | locally naked | interior regular | limited in the exterior (HIGHER_DIM) | instability proved by the blueshift, SO(3)×U(1) | outside the smooth class |
| 3+1 exact smooth vertices: Kasner, F(ε,c), g_j | **no, all hidden** | yes | yes | N ≥ 1 each, known rates below 1 (1.7) | no known mode above rate 1 |
| 3+1 Rodnianski–Shlapentokh-Rothman (1912.08478, 2204.09891) | yes | yes | **no: C^{1,s} in the null direction** | none found | outside the smooth class |

### 3.1 What the sources state
- **gr-qc/0506074** [CITED]: "discretely self-similar Type II critical behavior at the threshold of black hole formation", Δ ≈ 0.47, mass exponent 0.3289. The rate is λ = 2/γ ≈ 6.08, since mass has dimension length².
- **gr-qc/0608102** [CITED]: a second echoing solution "with two unstable modes", Δ₂ ≈ 0.395, rates ≈ 6.67 (toward collapse or dispersal) and ≈ 6.03 (along the threshold).
- **arXiv:0711.4612** [CITED]. What it reports, exactly:
 1. It treats the triaxial system. The threshold set between collapse and dispersal "is smooth, but it contains three copies of the critical solution, and the basin sets of these copies have fractal boundaries".
 2. It evolves one two-parameter family and estimates the dimension of the boundary points on a line: 0.722 ± 0.006 and 0.680 ± 0.006 on two samples.
 3. It calls this "chaotic scattering in a critical surface".
 4. It does **not** report a chaotic attractor, and not a chaotic limit set of one solution: "The solutions behave chaotically in the nearly double-critical regime, and then settle down to the Minkowski space-time or the black hole." On the possible role of the second solution as a strange repeller: "we do not have sufficient dynamical evidence to support such claim."
 5. So "chaos in the threshold set" means: *which copy is approached* depends on the data in a fractal way. Each observed solution on the threshold approaches one echoing solution.
- **arXiv:2610.22475** [CITED; Dias, Gundlach, Santos, Way, 2026]: direct construction of the first echoing solution as a periodic boundary value problem, Δ = 0.46717031 and one growing mode with λ = 6.086(1). Next modes: −1.52, −1.77, −1.85 in the sectors that they list. The companion paper with the full spectrum is cited there as in preparation.
- **arXiv:1003.3306** [CITED]: the biaxial system has no continuously self-similar solution that is regular (twice differentiable) from the center to the past cone.
- **gr-qc/0510051** [CITED, Dafermos–Holzegel]: in the triaxial class, if a trapped or marginally trapped orbit exists (with their condition on the initial slice), null infinity is complete. Their extension principle away from the center holds in the untrapped region. So a first singularity without a trapped orbit lies at the center.
- **gr-qc/0511064** [CITED]: Δ ≈ 0.78, γ ≈ 1.64, so λ = 6/γ ≈ 3.66. The mass function is not monotone in r for large squashing.
- **2204.09891** [CITED]: "the metric is C^{1,s}_{v̂}C^N_{u,θ}" across the cone, some s > 0. *Instability:* 1912.08478 contains only an expectation: without a vanishing condition at the cone "one expects" a generic perturbation to form trapped surfaces (quoted in VACUUM_BRIDGE 3.1).
- **Instability theorems near this topic**, none for a vacuum background of this type in 3+1: An–Wu 2609.04723 (Einstein–scalar, without symmetry, abstract through page extraction); Li–Li–Zhu 2609.23357 (Einstein–Euler background, C^{1,α} gravitational perturbations, abstract through page extraction). Singh's papers on this topic (for example 2210.11325, search summary) concern the scalar field. **I found no instability theorem for the Rodnianski–Shlapentokh-Rothman solutions.**
- **3+1 numerics:** "Surprisingly, we find no universality, and observe approximate self-similarity for some families of initial data" (2305.17171, abstract). 2612.21206 (abstract) speculates that "Bifurcation is part of the threshold dynamics" and that twist-free threshold solutions are unstable to cross-polarized perturbations.

### 3.2 The threshold set as a test of the criteria beyond one orbit
In the triaxial 4+1 system consider the compact set S₃ = {second echoing solution, its connections, three copies of the first one}. [RD] Section 6 requires: a chain can satisfy (H1) only if it leaves each member along a slower direction than the leading one. Here the numbers are:

| member | leading rate (off the threshold) | next rate (along the threshold) | does the chain leave along the slower one? |
|---|---|---|---|
| second echoing solution | 6.67 | 6.03 | **yes**, by the description in gr-qc/0608102 |
| first echoing solution | 6.086 | 1 (shift of the singular time), then negative | nothing leaves inside the threshold set |

- So S₃ passes the necessary condition that the corresponding set of the scalar model (solution 1 and its orbit to K = 1/3) violates. **This is the first vacuum limit set with more than one orbit on which (H1) can be tested.** The rates are fitted values.
- The statement itself is known for this set by another reason: data on the threshold lie in the boundary of two open sets, so they are nowhere dense ([TT] Proposition 2). The test concerns the method.

---

## 4. The 4+1 system in the variables of the scalar model

### 4.1 Equations
Metric (Bondi form, center at r = 0):
 (4.1) ds² = −gḡdu²−2g du dr+¼r²[e^{2B}(σ₁²+σ₂²)+e^{−4B}σ₃²].
Put A = ḡ/g = 1−μ, μ = m/r², and
 ρ(B) = ⅓(4e^{−2B}−e^{−8B}) (scalar curvature of the orbit divided by its value 6/r² on the round sphere), W′(B) = (4/3)(e^{−2B}−e^{−8B}),
 **h = r∂_rB+(3/2)B**, so B = r^{−3/2}∫₀^r s^{1/2}h ds, and ϑ = r∂_rB = h−(3/2)B.

> **Lemma 2 [PROVED HERE, symbolic check of the Ricci tensor, `ricci5.py`].** *The vacuum equations are*
> (4.2) ∂_r log g = 2ϑ²/r, ∂_r(r²ḡ) = 2rρ(B)g,
> (4.3) (∂_u−½ḡ∂_r)h = (1/2r){(2gρ−(3/2)ḡ)ϑ−gW′(B)},
> *and one equation that propagates, which is equivalent to the first law in (4.4).*

| quantity | scalar model (3+1) | 4+1 vacuum |
|---|---|---|
| h | ∂_r(rφ) = rφ_r+φ | rB_r+(3/2)B |
| θ | rφ_r | √2 rB_r |
| ∂_r log g | θ²/r | θ²/r |
| 1+a | 1/(1−μ) | **ρ(B)/(1−μ)** |
| ∂_r log ḡ | a/r | 2a/r |
| source of h | ½∂_rḡ·θ | the same with ḡ/4r added, **minus gW′/(2r)** |
| symmetry φ → φ+const | yes | **no** |

Laws on a past cone C, with ζ = −√2 dB/dt and t = −log r_C:
 (4.4) **d/dt log(1−μ) = −2a+ζ², θ′ = (2a+½)θ+(3/2)ζ−√2(1+a)W′/ρ.** (Scalar model: −a+ζ², aθ+ζ.)
Rays next to C: y = r/r_C satisfies (y−1)′ = (1−2a)(y−1). So the blueshift rate is **κ = ⟨2a⟩ = ⟨ζ²⟩** for an echoing solution [PROVED HERE: mean of (4.4)].

In the label frame, G = g/ḡ_C, b = ḡ/ḡ_C:
 (4.5) h_t = (b−y)h_y+(1/y){(2Gρ−(3/2)b)ϑ−GW′(B)}.

### 4.2 What changes
1. **The potential.** The sphere pushes B back to 0. At B = 0 the linear term is 8B/r² (ℓ = 2 in four space dimensions). In (4.3) it is a bounded memory term, like the other ones. It does not change the transport part.
2. **a can be negative.** ρ ≤ 1 with equality at B = 0 only. So ḡ is not monotone in r, and the redshift scale R_q of [D], defined by log ḡ = q, is not available. **Replacement: log g(R_q) = q.** This is monotone in every case and is the scale of Lemma 1.
3. **ρ changes its sign** at B = −(log 4)/6 = −0.2310. Below it the orbit has negative scalar curvature.
4. **No constants.** The spaces C^j/constants are replaced by C^j. The quadratic-cone variable p = ∂_xδh is not natural; use δh.
5. **The center is smoother:** h = O(r²).
6. **No self-similar solution** exists in the biaxial class (1003.3306). So (H3) is not obstructed by such members, and the control K = 1/3 has no counterpart.
7. "A static state with a regular center is flat" is false: −dt²+Taub–NUT is a static member of this class with a regular center. It is not in a compact S without flat member: its rescaled states tend to the flat state (argument of 1.6).
8. **Symplectic weight 3.** See 4.3.

### 4.3 Symplectic law and back-reaction
Let f = y^{3/2}δB on an outgoing cone cut at C, Y = δB at C, and w(1,2) = ∫₀¹(f₁∂_yf₂−f₂∂_yf₁)dy.
 (4.6) **w′ = 3w−(Y₁Y₂′−Y₂Y₁′).**
*Derivation:* the symplectic current is closed and has weight (length)^{D−2} [PROVED HERE]. The reduced form of w on a cone at fixed area is taken by analogy with [BS] (1.1) and checked numerically (`law.py`): the left and right sides agree to 1·10⁻⁵ at values up to 4·10⁻³, and the law with 2 in place of 3 fails clearly.
- The symmetric rate is (D−2)/2 = **3/2**, and not 1. So a quadratic form that uses this law counts the modes with rate above 3/2 ([QC] Proposition 4 with s = 3/2).
- **For the first echoing solution exactly one rate (6.086) is above 3/2**, if the published spectrum is complete. So the exclusion of [QC] item 6 does not apply to it. It applies to the second one (6.67 and 6.03).

Second variation of the mass, with K(x) = ∫_x^1θ²ds/s and G(x) = 2xρe^{−K}/(1−μ_C):
 (4.7) δ²[−log(1−μ_C)] = ⟨δ²K⟩_G−⟨δ²log ρ⟩_G−Var_G(δK−δlog ρ). [PROVED HERE: second derivative of −log∫2xρe^{−K}dx; numerical check `law.py`: 1.45830 and 1.45835]
- (log ρ)″ = −144e^{6B}/(4e^{6B}−1)² < 0 where ρ > 0. So the potential adds a positive energy, and the back-reaction is again minus a variance.
- **The sign needs ρ > 0 on the cone.** This is the same phenomenon as the sign change of 𝓚 on Kasner in [BS] 3.3, in a case where it can be computed.
- That (4.7) is the back-reaction form of the linearized flow, as (1.1) of [BS] states in the scalar model, is not derived here [OPEN].

### 4.4 Essential rate
At C the linearized (4.5) has the local coefficient 2(1+a)−3/2 = 2a+½ [PROVED HERE]. So on the sup norm of δh the essential rate is **κ+½**, on C^j it is κ+½−j(1−κ), and on L^p it is κ+½+(1−κ)/p. This agrees with ω(k) = (D−2)/2−(k−½)(1−κ) of [VB] Section 4 at k = 3/2+j. (The proof in RADIATED, compactness of the integral terms, transfers: the new terms are averages of h. Not rewritten.)
- **Consequence.** In the scalar model rough perturbations grow below rate 1. Here they can grow at rates up to 3/2. So "growth above rate 1" does not imply "smooth mode" in L^p with p near 1. One must use C^j with κ+½−j(1−κ) < 1. For κ < ½, j = 0 is sufficient.

### 4.5 A short computation [NUMERICAL]
`crit5.py`, `run5.py`, `ana5.py`: characteristic evolution, rays as grid points, 200 and 400 points, second order, data B = pr²e^{−r²} on one cone, bisection in p to double precision. Each run took less than one minute. About 10 echoes are visible.

| quantity | 200 | 400 | published (2610.22475) |
|---|---|---|---|
| period Δ | 0.4640 | 0.4663 | 0.46717 |
| growth rate of a small difference of two solutions, 2.4 periods | 6.10 | 6.07 | 6.086 |
| the same with a 10 times smaller difference, 2.2 periods | 5.89 | 5.83 | |
| max over r of μ | 0.456 | 0.456 | |
| range of B | −0.193 to 0.359 | −0.193 to 0.358 | |
| min of a | −0.399 | −0.400 | |
| **κ = ⟨2a⟩ on C**, last three periods | 0.093 to 0.096 | 0.093 to 0.094 | not found |
| ⟨ζ²⟩ on C | 0.093 to 0.098 | 0.093 to 0.095 | |

Consequences:
- **ρ > 0 on all computed cones**, with a small distance: min B = −0.193 against −0.231. So the variance term has its sign there.
- **a < 0 occurs.** So log ḡ is not monotone on this solution, and the replacement in 4.2 is necessary.
- **κ is small.** The first scalar solution has 0.386. The essential rate in the sup norm is 0.59, and ω(k) = 0 at k ≈ 2.2. So all norms with few derivatives see the mode. The gap between 6.09 and the next rate 1 is large.

**Hypotheses (H2) and (H3) of [D] on this solution**, at fixed central time u, scale log g(R_q) = q. With v = the difference of two solutions (amplitude of sup|δh| between 10⁻⁵ and 10⁻²), −δlog R_q = δlog g(R_q)/(2ϑ²).

| q | 0.05 | 0.1 | 0.15 | 0.3 |
|---|---|---|---|---|
| δlog g(R_q)/sup\|δh\| over 2.4 periods, grid 400: minimum, maximum | 0.014, 0.064 | 0.026, 0.139 | 0.052, 0.215 | 0.149, 0.473 |
| minimum, grid 200 | 0.013 | 0.026 | 0.050 | 0.105 |
| maximum of d log R_q/dT (needed ≥ 0) | 7.4 | 5.5 | 4.3 | 2.7 |

- **(H2) along v and (H3) hold for all four levels**, at all sampled phases, for both signs of the difference. By [RD] 2.3 the sign along v is the correct test for one orbit.
- By [D] Proposition 3 (ii), a narrow cone around v then satisfies (H1) and (H2), *given* that v is the simple dominant mode [published numerics].
- *Limits:* one family, two grids, no error bounds. v is a finite difference and not an eigenvector. The range of T starts while v still converges to the leading mode.

### 4.6 What transfers

| result of the scalar model | transfers? | work |
|---|---|---|
| Data space, local theory, lifetimes ([GB] Lemma 5) | yes | the potential terms are of lower order |
| [GB] Lemma 4, two-norm estimate | yes, with loss rate κ+½−j(1−κ) | rewrite with the new averages |
| Theorem A and [D] Theorem 1 | **yes, same proof**; center, one-dimensional E_tr, and C⁰-type norms exist [OUTLINE: the two lemmas above must be written] | the scale is log g(R_q) = q |
| Proposition 2 of [D], Lemma 1 of [RD] | yes, at once (linear) | none |
| Exit theorem for one echoing orbit | yes, N ≥ 1, m = 0 | the same lemmas |
| First singularity is at the center; trapped orbit ⇒ complete null infinity | **proved in the literature** (gr-qc/0510051) | none |
| Essential rate | yes, with values of 4.4 | recomputed here |
| [QC] Theorem 1 (quadratic cone ⇒ simple real mode) | yes, at once (abstract) | none |
| [QC] Theorem 3 (instant inequality on the background) | the algebra transfers, for any axis Z | recompute the kernel K, the multiplication term j, and S = LZ−Z_t. For Z = h: S = 𝒩′[h]h−𝒩[h], 𝒩 = the right side of (4.5). It contains (B W″−W′)G and the cubic terms. New weight at the center, no quotient by constants |
| Symplectic law | yes, constant 3 | the identity (1.1) of [BS] must be derived |
| Back-reaction is minus a variance | yes where ρ > 0 | (4.7) |
| Count of modes for time-independent operators ([BS] Theorem 2) | threshold 3/2; no self-similar solution to use it on | – |
| One-zero passage of θ, plateau estimates, cones of CONE_THEOREM | no: they use the kernel without potential | new analysis |
| Christodoulou's sign argument on C (θ′ = aθ+ζ) | no: the potential couples δB at C to δθ | – |
| Triaxial system | two fields, hyperbolic target metric dB²+dB dC+dC². Theorem 1 of [D] does not use the number of fields | essential part doubled |
| 8+1 system | the scheme is the same. Mass density can be negative; Dafermos–Holzegel state monotonicity as essential to their proof (remark in gr-qc/0511064) | the symmetric rate is 7/2, and the published rate 3.66 is only slightly above it |

**Numerical work for later.** (a) The exact periodic background by Newton iteration (64 to 128 points in r, 32 to 64 in t; small). (b) The full spectrum of the period map in the biaxial and triaxial sectors. (c) The instant inequality with the axes h and y∂_yh. (d) The second echoing solution, its two modes, and the connection to the first one. This needs more than double precision if it is found by bisection (the source used a relative accuracy of 10⁻²⁶), or a Newton iteration from an approximate profile. (e) The angle of the leading direction along the connection: does it stay away from the tangent of the threshold set?

---

## 5. Ranking

### 5.1 Vacuum statements within reach

| rank | statement | first concrete step |
|---|---|---|
| 1 | **4+1, biaxial and triaxial:** "data in the class whose rescaled orbit is precompact with limit set in S are meagre, if (H1) to (H3) hold on S" | write [GB] Lemmas 4, 5 for (4.3), with the spaces C^j and the rate κ+½−j(1−κ) |
| 2 | **4+1, first echoing solution:** (3.3) of [QC], an inequality on the background, with a numerical check | derive the kernel of (4.5) linearized, and compute the background by Newton iteration |
| 3 | **4+1, threshold set S₃:** numerical test of (H1) on a vacuum limit set with connections | compute the second echoing solution and the leading direction along one connection |
| 4 | **3+1, class 𝒟_Γ without continuous symmetry:** Theorem V | prove (R): a gauge representative that is bounded in two norms over a compact S |
| 5 | **3+1, exit theorem in 𝒟_Γ at Kasner (−1,2,2)/3**, where N_Γ > m_Γ | write the average over Γ in [ROE] Lemma 4′ |
| 6 | **3+1, no symmetry, entropy criterion** (Theorem E) | the same estimate (R), then the count of separated ends |
| 7 | **D ≥ 5, energy criterion** (Proposition 2) | compute 𝓔 on the smooth An–Zhang members |

Items 1 to 3 concern genuine vacuum equations, in a higher dimension and with symmetry. They do not bear on the 3+1 conjectures directly. Items 4 to 6 concern 3+1 vacuum, but no unenclosed limit set is known to which they apply.
**The advice of AUDIT** ("vacuum premature while the smooth round model is open") is supported for D = 4. The 4+1 system is an exception in this sense: it is a vacuum problem of the same difficulty as the round model, and it has no self-similar solutions that complicate (H3).

### 5.2 Scalar-model results that do not transfer to 3+1 vacuum

| result | reason |
|---|---|
| Monotone singular time along a line of data | four position parameters of the tip, no common center. Exception: 𝒟_Γ |
| F as a function of the cone data alone | the same |
| "A growing rate above 1 is physical" | gauge rates above 1 in wave gauge. Repaired by the quotient X_k |
| Growth above rate 1 as the expected case | the known rates at exact D = 4 vacuum vertices are below 1 |
| Symplectic form with the generator as Lorentz cone | infinite index of both signs, drift of the generators on N (2.3) |
| Back-reaction is minus a variance | 𝓚 can change its sign ([BS] 3.3). In 4+1 the same occurs if B < −0.231 |
| Theorem 3 with the axis h_x | no amplitude direction: vacuum has no field whose multiples are a natural perturbation. The axis must be replaced [OPEN] |
| Universal flux bound from "no trapped sphere" | ledger 8.9 |
| First singularity at the center | no analog without symmetry. It holds in the 4+1 class |
| Redshift scale from log ḡ | not monotone; replaced by Lemma 1 |
| Sign of one number on C (Christodoulou) | shear has two components per generator, and drift mixes generators |

---

## 6. Weak points and search record

### 6.1 Check first
1. **(R) is not proved.** Without it Theorem V is a scheme. For a general S the choice of a gauge representative in two norms is the main analytic step and not a detail.
2. Theorem V, step 3: the average of the right inverses over Γ, and the energy as the only Γ-invariant obstruction at infinity. For Γ = {1,−1} linear momentum is odd, but **angular momentum is even**. Rotations are Γ-invariant. Killing data that are asymptotic to rotations are unbounded and are excluded in the class 𝒟 by [ROE] Lemma 4′. In X_∞ the Kerr parameters take their place.
3. 1.6, pointed classes: Y must be corrected so that u stays proper time on c. The trace of h on c needs k > 3/2.
4. 1.4: the transformation of the twist potential under reflections uses dω = \*(X∧dX). It was not checked by computer.
5. Proposition 1 uses packets of [2+2] Theorem 7 (outline), and that the quadratic form Φ_T has small values on packets that stay inside P.
6. 1.3: the estimate for the relative shift of two tips is heuristic.
7. Section 4.5: second-order code, double precision. The estimate of Δ on the grid of 200 points is 0.7 % below the published value. κ depends on the location of C, found by bisection with the period as input. The logs print first d log R_q/dT after a short average over T.
8. (4.6) is checked along one dispersing solution at three times and not proved in reduced form.
9. The statement "exactly one rate above 3/2" uses the published mode count.
10. In the table of Section 3, regularity across N of the 4+1 and 8+1 solutions is inferred from evolutions of smooth data. No source states it.

### 6.2 Search record (2027-01-01)
- *Opened as source text:* gr-qc/0506074, gr-qc/0608102, 0711.4612, gr-qc/0511064 (in full); 1003.3306 (the two pages); 2610.22475 (main text, field equations); 1201.0463 (flux section, stability section); 1501.02522 (the theorem and its remark); gr-qc/0510051 (main theorem, equations, extension principle, not the proofs); 1912.08478, 2204.09891 (sentences on regularity and instability only); 2612.21206 (abstract, conclusions); 2305.17171, 2606.27431 (abstracts).
- *Through page extraction or search summary only:* 2609.04723, 2609.23357, 2607.07134, 2209.06134, 2210.11325, 2605.16095, 2209.08404. The review 2507.07636 was not opened.
- *Not opened:* the companion paper announced in 2610.22475 (in preparation); Abrahams–Evans 1993; Friedman–Schutz.
- *arXiv interface, eight queries:* "canonical energy" with "self-similar": 0; with "homothetic": 0; "vacuum gravitational collapse": 2; "critical collapse" with gravitational waves and vacuum: 4; echoing, vacuum, perturbations: 3; naked singularities, vacuum, instability: 5, none on a 3+1 vacuum background; squashed, vacuum, collapse: 0 (so this query misses known papers, and zeros are weak evidence); five-dimensional Bianchi IX collapse: 1. Five earlier queries failed for a technical reason and were repeated.
- *Web, four queries:* follow-ups of the 4+1 model; instability of vacuum naked singularities; canonical energy on self-similar backgrounds; critical collapse without axisymmetry. Nothing on a canonical-energy argument for a homothetic background, and nothing on a criterion for vacuum data with a finite symmetry group.
- *Not queried:* Zenodo, GitHub, INSPIRE, Hexagon, MathSciNet, zbMATH. So no statement on novelty is made. **No claim of novelty.** The reduced equations (4.2), (4.3) are equivalent to those of gr-qc/0506074. The value κ ≈ 0.094 was not found in the sources opened.
- No copy of a paper is stored.

### 6.3 Files (`vacuum_cone/`, run inside with `../.venv/bin/python`)
`ricci5.py` (Lemma 2, laws (4.4)), `crit5.py` (evolution), `run5.py N 1.06` (bisection), `ana5.py N` (table of 4.5), `law.py` ((4.6), (4.7)). Logs: `ricci5.log`, `run200.log`, `run400.log`, `an200.log`, `an400.log`, `law.log`. `st_200.npy`, `st_400.npy`: threshold parameters (small). Memory use is small. No existing file was changed. No git command was run.
