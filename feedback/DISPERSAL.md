# Uniform dispersal of cut tails near Kerr: the statement (L_ς)

31 December 2026. One author (AI), one session, no second reader. No existing file was edited. Script: `dispersal/check.py`, `dispersal/check.log`.
Levels: **PROVED HERE** (not reviewed); **PUB (id)**; **PRE (id)** (unrefereed as far as I know); **OUTLINE**; **HEURISTIC**; **OPEN**.
[SS] SETTLING_SLOW, [C] SLAB_CAUCHY, [SR] STRONG_REDUCTION, [F] SLAB_FULL. [S] = Szeftel 2609.40068. [KS] = Klainerman–Szeftel 2104.11857. [H] = Hintz 2606.28253. [Sh-K] = Shen 2303.12758 (exterior of Kerr). [Sh-1] = Shen 2405.00735 (exterior, borderline decay). [Sh-2] = Shen 2611.36865. [M] = Millet 2302.06946. [AHHV] = 2506.21183 (linear stability of Kerr). [DHRT] = 2410.03639 (quasilinear waves on Kerr). [MOT] = Mao–Oh–Tao 2308.13031.

## 0. Result

**(L_ς) is not proved. The first theorem in 𝒟^{(ς)}, ½ < ς < 1, does not close.** What changed:

| no. | statement | level |
|---|---|---|
| 0.1 | *Better approximants.* Each d ∈ 𝒟^{(ς)} with E > \|P\| is a limit in 𝒟^{(ς)} of data that equal a Kerr slice outside a ball, **with fixed outer spin a and center 0** (Proposition 1). In [SS] the outer spin could grow like ρ^{2−2ς} and exceed the mass, and then [S] cannot be applied | PROVED HERE, given PUB/PRE [MOT] |
| 0.2 | *Exterior.* The development outside the future of a fixed ball B_{R₁} exists, with complete outgoing cones. R₁ and the threshold do not depend on the cut radius ρ (Proposition 2) | PROVED HERE, given PUB [Sh-1] |
| 0.3 | *The two-region argument stops there.* The incoming part of the tail crosses the cone and enters the interior region during the whole time 1 ≲ t ≲ ρ. The exterior theorem gives no smallness in a fast weight on any later slice with t ≲ ρ | PROVED HERE for the scaling; Section 3 |
| 0.4 | *Linear part of (L_ς), at the level of curvature.* On each fixed subextremal Kerr, the Teukolsky fields of tail data decay near the hole like ηv^{−2−ς+} (s = +2) and ηv^{−2+} (s = −2), **uniformly in ρ** (Proposition 3) | PROVED HERE, given [M] |
| 0.5 | So linear curvature decay is not the gap. The gap is nonlinear, plus the metric/gauge level, which is not published even for the linear equations when ς < 1 | Section 5 |
| 0.6 | The existing nonlinear theorems for r^p-weighted energies on Kerr need the weight r^{3/2−} also for scalar equations ([DHRT]). A uniform theorem in the weight r^ς does not exist for the scalar model either | read in the source |
| 0.7 | *Substitute that does close, with a different data space:* tails r^{−s}, s > 3/2. Inputs: PRE [S] and the OUTLINE [C] 3.4(b) | from [SS] 0.6; Section 6 |

**Implication:** the open statement is now one nonlinear bootstrap in the weight r^ς on a finite time interval, for data with bounded, subextremal outer parameters. **Verdict: bad for closing the theorem, good for its form** (one gap in Theorem 4 of [SS] is repaired, and the linear curvature input is a theorem).

---

## 1. What is needed, and why the known theorems are not uniform

### 1.1 The statement
Fix b₀ = (a₀,m₀), 0 < |a₀| < m₀, and ½ < ς < 1. p_{ς,j} are the seminorms sup r^{ς+j}|∂^jh|, sup r^{1+ς+j}|∂^jk|. In [SS]:
> **(L_ς) [OPEN].** There are η > 0 and k such that each d that is Kerr outside a ball and has Σ_{j≤k}p_{ς,j}(d−Kerr(b₀)) < η has, at some finite retarded time T(d), an initial layer that satisfies the bound of [KS] 3.4.2.

[KS], Definition 3.4.2: the layer *"is admissible if it lies in the future of an asymptotically flat initial data set … of ADM mass m₀ and angular momentum a₀"*, and it is (ε₀,k)-admissible if in addition ℑ_k ≤ **ε₀²**. In [S], |a₀| < m₀ is required.

> **(L_ς⁰) [OPEN], weaker and sufficient.** *The same, only for the approximants of Proposition 1.*

### 1.2 Which norm grows, and at which rate
A tail of size η in p_ς that is cut at ρ has size ηρ^{s−ς} in the weight r^s, s > ς.

| theorem | weight on h = g−g_Kerr | size of the cut tail |
|---|---|---|
| [S], [KS] | r^{3/2+δ} (curvature: r^{7/2+δ}(\|α\|+\|β\|)) | ηρ^{3/2+δ−ς} |
| [Sh-K] (exterior of Kerr, s_Sh > 3) | r^{(s_Sh−1)/2}, exponent > 1 | ηρ^{(s_Sh−1)/2−ς}, exponent > 1−ς |
| [AHHV] (linear) | r^{1+α}, 0 < α < 1 | ηρ^{1+α−ς} |
| [DHRT] (scalar, quasilinear) | energies r^p, p = 1 and p = 2−δ′ | (amplitude) ηρ^{3/2−δ′/2−ς} for p = 2−δ′; ηρ^{1−ς} for p = 1 |
| **[Sh-1] (exterior, Minkowski background)** | **r⁰ for h, r¹ for k** | **≤ ηR₁^{−ς}: uniform** |

Row 4: with φ = ηr^{−ς} and ψ = rφ, ∫r^p|∂_vψ|²dv ≈ η²ρ^{p+1−2ς}. This is bounded only for p < 2ς−1 < 1. [DHRT], main theorem: *"initial data … satisfying 𝓔^{(1)}_k + 𝓔^{(2−δ)}_{k−2} ≤ ε₀ ≤ ε_global"*.

### 1.3 Correction to the plan
[Sh-1] is stronger than "r^{−1/2−δ}". Its class is (s,q) = (1,3): *"g_{ij} = δ_{ij}+o_{q+1}(r^{−(s−1)/2}), k_{ij} = o_q(r^{−(s+1)/2})"*, so h = o(1), k = o(r^{−1}). The decay r^{−1/2} is s = 2 (Bieri). 𝒟^{(ς)} is s = 1+2ς ∈ (2,3).

### 1.4 No escape through "one datum per open set"
[SS] Proposition 3: data with bounded norm in any weight r^s, s > ς, are nowhere dense in 𝒟^{(ς)}. An open set fixes the datum up to a small error for r ≤ ρ₀, with ρ₀ arbitrary. So each open set contains smaller open sets in which every datum has a large fast norm. M6° of [SR] asks for a datum in each bad one of these. (Its far bounds are needed only in slabs around a sequence v_n, but its near-zone rate v^{−1−δ} for all late v. For cut data the far bounds at late times are not the difficulty.) **The choice of the datum can improve the outer end (Proposition 1). It cannot remove the tail.** Scaling does not help, because M fixes the length.

---

## 2. Better approximants

> **Proposition 1 (PROVED HERE, given [MOT], obstruction-free gluing).** *Let d ∈ 𝒟^{(ς)}, ½ < ς < 1, with ADM energy-momentum E > |P|. Fix any a_out ∈ ℝ³ (for example a₀). There are smooth vacuum data d_ρ, ρ → ∞, with*
> - *d_ρ = d for r ≤ ρ;*
> - *d_ρ = a slice of a Kerr solution for r ≥ 64ρ, with momentum P, center 0, angular momentum per unit mass a_out, and energy E+o(1);*
> - *d_ρ → d in 𝒟^{(ς)}.*

**The theorem used** ([MOT], "Obstruction-free gluing for almost flat data on annuli"). Data on A₁ and A₃₂ (unit scale), s > 3/2, Γ > 1. With ΔQ the difference (out minus in) of the ten charges (𝐄,𝐏,𝐂,𝐉), assume

 Δ𝐄 > |Δ𝐏|, Δ𝐄/√((Δ𝐄)²−|Δ𝐏|²) < Γ, Δ𝐄 < ε_o², |Δ𝐂|+|Δ𝐉| < μ_oΔ𝐄, ‖in‖²+‖out‖² < μ_oΔ𝐄.

Then there is a vacuum solution on B₆₄∖B₁ equal to the given data on A₁ and A₃₂, with ‖(g−δ,k)‖² < C_oΔ𝐄. "Persistence of regularity" is stated in a remark.

*Proof.*
1. *Scaling.* Put the annulus r ≈ ρ at unit size. The norm of d is ε_ρ = o(ρ^{−ς})+O(ρ^{−1}·E). (The mass term is part of h, so it is contained in o(ρ^{−ς}).) The norm of the outer Kerr slice is O(ρ^{−1}).
2. *Charges.* The energy and momentum of d at radius ρ differ from (E,P) by O(ρε_ρ²) = o(ρ^{1−2ς}). 𝐂 and 𝐉 at radius ρ are o(ρ^{2−2ς})+O(1): their change per dyadic annulus is quadratic, O(ρ²ε_ρ²). For the outer slice 𝐂 and 𝐉 are O(1), up to O(log ρ) from quadratic terms of the boosted slice.
3. *Choice of the energy.* Take ω(ρ) → 0 so slowly that
  ω(ρ)ρ^{1−2ς} ≫ ρε_ρ² + ρ^{−1}log ρ.
 This is possible because ρε_ρ² = o(ρ^{1−2ς}), and ρ^{−1}log ρ = o(ρ^{1−2ς}) for ς < 1. Let the outer energy be E+ωρ^{1−2ς} and the outer momentum P.
4. *Hypotheses in scaled form.* Δ𝐄 = ωρ^{−2ς}(1+o(1)) → 0. |Δ𝐏| = O(ε_ρ²) ≪ Δ𝐄, so Γ = 2 is allowed. |Δ𝐂|+|Δ𝐉| = ρ^{−2}(o(ρ^{2−2ς})+O(log ρ)) ≪ ωρ^{−2ς}, if ω also dominates these o(·) terms. The two norms squared are O(ε_ρ²+ρ^{−2}) ≪ Δ𝐄.
5. *Cost.* p_{ς,j} on the annulus is ≤ Cρ^ς√Δ𝐄 = C√ω → 0. For r ≥ 64ρ the tail of d contributes o(1) and the Kerr slice O(ρ^{ς−1}).
6. *All derivatives.* ε_o, μ_o, C_o depend on s. For each m use s = m+3 and ρ ≥ ρ_m. Persistence of regularity gives smooth data. A diagonal sequence converges in all seminorms. ∎

(Step 3 in one sentence: ω tends to zero more slowly than every o(1) factor that occurs. Such ω exists for finitely many factors, and for each m there are finitely many.)

**Consequences.**
1. *Repair of [SS].* Theorem 4 of [SS] needs [S], whose definition asks for a datum with ADM parameters |a₀| < m₀. For the approximants in [SS] this can fail (|J| up to ρ^{2−2ς}). For the data above it holds with the fixed a_out.
2. The clause on ADM parameters can now be met directly: call the outer parameters (a₀,m₀). The hole differs from them by the radiated part, O(η²) in mass and O(η) in a. This enters ℑ_k as O(η), because r²·Δm·r^{−2} and r^{7/2+δ}·Δ(am)·r^{−4} are bounded by the parameter differences. So it only restricts η (HEURISTIC for the size of the radiated part, before a stability theorem). A text search in the source of [KS] finds the word "ADM" only in the definition.
3. *Both ends* of a two-ended datum can be treated at the same time, as in [SS] 4.1.
4. The energy has to increase, Δ𝐄 > 0. This agrees with the positive mass theorem, and Δ𝐄·ρ → 0.

---

## 3. The two-region argument

### 3.1 Exterior region, uniform in ρ
**[Sh-1], main theorem.** *"Consider an initial data set (Σ₀,g,k) which is (1,3)-asymptotically flat … Assume that we have on Σ₀∖K: 𝔍₍₀₎ ≤ ε₀ … small enough. Then, Σ₀∖K has a unique development (M,g) in its future domain of dependence … foliated by a double null foliation (u,u̲). Moreover, the outgoing cones C_u are complete for all u ≤ u₀"*, with norms O, R ≲ ε₀. Here 𝔍₍₀₎ contains sup r‖𝔡^{≤3}(Γ)‖_{L²(S)} and sup r²‖𝔡^{≤2}(α,α̲)‖_{L²(S)}.

> **Proposition 2 (PROVED HERE, given [Sh-1]).** *There are R₁ and η₁ such that for every d with Σ_{j≤4}p_{ς,j}(d−Kerr(b₀)) < η₁, cut or not, the development of Σ∖B_{R₁} covers its domain of dependence, with complete outgoing cones for u ≤ u₀(R₁). R₁ and η₁ do not depend on ρ.*

*Proof.* Scale B_{R₁} to the unit ball. Relative to the *flat* metric, the data have size ≤ C(m₀/R₁+η₁R₁^{−ς}) in the norm 𝔍₍₀₎; curvature and time derivatives in the layer follow from the equations. Choose R₁, then η₁. ∎

The Kerr background is treated here as a small perturbation of flat space. This gives uniformity. The price is that the conclusion measures the distance to flat space with rates of s = 1 only. The corresponding theorem relative to Kerr, [Sh-K], needs s > 3 and smallness ε₀ ≪ M/R₀ in that weight, so it is not uniform (1.2).

### 3.2 What remains: the region u ≥ u₀
The remaining region is bounded by C_{u₀} and a compact part of Σ. **The tail is not removed from it:**
1. A shell of the tail at radius ϱ ∈ [R₁,ρ] has an ingoing part. It crosses C_{u₀} at r ≈ ϱ/2 and reaches bounded r at time ≈ ϱ. So on C_{u₀} the incoming field has h ≈ ηr^{−ς}, α ≈ ηr^{−2−ς} for all r ≲ ρ.
2. On a slice at time T ≤ cρ the region r ≤ T is influenced only by shells ϱ ≲ T. At r ≈ T the field still has the size ηT^{−ς}. Its size in the weight of [S] is ηT^{3/2+δ−ς}, which **increases** until T ≈ ρ.
3. Only for T ≥ Kρ does it decrease. Backscattered field (linear, HEURISTIC): h ≲ ηm₀ρ^{1−ς}/T² at r ≈ T. So the fast norm is ≲ ηm₀ρ^{1−ς}T^{−1/2+δ}, which at T = Kρ is ηm₀K^{−1/2+δ}ρ^{1/2−ς+δ}. This is small if δ < ς−½.

*Check (script, part 3; a = 0, ℓ = 2).* Maximum of r^{5/2+0.01}|∂_v²ψ| on the cone u = T, for one shell with amplitude ρ^{−0.75}:

| ρ | T = 0 | ρ | 2ρ | 4ρ | 8ρ |
|---|---|---|---|---|---|
| 25 | 6.0 | 1.1 | 0.092 | < 0.001 | < 0.001 |
| 50 | 11.9 | 1.8 | 0.109 | < 0.001 | < 0.001 |
| 100 | 21.7 | 3.1 | 0.176 | < 0.001 | < 0.001 |

So in linear theory the layer at T = 4ρ is good, with T proportional to ρ. **The whole content of (L_ς) is that the nonlinear solution survives, and stays near Kerr, on 1 ≤ t ≤ Kρ, with a threshold independent of ρ.** For a *linear* equation (L_ς) without uniformity is trivial: scaling the datum does not change its dispersal time.

### 3.3 Three shortcuts, and why each fails
1. *Cut again on the slice T.* Cut at r ≈ KT, so that [S] covers the hole up to time ≈ KT. The norm to be small is ηT^{3/2+δ−ς}. Fails by 3.2, item 2.
2. *Use [S] in a smaller region r ≤ T^θ.* There the incoming field is only tidal, h ≈ ηT^{−2−ς}r². The norm of [S] is ηT^{−2−ς+θ(7/2+δ)}, small for θ < (2+ς)/(7/2+δ). So [S] controls the hole for a time ≈ T^θ. But T^{1−θ} repetitions are needed per dyadic interval, and each one needs the field at r ≈ T^θ as an input. That field contains the response of the hole. With only black-box constants C > 1 the error grows like C^{T^{1−θ}}. One coherent estimate for far and near region is needed.
3. *Small black hole in a given radiation field.* After scaling by ρ, a single shell is a weak vacuum background with a hole of mass m₀/ρ. PRE Hintz 2408.06715, Theorem: for a globally hyperbolic vacuum (M,g) with a timelike geodesic 𝒞 (for example with noncompact Cauchy surface) there are vacuum metrics g_ε *"on any compact subset of M"* that describe *"a mass ε Kerr black hole traveling along 𝒞"*. This is the nearest published nonlinear result for times ≈ ρ. It does not give (L_ς): the background is fixed while ε → 0, the scaled time is bounded, only one scale is present, and the data are produced by the construction and not prescribed.

---

## 4. The linear estimate, uniform in ρ

**[M], Theorem 1.1 (weak decay version).** *Let α ∈ (0,1), k ∈ ℕ. There is N such that for T_su = 0 with data for which r^{−1/2+α}(r∂_r)^{2j}u and r^{−1/2+α}(Δ^{[s]})^ju are in L²(Σ₀), j ≤ N, for p ≤ k and 𝔱 ≥ 1:*

 |(𝔱∂_𝔱)^pu| ≤ C𝔱^{−α+} r^{s+|s|+}/(r+𝔱)^{1+s+|s|}.

|a| < M, all half-integer s. "x+" means x+ε for each ε > 0, with constants that depend on ε. The precise form ([M], Corollary on the Cauchy problem with low decay) has data in weighted Sobolev spaces with weight r^{1+α}, and the constant is linear in this norm.

*Normalization.* The radial part of T_s in [M] is −Δ^{−s}∂_rΔ^{s+1}∂_r+4s(r−M)∂_r, with constant +s. Substitution of ψ = Δ^{−s}u in the standard Teukolsky operator gives exactly this. So **u = Δ^sψ^{[s]}** with ψ^{[+2]} = Ψ₀ and ψ^{[−2]} = (r−ia cos θ)⁴Ψ₄ (Kinnersley). At large r: u^{[+2]} ≈ r⁴Ψ₀ and u^{[−2]} ≈ Ψ₄.

> **Proposition 3 (PROVED HERE, given [M]).** *Let |a| < M, ½ < ς < 1, and let (γ̇,k̇) solve the linearized constraints on Kerr(a,M), with Σ_{j≤N}p_{ς,j} ≤ η. Then for r ≤ 𝔱, 𝔱 ≥ 1, and each ε > 0:*
> - *|Δ²Ψ₀| ≤ C_εη r^{4+ε} 𝔱^{−2−ς+ε};*
> - *|Δ^{−2}(r−ia cos θ)⁴Ψ₄| ≤ C_εη r^{ε} 𝔱^{−2+ε}.*
>
> *The same holds with (𝔱∂_𝔱)^p. C_ε depends on (a,M,ς,ε), not on a cut radius.*

*Proof.*
1. Ψ₀, Ψ₄ vanish on Kerr and are gauge invariant at first order. They are second-order expressions in the data. So |Ψ₀|+|Ψ₄| ≤ Cηr^{−2−ς} on Σ₀, with weighted derivatives.
2. Split the Teukolsky Cauchy data by a dyadic partition of unity into shells r ≈ ϱ = 2^i, u = Σu_ϱ. The Teukolsky equation has no constraint, so each part is a legitimate solution.
3. The norm of [M] for one shell is ≤ Cϱ^{1+α}·sup|u_ϱ|: that is Cηϱ^{3−ς+α} for s = +2, and Cηϱ^{−1−ς+α} for s = −2.
4. *Finite speed.* At a point (𝔱,r) with r ≤ 𝔱, u_ϱ = 0 if ϱ ≥ C₀𝔱. So only ϱ ≤ C₀𝔱 contribute.
5. s = +2: Σ_{ϱ≤C₀𝔱}ϱ^{3−ς+α} ≤ C𝔱^{3−ς+α}. Multiply by 𝔱^{−α+ε}r^{4+ε}𝔱^{−5}: the result is ηr^{4+ε}𝔱^{−2−ς+ε}. Every α ∈ (0,1) gives the same exponent.
6. s = −2: the exponent −1−ς+α is negative, so the sum is bounded by the first shell. The result is η𝔱^{−1−α+ε}r^ε for each α < 1. ∎

*Remarks.*
- The first bound agrees with the scaling prediction v^{−2−ς} and with the numerical rates of [SS] 3.2 (2.985, 2.743, and 2.547 for ς = 1, 0.75, and 0.55). It improves the statement "at least like t^{−2+ε}" there, for s = +2. The bound for s = −2 is not sharp.
- [M] alone is not applicable to r⁴Ψ₀ ≈ r^{2−ς}: this grows. Finite speed and the sum over shells replace the missing decay. **Uniformity in ρ is automatic, because the cut data have bounded p_ς.**
- Both rates are integrable in v, as [F] requires (v^{−1−δ}).

**The metric level.** [AHHV], Theorem 1.1: for *"|γ̇| ≲ r^{−1−α}, |k̇| ≲ r^{−2−α} for some α ∈ (0,1)"* one has h = ġ_b(ḃ)+𝓛_Vg_b+h̃, with |h̃| ≤ C𝔱^{−1−α+} for bounded r. The class ς < 1 is **not** covered. The shell argument (with the charges of each shell put into neighboring shells; OUTLINE) gives only |h̃| ≲ Σ_{ϱ≤C𝔱}ηϱ^{1+α−ς}𝔱^{−1−α+} ≈ η𝔱^{−ς+}. This is not integrable. The factor (r/𝔱)² of a tidal field, which Proposition 3 sees, is lost. One must recover the metric from Ψ₀, Ψ₄ in a gauge that moves with the hole. In linear theory I expect no obstruction. It is not done in the sources I read.

---

## 5. The remaining nonlinear statement

### 5.1 The sharpest reduction that I can give
Let 𝔛_T(g) be the best constant X such that on the development up to retarded time T, relative to Kerr parameters b(v) and a frame that follows the hole, with k derivatives:
- near zone (r₊(1−δ) ≤ r ≤ R): |g−g_{b(v)}| ≤ Xv^{−1−δ}, and |b(v)−b₀| ≤ X;
- far zone: Γ_g ≤ Xr^{−2}(1+|u|)^{1−ς}, Γ_b ≤ Xr^{−1}(1+|u|)^{−ς}, |α| ≤ Xr^{−2−ς}, with the weighted fluxes that correspond to s = 1+2ς.

> **(B_ς) [OPEN].** *There are η, C, k such that for each approximant of Proposition 1 with Σ_{j≤k}p_{ς,j} ≤ η, and each T for which the development up to T exists with 𝔛_T ≤ 2Cη: 𝔛_T ≤ Cη.*
> **(R_ρ) [OPEN, not uniform].** *If 𝔛_T ≤ 2Cη for all T, for one datum that is exactly Kerr outside a ball, then ℑ_{k_large+10} ≤ ε₀² at some finite T(d).*

> **Proposition 4 (PROVED HERE).** *(B_ς) and (R_ρ), with 2Cη small, imply (L_ς⁰).*

*Proof.* The set of T with 𝔛_T ≤ 2Cη is closed, nonempty for suitable C, and open by (B_ς) and local existence with persistence of regularity. In the exterior, Proposition 2 excludes a breakdown for u ≤ u₀. So all T are reached, and (R_ρ) gives the layer. ∎

(R_ρ) is not uniform. Its linear analog is known: [M], strong version for compactly supported data, and Section 3.2, item 3. Its nonlinear form is decay for the known fixed solution, with constants that depend on d. It is a smaller statement than (B_ς), but it does not follow from boundedness of 𝔛_T by a soft argument, because the layer norm has weights in T.

### 5.2 "One linear estimate plus one quoted nonlinear theorem": not possible at present
The requested form fails at the second item, for this reason. A quoted nonlinear theorem must measure its smallness in the weight r^ς (1.4). For Kerr there is none: not for the Einstein equations, and not for the scalar quasilinear model (1.2). For Minkowski there is: *"Let s ∈ (1,2] … maximal (s,2)-asymptotically flat … of sufficiently small size … the future development exists globally"* (Shen 2310.07483, as quoted in [Sh-2]), and [Sh-2] for s = 1. So the first linear estimate is available (Proposition 3), and the nonlinear theorem is missing.

### 5.3 Where the proof of [KS], [S] has to change

| step | known proof | with tails r^{−ς} | status |
|---|---|---|---|
| near zone, curvature | v^{−1−δ_dec} | linear: v^{−2−ς+}, v^{−2+} | linear done here; on perturbed Kerr OPEN |
| near zone, top order | error ∫\|∂h\|·E_k dv | Xv^{−1−δ} is integrable, so no growth | HEURISTIC: closes |
| null infinity | Γ_b = O(r^{−1}u^{−1−δ_dec}), integrable in u | r^{−1}u^{−ς}, not integrable | **first failing line.** In Minkowski, flux bounds replace it ([Sh-2]). With the hole: OPEN |
| mass and momentum | changes integrable | quadratic flux u^{−2ς}, integrable for ς > ½ | HEURISTIC: closes |
| center | bounded drift | position up to u^{2−2ς} | frame must follow the hole; OPEN |
| r^p method | p up to 2 and more | uniform only for p < 2ς−1; after one ∂_t, p < 2ς+1 | count below |

*Count for the scalar model.* E_p is uniform for p < 2ς−1. So the total energy decays only like τ^{1−2ς}, which is too slow for [DHRT] (they use τ^{−1−} for the lower-order energy). For ∂_tφ one has p < 2ς+1, so E[∂_tφ] ≈ τ^{−1−2ς}. Elliptic estimates near the hole then give |φ| ≲ τ^{−ς−1/2}. **This is integrable exactly for ς > ½.** So the exponent range of 𝒟^{(ς)} is the natural one, and the count shows no obstruction. It also shows the change needed in [DHRT]: use the local energy near the hole, controlled through ∂_tφ, in place of the total energy. For the general p < 2ς+1, with 2ς+1 > 2, one needs the extended r^p range or p = 2−δ′ with the rate τ^{−1+δ′/2}, which misses integrability slightly.

*Numerical check (script, part 2; a = 0, spherical scalar field, null form plus (∂_tφ)² near the hole, ς = 0.75).* Relative change of the field at r = 6 caused by the nonlinear terms: 0.008 (η = 0.1) and 0.026 (η = 0.3), **the same for ρ = 50, 100, 200, and 400**. For t > ρ/2 it decreases, from 0.006 to 0.001 for η = 0.1. The fast norm of the same data grows from 2.0 to 9.5 (η = 0.1), and to 28.5 (η = 0.3). This supports uniformity in one model. It contains no trapping at high angular frequency, no rotation, and no gauge.

**Proposed first step for a proof:** the scalar statement "[DHRT] with E_p, p < 2ς−1, for φ and p < 2ς+1 for ∂_tφ, uniform in ρ". It uses published linear estimates on Kerr, |a| < M.

---

## 6. The first theorem, with exact inputs

> **Theorem 5 (conditional).** *Assume (L_ς⁰), PRE [S] (for |a₀| ≪ m₀: the [KS] series), and the translation [C] 3.4(b) (OUTLINE). Then a neighborhood 𝒱 of Kerr(b₀) in 𝒟^{(ς)}, ½ < ς < 1, has a dense subset of data that settle, with rate v^{−1−δ_dec} and 0 < |a| < m.*

*Proof.* As [SS], Theorem 4, with Proposition 1 above in place of Proposition 1 there. The hypothesis |a₀| < m₀ of [S] is now satisfied. ∎

**Substitute that needs no open statement.** Let 𝒟_s, s > 3/2, be data "Kerr slice + O(r^{−s′}) for all s′ < s", with the parameters of the slice free ([C] 3.1). Then every datum near Kerr settles, by [S] and the OUTLINE [C] 3.4(b) ([SS] 0.6). The pulses of [C] stay in this space after gluing to a Kerr slice ([C] 3.4(a)). The reduction to a density statement needs only a Baire topology finer than C^∞_loc ([SS] 1.1). **So near Kerr the settling input is not an assumed statement if genericity is formulated in 𝒟_s, s > 3/2.** This is a change of the conjecture's data space. 𝒟_s is meagre in 𝒟^{(ς)}, so nothing transfers. The class r^{−3/2−δ} is the class of the known Kerr theorems. The choice is a decision for the project owner.

**Count.**

| setting | before ([SS]) | now |
|---|---|---|
| strong, class X, general data | 5: (C_σ), M4, M6°, M7″, M8* | 5, unchanged. M6° far from Kerr: no method |
| near two-ended Kerr, 𝒟^{(ς)} | 1: (L_ς) at both ends with the near-zone bound; plus PRE [S], OUTLINE | 1: (L_ς⁰) at both ends with the near-zone bound; sufficient: (B_ς) and (R_ρ). The same inputs |
| near two-ended Kerr, 𝒟 | 1 | 1, unchanged. Cut data are not dense there |
| near two-ended Kerr, 𝒟_s, s > 3/2 | 0 assumed; PRE [S], OUTLINE; the condition (D_ω) of BIFURCATION not checked | the same |

**One line: does not close. Inputs of the conditional theorem: (L_ς⁰) (open, nonlinear, finite time), [S] (preprint), and the frame translation (outline).**

---

## 7. Three places where an error is most likely

1. **Proposition 1: do the hypotheses hold at the same time?** The danger is that Δ𝐄 must dominate ρε_ρ², Δ𝐂, and Δ𝐉, and still cost nothing in p_ς. *Check.* The cost is √ω and the domination is by the factor 1/ω times an o(1) factor, so a slowly decreasing ω satisfies both. The script (part 1) tests the tail r^{−ς}/log r: the cost decreases from 0.36 to 0.057 between r = 10⁴ and 10²⁰, and |Δ𝐉|/(rΔ𝐄) stays below 0.2. The convergence is slow, which is harmless. *The case ς = 1 fails*, because then ρ^{−1} from the Kerr slice is not smaller than ρ^{1−2ς}. This agrees with the non-density in 𝒟. *Not checked by me:* the proof in [MOT], and the constants for large s. A tail with E = |P| is excluded.
2. **Proposition 3: is the variable u of [M] the one I use, and is the shell sum legitimate?** With the wrong power of Δ the exponent would change by 4. *Check.* The substitution was computed term by term: −Δu″−2(1−s)(r−M)u′+2su, which gives both the term 4s(r−M)∂_r and the change of the constant from −s to +s. A second check: a static quadrupole has Ψ₀ ≈ const and r⁴Ψ₄ ≈ r⁴, so u ≈ r⁴ and r⁰. These are the growth rates r^{s+|s|} in [M]. A third check: for a single shell at 𝔱 ≈ ϱ the bound gives ηϱ^{−2−ς}, as scaling requires. The constant in [M] must be linear in the data norm; the corollary there has this form by the closed graph theorem or by its proof.
3. **Section 3.2: does the exterior theorem give more than I use?** One could hope that control on C_{u₀} gives fast decay inside. *Check.* The incoming shells cross C_{u₀}; for a linear field in flat space, a shell at ϱ gives a field of size ηϱ^{−ς} at r ≈ ϱ, t ≈ ϱ, inside the future of B_{R₁}. The numerical table shows the same. So no theorem on the domain of dependence of the exterior can contain the needed smallness. *Second danger:* [Sh-1] is quoted for h = o(1), with a threshold for the size. For Kerr plus tail the size at radius R₁ is m₀/R₁+ηR₁^{−ς}, which is why R₁ must be large first.

*Other points.* The definition of 𝔛_T in 5.1 is a proposal; the correct norms (fluxes, frame) are part of the open problem. (R_ρ) may need extra weights. The passage from bounds on ℑ_k in one frame to the layer of [KS] was not checked.

---

## 8. Sources and limits

**Read as statements in the TeX sources:** [Sh-1] (definitions, main theorem, norms), [Sh-K] (both versions of the main theorem, norms, smallness constants; proved for s ∈ [4,6], extended to s > 3 in appendices), [Sh-2] (main theorem, table of decay classes), [S] (precise theorem, admissible layers, comparison with [H]), [KS] (Definition 3.4.2, main theorem, remark on ε₀²), [H] (remarks on weaker decay), [M] (both theorems, Cauchy corollary, form of the operator), [AHHV] (Theorem 1.1), [DHRT] (scheme on slabs, precise theorem), [MOT] (both obstruction-free theorems), Hintz 2408.06715 (main theorem). Proofs were not checked.
**Search:** three web queries for Kerr stability with slower tails and for quasilinear waves on Kerr with slow data. No theorem with smallness in a weight r^ς, ς ≤ 1, on Kerr was found. In [S] the exterior input is [Sh-K] with s = 4+2δ. [H] says about decay r^{−1} or slower: "we do not discuss weaker decay rates further here".
**Not used:** Bieri–Zipser, Lindblad–Rodnianski, Ionescu–Pausader, and Keir (flat background; [Sh-2] covers the needed range), and the original Caciotta–Nicolò theorem (s > 7; superseded by [Sh-K]).
**Project files read:** ESTABLISHED and SETTLING_SLOW in full; SLAB_CAUCHY Section 3; the lines on M6 in REVIEW_STRONG; the first sections of SCC_DENSITY and FULL_SCC_REDUCTION; in STRONG_REDUCTION and REVIEW_STRONG only the parts on M6°, (Set°), and (Set₂) (5.1, 5.3, 6; 4.2 to 4.4, 7.2).

**Proposed changes elsewhere (after a second reader).** SETTLING_SLOW 1.2, warning on the parameters: replace by Proposition 1. SETTLING_SLOW 4.1: replace (L_ς) by (L_ς⁰). ESTABLISHED 6.3: the linear curvature rate for tails r^{−ς} is uniform in the cut radius; the gap is nonlinear.
