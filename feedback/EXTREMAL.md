# Extremal black holes are thin: a finite-time criterion that replaces A1 and avoids decay on extremal Kerr

31 December 2026. One author (AI), no second reader. Script: `extremal/check.py`, `extremal/check.log`.
Evidence levels: **PROVED** (argument here, not refereed; standard theorems named); **PROVED, OUTLINE** (steps named, standard steps not written); **THEOREM (id)**; **PREPRINT (id)**; **CONDITIONAL**; **HEURISTIC**; **OPEN**. [R] = I read the statement in the source.
[Deg] = DEGENERATE.md, [In] = SLAB_INPUTS.md, [Full] = SLAB_FULL.md. Units G = c = 1. BH = black hole region.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Criterion.** If a horizon section has area A > 8πM_ADM², the final Kerr state is not extremal. Reason: area only increases, and the final mass is at most M_ADM. For extremal Kerr A = 8πM² | PROVED (Proposition 1) |
| 0.2 | The criterion is certified at finite time by one trapped surface in one slice. So it defines an **open** set 𝒪 with 𝒪∩ℰ = ∅, where ℰ is the extremal set. **A1 is not needed** | PROVED (Proposition 2) |
| 0.3 | **Cauchy data.** Let the exterior of d be *exactly* extremal Kerr after a finite time. Then 𝒪 has points arbitrarily close to d. So this part ℰ_ex of ℰ is nowhere dense. It contains Czimek's data. No symmetry, no decay on extremal Kerr, no stability theorem | PROVED, OUTLINE (Theorem A) |
| 0.4 | The same for extremal data that settle faster than every power of time and are exactly Kerr near spatial infinity | OUTLINE (4.1) |
| 0.5 | **Characteristic data on the event horizon.** The extremal set is closed and nowhere dense; it is the boundary {\|a\| = M} of the data space. Each extremal datum is a limit of admissible subextremal ones | PROVED (Theorem B) |
| 0.6 | Extremal data that settle at a uniform rate form closed sets. So they are meagre, or they contain a whole open set of data | PROVED, OUTLINE (Proposition 4) |
| 0.7 | **What remains for Cauchy data:** statement (R) in Section 4: each extremal datum is a limit of data whose exterior is exactly extremal Kerr after a finite time | OPEN in vacuum. The analog for linear waves on extremal Reissner–Nordström follows from a THEOREM (1910.07975), in energy spaces |

**A2, horizon data: closes. A2, Cauchy data: does not close; it is reduced to (R)**, or to a weaker form (R′) (Section 4). A1: not needed.

**Plain meaning.** An extremal black hole has the smallest horizon area that its mass permits. A weak wave of size ε that falls in adds energy ε², but it makes the horizon area larger by a multiple of ε. The hole can never lose area, and its mass can never exceed the total mass. So for small ε it cannot be extremal at the end, whatever happens later. For this argument we need to follow the solution only for a finite time.
The argument needs that the hole is already quiet when the wave arrives. If the hole itself still radiates more than ε², the argument gives no decision. That is the remaining case.
**Implication:** the missing decay theory on extremal Kerr is not needed for the data that are exactly extremal after finite time; for the others one approximation statement is missing. **Verdict: good for this item; neutral for the full conjecture.**

**Corrections to the task text and to earlier files.**
1. Mechanism (iii), read literally, fails. A perturbation supported *inside* the hole does not change the event horizon, so it does not change the final parameters. A pulse *on* the horizon that leaves the earlier horizon unchanged is also impossible (Section 3.1).
2. Mechanism (i) does not need a choice of δJ. The criterion uses δM = O(ε²) and the area only.
3. [Deg] 0.7 ("first failing line: decay on extremal Kerr") is too pessimistic. Decay is not needed for 0.3.
4. [Deg] 0.3 needs A1. It can be replaced by 𝒪.

---

## 1. Formulation

### 1.1 Cauchy data
X = a complete metrizable space of asymptotically flat vacuum data in which (T1) Cauchy stability holds on compact regions of the development, in C¹ of the metric at least; (T2) M_ADM is continuous; (T3) Cauchy stability holds in the region near spatial infinity, on asymptotically flat slices. Examples: 𝒟_w of [In] 2.1 (smooth data, parameters free, w > 2), and weighted spaces with local regularity H^s×H^{s−1}, 5/2 < s < 7/2. The second type contains Czimek's data.

**Extremal datum (no stability theorem assumed).** d ∈ ℰ means: the development has a complete null infinity and one final black hole component, and
- (E1) the areas of the sections of the event horizon tend to a limit A_∞;
- (E2) the final state is extremal Kerr of mass M_f: A_∞ = 8πM_f²;
- (E3) M_f ≤ M_ADM.

(E1), (E2) are part of "settles to extremal Kerr". (E3) follows from Bondi mass loss, if the settling holds up to null infinity: then the Bondi mass tends to M_f cosh χ ≥ M_f, with χ the boost of the hole. Hintz states this limit for perturbations of subextremal Kerr as a conjecture [R, last sections of 2606.28253], so it is not automatic. I include it in the definition.
*Relation to (N) of [Deg]:* an inner horizon piece asymptotic to this end has κ₋ = 0 if and only if κ₊ = 0. So "(N) for ends of this kind" is the statement "generic data are not in ℰ".
*Several final holes:* the proofs apply to the component whose horizon encloses the trapped surface that is constructed. They do not exclude that another component is extremal. For this reason ℰ is defined with one component.

- **A1:** 𝒮 (subextremal final state) is open in X.
- **A2:** ℰ ⊂ closure(𝒮).
- **A2\*** (sufficient, used here): ℰ ⊂ closure(𝒪), with 𝒪 of Section 2.

### 1.2 Horizon data
A characteristic datum is x = (M,a,h,y): |a| ≤ M; h = conformal class of the metrics on H = [v₀,∞)×S², with decay to that of Kerr(M,a); y = the free data on an ingoing cone and the transversal data at the corner S_{v₀}. Details in Section 3.

---

## 2. Cauchy data

### 2.1 The criterion

> **Proposition 1 (PROVED).** *Let d have one final black hole component with (E1), (E3), and a Kerr final state (M_f,a_f). If one section of the event horizon has area A > 8πM_ADM², then |a_f| < M_f. Quantitatively √(M_f²−a_f²) ≥ (A−8πM_ADM²)/(8πM_ADM).*

*Proof.* The area theorem (Chruściel–Delay–Galloway–Howard, gr-qc/0001003, THEOREM) gives A ≤ A_∞ = 8πM_f(M_f+√(M_f²−a_f²)) ≤ 8πM_ADM²+8πM_ADM√(M_f²−a_f²). ∎

The conclusion for a datum that does not settle at all is only "not in ℰ". This is what [Deg], Theorem A, needs.

> **Definition.** 𝒪 = set of d ∈ X such that the development contains an asymptotically flat spacelike slice Σ_T with a compact inner boundary S and:
> (a) *S separates the end of Σ_T from the rest of a Cauchy surface that contains Σ_T, and θ_out(S) < 0;*
> (b) *Σ_T is foliated by surfaces S_λ, λ ≥ 0, S₀ = S, with positive mean curvature with respect to the outward normal in Σ_T, bounded below by c/r near infinity;*
> (c) *Area(S) > 8πM_ADM².*

> **Proposition 2 (PROVED).** *𝒪 is open in X, and 𝒪∩ℰ = ∅.*

*Proof.* *Open:* (a)–(c) are strict inequalities on a compact part of the development and near infinity. Use (T1), (T2), (T3).
*Disjoint:* let d ∈ 𝒪∩ℰ.
1. S is outer trapped, so S and the surfaces close to it lie in BH (standard: Wald, *General Relativity*, Section 12.2; ESTABLISHED 6.1).
2. Let E = (BH∩Σ_T)∪(small collar of S). E is bounded, because a neighborhood of infinity in Σ_T can reach null infinity. The part ∂E of its boundary away from S lies in the event horizon, which is a locally Lipschitz hypersurface. So E has finite perimeter.
3. Let ν be the unit normal field of the foliation. div ν > 0 by (b). The divergence theorem on E gives Area(∂E) ≥ ∫_{∂E}⟨ν,n⟩ = Area(S)+∫_E div ν ≥ Area(S).
4. So a horizon section has area > 8πM_ADM². Proposition 1 contradicts d ∈ ℰ. ∎

**Variant with radiation.** Replace M_ADM by the Bondi mass M_B(u) at one finite retarded time u with Σ_T in its future. Then Propositions 1, 2 hold with a larger set 𝒪_B, if M_B(u) depends continuously on d for fixed u. This is expected (stability up to null infinity for a finite retarded time). I did not find a statement in the form needed: CONDITIONAL.
**On A1.** If d settles to *subextremal* Kerr with C² convergence, late spheres r = r₊−η and late slices satisfy (a), (b), and Area → 8πM_f(M_f+√(M_f²−a_f²)) > 8πM_f² = 8π lim M_B. So 𝒮 ⊂ 𝒪_B. Openness of 𝒮 itself is thus not needed for the thinness of ℰ. If one wants A1 as stated: near exact subextremal Kerr it is contained in Hintz's PREPRINT; at general data in 𝒮 it needs that theorem for hyperboloidal data with radiation ([Deg] 3.5): CONDITIONAL.

### 2.2 Data that are exactly extremal after a finite time

> **Definition.** ℰ_ex = set of d ∈ ℰ such that for some v₁: the part {v ≥ v₁} of the exterior, with its horizon, is isometric to {v ≥ v₁, r ≥ M} of extremal Kerr (M,±M), and the initial surface is a slice of this Kerr region near infinity. So M_ADM = M.

> **Theorem A (PROVED, OUTLINE).** *Let d ∈ ℰ_ex. There are d_ε ∈ X, 0 < ε < ε₀, with d_ε → d and d_ε ∈ 𝒪. So ℰ_ex ⊂ ∂𝒪, and ℰ_ex and ℰ∩closure(ℰ_ex) are nowhere dense in X.*

*Proof.*
1. **Perturbation.** In the Kerr end choose r₀ with v > v₁ there. Let h be a smooth solution of the linearized constraints with compact support in a small ball B at r ≈ r₀. Change the data by εh, correct by O(ε²) in a larger annulus, and glue to exact Kerr(M_ε,a_ε) outside. The gluing is that of Corvino–Schoen and Chruściel–Delay (gr-qc/0301073, THEOREM): the obstruction space at Kerr on an annulus is spanned by ∂_t and ∂_φ, and (M,aM) are the matching parameters ([In], proof of Theorem 1, step 3; a and M may be equal, since the data near B are far from the horizon). Since h satisfies the linearized constraints and has compact support, its first-order charges vanish. So
 M_ε = M+O(ε²), a_εM_ε = J+O(ε²), d_ε → d in X, d_ε = d inside the annulus. (2.1)
2. **Finite time.** Fix T > v₁. The past of the region {v ≤ T, r ≥ M} meets the changed data only in the exact Kerr region, because v does not decrease along future causal curves (use the regular optical function v of extremal Kerr, [R, 2610.35836, Section 13]). So for this step the background is exact extremal Kerr, and it is smooth. For fixed T the perturbed metric depends smoothly on ε (Cauchy stability). Nothing is uniform in T, and nothing has to be.
3. **Horizon at second order.** Let 𝓗_ε be the null hypersurface that starts from the horizon section of d at a time v = v₁′ before the arrival of the perturbation, with affine generator L. The Killing parameter of the extremal horizon is affine. Choose the gauge such that 𝓗_ε = {r = M}. Raychaudhuri: Lθ = −½θ²−|σ|². At ε = 0 both θ and σ vanish, and θ = 0 at v₁′. So on the section 𝓗_ε∩Σ_T
 θ = −ε²F+O(ε³), F = ∫|σ₁|²dv ≥ 0 along generators, and the area is 8πM²+O(ε²). (2.2)
 Here σ₁ is the linearized shear. **No sign, rate, or bound for σ₁ at late times is used.**
4. **F is not identically zero** for a suitable h and T. Take a high-frequency wave packet along an ingoing null geodesic that crosses the horizon. Its transverse traceless amplitude satisfies a linear transport equation, so it is not zero at the crossing. The errors are O(1/λ). (A correction of size O(λ^{−N}) with support in B makes the packet an exact solution of the linearized constraints: the source is P(compactly supported field), so it is orthogonal to the kernel ∂_t, ∂_φ.)
5. **Trapped surface outside the old horizon.** Let Σ_T be a stationary horizon-penetrating slice of Kerr, equal to {t = const} for large r. Consider in Σ_T the surface S_{x,g} = {r = M+εx+ε²g(θ,φ)}, x > 0 constant. In extremal Kerr the spheres {t,r = const} have θ_out = c(θ)(r−M)²(1+O(r−M)), c > 0, because the mean curvature vector is a multiple of g^{rr}∂_r log(area density)∂_r and g^{rr} ~ (r−M)². So the first variation 𝓛 of θ_out at the horizon has the positive kernel function given by ∂_r; its principal eigenvalue is 0, and the adjoint kernel is spanned by some ψ₀ > 0 (Krein–Rutman). Taylor expansion with (2.2):
 θ_out(S_{x,g}) = ε²(cx²+q x−F+𝓛g)+O(ε³), q = a smooth function on S². (2.3)
 Take x so small that ∫ψ₀(cx²+qx−F) < 0. This is possible since F ≥ 0 and F ≢ 0. By the Fredholm alternative there is g such that cx²+qx−F+𝓛g is a negative constant times a positive function. So S_{x,g} is strictly outer trapped for small ε. It lies in r > M.
6. **Area.** Let D(r,θ) be the determinant of the induced metric on the spheres. Then ∂_rD = sin²θ(4r(r²+a²)−2(r−M)a²sin²θ) > 0 for r ≥ M, and = 8M³sin²θ at r = M = a (script). So
 Area(S_{x,g}) = 8πM²+c₁xε+O(ε²), c₁ > 0, while 8πM_ADM(d_ε)² = 8πM²+O(ε²). (2.4)
 This is (c).
7. **Foliation.** On Σ_T the spheres r = const have positive mean curvature for r ≥ M, by the same formula. This is stable under the small change of the metric and of the first leaf, and near infinity the metric is exact Kerr(M_ε,a_ε). This is (b). S_{x,g} separates, as in the background. So d_ε ∈ 𝒪.
8. ℰ_ex ⊂ closure(𝒪)∖𝒪 = ∂𝒪, by Proposition 2. The boundary of an open set is closed and nowhere dense. ∎

*Why the gain is linear.* On exact Kerr with M² → M²+αε², J → J+βε², α > β: A−8πM² = 8πε√(2(α−β))+O(ε²) for M = 1 (script). The trapped spheres exist up to r ≈ M+ε√(2(α−β)). Here this is not assumed; it is replaced by (2.2)–(2.4).

**What Theorem A does not say.** It does not say that d_ε settles. If it settles to one Kerr hole, the hole is subextremal, with √(M_f²−a_f²) ≥ cε. So A2 in its literal form is CONDITIONAL on settling, but A2\*, which is sufficient for the thinness of ℰ, holds at ℰ_ex.

### 2.3 Which constructions supply the hypothesis
| construction | content [R] | in ℰ_ex? |
|---|---|---|
| Czimek, 2610.35836, Theorems B and 13.3, PREPRINT | vacuum; "M contains a full extremal Kerr exterior and its future horizon beyond a finite ingoing optical level. After a sufficiently late Cauchy level, the whole escaping region and the whole event horizon are the corresponding Kerr regions"; Σ has an exact Kerr end; data in H^{7/2−}×H^{5/2−} | **Yes**, in the spaces of 1.1 with 5/2 < s < 7/2. So near his data an open set of data has no extremal hole. The trapped Schwarzschild spheres inside do no harm: they are smaller than the final horizon |
| exact extremal Kerr itself (one asymptotically flat end considered) | – | yes; here one can also change the parameters directly |
| Kehle–Unger, 2211.15742, corollary on exact Reissner–Nordström collapse and theorem on the third law, THEOREM | charged scalar field, spherical; "For sufficiently late advanced times v ≥ v₀, the domain of outer communication, including the event horizon, is isometric to that of a Reissner–Nordström solution" | analog. The criterion becomes A > 4πM_ADM² (extremal Reissner–Nordström has A = 4πM²). I did not write the proof for this model |
| Kehle–Unger, 2402.10190 | charged Vlasov, critical solution exactly extremal at late times | analog, same remark. Consistent: on the collapsing side the final state is not extremal |

**Crossing of the pulse near an extremal background (question 2 of the task).** For ℰ_ex the time from the pulse to the horizon is fixed, so finite-time stability is sufficient. For general d the pulse must wait until d is quiet. Lemmas 3 and 4 of [In] give the crossing up to r ≥ M with loss v_n^C, and they do not use κ₊ > 0. So *the crossing of one pulse is not the obstacle*. The obstacle is the comparison of ε² with the remaining radiation of d.

---

## 3. Horizon data (mechanism (iii))

### 3.1 First failing line of the literal version
Keep d on the horizon for v ≤ v_n−1 and add a shear of size ε in the window. By Raychaudhuri θ < 0 after the window if the background is stationary there. For κ₊ ≥ 0 every horizon with θ → 0, θ integrable, satisfies θ(v) = ∫_v^∞e^{−κ₊(v′−v)}(|σ|²+½θ²)dv′ ≥ 0. So **no continuation to a horizon that settles exists.** The hypersurface refocuses, for κ₊ = 0 at time about 2/ε² after the pulse. The new horizon lies outside the old one, and it differs from it *before* the pulse. So one must prescribe the constraints from v = ∞ backward.

### 3.2 The data space
Use co-rotating angles and v with D_LL = κL, κ = κ₊(M,a) ≥ 0 constant. Write γ = φ²γ̂, where γ̂ has a fixed area form and |σ|² = ¼|∂_vγ̂|²_{γ̂}. The null constraints on H are
 φ″ = κφ′−½|σ|²φ, ∂_v(φ²ζ) = φ²(div σ̂−½∇θ), θ = 2φ′/φ (3.1)
(ζ = torsion of the sections, up to sign conventions). On Kerr σ = 0, and φ, ζ do not depend on v.
**𝒟_char**: x = (M,a,h,y), 0 < m_* ≤ |a| ≤ M, γ̂ = pullback of γ̂_Kerr by e^h with sup v^s|∂_v^i∇^jh| < ∞ for all i,j and all s < p, with p > 1 fixed (as in [In] 1.1); y = conformal class on the ingoing cone, lapse, and tr χ̲ at the corner, smooth. Condition: the solution φ below is positive on H (open condition). Topology: |(M,a)| and the weighted sup norms of h, and C^∞ of y. This is a closed half of a Fréchet manifold with boundary {|a| = M}, a Baire space.

> **Lemma 3 (PROVED).** *For each (M,a,h) there is exactly one solution (φ,ζ) of (3.1) with φ → φ_K, φ′ → 0, ζ → ζ_K. It depends continuously on (M,a,h), uniformly on H with all angular derivatives, up to and including κ = 0.*

*Proof.* The solution satisfies φ′(v) = ½∫_v^∞e^{−κ(v′−v)}|σ|²φ dv′ and φ = φ_K−∫_v^∞φ′. This is a linear Volterra equation. Its kernel is bounded by ½(v′−v)|σ(v′)|², *independent of κ ≥ 0*, and ∫v|σ|²dv < ∞ by the decay of h. So the iteration converges, uniformly in κ ≥ 0. For fixed v, v′ the kernel is continuous in κ at 0. Dominated convergence gives continuity (script: sup|φ_κ−φ₀| = 0.048, 0.015, 0.0032, 0.0004 for κ = 10^{−1},…,10^{−4}). θ and ∇θ are integrable, so ζ is given by integration from infinity. Angular derivatives commute with the equations. ∎

> **Theorem B (PROVED).**
> 1. *Each x ∈ 𝒟_char gives characteristic data that satisfy the constraints, so there is a unique local development (Luk, 1107.0898, THEOREM). H is a future complete null hypersurface whose section geometry (γ,θ,σ,ζ) converges to that of the Kerr(M,a) horizon.*
> 2. *ℰ_char = {|a| = M} is closed and nowhere dense in 𝒟_char. For x = (M,±M,h,y) the data x_n = (M+1/n,±M,h,y) are subextremal, tend to x in 𝒟_char, and their metrics and torsion tend to those of x uniformly on all of H.*
> 3. *For κ > 0 the transversal quantities (tr χ̲, χ̲̂, α̲ and their transversal derivatives) converge to those of Kerr as v → ∞. So x_n satisfies the hypothesis of [Full], Proposition 2, after an arbitrarily late time that depends on n.*

*Proof.* 1. Lemma 3 gives γ, θ, ζ on H, and in particular at the corner. All other quantities follow from linear equations along the generators with initial data from y. 2. The map x ↦ (M,a) is continuous, and Lemma 3 gives the convergence. 3. Each transversal quantity solves Lz+jκz = (source that converges at each rate v^{−s}, s < p), j ≥ 1, so z converges at the same rate. The constants depend on n. For κ = 0 this mechanism is absent: this is Aretakis' conservation law, and it is the reason why 𝒟_char asks for convergence of tangential quantities only. ∎

**Decision: A1 and A2 for horizon data close.** The result is simple for a clear reason: a limit at infinity is a continuous coordinate on data that are prescribed on the whole horizon in a uniform topology. It fails in a topology of local convergence on [v₀,∞): there each parameter value is dense.

**What it gives for strong censorship inside the hole.** In 𝒟_char the extendible data are contained in ℰ_char (nowhere dense) ∪ {extendible subextremal data}. For the second set [Full], [In] prove meagreness for data on Σ₀ inside the hole. For data on H one more step is needed: a pulse changes the horizon before the window by O(ε²e^{−κ(v_n−v)}) (Section 3.1), and (P) must be proved with this change. This is not written: OPEN, expected with the same method, since ε² ≪ ε. It has no relation to extremality.
**What it does not give:** nothing for Cauchy data. The data x_n are not known to come from Cauchy data near d. A pulse from outside is exactly what Theorem A treats.

---

## 4. General extremal Cauchy data

### 4.1 Fast settling
Let d ∈ ℰ be exactly Kerr near infinity. Let its exterior differ from extremal Kerr for v ≥ v_n by η_n in C^k, let the final horizon area minus the area at v_n be ≤ η_n, and M_B(u_n)−M_f ≤ η_n, u_n = v_n/2.
Repeat Theorem A with a pulse at r ≈ v_n of size v_n^{−m} ([In], Theorem 2, Lemmas 3, 4). It arrives with size ε_n ≈ v_n^{1−m}. All second-order remainders are ≤ ε_n²v_n^C with C independent of m. The first-order terms that come from products with the remaining field of d change sign with the pulse, so for one sign of the pulse the first-order change of M_B(u_n) is ≤ 0. (2.3) and (2.4) get the errors O(η_n)+O(η_nε_n). The gain in area is c₁xε_n. **So the argument works if η_n ≪ ε_n² = v_n^{2−2m}.** (OUTLINE; uses the variant 𝒪_B of 2.1.)
- For smooth data (all seminorms): needed for a fixed neighborhood is one fixed m, but m grows with the neighborhood. So one needs η_n ≤ C_Nv_n^{−N} for all N.
- For a space with finitely many seminorms: a finite rate η_n ≤ Cv_n^{−p}, p > p₀(space), is sufficient.
- Dynamical extremal holes are expected to have slow tails (Aretakis instability, horizon hair). So 4.1 does not cover the expected general case.

**First failing line for general d.** With slow tails one must let the pulse act until the time T_ε at which η(T_ε) ≪ ε². T_ε is a power of 1/ε. Over this time the difference of the two solutions must stay εh₁+O(ε²), with h₁ bounded. That is second-order perturbation control near extremal Kerr over polynomially long times. No such result exists, also not at first order without symmetry.

### 4.2 The remaining statement
> **(R)** *ℰ ⊂ closure(ℰ_ex): each extremal datum is a limit in X of data whose exterior is exactly extremal Kerr after some finite time.*

> **Corollary 5 (CONDITIONAL on (R)).** *ℰ is nowhere dense in X. No statement about decay or about the subextremal set is needed.* (Theorem A.)

**Why (R) is a better target than decay on extremal Kerr.**
- (R) asks to cut off the radiation of d through the horizon and to null infinity after a late time, and to solve *backward*. For κ₊ > 0 the backward problem has a blueshift at the horizon. For κ₊ = 0 this blueshift is absent.
- **Linear analog, THEOREM.** Angelopoulos–Aretakis–Gajic, 1910.07975, higher-order version of their main theorem (source label `thm:mainthmho`) [R]: on extremal Reissner–Nordström the forward map ℱ from the energy space 𝓔_{n;Σ₀} to 𝓔_{n;𝓗⁺}⊕𝓔_{n;𝓘⁺} and its extension are "bijective and bounded linear operators", for every n ∈ ℕ₀. The spaces on the right side are defined there as the completions of C_c^∞. So *solutions with zero radiation after a finite time are dense in 𝓔_{n;Σ₀}, for each n.* This is (R) for scalar waves in these norms (an immediate consequence; I did not find it stated). The norms are not those of X; their theorem on smooth solutions (label `thm:superpoly`) assumes superpolynomial decay of the scattering data.
- *Missing for vacuum:* a backward (scattering) construction near extremal Kerr. Superradiance makes the linear problem on extremal Kerr harder than on extremal Reissner–Nordström. I found no scattering theory for extremal Kerr.
- (R) has a finite-dimensional part (final parameters and gauge) that Czimek's gluing method treats for large data. His theorem glues to the horizon exactly, but it does not say that the result is close to a given d.

### 4.3 A weaker remaining statement
> **Proposition 4 (PROVED, OUTLINE).** *Let ℰ_K ⊂ ℰ be the data that settle with constant K: there are M ∈ [1/K,K] and an embedding Φ of {v ≥ K, r ≥ M} of extremal Kerr into the closed exterior, with Φ({v = K, r ≤ K}) in a fixed compact set (size K) of the development, such that Φ^*g−g_{Kerr} and its derivatives up to a fixed order are ≤ Kv^{−1/K} for bounded r with corresponding weights for large r, the areas of the horizon sections and M_B(u) approach 8πM² and M at the rate K v^{−1/K}, Ku^{−1/K}. Then ℰ_K is closed in X, up to the regularity of the limit metric. So ∪_Kℰ_K is meagre, or some ℰ_K contains a nonempty open set of X.*

*Outline.* Let d_j → d in X, d_j ∈ ℰ_K. M_j and Φ_j have convergent subsequences (Arzelà–Ascoli; the Φ_j are almost isometries with bounded base point). On each compact set the metrics converge by Cauchy stability, so the bounds pass to d. The region {r ≥ M} of the limit is in the past of null infinity up to its boundary, and the boundary is null and settles; so it is the event horizon. The last sentence is the definition of meagre: a closed set without interior is nowhere dense. ∎

> **(R′)** *Each nonempty open set of X contains a datum of closure(ℰ_ex)∪𝒪 or a datum that does not lie in ∪ℰ_K.*

(R′) with Proposition 4 gives: extremal data that settle at some power rate are meagre. Indeed, if ℰ_K contains an open set U, then U∩𝒪 = ∅, and U∩closure(ℰ_ex) = ∅ by Theorem A; this contradicts (R′). So (R) is needed at *one* datum in each hypothetical open set of extremal data, and there one has uniform settling bounds for all data in the open set. This is the case "open set of bad data" of ESTABLISHED 1.4.

---

## 5. Is the extremal part needed?

| statement | regularity | level |
|---|---|---|
| Gajic, 1509.06568, Theorems 1–3 (cited through [Deg] 1.1) | extremal Reissner–Nordström, linear waves: C⁰ and H¹_loc extension | THEOREM |
| Gajic, 1512.08953 [R], paraphrase: φ axisymmetric on extremal Kerr–Newman, regular characteristic data with ∫_{𝓗⁺}v²(∂_vφ)²+\|∇̸φ\|² < ∞; "Then φ admits a H¹_loc extension beyond CH⁺" | the linear analog of connection in L² | THEOREM (extremal Kerr: axisymmetric φ only) |
| same, for extremal Kerr from Cauchy data [R] | C⁰ extension, axisymmetric φ | THEOREM |
| same, non-axisymmetric φ on extremal Kerr | – | OPEN |
| Gajic–Luk, 1709.09137 (through [Deg]) | Einstein–Maxwell–Klein–Gordon, spherical: C^{0,1/2}∩W^{1,2}_loc, extension as a solution | THEOREM, conditional on horizon decay |
| exact extremal Kerr | smooth extension | explicit |
| vacuum, dynamical | connection in L² (Gajic, Conjecture 7) | conjecture |

**Confirmed: yes, it is needed.** Exact extremal Kerr is a bad datum in the L² connection class, and in the models all settling extremal data are bad. So "extremal data are not extendible" is false in general, and one must show that they are thin. Two limits:
- That *every* vacuum extremal datum is bad is not proved. The nonvanishing of the Aretakis charges is a transversal derivative statement of higher order. It does not contradict an L² connection.
- Thinness is needed only for ℰ∩{extendible data}. This set is not easier to describe.

---

## 6. Decisions

| item | decision |
|---|---|
| A1, horizon data | **closes** (Theorem B) |
| A2, horizon data | **closes** (Theorem B). The part of strong censorship for subextremal data in this class needs one more written step (3.2) |
| A1, Cauchy data | **not needed**; replaced by the open set 𝒪 (Proposition 2) |
| A2\*, Cauchy data that are exactly extremal after finite time | **closes** (Theorem A), outline from published theorems |
| A2\*, fast settling | outline; needs continuity of the Bondi mass at finite retarded time |
| A2\*, all extremal Cauchy data | **does not close**. Single remaining statement: **(R)**, or the weaker (R′) for data with a rate |
| statement (N) of [Deg] for ends of extremal holes | CONDITIONAL on (R). Line 6 of [Deg] (trapped complete generators in noncompact pieces) is not affected |

**What a referee should check first.**
1. Theorem A, step 5: that θ_out has no term of first order in ε at r = M. This rests on the choice of gauge 𝓗_ε = {r = M} and on θ = σ = 0 for the background. If the background had θ of order ε, the argument would fail.
2. Proposition 2, step 3: the foliation must start inside BH, and E must contain the first leaf. Mean convexity on all of Σ_T is used.
3. (E3). If "settles to Kerr" were defined without control at null infinity, M_f ≤ M_ADM would need a proof.
4. Theorem A, steps 1 and 4: smooth dependence on ε of the glued data. Only M_ADM(d_ε)−M = o(ε) is used.

**Controls**
| case | result |
|---|---|
| no pulse (ε = 0) | F = 0, no trapped surface, no conclusion. Correct |
| spin-up pulse in the same sense of rotation | the energy flux relative to the horizon generator is \|σ₁\|² ≥ 0 for each pulse, so F ≥ 0. No pulse makes the hole superextremal at this order. Agrees with the known second-order result for test matter |
| Czimek's process Schwarzschild → extremal Kerr | allowed: large pulses, 16πM₁² < 8πM_f². The criterion is not violated |
| subextremal background | the criterion holds trivially: A > 8πM² |
| spherical neutral scalar model (2603.10378, THEOREM near the Reissner–Nordström family) | the extremal set is a C¹ hypersurface; consistent. There, noncollapsing data occur on one side; Theorem A gives points on the other side |

**Changes proposed for other files** (I did not edit them): ESTABLISHED 6.x: "extremal black holes: A1 is not needed; the set of data that are exactly extremal after finite time is nowhere dense; remaining statement (R)", after a second independent check. [Deg] 3.6, Theorem C: replace (A1), (A2) by (R).

---

## 7. Prior work
| channel | result |
|---|---|
| arXiv listings: "extremal" and "horizon" (60 newest), "third law" and "extremal" (25), extremal Kerr in math.AP and math.DG (30) | no paper with a genericity statement for extremal black holes in vacuum, and no use of area against ADM mass for this purpose |
| 2603.10378 (full introduction, conjectures) | method: C¹ submersion of the final ratio in the spherical neutral model, from uniform stability across extremality. It conjectures the hypersurface structure for vacuum. "Noncollapse criterion: \|Q\| > M_{𝓘⁺} somewhere on 𝓘⁺" is a similar finite-time criterion on the other side |
| forward citations of 2211.15742 (Semantic Scholar, newest part of the list) | 2612.41294 (gluing threshold for charged fields), 2610.23486, 2602.11256, 2512.23629 (dynamical extremal holes): none states Theorem A |
| web, 5 queries (one with Hexagon, Physics Commons, Zenodo) | nothing with this statement. Related physics: tests of overspinning, and the irreducible mass argument (Christodoulou, Hawking), from which Proposition 1 is an immediate consequence |
| Zenodo (3 queries: two failed, one not evaluated), GitHub (repositories, 3 queries), openai/math issues (1) | nothing relevant found |

No direct search of Hexagon or Physics Commons was made. **No priority claim.** Proposition 1 is elementary, and it is likely that experts know it.

Read at the source for this file: 2610.35836 (introduction and Section 13, parts), 1910.07975 (theorems and definitions of the spaces), 2211.15742 (theorems), 2603.10378 (introduction, conjectures), 1512.08953 (theorems), 2606.28253 (text on extremal Kerr and on the Bondi mass), gr-qc/0001003 (abstract). Others through [Deg], [In], [Full].
