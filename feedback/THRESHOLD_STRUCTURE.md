# Structure of the dispersal threshold in vacuum: adjacency, the critical order, and the first singular end (2027-01-02)

**Link to WCC/SCC:** the external papers give the boundary between visible and hidden singularities. `DISPERSAL_THRESHOLD.md` [DT] gives the existence of the boundary of dispersal. This report studies how these boundaries meet, how small a visible collapse can be in the scale-critical norm, and what a threshold solution looks like. All three are questions on weak cosmic censorship (WCC). There is no consequence for SCC.

**Correction note (2027-01-02, from `LEAN_PHASES.md`).** Corollary 2.1 is false as stated: a point of K always lies in the closure of the dispersal phase, so the covering hypothesis does not exclude the second case of Theorem 2 (b). Repair: assume that the closures of the preimages of the visible and the hidden phase cover K. No other statement depends on it. Theorems 1 and 2 build in Lean in abstract form (`lean/Phases`).

**Result:** does not close adjacency, and does not close the critical order. It closes the following parts (proved here, not reviewed, conditional on the external papers where marked).
1. *Adjacency.* Exactly one of two cases holds in the smooth topology (Theorem 1). Either the closures of dispersal and of the visible phase meet. Or there is a nonempty open third set, in which incomplete data are dense, and every path between the two phases crosses it. If the common points lie in countably many submanifolds of codimension ≥ 2, the third set exists in any case, and generic paths cross it.
2. *Two parameters.* In a square family the boundary of dispersal contains a continuum that joins opposite sides. If it borders both other phases, and no fourth kind of point occurs, a triple point exists (Theorem 2). In H^s, 1 ≤ s < 3/2, the phases do touch: the flat datum is a common limit of all three (Proposition 2.3).
3. *Order 3/2.* For a fixed solution, going to earlier slices does not make the norm small. The lower limit is at least half the norm of the incoming news in Ḣ^{1/2}(ℝ; L²(S²)) (Theorem 3). For a pulse of energy m and duration ℓ, the square of the news norm is at least 8π²m/ℓ (Theorem 4). A lower bound that is uniform over all visible solutions is open.
4. *Threshold solution.* The first advanced time c\* at which a singular end or a trapped observer appears is a lower semicontinuous function of the data (Theorem 5). It gives a clean division of the finite case and the infinite case, and the statement without a black region (Theorem 6).

**Implication:** a proof that a black hole phase always separates dispersal and visible collapse must produce an open set of singular data that are not in the closure of the visible phase. The construction of small visible collapse by early slices stops exactly at the critical order. A visible collapse with small critical norm needs incoming radiation that lasts much longer than its mass (in units G = c = 1).

**Verdict: good** for the structure theorems. **Neutral** for WCC and for the two main questions, which stay open.

One author (AI), one session, no second reader, no Lean.

Marks: **[P]** proved here. **[P, S]** proved here from a statement of the external papers. **[C]** cited. **[S]** read in the external papers (commit a2bbc6fd79, `build/main.tex`; papers I, II, V, VI of "Vacuum gravitational collapse"). Whether these statements have Lean proofs was not checked here. **[R]** from a campaign report. **[Inf]** inference.
Other reports: [HW] = HORIZON_WCC, [CR] = CRITICAL_REG, [LR] = LOW_REGULARITY_WCC, [OE] = ONE_EXIT, [RD] = RATE_DICHOTOMY.

---

## 1. Notation

- X_J, 𝓕, 𝓓 = int 𝓕, 𝓥, dilation D_σ, and ∂𝓓: as in [DT] Section 2. 𝓓 and 𝓥 are open and disjoint.
- 𝓗 = interior in X_J of the set of data with complete null infinity and a nonempty black region.
- ρ, {ρ ≤ c}, F, E_c, (EX), (R): as in [HW] Section 1 and 4.2. "Compact trace" means that ρ is bounded on the curve.
- cl = closure in X_J unless stated. A *path* is a continuous map from [0,1].

---

## 2. Adjacency

### 2.1 The alternative

> **Theorem 1 [P].** *Let 𝓓 and 𝓥 meet one path component of X_J ([DT] Theorem 1). Put 𝓖 = X_J∖(cl 𝓓 ∪ cl 𝓥). Exactly one holds:*
> - *(A) cl 𝓓 ∩ cl 𝓥 ≠ ∅. Then the common points lie in ∂𝓓∩∂𝓥;*
> - *(B) cl 𝓓 ∩ cl 𝓥 = ∅. Then 𝓖 is a nonempty open set, and on every path from 𝓓 to 𝓥 there is a nonempty open interval of parameters with data in 𝓖.*
>
> *In both cases future incomplete data are dense in 𝓖.*
> *Moreover, let cl 𝓓 ∩ cl 𝓥 lie in a countable union of C¹ submanifolds of codimension ≥ 2. Then 𝓖 ≠ ∅, and there are paths from 𝓓 to 𝓥 that avoid these submanifolds. Each of them has an open interval of parameters in 𝓖.*

*Proof.*
1. A common point is not in 𝓓, because 𝓓 is open and disjoint from 𝓥. It is not in 𝓥 for the same reason. So it is in ∂𝓓∩∂𝓥.
2. Let γ be a path from 𝓓 to 𝓥 that contains no common point. Put t₂ = min{t : γ(t) ∈ cl 𝓥} and t₁ = max{t ≤ t₂ : γ(t) ∈ cl 𝓓}. Both exist since the sets are closed and γ(0) ∈ 𝓓. γ(t₂) is not a common point, so t₁ < t₂. On (t₁,t₂) the path is in 𝓖.
3. Under (B) every path is of this type.
4. 𝓖 is open and disjoint from 𝓓 = int 𝓕. So no open subset of 𝓖 lies in 𝓕. So X_J∖𝓕 is dense in 𝓖.
5. Last part: [DT] Theorem 2 (c), steps 1 to 5, gives paths from 𝓓 to 𝓥 that avoid a countable union of C¹ submanifolds of codimension ≥ 2. Use step 2. ∎

**What this says.**
- "A third phase always lies between" is equivalent to (B). It is then an open set of data, and not only a wall.
- In (B) the third phase cannot consist of complete solutions with unusual late behavior. Incompleteness is dense in it.
- So generic adjacency needs a contact set that is too large for codimension 2. A single triple line of codimension 2 is not enough.
- *Limit.* Density of incomplete data does not give hidden singularities. Let 𝓥 be replaced by the interior of all data with a finite last Bondi time. Then the data of 𝓖 with a finite last Bondi time have empty interior. Two sets with empty interior can still cover 𝓖. So "𝓖 contains black holes" is not proved.

### 2.2 Two parameters

> **Theorem 2 [P; plane topology C].** *Let Q = [0,1]² and let p: Q → X_J be continuous. Let the left side map into 𝓓, and let the right side not meet p⁻¹(𝓓). Let U be the component of p⁻¹(𝓓) that contains the left side. Then:*
> - *(a) one connected component K of the boundary of U in Q meets the bottom side and the top side, and p(K) ⊂ ∂𝓓;*
> - *(b) let K meet both cl p⁻¹(𝓥) and cl p⁻¹(𝓗). Then K contains a point of cl p⁻¹(𝓥)∩cl p⁻¹(𝓗), or a point with a neighborhood in Q that does not meet p⁻¹(𝓥∪𝓗);*
> - *(c) in the first case of (b) the image point is in cl 𝓓∩cl 𝓥∩cl 𝓗. It is a triple point, and alternative (A) of Theorem 1 holds.*

*Proof.*
1. Let ∂U be the boundary of U in Q. It is compact and does not meet p⁻¹(𝓓): a boundary point in p⁻¹(𝓓) would be in the open component U.
2. Suppose that no component of ∂U meets both top and bottom. Then ∂U is a disjoint union of closed sets F₁, F₂ with F₁ disjoint from the top and F₂ disjoint from the bottom. By the separation theorem for the square (Newman, Chapter V) [C, not opened] there is a path from the left side to the right side that avoids ∂U. It starts in U and ends outside. This is a contradiction.
3. p(K) ⊂ cl 𝓓∖𝓓 = ∂𝓓.
4. If each point of K is in P₁ = cl p⁻¹(𝓥) or in P₂ = cl p⁻¹(𝓗), then K is the union of two nonempty closed sets K∩P₁ and K∩P₂. K is connected, so they meet. ∎

**Corollary 2.1 [P].** *Suppose that the closures of 𝓓, 𝓥, and 𝓗 cover p(Q), and that p⁻¹ commutes with closure for 𝓥 and 𝓗. Suppose that the first exit from 𝓓 along the bottom side is a contact with 𝓥, that the one along the top side is a contact with 𝓗, and that both lie on K. Then there is a triple point.*

So a triple point follows from two one-parameter facts. It does not follow from the thresholds B < C alone, as the next item shows.

### 2.3 What is known for the families of the external papers

**Right edge.** On each segment of VI, Theorem 19.1, the phases are, in the order of b: visible without black region (b ≤ B), visible with a black region (B < b < C), contact (b = C), hidden (b > C) [S: VI, Theorem A, lines 224 to 285].

**Statement on this edge [P, S].** No point of it is in cl 𝓓, for b ≠ B, C. Each strict phase is open in X_J [S: VI, Corollary 19.2, by CORRECTED_WCC_STATEMENTS 1.4], and all its members are future incomplete. So it does not meet 𝓓. For b > C the distance from 𝓓 also follows from trapped spheres ([DT] Section 6). The thresholds themselves:
- *b = B:* there are no weakly trapped surfaces in a neighborhood of birth, and every timelike geodesic is incomplete for b ≤ B and just above B [S: VI, Theorem 19.37 and the end of its use in the proof of 19.1]. The proof in VI states persistence "in the Cauchy topology at a birth solution". If the incompleteness statement is included, then b = B is not in cl 𝓓. I read this as the meaning of "the stronger geodesic assertions have the same persistence by the strict edge condition". [S; my reading]
- *b = C:* not decided here. The emitters have the same core [S], and the core is stable ([RD] 1.4). So I expect that b = C is not in cl 𝓓 either. [Inf]

**So dispersal does not touch this edge off the two thresholds.** At b = B the same holds under my reading above. At b = C it is expected only.

**A square that contains all phases.** For news 𝒩 ∈ 𝒫 and the pulse b_p of VI, Theorem 16.1, put
  𝒩_{a,μ}(v,n) = a𝒩(v,n)+μ b_p(v/L,n), 0 ≤ a, μ ≤ 1.

| corner | phase | mark |
|---|---|---|
| a = 0, μ = 0 | flat, in 𝓓 if (E) of [DT] Section 7 holds near zero news | [Inf] |
| a = 1, μ = 0 | visible | [S: VI, Theorem 11.2] |
| a = 1, μ = 1 | hidden, rotating Kerr exterior | [S: VI, Theorem 16.1] |
| a = 0, μ = 1 | the pulse alone; hidden expected, since 𝒩 has small mass in units of L | [Inf] |

**Proposition 2.2 [P, conditional on (E) for the square, continuity of the data in (a,μ), and the two [Inf] corners].** *∂𝓓 contains a continuum in the square that separates the corner (0,0) from the two sides {a = 1} and {μ = 1}, if these sides do not meet 𝓓. It joins the axis μ = 0 to the axis a = 0. On it there is a triple point, or a threshold datum with a neighborhood in the square without data of 𝓥∪𝓗, or this continuum borders at most one of 𝓥 and 𝓗.*
*Proof.* Theorem 2, with the corner blown up to a side. ∎

- *Expected picture for L → ∞ [Inf].* The first collapse ends before the pulse arrives. So the two thresholds should become almost independent: a = a\* and μ = μ\*. Then the region a > a\*, μ < μ\* is visible, and all data with μ > μ\* are hidden. The corner (a\*,μ\*) is a triple point, if the exit at a\* on μ = 0 leads directly into the visible phase. So the delayed pulse does not help to decide adjacency. It transfers the question to the single line a ↦ a𝒩.
- *A trivial square gives nothing.* Take the path of [DT] Theorem 1 to one visible datum, followed by the b-segment. This is a square whose image is one-dimensional. Its top path meets 𝓥 before 𝓗. So three open phases on one edge do not imply a triple point.

### 2.4 Low differentiability: the phases touch

> **Proposition 2.3 [P, S].** *Let 1 ≤ s < 3/2 and ½ < a < 1. In the norm H^s_{−a}×H^{s−1}_{−a−1} the flat datum (δ,0) is a limit of data in 𝓓, of data in 𝓥, and of data in 𝓗 (for 𝓗: the smooth data of VI, Theorem 16.1, in the class 𝒟).*

*Proof.* Let d = (h,k) be smooth data with h−δ = O(1/r), k = O(1/r²), and all scaled derivatives. D_σd has the homogeneous norm σ^{s−3/2}‖d‖ of order s on a ball. Its lower-order part on the unit ball is O(σ^{−1}), because of the 1/r tail. For r ≥ 1 it has scaled size O(1/(σr)), and a < 1 makes the weighted sum O(1/σ). So D_σd → (δ,0) as σ → ∞. Each phase is invariant under D_σ. Small Corvino data give 𝓓 ([DT] Section 2). ∎

- So the answer to "do dispersal and visible collapse touch?" depends on the topology. It is yes below order 3/2.
- This proof needs only dilations. It is simpler than [DT] Lemma 3.1, which also covers W^{1,q}×L^q with q > 3.
- By [LR] Theorem 3, data with strictly trapped spheres are dense for s < 3/2 [R]. So 𝓓 has empty interior there, and "phase" has no meaning at these orders. The question is meaningful from order 3/2 on.

### 2.5 What would decide the question
1. *For (A):* one visible end with exactly one growing mode modulo sliding directions, such that one sign of the mode gives dispersal. None is known.
2. *For (B):* an open neighborhood of ∂𝓥 without dispersing data. A sufficient condition is that each limit of data in 𝓥 has a stable singular core. Cores lose stability at the edge of a basin. So this is not available.

---

## 3. The critical order s = 3/2

### 3.1 The quantity
For news 𝒩(v,ω) put
  𝒬(𝒩) = ∫_{S²}‖𝒩(·,ω)‖²_{Ḣ^{1/2}(ℝ)}dω, ‖g‖²_{Ḣ^{1/2}} = (2π)^{−1}∫|ξ||ĝ(ξ)|²dξ.

**Invariance [P].** 𝒬 does not change under 𝒩(v) ↦ 𝒩(σv), under rotations, or under v ↦ v+α(ω) (supertranslations).
Under a boost with frequency factor K(ω) the news gets the factor K², v the factor K^{−1}, and dω the factor K^{−2}. So 𝒬 becomes ∫K²‖𝒩(ω)‖²_{Ḣ^{1/2}}dω. This is a quadratic form S(t,t) in the unit timelike vector t of the new frame. For 𝒩 ≠ 0 it tends to ∞ for infinite boosts, because ∫(1−ω·e)²‖𝒩(ω)‖²dω has a positive minimum over unit vectors e. So 𝒬 has a positive minimum over all frames. *Check of the factor:* the energy flux law requires |𝒩|²dv dω to transform with one factor K, and K⁴·K^{−1}·K^{−2} = K. ∎

### 3.2 Earlier slices do not help

> **Theorem 3 [P, S: II, Proposition 15.2].** *Let d₁ ∈ X have a smooth regular past leg with incoming news 𝒩 and rest mass m > 0. Let S_T be the slices of [DT] Lemma 3.1, T → ∞, with second fundamental forms k_T, in the coordinates given there. Then for every choice of dilations σ_T*
>   *liminf_{T→∞} ‖D_{σ_T}k_T‖²_{Ḣ^{1/2}(ℝ³)} ≥ ¼𝒬(𝒩) > 0.*

*Proof.*
1. Ḣ^{1/2} of k is invariant under dilations. So take y = x/T.
2. In the Bondi coordinates of II, Proposition 15.2 (1), the tangential trace-free part of the metric perturbation is C(u,ω)/r+O(r^{−2}) for u in compact sets, and the same holds for u-derivatives. This uses the smooth conformal boundary of a regular leg. The news is the derivative of C, up to the time orientation. The remaining terms of k, from lapse and shift, are O(r^{−2}) there, or are not tangential and trace-free.
3. So the scaled field f_T(y) = Tk_T(Ty), at y = (1−u/T)ω, has tangential trace-free part converging to ½𝒩(u,ω), locally uniformly.
4. ‖f‖²_{Ḣ^{1/2}(ℝ³)} = c₃∫∫|f(y)−f(y′)|²|y−y′|^{−4}dy dy′. Restrict to y = (1−u/T)ω, y′ = (1−u′/T)ω′, with |u|, |u′| ≤ M and ω′−ω = ζ/T, |ζ| ≤ R. Then dy dy′|y−y′|^{−4} → du dω du′d²ζ (|u−u′|²+|ζ|²)^{−2}.
5. By Fatou's lemma the lower limit is at least c₃∫∫∫|½𝒩(u,ω)−½𝒩(u′,ω)|²∫_{|ζ|≤R}(|u−u′|²+|ζ|²)^{−2}d²ζ. Let R, M → ∞. The inner integral tends to π|u−u′|^{−2}. The result is a multiple of 𝒬(½𝒩). The multiple is 1: for a smooth profile with compact support the field φ(T(1−|y|),ω) has normal frequency Tξ and volume element du/T, so its Ḣ^{1/2} norm converges to that of φ in Ḣ^{1/2}(ℝ;L²).
6. 𝒬 > 0: the energy at a regular i⁻ is zero, and the end has mass m > 0. So ∫|𝒩|² ≠ 0 by the flux law [S: I, Theorem B, line 348]. ∎

**Consequence.** [DT] Lemma 3.1 gives smallness for s < 3/2 by going to the past. At s = 3/2 this method has the exact floor ¼𝒬(𝒩). The energy of the wave spreads, but its critical norm does not.

### 3.3 Pulses: energy and duration

> **Theorem 4 [P; flux law S].** *Let the news be a pulse. In the direction ω let 𝒩(·,ω) have support in an interval of length ℓ(ω), and let I(ω) = ⅛∫|𝒩(v,ω)|²dv. Then*
>   *𝒬(𝒩) ≥ 2π∫_{S²}I(ω)/ℓ(ω)dω.*
> *In particular, if ℓ(ω) ≤ ℓ and the incoming energy is E = (4π)^{−1}∫I dω, then 𝒬(𝒩) ≥ 8π²E/ℓ ≥ 8π²m/ℓ, m = the rest mass.*

*Proof.* Let g have support in an interval of length ℓ. Then |ĝ|² ≤ ℓ‖g‖²_{L²}. So frequencies |ξ| < Ξ carry at most (Ξℓ/π)‖g‖² of the L² norm squared. For Ξ = π/(2ℓ) this is one half. So ‖g‖²_{Ḣ^{1/2}} ≥ ½Ξ‖g‖² = (π/4ℓ)‖g‖². Use this for each ω, with ∫|𝒩|²dv = 8I. Energy is at least rest mass. ∎

*Numerical check:* for g = sin(πkx) on [0,1] the quotient is 2.43 (k = 1) and 5.67 (k = 2). The bound is 0.785.

**Consequences.**
- A sequence of visible pulse solutions with 𝒬 → 0 must have m/ℓ → 0 [P]. The radiation must last much longer than the light-crossing time of its mass. Long, weak, and multi-scale pulses are the only possible arrangement.
- *Positive bound in each basin [P, S].* 𝒬 is continuous on Schwartz news. So 𝒬 ≥ ½𝒬(𝒩_\*) near the reference 𝒩_\* of VI, Theorem 11.2. The bound depends on the basin. The papers give infinitely many basins (one or more for each j).
- *High carrier frequency makes 𝒬 larger.* News of frequency ≥ Ω has 𝒬 ≥ Ω·32πE. The external construction uses high-frequency waves [S: through RD 4.2]. I did not compute 𝒬 for it.

### 3.4 Can logarithmic sums make the norm small?

| attempt | outcome |
|---|---|
| news equal to a constant on a long interval, with logarithmic cutoff. This has 𝒬 ~ 1/log L, since points have zero capacity in Ḣ^{1/2}(ℝ) | The flux is large, but curvature is not. The curvature is a derivative of the news, and it is O(1/log) at each scale. In linear theory slowly varying news of degree ≥ 2 gives almost no field near the center. No collapse is indicated [Inf] |
| energy in a cap of opening θ, amplitude A, thickness δ. Here 𝒬 ~ A²θ² | Collapse needs radius R ~ A²δθ² ≥ cδ. So 𝒬 ≥ c. Concentration in angle gives no gain [Inf, scaling] |
| many scales, each of critical size ε, number of scales n | 𝒬 ~ nε². In the known self-similar cases the blueshift needs nε² ≥ c ([CR] 4.2 proved or numerical in the scalar model, 4.3 formal in vacuum) [R]. So the square sum does not become small |
| boost to a better frame | 𝒬 has a positive minimum over frames (3.1) |
| trapped surface already in the slice | excluded for small B^{3/2}_{2,1} data: Luk–Moschidis, arXiv:2204.09855 [C, abstract]. For H^{3/2} the question is discussed there |

No arrangement with small 𝒬 was found. No uniform lower bound was proved. **The case s = 3/2 is open.**

### 3.5 The conjecture

> **Conjecture (critical dispersal).** *There is ε₀ > 0 with these properties.*
> - *(news form) Each compact pulse with 𝒬(𝒩) < ε₀ has a universal retarded solution that is future complete, and its data are in 𝓓.*
> - *(data form) Each datum in X with inf ‖(h−δ,k)‖_{Ḣ^{3/2}×Ḣ^{1/2}} < ε₀ is in 𝓓. The infimum is over asymptotically Euclidean global coordinates in which |h−δ| ≤ 1/10.*

The news form contains statement (E) of [DT] as its existence part. 𝒬 needs no spatial gauge, and it is supertranslation invariant. So the news form is the better statement.

**What it gives [P, conditional].** If it holds, 𝒬 ≥ ε₀ for each visible pulse, for each hidden pulse, and for each threshold pulse. On a line λ𝒩₁ this gives λ\* ≥ (ε₀/𝒬(𝒩₁))^{1/2}. This is the scale-invariant lower bound that [DT] Section 7 asks for.

**Relation to known theorems.**

| theorem | hypothesis | comparison with the conjecture |
|---|---|---|
| Klainerman–Rodnianski–Szeftel, arXiv:1204.1767 [C, abstract] | L² norm of curvature, lower bound on volume radius. Time of existence depends on these only | order 2, above the critical order by ½. It gives a time of order ‖R‖^{−2}_{L²} and no global statement. The abstract says that it is "not optimal with respect to the standard scaling" and "critical with respect to its causal geometry". So the conjecture needs control below the order at which light cones are known to be regular |
| An–Luk, arXiv:1409.6270 [C, abstract; hypotheses through CR 3.2] | data "large merely in a scaling-critical norm" give a trapped surface. Parameter a ≥ Cb₀², δ → 0 | 𝒬-type size ~ a, which is large [R: CR 3.2]. So it is consistent, and it shows that no *bound* in the critical norm suffices. L³ of (∂h,k) tends to 0 there, so L³ cannot replace Ḣ^{1/2} |
| Shen–Wan, arXiv:2611.34283 [R: CR 1.2] | spherical scalar field, small Ḣ^{1/2} norm | the exact analog is true in this model |
| small-data theorems in weighted norms | more derivatives and weights | contained in the conjecture only as regards the conclusion "complete" |

**Possible failure.** Quasilinear wave equations can be ill-posed at low order without blowup of smooth solutions. The conjecture concerns smooth data only, and it does not assert well-posedness in H^{3/2}.

---

## 4. The threshold solution

### 4.1 The first advanced time of a singular end

Fix B_c ⊂ ℝ³ as coordinate balls. For a datum d put
  **c\*(d) = sup{c > 0 : {ρ ≤ c} is compact in M_d} ∈ (0,∞].**

> **Theorem 5 [P].**
> - *(a) c\*(d) < ∞ if and only if some future inextendible causal curve has compact trace. If c\* < ∞, there is such a curve with ρ ≤ c\*, and there is none with sup ρ < c\*. So a first end exists at the advanced time c\*.*
> - *(b) c\* is lower semicontinuous on X_J. So {c\* > c} is open for each c, and {c\* = ∞} is a G_δ set.*
> - *(c) c\*(d) = ∞ if d has a regular future leg.*
> - *(d) c\*(D_σd) = c\*(d)/σ.*

*Proof of (a).* If {ρ ≤ c} is compact, no future inextendible causal curve stays in it. Let {ρ ≤ c} be noncompact for every c > c\*. Take c_n ↓ c\* and points without accumulation in {ρ ≤ c_n}, and join them to Σ by causal curves. They start in a fixed compact ball. A limit curve is future inextendible, and ρ ≤ c\* on it by continuity ([HW] Lemma 2.1, step 2). Also c\* > 0, since a small ball has a compact {ρ ≤ c} by local existence.

*Proof of (b).* Let c < c₁ < c\*(d). K = {ρ ≤ c₁} is compact.
1. Choose a compact neighborhood K′ of K in J⁺(Σ), so that K ⊂ P := I⁻(K′)∪I⁻(Σ). Enlarge Σ slightly to the past to make this an open past set.
2. Σ′ = ∂P is achronal. It agrees with Σ outside a compact set. Each inextendible causal curve crosses it: the curve starts in I⁻(Σ), and it leaves the compact set J⁻(K′)∩J⁺(Σ). So Σ′ is a topological Cauchy hypersurface. It does not meet K, except on Σ outside B̄_{c₁}, because K ⊂ P and P is open.
3. So ρ > c₁ on Σ′ where Σ′ ≠ Σ. Where Σ′ = Σ, ρ is at least the radius, and this region lies outside a ball B_L with L > c₁.
4. The slab between Σ and Σ′ over B̄_L is compact. By Cauchy stability nearby data d′ have a development that contains a nearby slab. ρ changes little on it. So ρ > c on the corresponding Σ′.
5. ρ does not decrease to the future. So {ρ ≤ c} for d′ lies in the compact slab. Hence c\*(d′) ≥ c. ∎

*Proof of (c).* Let p_n leave every compact set to the future. In the conformal closure a subsequence tends to 𝓘⁺, to i⁺, or to spatial infinity. In each case I⁻(p_n) finally contains points of Σ of any given radius. For i⁺ this uses I⁻(i⁺) ⊃ Σ, and that I⁻ of a point is open. So ρ(p_n) → ∞, and {ρ ≤ c} is compact. (d) is clear. ∎

*Reading.* "End" includes complete causal curves with compact trace, for example observers inside a black hole region that stay there for infinite time. If the curve is incomplete, it is a singular end.

### 4.2 Finite time and infinite time along a path

> **Theorem 6 [P, S].** *Let d_λ be a path with c\*(d₀) = ∞ and c\*(d₁) < ∞. Put λ_c = inf{λ : c\*(d_λ) < ∞}. Exactly one holds:*
> - *(infinite time) c\*(d_{λ_c}) = ∞. Then c\*(d_λ) → ∞ as λ → λ_c. The first ends appear at later and later advanced times;*
> - *(finite time) c\*(d_{λ_c}) < ∞. If λ_c > 0, then c\* jumps from ∞ to a finite value at λ_c.*
>
> *In the finite case put d\* = d_{λ_c} and let Γ be a future inextendible causal curve with ρ ≤ c\*(d\*). Then:*
> 1. *for every c < c\* the region {ρ ≤ c} is compact. So Γ is a first end: no end has a smaller advanced time;*
> 2. *if F = ∅, all of J⁺(Σ) lies in the past of null infinity. So Γ is entirely visible, and (EX) fails;*
> 3. *if F = ∅ and 𝓘⁺ is complete, first arrivals from points on Γ tend to infinite Bondi time, uniformly over the sky (under the hypotheses of [HW] Theorem 7.1);*
> 4. *if F ≠ ∅, then Γ finally enters int F, or it is a limit of visible points. If d\* ∈ ∂𝓓, no closed strictly trapped surface lies in F.*

*Proof.* The division is Theorem 5 (b): at a point with c\* = ∞ lower semicontinuity gives c\* → ∞. λ_c is a limit of parameters with c\* < ∞, or it has this property itself. Since c\*(d₀) = ∞, λ_c = 0 is possible only in the first case. Item 1 is Theorem 5 (a). Item 2: F = J⁺(Σ)∖I⁻(𝓘⁺). Curves with compact trace must enter int F under (EX), and int F = ∅. Item 3 is [HW] Theorem 7.1. Item 4: if Γ never enters int F, it stays in E_c, whose points are visible or on ∂F. The last statement is [DT] Theorem 3 (a). ∎

*Use on the path of [DT] Theorem 1.* d₀ is small Corvino data, with a regular future leg, so c\*(d₀) = ∞. The end d₁ ∈ 𝓥 has c\* < ∞, if an incomplete emitter lies in the domain of dependence of a ball. The collapse theorem uses data on a ball only [S: V, Theorem `thm:local`, by RD 1.4]. So Theorem 6 applies. [Inf for this last step]

**The statement without a black region.** [HW] Corollary 5.4 assumes F ≠ ∅. The form for F = ∅ is:

> **Corollary 4.1 [P, from HW Theorem 5.1].** *Let d ∈ X_R (Kerr outside a ball) have F = ∅, and let the far-zone condition (R) hold.*
> - *If c\*(d) = ∞, then 𝓘⁺ is complete in every direction, also if M has incomplete geodesics.*
> - *If 𝓘⁺ is incomplete in some direction, then c\*(d) < ∞, and there is a first end Γ, which is entirely visible.*

*Proof.* For F = ∅, (EX) says that no future inextendible causal curve has compact trace. This is c\* = ∞. [HW] Theorem 5.1 permits F = ∅. ∎

**Caution.** "No trapped surface" does not imply "no black region". For b slightly above B the external solutions have a black region and no weakly trapped surface [S: VI, Theorem A]. So for a threshold datum F = ∅ is a hypothesis, and not a consequence of [DT] Theorem 3 (a).

### 4.3 The complete case

> **Proposition 4.2 [P, S where marked].** *Let d\* ∈ ∂𝓓 be future timelike and null complete.*
> - *(a) Let d_n → d\* be future incomplete data. For each compact set 𝒞 of initial points and causal directions, normalized on Σ, the affine lifetimes of incomplete geodesics of d_n with initial data in 𝒞 tend to ∞, uniformly.*
> - *(b) M\* has no regular i⁺ [S, by DT Theorem 3 (b), exact Schwarzschild end].*
> - *(c) M\* does not converge to a subextremal Kerr solution in C¹ on a late region that extends a fixed distance inside the horizon.*
> - *(d) M\* does not converge, locally smoothly along a complete timelike curve and its time translates, to a stationary solution that is geodesically complete and not flat.*

*Proof.* (a) Geodesics of M\* with data in 𝒞 exist up to each affine length L, and they sweep out a compact set. Cauchy stability gives length ≥ L for large n. (c) Spheres slightly inside a subextremal horizon are strictly trapped. Strict trapping is open in C¹. This contradicts [DT] Theorem 3 (a). (d) A geodesically complete stationary vacuum solution is flat (Lichnerowicz; Anderson) [C, not opened]. ∎

**So these late behaviors remain [Inf: this is a list of known types, and not a classification].**
1. *Extremal Kerr exterior.* It has no strictly trapped surface. In charged collisionless matter an extremal black hole does occur at the threshold (Kehle–Unger, arXiv:2402.10190, abstract) [C]. In vacuum this is open.
2. *A nonstationary solution that does not settle.* None is known.
3. *Local decay to flat space without a regular vertex*, for example decay that is too slow.
4. *Trapping of energy on finer and finer scales*, with c\* = ∞.

### 4.4 Growing modes

Let a threshold development converge, after rescaling in the finite case, to a model with N growing modes modulo gauge. Let m be the number of Killing directions that move the singular point ([OE] Section 0) [R].

> **Proposition 4.3 [P].** *Let the data attracted to a model contain a neighborhood of d\*, and let all these data be future complete, or all be future incomplete. Then d\* ∉ ∂𝓓.*
> *Proof.* In the first case d\* ∈ int 𝓕 = 𝓓. In the second case d\* has a neighborhood without points of 𝓓. ∎

- So a model with an open basin and one fixed outcome is excluded. This is the case N = 0.
- **The correct count is N−m, and not N.** Killing directions can compensate growing modes by a shift of the singular point ([OE] 0.1 and 0.4). The expected codimension of the attracted data is N−m. So the generic threshold model should have **N−m = 1**. [Inf; it needs a stable manifold theorem, which is open in vacuum]
- If N−m ≥ 2, and the attracted data form C¹ submanifolds of this codimension, [DT] Corollary 9.1 says that generic paths avoid them. [P, conditional]

**Which criteria of the campaign apply?**

| criterion | finite case, homothetic or echoing limit | complete case |
|---|---|---|
| exit theorem, [OE] Theorem 1 (N > m) | applies, given its hypotheses (regular center, (H1) to (H3)). It shows that the data with this end are meagre. It is consistent with ∂𝓓, which has empty interior. It does not say that an exit is dispersal | does not apply: it is a theorem on vertices |
| cone and domination criteria ([RD] 3.2) | proved in the scalar model only. In vacuum the forms are not reviewed | do not apply |
| [RD] Proposition 1: quotient rate < 1 excludes the criteria | applies to the stable limits in 𝓥, and these are never threshold data | – |
| trapped surfaces | a limit whose rescaled model contains a closed strictly trapped surface is excluded, by openness and [DT] Theorem 3 (a) [P] | same |

The last row restricts the candidates: every homothetic model that is hidden by closed strictly trapped surfaces in the region of convergence is excluded.

---

## 5. Search for counterexamples

| statement | attack | outcome |
|---|---|---|
| Theorem 1 | a toy plane with three sectors that meet at a point | (A) holds, and the contact can have codimension 2. Then generic paths cross the third sector, as the last part says |
| Theorem 1 | a toy with one wall between the two phases | (A) holds with codimension 1, and 𝓖 may be empty. So neither case can be excluded by topology alone |
| Theorem 1 | the third set contains only complete data | excluded by 𝓓 = int 𝓕 |
| Theorem 2 (a) | dispersing islands beyond the first boundary | permitted. Only the component U is used |
| Theorem 2 (b) | degenerate square (2.3) | K does not border 𝓗. The hypothesis fails, as it should |
| Theorem 2 (c) | closure in Q against closure in X_J | closure in Q implies closure in X_J, by continuity. The converse can fail. Corollary 2.1 states it as a hypothesis |
| 2.3, edge | b = B is a limit of dispersing data | excluded only under my reading of the persistence statement in VI |
| Proposition 2.3 | s = 3/2 | the homogeneous norm is invariant, and the proof stops |
| Theorem 3 | other slices, for example boosted or curved ones, have a smaller norm | not excluded. The theorem covers the slices of [DT] Lemma 3.1. For boosts see 3.1 |
| Theorem 3 | coordinates remove the radiative part | k is a tensor, and the coordinates are fixed in the statement. An infimum over coordinates is not claimed |
| Theorem 3 | wrong constant ¼ | only positivity is used later |
| Theorem 4 | long constant news with small 𝒬 | consistent: E/ℓ is then small after logarithmic tails are included, or the support is long |
| Theorem 4 | news without compact support | not covered. Pulses are dense in the news sets [S: VI, Theorem 11.2] |
| conjecture in 3.5 | four constructions in 3.4 | none gives small 𝒬 with collapse |
| Theorem 5 (b) | upper semicontinuity | false: c\* jumps down from ∞ in the finite case. Only the lower statement is claimed |
| Theorem 5 (b) | change of the data near infinity | harmless: Σ′ = Σ there, and ρ is at least the radius |
| Theorem 5 (c) | 𝓓 without a regular vertex | not covered. c\* = ∞ is not claimed on all of 𝓓 |
| Theorem 6, item 2 | black region without trapped surfaces | real possibility. F = ∅ is a hypothesis |
| Proposition 4.2 (c) | convergence only up to the horizon | not covered, and stated |
| Proposition 4.2 (d) | periodic vacuum solutions | not covered. They belong to item 2 of the list |
| "N = 1" as the generic count | Killing directions | the count is wrong for m ≥ 1. Corrected to N−m |

**No counterexample found** to the statements in their final form.

---

## 6. Weak points for a referee
1. Theorem 1 is elementary. Its content is the use of [DT] Theorem 2 (c) and the definition 𝓓 = int 𝓕. It does not decide between (A) and (B).
2. Theorem 3, step 2, uses the expansion in 1/r at past null infinity with derivatives in u. II, Proposition 15.2 states bounds. The expansion comes from the definition of a regular leg, and I did not read that definition line by line.
3. Theorem 5 (b) uses a topological Cauchy hypersurface and Cauchy stability in X_J, which has high order J. The step with Σ enlarged to the past is only described.
4. Theorem 2 depends on a cited theorem of plane topology that was not opened.
5. Section 2.3 uses VI, Corollary 19.2 in X_J. The corollary is stated for the topology "at the data supplied". The two topologies were not compared.
6. The heuristics in 3.4 are scaling arguments.

**Novelty.** Five arXiv queries were made (scale-critical vacuum, threshold of dispersion, trapped surfaces in Besov classes, extremal critical collapse, codimension-one thresholds). No statement like Theorems 1, 3, 4, 5, or 6 was found. This is a weak search, and no novelty claim is made. A first version of Section 3 contained a proof that small B^{3/2}_{2,1} data have no trapped surface. This is the theorem of Luk and Moschidis, and it was removed.

## 7. Next steps, in order of value
1. Statement (E) of [DT], with the bound 𝒬 as the measure of size. It would make the square of Section 2.3 rigorous.
2. The conjecture 3.5 for news in one dyadic frequency band, where 𝒬 is equivalent to Ω·E. This is a large-time problem with one frequency, and it is the simplest case that is not known to me.
3. Exclude the infinite-time case of Theorem 6 on one explicit path, by an upper bound of c\* near λ_c.
4. A threshold model with N−m = 1 and dispersal on one side. It would prove (A) of Theorem 1 near this model, if the other side is visible.

Downloads were kept outside the repository, were not executed, and are deleted.
