# Reduction pass on strong censorship (2026-12-31)

One author (AI), one session, no second reader. Vacuum, Λ = 0, 3+1 dimensions, smooth data. No existing file was edited.
Marks: **PROVED HERE** (argument in this file, not reviewed); **REV** (project file with one AI review); **CITED** (published or posted, statement quoted in Section 9); **PRE** (unrefereed preprint); **OUTLINE**; **HEURISTIC**; **ASSUMED**.
[T3] TOP_DOWN_3, [T2] TOP_DOWN_2, [RT] REVIEW_TOWERS, [Red] FULL_SCC_REDUCTION, [Den] SCC_DENSITY, [Weak] SCC_WEAKFORM, [Int] KERR_INTERIOR, [C] SLAB_CAUCHY, [B] BIFURCATION, [RB] REVIEW_BIFURCATION, [E] EXTREMAL, [RE] REVIEW_EXTREMAL, [Deg] DEGENERATE, [Mar] MARGIN, [48], [49] = astra/ROUND4_RIGIDITY, ROUND4_TIDAL.

## 0. Result

**Strong censorship does not close. In class X (continuous metric, L²_loc connection) the number of independent assumed statements goes from 6 to 5, and also in the Lipschitz class. In class C² the number stays 5, and one statement becomes smaller.** (M8 is a remainder statement with parts. If its parts are counted separately, 7 becomes 6; see 6.2.)

| no. | result | level |
|---|---|---|
| 0.1 | **M9 is not an independent statement.** A spacelike contact point has a past set with compact trace. So Theorem L of [T3], [RT] applies to it without change. Only spacelike contacts enclosed by trapped regions at arbitrarily small scales remain. The same is true for null contacts with compact trace. The two remainders are one statement, a part of M8 | PROVED HERE (2.1), given Theorem L |
| 0.2 | **Proposition 2.** At a boundary point of a continuous extension, each rescaled limit with bounded geometry along the exit curve is flat, or it has a null direction n that is a repeated principal null direction and lies on a null hypersurface without expansion and shear. This excludes every limit of Petrov type I and **every** nonflat Kasner metric. [49] excluded distinct exponents only | PROVED HERE (2.3), needs σ > 3/2 |
| 0.3 | So a contact point is never enclosed by trapped regions with bounded rescaled geometry that stay near the exit curve | PROVED HERE (2.3) |
| 0.4 | M7′ does not follow from M6. It follows from M6 and a weaker statement M7″: *in an open set where every settled datum is extremal, an open subset has trapped surfaces with area above 8π·(Bondi mass)² at one finite retarded time*. M7″ asks for no final state | PROVED HERE (3), one final hole |
| 0.5 | M8′ (i): the case "the hypothesis of M6 fails" is removed. A past set with unbounded trace in a settled end contains the whole late event horizon, and the geodesic enters the hole. What remains is the inner horizon beyond U_\*(d), one-ended or far from Kerr | PROVED HERE (4) |
| 0.6 | M6 is needed at **one** datum in each open set of the bad type. Far from the hole it is needed only in slabs around a **sequence** v_n → ∞. Near and inside the hole all late times are needed | PROVED HERE (5.1) from [C], [Int] |
| 0.7 | (Set₂) follows from a one-ended statement if that statement holds for a **residual** set of one-ended data. A dense set is not sufficient | PROVED HERE (5.3), given gr-qc/0403042, gr-qc/0301073 |
| 0.8 | **Correction that affects both conjectures:** "compact trace" does not separate local singular ends from inner horizons. (C_σ) and Theorem L must be restricted to past sets with bounded time separation from Σ (1.2). Without this, (C_σ) is probably false for closed Σ | the defect: exact control with Λ > 0, HEURISTIC for Λ = 0. The repair: PROVED HERE |

**The five statements:** (C_σ), M4, M6°, M7″, M8*.
**Plain meaning.** One of six assumptions was not needed as a separate assumption. The three statements outside the local problem are weaker than before.
**Implication:** the list is shorter and more exact. **Verdict: good for the structure, neutral for the conjecture.** No remaining statement has a method for general data.

---

## 1. Conventions and one correction

### 1.1 Contacts and bad triples
An *exit chart* of a continuous extension is {−d₀ < t < f(z)} ⊂ M with a Lipschitz graph f in ∂M ([Red] 2.1). c_z(t) = (t,z) is the vertical curve and P_z = I⁻(c_z), t → f(z). P_z is a singular TIP: it has no end point in M.
A *bad triple* (U,O,K) is defined in [T2] 2.3, step 3. Then J_d ≤ K on ≥ 99.5% of O for **every** d ∈ U. **If (U,O,K) is a bad triple and ∅ ≠ U′ ⊂ U is open, then (U′,O,K) is a bad triple.** (Its definition speaks about every nonempty open subset.) This is used several times.

### 1.2 Near and remote ends (correction)
> **Definition.** *A TIP P is **near** if its trace on Σ is relatively compact and sup_P d(Σ,·) < ∞, d = time separation. Otherwise it is **remote**.*

**Why the second condition is necessary.** [T3] uses "compact trace" only. If Σ is compact, every TIP has compact trace, also the past set of a point of the inner horizon of a black hole that settles.
- *Control with Λ > 0.* Kerr–de Sitter has compact Cauchy surfaces, and its inner horizon admits continuous extensions. The past set of an inner horizon point is a singular TIP with compact trace. It contains observers near the event horizon with unbounded proper time. I see no small trapped region that encloses it, and it has no tower, since its time separation from Σ is unbounded.
- *Λ = 0.* A rotating black hole in a vacuum universe with compact slices that expands forever would give the same for an open set of data, if the solution is stable. HEURISTIC; I found no theorem. In that case the analog of Theorem L is false on an open set, so (C_σ) is false as worded ([RT] Proposition 4), although nothing is wrong with censorship in class X. The same can occur for asymptotically flat Σ with nontrivial topology.

**Repair.** In E, (C_σ), M4, Theorem L replace "compact trace" by "near".
- *The proofs do not change.* An end with a tower is always near: q_i ∈ D⁺(U_j) and heights are ≤ Cs_j with Σs_j < ∞, and d(Σ,·) is finite and continuous on the compact set U₀.
- (C_σ) becomes weaker. M1′ of the weak side must then provide a *near* end. This is an explicit addition there. On X_R (Σ = ℝ³) I know no example of a remote TIP with compact trace.
- For the strong side, null contacts are now divided into near (old type 2) and remote (old type 3 and the new case).

From here (C_σ), M4, Theorem L mean the versions of [RT] 2.6 with this repair, and σ is an integer ≥ 2 (Section 2.3 needs σ > 3/2, [RT] needs σ ≥ 1).

---

## 2. M9 and M8′ (ii): contacts with near past set

### 2.1 Spacelike contact is a near end
> **Lemma 1 (PROVED HERE).** *Let z be a point of an exit chart of a continuous extension at which f is differentiable with spacelike tangent plane. Then P_z is a near singular TIP.*

*Proof.* Let the slope be a < 1. For small λ the closed ball B̄_λ = {t = f(z)−λ, |z′−z| ≤ Rλ}, 1 < R < 1/a, lies in M and is compact. By step (iv) of the proof of [Red] Theorem 4, each past inextendible causal curve of M that starts on c_z above t = f(z)−λ meets B̄_λ: it has slope ≤ 1+o(1), stays below the graph, and cannot leave through ∂M. So P_z ⊂ J⁻(B̄_λ) ∪ (D⁺(B̄_λ)∩J⁺(B̄_λ)). The trace lies in J⁻(B̄_λ)∩Σ, which is compact. For x ∈ D⁺(B̄_λ)∩P_z, d(Σ,x) ≤ sup_{B̄_λ}d(Σ,·)+Cλ < ∞. ∎

> **Theorem 1 (PROVED HERE, given Theorem L).** *For data outside a meagre set: every contact point with near past set, spacelike or null, in every continuous extension, has a past set P_z that is enclosed by outer trapped regions at arbitrarily small scales.*

*Proof.* P_z is a near singular TIP. If it is finally unenclosed, d ∈ E, and E is meagre. ∎

So Theorem L treats type 1 exactly as type 2. [T3] 2.6 used M9 for all of type 1. **What remains of M9:**
> **M9\* .** *There is no bad triple of type 1 such that for a residual set of d ∈ U the past sets of all contact points are enclosed at arbitrarily small scales.*

The remainder of M8′ (ii) is the same sentence with "type 2, near". The enclosure condition does not refer to the tangent plane. So both are one statement:
> **(Enc).** *There is no bad triple whose contacts are near, such that for a residual set of d ∈ U the past sets of all contact points are enclosed at arbitrarily small scales.*

(Enc) replaces M9 and M8′ (ii). It is weaker than M9 and M8′ (ii) together. Generators imprisoned in a compact set, compact horizons with low regularity, and regular horizon points leave M8 as soon as they are unenclosed: they are excluded by (C_σ) and M4 (compare [RT] 3.4).

**Is M9 needed with Christodoulou's formulation?** The proof does not separate curvature blow-up from inextendibility: [Den] uses the necessary condition ℐ < ∞ for any extension. So at a spacelike singular boundary with ℐ = ∞ nothing is needed. M9 is only about contacts at which ℐ is finite on a positive-measure set of seeds. After Theorem 1 only the enclosed ones remain.

### 2.2 Classes with more regularity
In class C² and in C⁰∩W^{3,2}_loc type 1 has no positive measure for every datum (REV/CITED, [T2] 5.1.8). There (Enc) concerns null contacts only.

### 2.3 What continuity of the metric excludes
**Setting.** p ∈ ∂M, chart with continuous g̃, g̃(p) = η, exit curve c → p, c timelike and C¹ up to p. **Pieces with bounded geometry along c:** C² embeddings Φ_i: B̄₂ → M, spacelike and achronal, scales s_i → 0, rescaled data in 𝒟_n ([RT] 2.1) with σ > 3/2, and points x_i ∈ c∩Φ_i(B̄_ρ), x_i → p. By [RT] Lemma 1 the local solutions G_i = s_i^{−2}g embed in M to the future and to the past. After a subsequence G_i → G in C² on a fixed region 𝒦. G is vacuum. *G is called the limit germ.*

> **Proposition 2 (PROVED HERE).** *Let ω_i be points of the pieces, in a fixed compact part of int 𝒦, ω_i → ω in 𝒦, whose images tend to p in the chart. Then either G is flat near ω, or there is a future null vector n at ω such that:*
> *(N) for each geodesic x(r) = exp_ω(rX), X ⊥ n, 0 ≤ r ≤ r₀, the parallel transport n(r) of n is (up to a factor) the direction of the chart field ∂_t in the limit, and t(x_i(r)) ≤ t(ω_i)+o(s_i).*
> *So n^⊥ integrates to a null hypersurface S with ∇_Y n ∥ n for all Y tangent to S. In particular S has no expansion and no shear, and R(Y,Z,n,W) = 0 for Y,Z,W ∈ n^⊥: n is a repeated principal null direction.*

*Proof.*
1. *Two charts at one scale.* Let y be the image of a point x ∈ int 𝒦, close to p. Go up and down from y along ∂_t in the chart by a length ℓ, until the maximal geodesic between the ends a, b has rescaled G-size δ. Before this the curve stays in a compact part of M, so it does not reach ∂M. Let e^{β} = δs/ℓ be the rapidity between ∂_t and the frame of G. In the chart, scaled by ℓ and normalized at y, g̃ is within ϖ_i → 0 of η (uniform continuity). In normal coordinates of G in the boosted frame, scaled by ℓ, g is within Cδ² of η, for every boost, because the error is bounded by |y∧W|² and a boost enlarges a bivector only by e^{β} ([48] (48.2); Lean `IsBoost.bivSq_le`, `boosted_curvature`; only bounded curvature is needed).
2. *Rigidity with error.* As in [48] 48.3, the time separations of points of the flat diamond between a and b agree in the two charts, up to ε := C(δ²+ϖ_i). Pair with four fixed timelike ordered anchor points. The Gram matrices agree up to ε, so the change of chart is a Lorentz map up to an error Cε at unit scale. (Exact case: Lean `lorentz_of_dense`.) So the direction of ∂_t is parallel in the diamond up to a rapidity Cε, measured in the rest frame of ∂_t.
3. *Bounded β.* If β_i(ω_i) is bounded on a subsequence, unit G-length needs C/δ steps. The change of ∂_t per unit length is ≤ Cε/δ ≤ Cδ+o(1). Let i → ∞, then δ → 0. The limit is a parallel timelike field near ω. Vacuum gives R = 0.
4. *Unbounded β.* A chart step of length ~ℓ orthogonal to ∂_t and to the boost direction is a G-step of length ~δe^{−β}. A rapidity error ε in the rest frame is an angle error εe^{−β} in the G-frame. So the null direction n changes by ≤ Cε/δ per unit G-length in directions E ⊥ n. Along n a G-step has length ~δ and angle error εe^{−β}. So in the limit n is parallel up to a factor along every curve tangent to n^⊥. β itself can vary; this does not enter.
5. *Change of t.* A step E changes t by ≤ C(ε+ϖ_i)ℓ, that is ≤ C(ε+ϖ_i)s per unit G-length. A unit step along n changes t by ≤ Cse^{−β}. This gives (N) (i → ∞, then δ → 0).
6. *Consequences.* n is parallel up to a factor along curves in S, and it is defined pointwise as a limit of ∂_t, so it does not depend on the path. The geodesics x(r) stay in S. Then R(Y,Z)n ∥ n for Y,Z ∈ TS. ∎

> **Corollary 3 (PROVED HERE).** *If along one sequence of scales the limit germ at points of c is not flat and has no repeated principal null direction, or is any nonflat Kasner metric, there is no continuous extension through p.*

*Proof for Kasner.* The magnetic part is zero and the electric part has eigenvalues p_i(1−p_i)/T². For distinct exponents these are distinct, the type is I, and there is no repeated direction. (Check: min over all null directions of |Ψ₀|²+|Ψ₁|² is positive for u = 1.2, 1.618, 3, 10, and 0 for u = 1.) For (−1,2,2)/3 the repeated directions are k = ∂_T±T^{1/3}∂_x at each point, so n = k on S. But ∇_{E_y}k = (2/3T)E_y is not parallel to k. ∎
This extends [49] to the repeated exponents and to all limits of Petrov type I. *Consistent controls:* flat Kasner; plane waves (type N, n without expansion), which model weak null singularities with continuous metric.

> **Proposition 4 (PROVED HERE).** *Let the pieces of Proposition 2 contain compact regions Ω_i ⊂ B̄_ρ with x_i ∈ Φ_i(Ω_i), ∂Ω_i bounded in C^{2,α} by n, and rescaled outgoing expansion ≤ −1/n on ∂Ω_i. Assume*
> *(T) there are q_i ∈ c, q_i → p, and timelike curves from q_i to the points of Φ_i(Ω_i), continuous in the end point, which for the end point x_i are the segment of c.*
> *This is impossible for a continuous extension.*

*Proof.*
1. *Localization.* Follow the component of Ω_i near x_i in the chart. By (T) and speed ≤ 1+o(1) its points y satisfy t(y)−t(q_i) ≥ (1−o(1))|z(y)−z(q_i)|. If the component left a fixed ball, t would be large at the exit. So t has a local minimum over Ω_i at a point ω_i → p.
2. If β is bounded near ω_i, G is flat there and the chart is a Lorentz map in the limit. Then replace ∂_t by a chart vector with a boost b_i → ∞ so slowly that g̃ in the boosted chart still tends to η near p. So we can assume β → ∞, and (N) holds.
3. *All points exp_{x(r)}(λn)−(any past displacement) have smaller t:* a past G-displacement of time length η lowers t by ≥ (1−o(1))ηs, and S changes t by o(s).
4. If ω is interior to Ω, choose X tangent to Φ(B̄₂) with ⟨X,n⟩ > 0. The vector rX−λn is past timelike for λ > r|X|²/(2⟨X,n⟩). So t is smaller at a point of Ω. Contradiction. So ω ∈ ∂Ω, T_ω∂Ω ⊂ n^⊥, and n is the outgoing null normal, since Ω lies in the future of S.
5. For X ∈ T_ω∂Ω let c̄ be the geodesic of ∂Ω with velocity X. Its displacement from exp_ω(rX) ∈ S is ½r²A+o(r²), A = second fundamental form of ∂Ω at (X,X). If ⟨A,n⟩ > 0, then ½r²A−λn is past timelike for suitable λ ~ r², and t is smaller on ∂Ω. Contradiction. So −⟨A,n⟩ ≥ 0 for all X. The trace is the outgoing expansion of ∂Ω at ω. So it is ≥ 0, against ≤ −1/n. ∎

**Weakest remaining form of (Enc).** At the contact points the enclosing trapped regions can only be of one of these kinds: (a) their rescaled geometry is not bounded on any sequence, or (b) they are not in the local future of late points of the exit curve (they reach P through another route, or they are long and nearly null). A trapped region that comes from a hidden germ of a tower along c, with (T), is excluded.

### 2.4 A second form, with a price
Define "properly enclosed along γ" by the hypotheses of Proposition 4. Let E^γ = data with a future inextendible timelike curve γ whose past is near and which is not properly enclosed. By Proposition 4 every near contact of every continuous extension belongs to E^γ. If (C_σ) and M4 are stated for E^γ (with (T) as an additional closed condition on towers), the proof of [RT] 2.6 gives: E^γ is meagre. Then **(Enc) is not needed, and generic data have no near contact in any continuous extension.**
*Price:* (C_σ) must hold also for ends inside black holes that are enclosed only by trapped regions of kind (a) or (b). By Proposition 2 a contact has a tower only with limits of the special type (N). So for contacts this form of (C_σ) is almost the assertion that they are not generic. **I do not count this as a reduction.** It shows that Theorem L in the stronger form would close all near contacts, also in class C⁰.
*Not refuted by oscillating ends:* by [Mar] Theorem 5 infinitely many Kasner epochs have trapped spheres of radius 11 times the remaining time with a fixed margin, so such ends are properly enclosed (if the solution is close to Kasner there).

---

## 3. M7′: extremal holes

### 3.1 What the area criterion gives
[RE] S1 (REV): d has complete null infinity, one final hole that settles to Kerr(M_f,a_f), complete horizon generators, section areas that tend to the Kerr area, and M_f ≤ m. If an outer trapped S bounds a mean-convex foliation of the exterior in a slice and Area(S) > 8πm², then |a_f| < M_f. Here m = m_ADM, or m = m_B(u), the invariant Bondi mass at one retarded time u (same proof, [RE] 1.5: for extremal data Area(S) ≤ A_∞ = 8πM_f² ≤ 8πm_B(u)²). The conclusion presupposes the final state. For a datum that does not settle S1 says only "not extremal".

> **M7″ [ASSUMED].** *Let (U,O,K) be a remote bad triple with unbounded trace such that every d ∈ U that satisfies the conclusion of M6° (Section 5.1) is extremal, with one final hole. Then there is a nonempty open U′ ⊂ U such that each d ∈ U′ has S and u as above with Area(S) > 8πm_B(u)².*
> *(For several final holes: M7′ of [T3], unchanged.)*

> **Proposition 5 (PROVED HERE).** *M6° and M7″ imply: each remote bad triple with unbounded trace contains a datum that satisfies the conclusion of M6° with 0 < |a| < M.*

*Proof.* Suppose not. Then the hypothesis of M7″ holds. Take U′. (U′,O,K) is a bad triple (1.1). M6° gives d ∈ U′ that settles. By S1 it is not extremal. Contradiction. ∎

So **the settling of the perturbed datum need not be assumed in the extremal statement; M6° supplies it.** M7′ contained both settling and removal of extremality. M7″ is a finite-time statement. It is implied by "ℰ ⊂ closure(𝒪_B) and (W)" of [RE], and it asks for it at one datum of each open set only. With the ADM mass in place of m_B(u) the statement would be too strong: in an open set of data that all radiate a fixed fraction of the mass, no S satisfies it.

### 3.2 Is M7″ a theorem by an explicit pulse?
**Only if the hole is quiet.** Let η(v) be the part of the horizon area gain, the mass loss, and the metric difference that is still to come at time v. A pulse of size ε at the hole gives ([E] (2.3), (2.4), checked in [RE] 2)
 rescaled expansion ε²(cx²+qx−F)+𝓛g+O(η), Area(S)−8πm² = c₁xε+O(ε²)+O(η). (3.1)
- *η = 0* (exterior exactly extremal Kerr after a finite advanced time, no radiation): M7″ holds near such data ([RE] S2, OUTLINE). Nonempty by PRE 2610.35836; the charged scalar analog is 2211.15742.
- *General data:* the trapped surface needs η ≪ ε². Closeness in k weighted derivatives forces ε ≲ v^{−k} for a pulse of fixed wavelength. So η must be smaller than every power of v. Settled extremal data are expected to have slower tails. **This comparison is the exact obstruction.** Longer pulses cost no derivatives, but no lower bound for what reaches an extremal horizon is available.
- *Second law and mass bound:* both are used. They are not the obstruction.

### 3.3 Is M7′ contained in M6?
- *As logic, no.* M6 can hold with all settled data of an open set extremal. The neutral scalar model (PRE 2603.10378) shows the expected picture (extremal set = C¹ hypersurface), but as a theorem of that model and not from settling.
- One can write "0 < |a| < M" into the conclusion of M6. This joins two different estimates in one sentence. I do not count it as a reduction.
- Not needed: axisymmetric one-ended data (a_f = 0, [Deg] Proposition 3); neighborhoods of subextremal Kerr.

---

## 4. M8′ (i): null pieces attached to timelike infinity

### 4.1 Unbounded trace implies the late horizon
**Settled end e:** (Set) of [T2], with the function v on {v ≥ v₀, r ≥ r₁}, r₋ < r₁ < r₊, and
**(Comp)** timelike geodesics that stay in {v ≥ v₀, r ≥ r₁} are complete. (Near Kerr: [B] Lemma 7 with the repair in [RB] 5.)

> **Lemma 6 (PROVED HERE).** *Let e be settled, 0 < |a| < M. Let ξ be a future inextendible timelike geodesic of finite lifetime, and let the trace of P = I⁻(ξ) be unbounded in e. Then ξ enters the black hole of e, and P contains the event horizon 𝓗⁺∩{v ≥ v₀} completely.*

*Proof.*
1. Choose x_k ∈ P∩Σ in e with v(x_k) = V_k → ∞, and points m_k of ξ in I⁺(x_k). v does not decrease along future causal curves in {v ≥ v₀, r ≥ r₁}. This region can be left to the future only through {r = r₁}, which is spacelike.
2. If ξ crosses {r = r₁} at a value v = V, consider k with V_k > V. The causal curve from x_k to m_k (take m_k late, below {r = r₁}) crosses {r = r₁} at some y_k with v(y_k) ≥ V_k. If ξ does not cross {r = r₁}, then either m_k stays in the region, with v(m_k) ≥ V_k, for infinitely many k, and ξ stays there from some time on; (Comp) contradicts the finite lifetime. Or m_k has left it by another part of the hole, and the curve from x_k again gives y_k.
3. So y_k ∈ P with v(y_k) → ∞, r(y_k) = r₁. The curve from x_k to y_k crosses 𝓗⁺, and m_k is in the hole.
4. In Kerr each point of 𝓗⁺ with v ≤ V−C_* lies in the past of each point {r = r₁, v = V}. (A causal curve can go around the sphere between r₊ and r₁ in bounded v. Stationarity makes C_* uniform.) This persists in the late region, since the metric converges there. So 𝓗⁺∩{v₀ ≤ v ≤ V_k−C_*} ⊂ P for all large k. ∎

(For |a| = M the surface {r = r₁}, r₁ < M, is not spacelike, and the proof fails. The lemma is not used there.)

*Consequences.*
1. In M6 of [T2] the hypothesis "more than 1% of O enters the hole and ends on a null piece whose past contains the late part of an event horizon" follows from settling and unbounded trace. So the case "the hypothesis of M6 fails" of M8 (i) is empty for settled data.
2. *Pieces attached to i⁺.* The pieces with v → ∞ and lim u < U_\*(d) are covered: for residual d, if d settles with 0 < |a| < M, then J_d = ∞ for almost every seed that ends there (REV [C] Theorem 3 and [B] Proposition 8; meagre among settled data).
3. **The sentence "every null piece that emanates from i⁺ of a settled hole is covered" is not proved.** It is true up to U_\*(d), the supremum of the u for which the bounds (6.1) of [B] hold. For U_\* < ∞ the horizon can continue; for u ≥ U_\* no bound of ∫sup_v‖χ̲‖du is known.
4. Near two-ended Kerr U_\* = ∞ (REV [B], [RB]).

### 4.2 Pieces that are not attached to i⁺

| piece | treated by |
|---|---|
| horizon of a vertex or of another local singular end, near past set, unenclosed | (C_σ), M4 through Theorem 1. PROVED HERE as implication |
| the same, inside a black hole, enclosed at small scales | (Enc). By Proposition 4 only kinds (a), (b) remain |
| spacelike contact | the same two lines (Lemma 1) |
| compact horizon, smooth Ricci-flat extension | theorem ([T2] 5.1.6, 5.1.7) |
| compact horizon, low regularity; imprisoned generators | near and unenclosed: (C_σ), M4. Otherwise M8* |
| remote with compact trace (1.2) | M8* (iii) |

### 4.3 The remaining statement
> **M8\* [ASSUMED].**
> *(i) Let (U,O,K) be a remote bad triple with unbounded trace, such that every nonempty open U′ ⊂ U contains a datum as in Proposition 5. Then for one such d more than 1% of O ends on {v = ∞, u < U_\*(d)}; or some d′ ∈ U has J > K on more than 1% of O.*
> *(ii) (Enc).*
> *(iii) No bad triple has contacts that are remote with compact trace.*

(iii) was hidden in "type 2" before. For Σ = ℝ³ I know no case of it.

---

## 5. M6: settling

### 5.1 The weakest form that the proof uses
> **M6° [ASSUMED].** *Let (U,O,K) be a bad triple whose contacts are remote with unbounded trace. Then **one** d ∈ U has an end e with (Set°), (Comp), 0 < |a| ≤ M, and more than 1% of O consists of seeds with finite lifetime and trace unbounded in e.*
> **(Set°):** *(b) for all late v and r₁ ≤ r ≤ R: |∂^k(g−g_Kerr)| ≤ Cv^{−1−δ}, k ≤ J_♯ (for |a| = M only convergence); (a) the far bounds of (S′) in [C] 2.1 only in slabs {|v−v_n| ≤ 2} for one sequence v_n → ∞.*

| question | answer | reason |
|---|---|---|
| dense set, or nonmeagre? | one datum in each bad triple | [T2] Lemma 2.1; Proposition 5 (sub-triples) |
| only a sequence of times? | far from the hole: yes. (P) of [Int] 4.1 needs v_n → ∞ along one sequence. In [C] 2.3 to 2.6 the far bounds (a) are used only in the slab of the pulse | reading of [C]; second reader needed |
| only near the horizon? | no. The pulse must come from r ≈ v_n, since it must leave the solution unchanged for v < v_n and tend to 0 in the data space | [Int] 4.3 |
| near and inside the hole along a sequence? | no. The interior bounds at (u,v_n) use the data on Σ₀ for all C_R−u ≤ τ ≤ v_n, with integrable rate | SLAB_FULL Theorem 1 |
| rate for extremal limits | not needed for Proposition 5; needed to prove M7″ | (3.1) |

### 5.2 Relation to the weak side
- **Weak censorship does not give M6°.** It gives complete null infinity. It gives no decay at the horizon, no convergence to a stationary solution, and no uniqueness of stationary limits. Periodic or slowly changing exteriors with complete null infinity are compatible with it. In vacuum their absence is the final state problem.
- **M6° does not give weak censorship.** It speaks only about bad triples.
- **M1′ is independent of M6°.** M1′ concerns finite retarded time ([T2] 4.3).
- No remaining statement of the strong list follows from the weak list. Common statements: (C_σ), M4.

### 5.3 (Set₂) from one-ended statements
Let 𝒱 be the data near two-ended Kerr(b₀) in 𝒟, 0 < |a₀| < M₀. E_R = {r ≥ 𝔪₀} at the right end, r₋ < 𝔪₀ < r₊, E_L at the left, and r_R, r_L the restriction maps to the spaces 𝒟(E_R), 𝒟(E_L) of vacuum data on these closed sets.

> **(Set₁ʳ) [OPEN].** *For a **residual** set of data on E_R near Kerr(b₀) in 𝒟(E_R), the development of E_R satisfies (S′), the bounds of (D_ω) of [B] on the part of Σ₀ that it contains, with the ω₀ of [B] Theorem 1, and (Comp). The same on E_L.*

> **Proposition 7 (PROVED HERE, given the two cited inputs).** *(Set₁ʳ) implies (Set₂) for 𝒱 small enough. So with [B] Theorem 4: the data in 𝒱 with a class-X extension are meagre.*

*Proof.*
1. {r = 𝔪₀} is spacelike, so the late exterior at the right end depends only on the data on E_R ([C] Section 5). The region between the ends is reached in finite time from data near Kerr: Cauchy stability ([B] 2.3).
2. *Openness of r_R at data without local symmetries.* Let d ∈ 𝒱 have no Killing initial data on any open set. Such data are dense in 𝒱 (gr-qc/0403042). Let d_R′ be close to d on E_R. Extend it smoothly a little beyond ∂E_R and interpolate to d in a compact collar outside E_R. The constraint error is small and supported in the collar. The linearized constraint operator there has no cokernel, so a small correction with support in the collar solves the constraints (method of gr-qc/0301073). So r_R(neighborhood of d) contains a neighborhood of r_R(d).
3. Let ∩O_n be the residual set of (Set₁ʳ), O_n open and dense. r_R^{−1}(O_n) is open. It is dense: an open W ⊂ 𝒱 contains d as in step 2, r_R(W) contains an open set, and this meets O_n. So the preimages from both sides are residual, and so is their intersection. It is dense and satisfies (Set₂). ∎

- **Density in the one-ended statement is not enough:** two dense sets can be disjoint, and gluing of a settled right part to a settled left part changes at least one of them.
- (Set₁ʳ) holds for all data if a stability theorem covers r^{−1} tails with smallness. First failing line unchanged: no theorem treats r^{−1} tails ([C] 3.3).

---

## 6. The final list

### 6.1 The theorem
> **Theorem T-S° (PROVED HERE, given (C_σ), M4, M6°, M7″, M8\*, and the REV inputs of [T2] 2.3).** *The data in 𝒟 with a future extension in class X form a meagre set.*

*Proof.* Suppose not.
1. Divide the contact set in an exit chart into near points, remote points with compact trace, and points with unbounded trace. The conditions "trace ⊂ K_n and d(Σ,·) ≤ m on P_z" are relatively closed in z, by the proof of [Red] Lemma 2.3, so the three sets are measurable. As in [T2] 2.3, steps 2 to 4, there is a bad triple of one of the three types.
2. *Near.* By Theorem 1, for residual d ∈ U all near contacts are enclosed at small scales. (Enc) contradicts this.
3. *Remote, compact trace.* M8\* (iii).
4. *Unbounded trace.* Proposition 5 on every open subset gives settled data with 0 < |a| < M. M8\* (i) gives d with more than 1% of O on {v = ∞, u < U_\*(d)}, or J > K on more than 1% of O for some d′ ∈ U. The first contradicts [T2] Lemma 2.1 with the window property (REV [C], [B] Proposition 8). The second contradicts the bad triple. ∎

### 6.2 Count

| extension class | before | after | list |
|---|---|---|---|
| class X | 6 | **5** | (C_σ), M4, M6°, M7″, M8* |
| Lipschitz | 6 | **5** | the same |
| C² | 5 | 5 | the same; (Enc) only for null contacts |
| C⁰ | false near Kerr (1710.01722, given exterior stability) | near contacts only: 2, at the price of 2.4 | (C_σ), M4 for E^γ |
| class X, near two-ended Kerr, 𝒟 | 1: (Set₂) | 1: (Set₁ʳ) | sufficient, not weaker in logic |
| class X, near two-ended Kerr, 𝒟_w | 0, given PRE 2606.28253 and one outline | the same | |

- *Honest reading.* M8 is a remainder statement. Counted by parts: before (C_σ), M4, M6, M7′, M8 (i), M8 (ii), M9 = 7. After (C_σ), M4, M6°, M7″, M8* (i), (Enc) = 6, and (iii) for data where it can occur.
- The five statements are "independent" in this sense: I found no implication between them. No proof of independence exists.
- Both conjectures together (W and class X): M1′, (C_σ), M4, M6°, M7″, M8* = 6 (before 7).

### 6.3 Dependence

```
(C_σ), M4 ──[RT 2.6, REV]──> Theorem L (near ends)
Theorem L + Lemma 1 ──[2.1, HERE]──> near contacts of type 1 and 2 are enclosed
      └── + M8*(ii)=(Enc) ──[6.1, HERE]──────────────> no near bad triple
Proposition 2 ──[2.3, HERE]──> Corollary 3, Proposition 4 ──> (Enc) reduced to kinds (a),(b)
M6° + M7″ + S1 [REV] ──[Prop. 5, HERE]──> settled, 0<|a|<M, in every open subset
settled, |a|<M ──[Lemma 6, HERE]──> seeds enter the hole, past contains the late horizon
Prop. 5 + M8*(i) + window property [REV C, B] ──[T2 Lemma 2.1]──> no bad triple, unbounded trace
M8*(iii) ────────────────────────────────────────────> no remote bad triple, compact trace
all three ──[6.1, HERE; Den 2, REV]──> strong censorship, class X

(Set₁ʳ) ──[Prop. 7, HERE; CITED]──> (Set₂) ──[B Thm 4, REV]──> class X near two-ended Kerr in 𝒟
PRE 2606.28253 + change of slice [OUTLINE] ──[B Thm 3, REV]──> the same in 𝒟_w
Refuted or not proved:  M6 ⇒ M7′;  weak censorship ⇒ M6;  M6 ⇒ (Set₂);
                        dense one-ended settling ⇒ (Set₂);  C⁰ stability at i⁺ ⇒ M8*(i)
```

### 6.4 Is there a method?

| statement | method | first failing line |
|---|---|---|
| (C_σ) | none | creation of high frequency from bounded first derivatives |
| M4 | none for general limit sets | a stable limit set contains a hidden germ |
| M6° | near Kerr with fast tails: PRE. With r^{−1} tails: extension of these works, missing. Large data: none | final state problem |
| M7″ | quiet holes: yes (OUTLINE). General: none | η ≪ ε² in (3.1); decay near extremal Kerr |
| M8* (i) | near two-ended Kerr: done. One-ended: none | the boundary at u ≥ U_\* |
| (Enc) | partial (Propositions 2, 4). A next step exists: remove "bounded geometry" from Proposition 4 for trapped regions of size D whose available future has height ≥ cD and bounded boost | trapped regions that are long and nearly null, or whose height is o(size) |
| M8* (iii) | near a settled hole in a vacuum universe that expands: expected as for Kerr. No theorem | stability of such a universe |

---

## 7. Cases of strong censorship that are theorems now

"Theorem" = proof exists with the support named. None covers generic one-ended asymptotically flat vacuum data without symmetry.

| no. | scope | class | support |
|---|---|---|---|
| 1 | Vacuum T³ Gowdy: open dense set 𝒢_c of smooth symmetric data, both time directions | C⁰ | independent group, REVIEW_ASTRA_GOWDY: no failing line; inputs published |
| 2 | Einstein–scalar field on S³: an open set without symmetry near one recollapsing solution, both ends. **Not vacuum** | C⁰ | independent group, REVIEW_ASTRA_S3: no failing line; one book citation not checked verbatim |
| 3 | One scalar potential, every closed 3-manifold, open sets. Not vacuum | C⁰ | independent group, internal checks only |
| 4 | Data given inside a rotating hole that approach Kerr, 0 < \|a\| < M: meagre for extensions across {v = ∞, u < u_f} | X | REV SLAB_FULL; no 2026 preprint |
| 5 | Two-ended data on a slice inside the hole, near Kerr: the whole Cauchy horizon with the bifurcation sphere; meagre for every extension | X | REV [B], [RB]; no 2026 preprint |
| 6 | Cauchy data near two-ended Kerr, tails faster than r^{−s}, s < 3+ε₀: meagre for every extension, future or past | X | REV [B], [RB]; conditional on PRE 2606.28253 with its proof, and on one outline |
| 7 | Cauchy data near Kerr at one end only, same tails, arbitrary elsewhere: meagre for extensions across u < u_f | X | REV [C]; conditional on PRE 2606.28253 |
| 8 | In 𝒟: among settled data, 0 < \|a\| < M: meagre for extensions across u < U_\*(d) | X | REV [C], [B]. Content only if settled data are not meagre |
| 9 | Closed Σ: smooth Ricci-flat extension with compact Cauchy horizon: nowhere dense. Asymptotically flat Σ: no such component | smooth | PROJ [Deg], with published rigidity theorems |
| 10 | Horizon pieces with closed incomplete generators: not for residual data | smooth | PROJ [Red] Theorem 6, given published theorems |
| 11 | Spacelike contact of positive measure: for no datum | C², C⁰∩W^{3,2}_loc | PROJ from 1204.1767, 1807.08306 |
| 12 | Every datum: no extension through a point whose exit curve has one sequence of bounded rescaled geometry with a limit that is nonflat Kasner or has no repeated principal null direction | C⁰ | PROVED HERE (Corollary 3), not reviewed; distinct Kasner exponents: [49], with algebra in Lean |

---

## 8. Three places where an error is most likely

1. **Proposition 2, steps 2 to 4: accumulation of errors over e^{β}/δ steps.** *Danger:* an error per step that does not carry the factor e^{−β} would destroy the parallel transport. *Check.* The error per step is a rapidity Cε in the rest frame of ∂_t. A transverse rapidity ε changes the null direction in the G-frame by an angle ~εe^{−β}, and a step has transverse G-length ~δe^{−β}. The quotient ε/δ = C(δ+ϖ_i/δ) does not contain β. The curvature error is δ² and not δ; with an error of order δ the argument fails. *Controls:* plane wave (n = its parallel null field: allowed); Kasner u = 1: Ψ₀ = Ψ₁ = 0 on the axis is found numerically, and only the second condition (no expansion) excludes it; distinct exponents agree with [49]. *Remaining doubt:* the comparison of time separations (step 2) quotes [48] 48.3 with errors instead of limits.
2. **Theorem 1 and the count: is the old M9 only renamed?** *Check.* Theorem L is applied with its own definition of an unenclosed end, and Lemma 1 supplies all hypotheses. (C_σ) and M4 are not strengthened. So the unenclosed part of M9 is removed without price. The enclosed part is not removed; it is joined to M8 (ii) because the two sentences are the same. If a reader counts (Enc) as a separate statement, use 7 → 6. *Consequence to accept:* (C_σ) now visibly contains the assertion that unenclosed spacelike contacts are not generic. This was already a logical part of it ([RT] 3.4, item 2).
3. **Near and remote ends (1.2).** *Danger:* the condition sup d(Σ,·) < ∞ could remove ends that the proofs need. *Check.* Towers are near. Spacelike contacts are near. Inner horizon points of settled holes are remote (Lemma 6: P contains horizon points with v → ∞, and curves along the horizon at r slightly below r₊ have unbounded length). A null contact with unbounded trace but bounded time separation is remote by definition and stays in M6°, M8* (i). For closed Σ step 4 of 6.1 does not occur, and all inner horizons are in M8* (iii); (Set) for such Σ is not formulated.

Smaller points: Lemma 6, step 4, uses a property of Kerr that I did not write out; (Comp) is proved only near Kerr; Proposition 7, step 2, uses the local solvability of the constraints as a method and not a quoted theorem.

**One line: 6 independent statements before, 5 after (class X); it does not close.**

---

## 9. Sources and limits

**Statements read in the TeX source for this file.**
- gr-qc/0403042 (Beig–Chruściel–Schoen), Theorem on data without local KIDs: 𝒱 = *"vacuum initial data such that 𝒦(𝒰)={0} for any open subset 𝒰 of M … Then 𝒱 is of second category in a neighborhood of (K₀,g₀)"*, for data without global KIDs, topology C^{k,α}, k ≥ 6 in dimension 3. Theorem on global KIDs: *"Λ=0 with an asymptotically flat region … the subset of vacuum initial data sets without global KIDs is open and dense"*. Smooth weighted version: as in [Red] 7.1, not in the quoted text.
- gr-qc/0001003 (Chruściel–Delay–Galloway–Howard), area theorem, case b): *"the generators of 𝓗 are future complete and the null energy condition holds on 𝓗"*.
- gr-qc/0512095 (Bernal–Sánchez): *"Any compact spacelike acausal submanifold H with boundary"* extends to a spacelike Cauchy hypersurface (used through [Red], [RT]).
- 2211.15742 (Kehle–Unger), Theorem 1: *"Subextremal black holes can become extremal in finite time, evolving from regular initial data … form an exactly Schwarzschild apparent horizon, only for the spacetime to form an exactly extremal Reissner–Nordström event horizon at a later advanced time."* Matter model; C^k data.
- 1801.06037 (Chruściel–Klinger), Theorem 1.2: with a globally expanding singularity to the past, *"in every continuous past extension of 𝓜 the boundary … is null at all its differentiability points"*. An alternative for spacelike contacts under a global hypothesis; not used.
- gr-qc/0301073: method of local solution of the constraints; no theorem quoted verbatim for Proposition 7.

**Through project files only:** 1710.01722, 2606.28253, 2603.10378, 2610.35836, 1204.1767, 1807.08306, Ringström, and all others.

**Read in full:** ESTABLISHED, TOP_DOWN_3, REVIEW_TOWERS, BIFURCATION, REVIEW_BIFURCATION, EXTREMAL, REVIEW_EXTREMAL, DEGENERATE, KERR_INTERIOR, FULL_SCC_REDUCTION, SCC_DENSITY, SCC_WEAKFORM, SCC_BACKWARD, SLAB_CAUCHY, TOP_DOWN_2, astra ROUND4_RIGIDITY, ROUND4_TIDAL, ROUND5_GOWDY. **In part:** SLAB_FULL (Sections 0 to 3.1), the two reviews of the independent group (verdicts and step tables), REPORT_16, MARGIN (Sections 2 to 7), M1PRIME (Sections 0 to 3), LEAN_RIGIDITY (Sections 1, 2).

**Prior work.** Four arXiv queries by title and abstract only. No statement like Proposition 2 was found. Recent titles on continuous inextendibility that I did not open: 2612.08523, 2610.35012, 2607.14741. This is no basis for a claim of novelty.

**Changes that I propose in other files (not made):** ESTABLISHED, TOP_DOWN_3, REVIEW_TOWERS: "compact trace" → "near" (1.2). TOP_DOWN_3 2.6 and 2.9: delete M9, use M6°, M7″, M8*. All need a second reader first.
