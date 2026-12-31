# Top-down proofs of weak and strong censorship, third version (2026-12-31)

One author (AI), no second reader. This file is a consolidation. It replaces TOP_DOWN_2.md where it states a change; every line of TOP_DOWN_2 that is not named here stays valid.
Vacuum, Λ = 0, 3+1 dimensions, smooth data, no symmetry, unless a line says otherwise.

**Neither conjecture is proved.**

Marks as in TOP_DOWN_2: [PUB], [PRE] unrefereed preprint, [REV file; review] read by one AI referee, [PROJ file] one author, [OUT], [HERE] new in this file and not reviewed, [NUM], [HEUR], [ASSUMED]. "Reviewed" never means refereed by a human expert.
Short names: [TD2] TOP_DOWN_2, [RTL] REVIEW_TWO_LINKS, [Mar] MARGIN, [Unc] UNCERTAINTY, [SI] SHEAR_INEQUALITY, [ST] STRAIN_TRAP, [Ext] EXTERIOR, [CM] CENTER_MASS, [CH] CONE_HIDDEN, [Bif] BIFURCATION, [RBif] REVIEW_BIFURCATION, [Comb] COMBINE, [Eps] EPS_REGULARITY, [Red] FULL_WCC_REDUCTION.

## 0. Result in short

1. **Reductions.** (a) M3 is not needed if M2 is replaced by one stronger estimate (C_σ), which is stated on sequences of slices ("towers") without a gauge (2.2, new, not reviewed). (b) M1 is weakened to M1′: visibility from infinity is not required (2.4). (c) M4 is narrowed to limit sets without any hidden germ (2.3). (d) M7 and M8 are weakened; M3 (a) is weakened by M3A.
2. **Weak censorship in three lines** (2.5): generic singular ends are enclosed by trapped regions (Theorem L), and then null infinity is not lost (M1′).
3. **Count** (2.9): weak 3, strong class X 6, both 7, *if Section 2.2 holds*; otherwise 4, 7, 8 as before.
4. **One open problem** (3.1): a stable limit set of vacuum data contains a hidden germ.
5. Near two-ended Kerr the inner horizon is closed as a whole, conditional on one preprint and one outline (5.1.14).


---

## 1. Changes since version 2

### 1.1 Weak-censorship chain and lemmas M1 to M4

| item in [TD2] | old status | new status | source |
|---|---|---|---|
| T-W step 10, COMBINE Theorem 2 | [PROJ], "gauge continuity not verified" | the abstract theorem is reviewed; its setting was an unlisted assumption | [RTL] 3 |
| M3 | parts (a), (b), (c) | **part (d) must be added:** (i) the end points of different data lie in one compact metric space; (ii) (y,q) ↦ rescaled germ at depth s₀ is continuous on the graph of Γ, in one gauge. Section 2.2 removes (d) again, at a stated price | [RTL] 3 |
| T-W step 6 | from M2 | from M2 and M3 (c), (d); "one bound" includes the scale from which it holds (countable union over s₀ = 1/i) | [RTL] 3 |
| M2, wording | normalized energy on a **maximal** foliation with lapse ≥ c₀ | **defective.** In a nonflat Kasner solution a maximal slice has no interior local minimum of t, so it cannot stay at a fixed distance from the singularity. Corrected wording in 1.2 | [Mar] 1.5 (local statement proved; not reviewed) |
| T-W step 9, "openness of trapping" | C¹ openness, but the state space has the weak H² topology | outer trapped balls persist under **weak** H²×H¹ convergence, if the surface may move. One hidden germ in the limit set is sufficient | [PROJ Mar Theorems 1, 2], under hypothesis (E) of [Mar] 1.3 |
| M4, scope | all untrapped limit sets | no nonflat Kasner state, no Bianchi II solution, and no solution that tends to such a state occurs in a limit set that M4 must treat | [PROJ Mar Theorem 3, 2.4, Corollary 2], given (E) |
| M3 (a), first theorem | [OUT L2_L3 4.2] | **written:** \|∫φQ(DT,T,T)\| ≤ C_φK(1+ℓ)²κ^{1/451}. One step of the outline was false (gauge part of ∂g) and is repaired: K is the energy of the metric | [PROJ M3A Theorem 1] |
| M3 (a) | assumed | assumed in the weaker form **(a′):** *weakly converging slabs near flat space have finitely many wave charts with (1+ℓ_j)^Aκ_j → 0, and end slices uniformly close to chart slices* | [PROJ M3A Corollary 2, Section 9] |
| M3 (b) | assumed | one part proved for bounded ℓ_j: (tensor of the limit + defect) is divergence-free. Uniqueness of the transport is open | [PROJ M3A Corollary 3] |
| replacement of {M2, M3} | statement (C): curvature and one derivative | statement (C_σ): any σ > 0 more than L² curvature. Section 2.2 | [OUT Unc 6] |
| M2, "all cells of critical size bounded implies bounded energy" | – | false as a local statement (plane waves) | [PROJ Unc Proposition 3] |
| M4, route (G) | "for a single hyperbolic limit only" | the natural hypothesis is one uniformly growing direction transversal to the limit set; neutral phases destroy hyperbolicity | [RELATIVE_PHASE 4.4], outline |
| M4, "shear, regular center, vacuum ⇒ growing mode" as target | open | **false in high dimension** (Kasner, D = 50). A proof must use D = 4 or smoothness of the surface N | [PROJ KASNER_MODE 4.2] |
| M4, route (T), end of the argument | a closed trapped sphere must be found | a finite focal length on every outgoing generator of **one** section of N is sufficient, without a closed embedded sphere | [PROJ SI Proposition 1] |

**1.1.1 "Smooth past cone" means two different properties** (ledger 3.9; [SI] 3.2).
- **(M)** the metric is smooth (at least C²) across N.
- **(S)** N is a smooth hypersurface.

The rough naked vacuum solutions of Rodnianski and Shlapentokh-Rothman (RSR) fail (M). The Kasner vertices other than (−1,2,2)/3, and F(ε,c) with c ≠ 0, satisfy (M) and fail (S); all of them are hidden. So (M) separates RSR from the known exact vertices. Each statement below names (M) or (S).

### 1.2 Corrected wording of M2
> **M2 (corrected).** *Let 𝒪 be an open set of data, and let nonmeagre many x ∈ 𝒪 have a singular TIP with compact trace (visible, or case (2a)). Then for nonmeagre many x one such P has, at every late scale s, a compact acausal spacelike ball U_s with a base point q_s ∈ P∩U_s, P = I⁻({q_s}), such that for each R the part of U_s within distance Rs of P is noncollapsed and has*
> *s^{1/2}(‖Ric_h‖_{L²}+‖∇k‖_{L²})+s^{1/4}‖k‖_{L⁴} ≤ n·G(R), n = n(x), with one growth function G fixed in advance.*

- No condition tr k = 0, and no lapse. On Kasner the slices t = const satisfy it.
- G is needed for a countable union in the category step, and at most polynomial growth is needed for the window argument of [TD2] step 8.
- *Price:* the L² curvature theorem ([PUB 1204.1767]) is stated for maximal slices. For other slices the version must be named. [Mar] 1.5 lists this as not done. The form in 2.2 does not have this problem.
- U_s compact and acausal, q_s ∈ P: this includes hypothesis (E) of [Mar].

### 1.3 Black-hole interiors, M6 to M8

| item in [TD2] | old status | new status | source |
|---|---|---|---|
| Lemma 8 of SLAB_CAUCHY (𝒟_w meagre in 𝒟) | [PROJ] | reviewed, confirmed | [RTL] 1.10 |
| T-S step 2, covering step | one derivation | reviewed; several derivations agree | [RTL] 1.11 |
| T-S step 12, arrival of the pulse | not reviewed | **reviewed, holds after small repairs.** The window lemma stays off the list of assumptions | [RTL] 1 |
| (Set) in M6 | includes a bound on ∂_tg | delete this condition; allow \|g−η\| ≤ Cr^{−1}log r | [RTL] 1.2, 1.3 |
| [TD2] 6.5, "the condition is necessary for the proof" | – | false | [RTL] 1.3 |
| 5.1.5 (near Kerr, Cauchy data) | not reviewed | reviewed after repairs; conditional on [PRE 2606.28253], 𝒟_w only | [RTL] |
| 5.1.5a (settled data in 𝒟) | not reviewed | reviewed after repairs; content only if settled data are not meagre | [RTL] |
| M8, part u ≥ u_f near two-ended Kerr | open | **closed.** Interior bounds hold for all u, v up to the bifurcation sphere, also for two different end parameters. Data with **any** class-X extension are meagre in 𝒟_w | [REV Bif; RBif], after repairs; for Cauchy data conditional on the preprint, on high-order smallness from its proof, and on a change of slice for boosted ends (outline) |
| S(d), M8 (i) | u < u_f(d) | u < U_\*(d), the number of [Bif] Proposition 8; U_\* ≥ u_f, and U_\* = ∞ near two-ended Kerr | [REV Bif; RBif] |
| "strong censorship near two-ended Kerr is based on M6 only" ([Bif] 0) | – | **too strong, not adopted.** In 𝒟 it is based on (Set₂): settling at both ends, for a dense set of data, with small constants. M6 does not imply (Set₂) | [RBif] 7 |
| M7 | ℰ is meagre | a weaker statement is sufficient, 2.4 | [HERE] |

### 1.4 Other corrections

| file | statement | replaced by |
|---|---|---|
| COMBINE table after 2.2 | "rate any λ > 0, sign none" | exception: p = ς/λ ∈ ℕ with leading term ct^p. The periodic part needs to be only bounded and measurable ([RTL] 2.2, 2.3). No step of this file uses COMBINE Theorem 1 |
| [ST] 0.8, 5.1 | (γ,Y) on N is free | free for the constraints on N only; smoothness (M) restricts it ([CH] 1.1) |
| [ST] 5.3, [CH] task | family Y = ε cos θ ∂_φ, window ε < 0.961 | the family has no exterior that is C¹ at N for any ε ≠ 0 ([CH] 3.3) |
| [CH] Theorem 2 | shear gap 1.098 | 1.1846 ([SI] Theorem 1) |
| RELATIVE_PHASE 4.5 | rates 2.10, 2.53, 2.81 as evidence for growing twist modes | no evidence for a rotation: on the same background the twist mode decays ([PROJ TWIST_MODE 3.3]) |
| RELATIVE_PHASE 2.4, TWIST 7 | Pretorius gives no rate | he gives a rough indication that corresponds to κ ≈ ½ (TWIST_MODE 4) |
| INVERSION Theorem 3, "rate D−3" | for all nonflat smooth cones | needs an Einstein metric in the conformal class at N; at D = 4 the mode is the time shift, not a neutral mode (DIMENSION_DIAL 0.1, 0.2) |
| EXACT_CATALOGUE Proposition 7 | an even value of R/(R−1) makes N smooth | false for 1 < R < 2: a logarithm remains (KASNER_MODE 4.3) |
| [Unc] 6 | (C_σ) "makes M3 unnecessary" | correct for (a), (b), (c); (d) was not addressed there. See 2.2 |

---

## 2. Reductions

### 2.1 One notion in place of two: finally unenclosed ends [HERE]
An *outer trapped enclosure* is a compact ball-like region Ω of a Cauchy hypersurface with outgoing expansion < 0 on ∂Ω ([Red] Section 3).
> **Definition.** *A singular TIP P with compact trace is **enclosed at small scales** if for every q ∈ P and ε > 0 there is an outer trapped enclosure Ω of diameter < ε with Ω∩P∩I⁺(q) ≠ ∅. Otherwise P is **finally unenclosed**.*

- *Visible in some direction implies finally unenclosed:* a visible P meets no enclosure at all [REV Red 3.2; directional form PROJ S1_WEAK Proposition 4]. The converse is not claimed.
- [TD2] used "visible" for weak censorship and "not enclosed at arbitrarily small scales" for strong censorship (case (2a)). The second notion contains the first. So one local theorem serves both.

### 2.2 The local problem: M3 is removed, and one estimate replaces M2 [HERE, not reviewed]

**Towers.** Fix σ > ½. (Then s = 2+σ > 5/2 and classical local existence in wave coordinates applies. For 0 < σ ≤ ½ use the theorems of Klainerman–Rodnianski and Smith–Tataru, [CITED, quoted in FINITE_SMOOTHNESS 1.5].) Let n ∈ ℕ and let θ = θ(n) < 1 be close to 1.
> **Definition.** *An n-tower of the datum x is a sequence of compact acausal spacelike balls U_j with q_j ∈ U_j in the maximal development M(x), with scales s_j = θ^js₀, such that:*
> *(T1) each U_j lies with rescaled margin 1/n in a larger slice U_j⁺, whose data, rescaled by s_j, are bounded by n in H^{2+σ}×H^{1+σ} in at most n harmonic charts of radius 1/n; rescaled diameter ≤ n;*
> *(T2) U_{j+1}⁺ lies, with margin 1/n, in the region of D⁺(U_j) that the local existence theorem gives for the bound n;*
> *(T3) q_{j+1} ∈ I⁺(q_j), with margin 1/n;*
> *(T4) the rescaled data of U_j⁺ have distance ≥ 1/n from all flat data with the bound n, in H^{2+σ′}×H^{1+σ′}, ½ < σ′ < σ;*
> *(T5) q₀, s₀, and the normal of U₀ at q₀ lie in one of countably many compact start boxes on which Cauchy stability holds.*

The tower uses no foliation, no lapse, no gauge, and no choice of an ideal end point. Different towers for one end are permitted.

> **(C_σ), tower form [ASSUMED].** *Let 𝒪 be an open set of data, and let nonmeagre many x ∈ 𝒪 have a finally unenclosed singular TIP with compact trace. Then for nonmeagre many x ∈ 𝒪 one such TIP is P = I⁻({q_j}) for an n-tower, n = n(x).*

> **Lemma A [HERE].** *(i) If U_j satisfy (T1), (T2), (T3) and P = I⁻({q_j}) is singular, then (T4) holds for some n′. (ii) In a tower, q_j has no limit in M, so P is a singular TIP; its trace is compact. (iii) For each n and each start box: if y_k → y and y_k has an n-tower in the box, then a subsequence of the towers converges to an n-tower of y. So the set F_n of such data is closed. (iv) The space X̂_n of all rescaled n-towers is a compact metric space, and the shift j → j+1 is continuous on it.*

*Proof.*
1. *(Compactness of one step.)* The bound n in H^{2+σ}×H^{1+σ} gives compactness in H^{2+σ′}×H^{1+σ′} on the inner charts. The bounds pass to limits. (T2) to (T4) are closed conditions, since the local solution depends continuously on the data in H^{2+σ′}×H^{1+σ′}. This gives (iv); the space of sequences is closed in a product of compact spaces.
2. *(iii).* In the start box y_k → y smoothly near U₀. The initial normals are bounded, so U₀ converges to a slice in M(y). The local existence theorem at U_j⁺ shows that M(y) contains the region in which U_{j+1}⁺ lies, uniformly in k. Cauchy stability gives smooth convergence of the metrics there. Continue by induction in j. Each step needs only a finite region.
3. *(ii).* Suppose q_j → q ∈ M. Then w_j = q−q_j is timelike with a margin and has rescaled size of order one in the frame of U_j, by (T3). So the size of U_j in a fixed frame at q is comparable to |w_j| → 0, also if the frames of the U_j are more and more boosted. The rescaled curvature in the frame of U_j is ≤ C|w_j|²|Rm|(q) → 0, and so are its rescaled derivatives. So the rescaled data tend to flat data, against (T4). By (T2), P∩J⁺(U₀) ⊂ D⁺(U₀), so the trace is compact.
4. *(i).* Suppose that a subsequence of the rescaled data tends to flat data on a ball U⁺ ⊃ U. The domain D⁺(U) in the development of flat data on U⁺ is compact: the developing map sends it to Minkowski space; past cones from points of D⁺(U) end in U, so heights are bounded; a causal curve that does not converge in D⁺(U) would have a limit point in Minkowski space with past cone inside U, and the development could be enlarged. By stability D⁺(U_j) is compact in M for one j. All later q_i lie in it. So they converge, and P is not singular. ∎

> **Theorem L (local theorem) [HERE, given (C_σ) and M4].** *The data with a finally unenclosed singular TIP with compact trace form a meagre set.* Equivalently: **for generic data every singular TIP with compact trace is enclosed by outer trapped regions at arbitrarily small scales.**

*Proof.* Let E be this set, not meagre. Then E is nonmeagre in every nonempty open subset of some open 𝒪.
1. By (C_σ) nonmeagre many x ∈ E∩𝒪 have an n(x)-tower for a finally unenclosed P. Fix n and the start box by a countable union.
2. Apply [REV Comb Theorem 2; RTL 3] with state space X̂_n, semiflow = shift, "end points" = (start parameters, rescaled tower), germ map = projection. Its setting 3.1 holds by Lemma A: compact parameter space, closed graph, continuous germ map. So for residual x: for each neighborhood V of the chain component of the limit set and each neighborhood B of the tower, every y near x has an n-tower in B with limit set in V. That is, the limit set is stable.
3. Take such an x from step 1. If a limit germ is hidden, outer trapped balls Ω_i ∋ q_{j_i} of diameter ≤ Cs_{j_i} exist in U_{j_i} for large i ([PROJ Mar Theorem 1]; for σ > ½ this is ordinary C¹ openness). q_{j_i} is in P and finally in I⁺(q) for each q ∈ P. So P is enclosed at small scales. Contradiction. So no limit germ is hidden.
4. M4 says that the limit set is not stable. Contradiction with 2. ∎

**What this removes.**

| part | old use | now |
|---|---|---|
| M3 (a) or (a′) | nonflat limit in each window (step 8, whose local form was an outline) | not needed: all limits are nonflat, by (T4) |
| M3 (b) | continuous semiflow on (germ, defect) | not needed: no defect, strong convergence |
| M3 (c) | singular end points form a closed set | Lemma A (ii), (iii) |
| M3 (d) | compact set of end points, one gauge | not needed: the shift on towers replaces the semiflow, and start boxes replace ideal points |
| L² curvature theorem, weak continuity of \|E\|²−\|B\|², trilinear estimate | steps 7, 8 | not used on this route |
| minimal TIP (step 4), maximal slices, lapse bounds, growth of the bound in R | steps 4 to 8 | not used |

**The price, stated exactly.**
1. (C_σ) is stronger than M2. It asks for σ derivatives more than L² curvature. I have no derivation from M2 and M3. For σ = 1 it is about statement (C) of [TD2], with which [TD2] already had the list {M1, (C), M4}. New here: σ is smaller, part (d) is removed, and M1 and M4 are weaker.
2. (T2) is a condition on a collar outside P: the domains of dependence must be nested on the scale of the end. It is the only part of M3 (d) that remains, and it is now part of (C_σ). At a homothetic or echoing vertex it holds if nearby ingoing cones separate from N in rescaled variables (exponent W > 0). Ledger 5.7 gives the corrected rate ≤ 1 at attracting generators; the equality case can fail (T2).
3. M4 is read on towers. Because towers have a free choice of slices, V must be understood up to this choice. I expect this form to be equivalent to the old one when a continuous gauge exists. I did not prove it.
4. Lemma A and Theorem L are by one author. **Until they are reviewed, M3 with parts (a′), (b), (c), (d) returns as an assumption on the route through M2.**

**The route through M2.** With M2 (1.2) the same tower argument removes (b), (c), (d) from the hypotheses, if an L² curvature theorem is available for the slices U_s [OUT, HERE]. Then M2, M3 (a′) with the local window argument of [TD2] step 8, and M4 remain. This splits M3 into a part with a method, (a′), and a part without one, (b2) of M3A Section 9 (uniqueness of transport on rough limits). The second part is no longer used.

**Is the outline of [Unc] 6 sound?** Yes for steps 1 to 5, with two repairs: part (d) was missing, and its step 5 used [Eps] Theorem 1, which is stated for maximal slices. Lemma A (i) replaces it.

### 2.3 M4 in its narrowest form
> **M4 [ASSUMED].** *Let x be smooth vacuum data with an n-tower whose limit set contains no hidden germ. Then there are a neighborhood V of the chain component of the limit set, a neighborhood B of the tower, and smooth vacuum data y_k → x such that no y_k has an n-tower in B with limit set in V.*

This is Problem O in contrapositive form. Compared with [TD2] it is weaker in these points:
- Limit sets with **one** hidden germ are excluded by hypothesis, not only sets in which an enclosing trapped sphere was already known.
- "The chain component contains a nonflat germ" is automatic, by (T4).
- Only n-towers of y_k count, with the same n, and only near the given tower. Other singular ends of y_k are permitted.
- x may be taken in any residual set.
- *Not in the scope any more:* all nonflat Kasner states, Bianchi II transitions, the golden-ratio orbit, solutions that tend to such states; the vertices of HIDDEN Theorem 1, F(ε,c) with c < c\*, and echoing vertices with two commuting Killing fields (1.1, 5.2). This assumes that the balls U_j are large enough to contain the trapped sphere, for example rescaled radius 11 for Kasner orbits.

M5 (horizon necks) stays a named part of (C_σ) and M4. It is not an additional assumption.

### 2.4 Weaker forms of the other lemmas [HERE]

**M1′.**
> *Let 𝒪 ⊂ X_R be nonempty and open with Λ_{R′} ≤ m on 𝒪. Then nonmeagre many x ∈ 𝒪 have a finally unenclosed singular TIP with compact trace.*

- M1 implies M1′, by 2.1. M1′ asks less: the TIP can be invisible from null infinity. Regular segments of null infinity do not occur in the statement.
- *Meaning.* M1′ says: **if generic data in 𝒪 have all their singular ends enclosed at small scales, then null infinity is not lost in bounded time on 𝒪.** Christodoulou stated in 1999, without proof, that his trapped-surface conjecture implies weak censorship. With the clause "encloses points of P" ([Red] 3.4), M1′ is the missing part of this implication, in generic form.
- *It cannot be weakened further.* Given Theorem L, M1′ is **equivalent** to generic weak censorship in Definition W. (If censorship holds, no such 𝒪 exists. The converse is 2.5.)
- What a failure needs is unchanged: at least four lost directions not in a closed hemisphere [PROJ S1_WEAK Theorem 1], and hidden ends that run to infinity or incomplete rays that run to infinity [PROJ S1_VACUUM Proposition 6].

**M10′** (per-direction definition): the same conclusion, with the hypothesis of M10. M10 implies M10′. M1′ and M10′ are not comparable. Both follow from one stronger statement: *loss of regular null infinity in one direction gives a finally unenclosed TIP.* No theorem needs both, so this is not a reduction.

**M7′.**
> *There is no nonempty open U ⊂ 𝒟 in which the data that satisfy (Set) at a hole, with more than 1% of the seed ball O entering it, are nonmeagre and all extremal.*

- Reason: Lemma 2.1 of [TD2] needs **one** datum in U with |a| < M. The word "meagre" in M7 is never used. M7 implies M7′.
- With M6 this gives one datum in U that settles to a subextremal rotating hole. I do not count {M6, M7′} as one statement: settling and removal of extremality are two different estimates.

**M6.** Without the condition on ∂_tg, and with r^{−1}log r in (Set) (1.3). Near two-ended Kerr in 𝒟 the statement in use is (Set₂) of [Bif], which M6 does not give.

**M8′.** (i) as M8 (i), with U_\*(d) in place of u_f(d). (ii) as M8 (ii), with "enclosed at small scales" in the sense of 2.1. Closed near two-ended Kerr (1.3).

**M9, M11:** unchanged.

### 2.5 Weak censorship, shortest form
> **Theorem T-W [HERE, given M1′, (C_σ), M4].** *The data in X_R with complete future null infinity (Definition W) form a residual set.*

*Proof.*
1. If not, there is a nonempty open 𝒪 with Λ_{R′} ≤ m on 𝒪 [REV Red Theorem A].
2. By M1′ nonmeagre many x ∈ 𝒪 have a finally unenclosed singular TIP with compact trace.
3. By Theorem L these x form a meagre set. Contradiction. ∎

**Organizing statement: Christodoulou's trapped-surface form.** Weak censorship = Theorem L (generic singular ends are enclosed by trapped regions) + M1′ (then null infinity is not lost).
- *Not used in the proof any more:* step 2 of [TD2] (four directions), step 4 (minimal TIP), step 9 in its directional form, and [Red] Proposition 3.2. The last two only show that M1′ is weaker than M1.
- *Links that need a second reader first:* Lemma A, Theorem L. They replace the three weakest links named in [TD2] 2.1.

> **Theorem T-W′ [given M10′, M11, (C_σ), M4]** (per-direction definition), and version W″ without M11: steps 1′, 2′, 5′, 6′ of [TD2] 2.2, and Theorem L in place of steps 3′, 4′.

### 2.6 Strong censorship, class X
> **Theorem T-S [HERE, given (C_σ), M4, M6, M7′, M8′, M9].** *The data in 𝒟 with a future extension in class X form a meagre set.*

*Proof.* Steps 1 to 4 of [TD2] 2.3 reduce the claim to bad triples (U,O,K).
- *Type 1:* M9 (a theorem in class C²).
- *Type 2.* If nonmeagre many d ∈ U have a finally unenclosed end that at least 1% of O reaches, Theorem L is contradicted. Otherwise M8′ (ii).
- *Type 3.* M6 and M7′ give one d ∈ U with (Set), 0 < |a| < M, and more than 1% of O in the hole. If more than 1% of O ends on {v = ∞, u < U_\*(d)}, the window property [REV SLAB_FULL, SLAB_CAUCHY Section 2, Bif Proposition 8] and Lemma 2.1 of [TD2] give a contradiction. If the hypothesis of M6 fails, or at most 1% of O ends on that set, use M8′ (i). ∎

Weak and strong censorship now use the same Theorem L, with no change in its hypotheses.

### 2.7 Hypotheses that are not used

| hypothesis | file | comment |
|---|---|---|
| P visible | M1, M2, M4 | "finally unenclosed" is sufficient |
| minimal TIP; one closed hemisphere; Proposition 4 of S1_WEAK | T-W | 2.5 |
| maximal slices, lapse ≥ c₀, growth in R | M2 | not used on the route (C_σ) |
| compactness and uniform margin of all hidden pieces | [Mar] idea (2) | one hidden germ is sufficient |
| bound on ∂_tg | (Set) | [RTL] 1.3 |
| ℰ meagre; nonmeagre many settled data | M7 | one datum is sufficient |
| sign and rate of an instability, its outcome | M4 | COMBINE; Theorem 1 there is not used in any top-down proof |
| ‖g−η‖^c in the trilinear estimate | L2_L3 (4.1) | M3A 0.1 |
| closed embedded trapped sphere | route (T) | [SI] Proposition 1 |

### 2.8 Steps with two proofs: which one to keep

| step | proofs | keep |
|---|---|---|
| uniform bound on an open set | COMBINE Proposition 5; Lemma A (iii) | Lemma A |
| limits are not flat | TOP_DOWN 7.4 (window); COMBINE Proposition 6; Lemma A (i) | Lemma A |
| a hidden limit hides the end | HIDDEN Corollary 2 (C¹); STABLE_HIDDEN 8.3; [Mar] Theorems 1, 2 | [Mar] (weak topology, one germ) |
| meagreness near two-ended Kerr | direct proof in [Bif]; union of two one-sided sets in [RBif] 6 | the second |
| covering step for class X | SCC_DENSITY; SLAB_CAUCHY 4.1 | SLAB_CAUCHY (reviewed) |
| torsion number 4π | [ST], [Ext], [CM] | [Ext] Theorem 1; on N it contains [ST] |
| shear gap | [CH] Theorem 2; [SI] Theorem 1 | [SI] |
| Kasner mode ⅔ | SRestia repository, TWIST, KASNER_MODE, TWIST_MODE | KASNER_MODE Theorem 4 |
| weak censorship with whole lifetimes Λ° | S1_VACUUM Theorem 5; S1_WEAK Theorem 3 | S1_WEAK (gives Λ) |

### 2.9 Count of independent assumed statements
A merged statement counts as one only if it is one estimate. (C_σ) is one estimate: a bound of one norm along one end, with nested domains.

| conjecture | version 2 | version 3, given the unreviewed Section 2.2 | if Section 2.2 fails |
|---|---|---|---|
| weak, Definition W | 4 (M3 incomplete) | **3: M1′, (C_σ), M4** | 4: M1′, M2, M3 (a′)–(d), M4 |
| weak, W″ | 4 | 3: M10′, (C_σ), M4 | 4 |
| weak, Definition W′ | 5 | 4: M10′, M11, (C_σ), M4 | 5 |
| strong, class X | 7 | **6: (C_σ), M4, M6, M7′, M8′, M9** | 7 |
| strong, class C² | 6 | 5: without M9 | 6 |
| both, W and class X | 8 | 7 | 8 |
| both, W and class C² | 7 | 6 | 7 |
| strong, near two-ended Kerr, 𝒟 | – | 1: (Set₂) | the same (independent of 2.2) |
| strong, near two-ended Kerr, 𝒟_w | – | 0, but an unrefereed preprint and one outline | the same |

**Read this table with care.** The number falls by one because one lemma is stronger. The difficulty does not fall by the same amount. The parts that are weaker without any price are M1′, M4 (scope), M7′, M8′, and M3 (a′).

---

## 3. The middle zone

### 3.1 The open problem

Terms (precise definitions in 2.1 and 2.2). An *n-tower* of a datum x is a sequence of spacelike balls U_j ∋ q_j at scales s_j = θ^js₀, each inside the domain of dependence of the one before, with rescaled data bounded by n and at distance ≥ 1/n from flat data. A *hidden germ* is a limit of rescaled U_j that contains an outer trapped ball around the base point. A limit set is *stable* if for each neighborhood V of its chain component and each neighborhood B of the tower, every datum near x has an n-tower in B with limit set in V.

> **Problem O.** *Show: for a smooth vacuum datum, a stable limit set of an n-tower contains a hidden germ.*

This is M4 in its narrowest form (2.3). **With M1′ and (C_σ) it gives weak censorship; it is also the local part of strong censorship.** One may assume in addition that x has any given residual property, for example no local Killing field.

**What the hypothesis says in physical terms.** Gravitational waves of moderate strength are present at every scale: not near flat (the tower condition), and not trapped (no hidden germ). The interior is regular (each U_j is a ball with bounded geometry). The solution is smooth before the end, and an open set of data does the same.

**Regularity across the past cone.** Limits of an n-tower are bounded only in H^{2+σ}×H^{1+σ}.
- Property (M) follows for every limit germ if σ > 3/2, by the Sobolev inequality in dimension three. For smaller σ it does not follow. A term w^{1+p} across N is in the class if p > ½+σ [HERE, scaling].
- So σ is one parameter for a trade: a larger σ makes (C_σ) stronger and Problem O easier. RSR solutions with small κ are excluded for every σ > 0.

**Special case, not sufficient for weak censorship.**
> **Problem O₁.** *Let g be a nonflat homothetic vacuum vertex in 3+1 dimensions, regular center, (M). Show that it is hidden, or that it has a smooth growing mode.*

O₁ removes only limit sets that are one homothetic orbit. Echoing orbits, connecting orbits, and chaotic sets remain. Most exact constraints below concern O₁.

### 3.2 Exact constraints, in one normalization

**Normalization.** Outgoing null generator L = ∂_s, s affine, 𝒟² = area density, 𝒟″ = −½|σ|²𝒟. The dimensionless shear strength is **F = s²·½|σ|²**. On a section of N the scale is fixed by g(K,L) = 2, g(L,L̲) = −2; for a round section θ = 2, so s is replaced by 1/θ-units and the entry is ½|χ̂|². Torsion ζ_A = ½g(∇_AL,L̲). On slices the entry is s²|k|² with s the remaining time and lapse n. Rows on different cones or slices are compared in order of magnitude only.

**(A) Conditions along one outgoing generator or one outgoing cone**

| no. | threshold | statement | level, source |
|---|---|---|---|
| 1 | **¼** | sup_x x∫_x^b½\|σ\|² ≤ ¼ on a light cone with regular vertex: no focusing before b. Sharp | [PROJ Unc Theorem 1] |
| 2 | **1** | the same number > 1: the expansion becomes negative. Sharp | same |
| 3 | ¼+π²/T² | constant F spread over T units of log scale focuses only above this value (T large) | same, 2.2 |
| 4 | ¼ | F > ¼ on all scales traps in that direction. If O has a regular future cone, the mean of F on it is ≤ ¼ automatically | [PROJ ST Proposition 4] |
| 5 | ¼ | (s+1/θ₀)²·½\|χ̂\|² ≤ ¼ on the cone of an untrapped section: this cone stays untrapped | [PROJ Ext Proposition 2 (i)] |
| 6 | – | axisymmetry: on the two polar generators σ = 0. So a cone from an untrapped pole never contains a trapped sphere, and no future light cone of a point on the axis does | [PROJ Ext Theorem 2; CM Proposition 3] |
| 7 | 0.09 | F on the equatorial generators of Kasner (−1,2,2)/3, which is hidden. So ¼ is not necessary for trapping | [PROJ ST 3.3] |

**(B) Torsion: the number 4π, in three formulas**

| no. | place | statement | level, source |
|---|---|---|---|
| 8 | section of N | ∮(−κ̲)θ = 8π−2∮\|ζ\|². If −κ̲ > 0 and ∮\|ζ\|² ≥ 4π, then θ ≤ 0 somewhere | [PROJ ST Theorem 5, Proposition 6] |
| 9 | marginal sphere outside N | **∮\|ζ\|²+½∮a\|χ̂\|² = 4π** exactly. Kasner: 18.24% torsion, 81.76% shear | [PROJ Ext Corollary 1]; checked on F(ε,c) |
| 10 | light cone of a central point | 2m/r can first reach 1 at bounded shear only if ∮\|ζ\|² ≥ 4π. With shear S and Z = (1/8π)∮\|ζ\|²: (2m/r)′ = −½(2m/r)+S(1−2m/r)+Z. For Z = 0 it saturates at 2S/(1+2S) < 1 | [PROJ CM Proposition 2] |

Rows 8 to 10 use the cross-focusing equation and Gauss–Bonnet on three different surfaces. They are one mechanism, not three independent facts. Row 8 is the case a = 0 of the identity behind row 9.

**(C) Shear on N (units θ = 2 at a round section; first column sup|χ̂|, second ½ sup|χ̂|²)**

| no. | sup\|χ̂\| | ½ sup\|χ̂\|² | statement | level, source |
|---|---|---|---|---|
| 11 | ≥ 1.1846 | 0.70 | lower bound in the limit of small data without conformal part, metric C^{1,s} at N | [PROJ SI Theorem 1] |
| 12 | 1.78 | 1.58 | value that the same test tensor suggests | [NUM SI 5.3] |
| 13 | 2.121 = 3/√2 | 2.25 | no argument on N alone can give more | [FORMAL, SI 5.3] |
| 14 | 2.310, 2.441 | 2.67, 2.98 | **untrapped** exteriors with (M), no center, limits of exteriors with nonzero drift | formal series; untrapped to r = 10⁴ [NUM SI 6; CH 2.3] |
| 15 | 5.66 | 16 | hidden in the same test family (λ ≥ 4); 2.44 to 5.66 not decided | [NUM CH 2.3] |
| 16 | – | ≤ ¼ in the mean | shear of N itself, automatic | [PROJ ST 3.3; INTERFERENCE] |
| 17 | – | ≤ ⅛ | shear of N itself at a nonrotating fixed generator; blueshift relative to area ≤ 3−2√2 = 0.172 | [PROJ RATE_ONE (4.2)], given its Theorem 4 (one step in outline) |

**(D) Strain on slices**

| no. | value | statement | level, source |
|---|---|---|---|
| 18 | 1 | no invariant foliation of a nonflat vertex has s·sup n(H+√6\|k_tf\|+3\|∇log n\|) < 1. On maximal slices without lapse gradient: sup s²\|k\|² ≥ 1/6 | [PROJ ST (1.2)], ledger 3.3 |
| 19 | ⅓ | any first breakdown (maximal, noncollapsed): the mean over log scale of s·sup n(√(2/3)\|k\|+\|∇log n\|) is ≥ ⅓. Without lapse term this is again s²\|k\|² = 1/6 | [PROJ Eps Theorem 2] |
| 20 | 0.0337·𝖥 | lower bound for the mean of s²n\|k\|²; 𝖥 ≤ 1 depends on the solution | [PROJ ST (2.3)], given maximal invariant slices |
| 21 | 3 | mean of s²n\|k\|² at which the mean outgoing expansion of ∂Ω is ≤ 0 (no drift) | [PROJ ST (4.4)] |
| 22 | ε₁ > 0, not explicit | pointwise strain below ε₁/s at all late times: regular | [PROJ Eps Theorem 3] |
| 23 | 0.5907 | Hardy constant for trace-free divergence-free tensors on ℝ³ (scalar 0.25). It narrows the gap 18 to 21 by at most the factor 2.36 | [NUM value, Unc Proposition 4] |

So the two sides differ by a factor 18 (row 18 against 21), or about 90 (row 20 against 21), in the square of the strain.

**(E) Position and rates**

| no. | statement | level, source |
|---|---|---|
| 24 | No vertex near flat space. A vertex with shear-free regular past cone is a regular point | [PROJ CENTER, VACUUM_VERTEX, BOTH_CONES], ledger 3.3 |
| 25 | In Kasner, round spheres of radius > 2/(1−p₃) times the remaining time are trapped. In every infinite Kasner orbit, infinitely many epochs have trapped spheres of radius 11. At flat states the needed radius tends to infinity | [PROJ Mar Theorems 4, 5] |
| 26 | The corrected blueshift rate κ\* is ≤ 1 at attracting hyperbolic generators, and ≤ 0 at nonrotating fixed vacuum generators | [PROJ RATE_ONE Theorem 4], one step in outline |
| 27 | The border of stability is rate 0. Smooth rates pair as λ ↔ 2−λ with solutions supported in the closed past cone; the center 1 of the pairing is not a border | [STABLE_HIDDEN 2.2; DIMENSION_DIAL 1.2; TWIST_MODE 1.6] |
| 28 | A Killing field X with [K,X] = −cX, c > 1, gives a smooth growing solution of rate 2c−2 (exact formula), up to an explicit gauge exception. Kasner: ⅔ | [PROJ KASNER_MODE Theorem 4] |
| 29 | Echoing or self-similar vertex, axis, second commuting spacelike Killing field, twist-free rotation: flat or g_j. The nonflat ones are hidden and have a twist mode of rate in [⅔, 0.829) | [PROJ TWIST_MODE Theorem 1; HIDDEN Theorem 2] |
| 30 | The data (γ,Y) on N do not decide hiding: equal data, one exterior hidden and one untrapped | [NUM CH 2.3] |
| 31 | The exteriors of row 14 are not exteriors of uniformly regular vertices with small drift | [CONDITIONAL, SI 7.2] |

**Conclusion from the table.** Rows 13 and 14 together show that a proof of "hidden" must use the regular center at finite distance from flat space. The only known identity that connects the center with χ̂ contains the product χ̂·h and has no sign ([SI] 7.3).

### 3.3 Routes that are refuted (do not repeat)

| no. | route | reason in one line | file |
|---|---|---|---|
| 1 | "naked implies unstable" without the vacuum equations | the sigma model has a stable smooth naked vertex | PARITY; ledger 3.1 |
| 2 | interior alone, or past cone alone | the hiding spheres lie outside N; equal cone data have different outcomes | CENTER, STRAIN_TRAP, CONE_HIDDEN |
| 3 | outer side of N alone | formal untrapped exteriors with (M) and drift exist | SHEAR_INEQUALITY 6 |
| 4 | improve the shear gap on N | its limit 2.121 lies below an untrapped case, 2.31 | SHEAR_INEQUALITY 5.3 |
| 5 | smoothness quantizes the blueshift rate | smoothness removes a coefficient; the rate 1/(5+4k) varies continuously in F(ε,c) | SHEAR_INEQUALITY 4 |
| 6 | expansion about flat space | first-order solutions with regular center have a logarithm at N, and smoothness removes them | SHEAR_INEQUALITY 7.1; CENTER |
| 7 | expansion in D−4 | at D = 4 the examples become flat space, and the mode becomes the time shift | DIMENSION_DIAL |
| 8 | inversion in four dimensions | a cone vertex is flat in D = 4 | INVERSION |
| 9 | strain ≥ 1 implies trapping | the constants differ by 18 to 90, and the loss through N focuses N and not outgoing light | STRAIN_TRAP 3, 4 |
| 10 | strain ≥ 1 implies a growing twist mode | an echoing scalar solution is a counterexample to every bound that uses only the linear equation and strain: rate −0.6732 | TWIST_MODE 3 |
| 11 | shear, center, vacuum, in all dimensions, imply growth | Kasner in D = 50 has no growing mode | KASNER_MODE 4.2 |
| 12 | a local formula in g and K for a universal growing mode | all such rates are even integers, and Kasner has only ⅔, ⅓, ⅓ | KASNER_MODE 3.5 |
| 13 | shifts, boosts, conformal fields, families of solutions as growing modes | gauge, or rate 0 | KASNER_MODE 3 |
| 14 | Hawking mass on light cones of central points | 2m/r saturates below 1, and with an axis no section is trapped although O is hidden | CENTER_MASS |
| 15 | mass, energy, Bondi flux, Kenig–Merle | no mass threshold in 3+1; accelerating bodies | GLOBAL_MONOTONE, S1_SCRI, MINIMAL_CHAIN |
| 16 | a strictly monotone scale-invariant functional | homoclinic and periodic solutions exist, also in vacuum | LYAPUNOV, MONOTONE_VACUUM |
| 17 | a pointwise scale-invariant quantity monotone if untrapped | none in the low-degree dictionary | EXTERIOR 2.6 |
| 18 | canonical energy, handedness | indefinite at nonflat vertices; no sign from helicity | TWO_PLUS_TWO, IDEA_DYNAMICS |
| 19 | reversibility, symplectic form, information | the sigma model has all these properties | INFORMATION 6.2 |
| 20 | charges at null infinity, of any spin | a triangular system with free initial values; no sign for spin ≥ 2 | HIGHER_SPIN |
| 21 | pairing of a mode with its dual determines the horizon coefficient | the dual vanishes outside the past cone | COMBINE 4.2 |
| 22 | "stable implies hidden" by a leak through the exterior | the number of growing modes does not depend on the exterior | STABLE_HIDDEN 3.2 |
| 23 | a threshold in the blueshift rate separates naked from hidden | rate 0 occurs for both types | STABLE_HIDDEN 5.4 |
| 24 | dichotomy "all cells weak / one cell strong" | regularity needs a sum over scales, trapping one cell; vertices satisfy neither | UNCERTAINTY 3, 6 |
| 25 | generic phases remove the logarithm | topologically generic phases are the worst case | UNCERTAINTY 5.2 |
| 26 | rough data classes | the exterior mechanism needs s < 2 at every known vacuum vertex, where no local theory exists | FINITE_SMOOTHNESS |
| 27 | smooth pulses outside N | not amplified for κ\* < 1 | ledger 2.1; RATE_ONE |
| 28 | polarized vertices only, or single echoing orbits only | the second polarization can grow; tori and connecting orbits are not excluded | RELATIVE_PHASE |
| 29 | order between polarized and twisted solutions | an Ehlers transformation adds twist and keeps all axisymmetric cones | INDEPENDENT; ledger 4.3 |
| 30 | "a growing mode is sufficient" for chaotic limit sets | a set can have an unstable direction and be stable as a set | COMBINE 3.5 |
| 31 | "all pieces of the limit set are hidden with one margin" | false if the set contains flat states; not needed, since one hidden germ is sufficient | MARGIN 0.7 |
| 32 | a list of singularity types | cannot be shown complete | ledger 1.3 |

### 3.4 Controls that each future proof must pass

| control | properties | the line of the proof that must fail there |
|---|---|---|
| **Sigma model, stable naked vertex** | regular center, (M), matter with energy condition, bounded geometry, no growing mode, visible | a line that uses the vacuum equations |
| **RSR, with the interior of 2204.09891** | vacuum, regular interior, naked, shear on N ~1/ε, (M) fails | for O₁: a line that uses α bounded across N. For O: (C_σ) fails for small κ |
| **Kasner, D = 50**, exponents −1/7 (21 times), 1/7 (28 times) | vacuum, regular center, (M), shear on N, hidden, no growing mode; (S) fails | in a proof of growth: a line that uses D = 4 or (S). A proof of hiding may hold there |
| **Plane waves** | vacuum, bounded strain, all critical cells small, curvature energy → ∞ | a local estimate for (C_σ) must fail; one must use many scales or the smoothness of the data |
| **Threshold solutions** | expected naked, with one growing mode, not generic; published for the scalar field, only approximate in vacuum | a proof of "every vertex is hidden" would exclude them in vacuum. So hiding of all vertices can be false although weak censorship is true. Problem O permits them |
| Self-similar scalar solution K = ⅓ | hidden, no growing mode | a proof of "every vertex has a growing mode" must fail |
| Kasner (−1,2,2)/3; golden-ratio Bianchi II solution | hidden, growing mode; returning orbit | each criterion must say "hidden"; no monotone functional |
| Echoing scalar solution 1, axial perturbations | strong strain, twist mode decays | a proof of twist growth must use Ric = 0 |
| Untrapped formal exteriors, sup\|χ̂\| = 2.31, 2.44 | vacuum, (M), no center | a proof of hiding must use the center |
| Minkowski; Taub–NUT type orbits that end at a flat state | not hidden, not singular in the sense of a vertex | must not be called hidden |

---

## 4. Candidates for the ledger

ESTABLISHED.md was not edited. Rule there: two independent runs, or one run and one external source. I state how independent the sources are.

| no. | conclusion | sources | independence |
|---|---|---|---|
| 4.1 | COMBINE Theorem 2 (for residual data the chain component of the limit set is stable under all small perturbations) holds as an abstract theorem; its setting must be supplied for vacuum | COMBINE; REVIEW_TWO_LINKS 3 | author and referee |
| 4.2 | Covering step: a class-X extension of a vacuum development gives finite tidal integrals on a positive-measure set of seeds | SRestia repository (Proposition 8); SCC_DENSITY; SLAB_CAUCHY 4.1; REVIEW_TWO_LINKS 1.11 | good: external source and three derivations |
| 4.3 | A vertex with a Killing field X, [K,X] = −cX, c > 1, has a growing mode of rate 2c−2 (Ehlers type); Kasner: ⅔. A rotation axis gives −2 | SRestia repository; KASNER_MODE; TWIST_MODE Theorem 1 (closed form for g_j) | external source and two runs; the runs cite each other's predecessors |
| 4.4 | The axial l = 2 (twist) mode of echoing scalar solution 1 decays at 0.6732 ± 1.6725i. So strong strain does not force twist growth | HORIZON_LOSS (0.67318, 1.67255); TWIST_MODE 3.3, separate code | good for the number; the consequence is in TWIST_MODE only |
| 4.5 | A sphere can be marginal only if torsion plus weighted shear reaches 4π | STRAIN_TRAP (on N); EXTERIOR (outside N, and with a check on a metric with one Killing field); CENTER_MASS (light cones, by the Hawking mass) | three derivations by one mechanism; the later files read the earlier ones |
| 4.6 | Two free scalar fields: the relative phase of solution 1 locks, slowest rate −0.365 | RELATIVE_PHASE, two methods; published 0.362 ± 0.012 (gr-qc/9606072) | good |
| 4.7 | In the hedgehog family the change from naked to hidden is at coupling 0.0688 and is not visible in the stability count | STABLE_HIDDEN; published values 0.0688, 0.1518 (gr-qc/0006034); N = 0 published numerically | good for the position; the statement on stability combines both |
| 4.8 | One hidden germ in the limit set hides the end; margins on all pieces are not needed | STABLE_HIDDEN 8.3 (remark); MARGIN Theorem 2 | weak: MARGIN read the remark |
| 4.9 | The border of stability of a vertex is rate 0 (after removal of symmetries), not 1 and not 1−κ | STABLE_HIDDEN 2.2; DIMENSION_DIAL 1.2; TWIST_MODE 1.6 | partly independent |
| 4.10 | At every known vacuum vertex exterior pulses act only below H², where no local theory exists | FINITE_SMOOTHNESS 1.3; DIRECTION Theorem 2 and RATE_ONE Corollary (κ\* ≤ 0) | partly independent; formal scaling |
| 4.11 | Accounting at null infinity (symplectic flux; charges of all spins) restricts no naked vertex; the sigma model satisfies all these laws | INFORMATION; HIGHER_SPIN | two different laws; HIGHER_SPIN read INFORMATION |
| 4.12 | Dimension dial and cones: no nonflat D = 4 vertex is a limit of the higher-dimensional cones | DIMENSION_DIAL; INVERSION and McIntosh's theorem (ledger 3.4) | good |

*Not candidates, one source only:* MARGIN Lemma 2 (maximal slices), MARGIN Theorem 1, UNCERTAINTY Theorem 1, KASNER_MODE D = 50, M3A Theorem 1, all of Section 2 here.
*Wording:* ledger 3.9 (i) says that the only hypothesis that RSR fail is "smoothness of the past cone". With 1.1.1 this is property (M). The words "any proof must use C^∞ smoothness of the past cone or D = 4" concern proofs of **growth**, by the D = 50 example; that example is hidden.

---

## 5. What is closed

"Closed" as in [TD2] 5: a theorem can be stated today with this scope and support. **No line is a case of a full conjecture for generic one-ended asymptotically flat vacuum data without symmetry.** "New" and "changed" refer to [TD2].

### 5.1 Strong censorship

| no. | statement and scope | support |
|---|---|---|
| 5.1.1 | T³ Gowdy, vacuum: open dense set of smooth data with no continuous extension | independent group; [REV REVIEW_ASTRA_GOWDY]; inputs [PUB] |
| 5.1.2 | Einstein–scalar field on S³: one open set without symmetry, no continuous extension. Not vacuum | independent group; [REV REVIEW_ASTRA_S3] |
| 5.1.3 | One scalar potential, every closed 3-manifold. Not vacuum | independent group, internal checks only |
| 5.1.4 | Interior of rotating holes, data given inside the hole, u < u_f: extendible data are meagre | [REV SLAB_FULL; REVIEW_SLAB] |
| **5.1.5 changed** | The same for Cauchy data close to Kerr on r ≥ m₀ at one end, space 𝒟_w, u < u_f | **[REV SLAB_CAUCHY; RTL]** after repairs, conditional on [PRE 2606.28253] |
| **5.1.5a changed** | In 𝒟, among data that satisfy (Set), 0 < \|a\| < M: meagre. For all u < U_\*(d) | **[REV SLAB_CAUCHY; RTL], [REV Bif Proposition 8; RBif]**. Content only if settled data are not meagre |
| **5.1.13 new** | Two-ended data on a slice inside the hole, asymptotic to two nearby Kerr metrics with small constants: the development is controlled up to the bifurcation sphere of the inner horizon; almost no timelike geodesic ends on that sphere | **[REV Bif Theorem 1, Lemma 5; RBif]**, no 2026 preprint |
| **5.1.14 new** | Near two-ended Kerr, 0 < \|a₀\| < M₀, Cauchy data in 𝒟_w at both ends: data with **any** class-X extension, future or past, are meagre | **[REV Bif Theorem 3; RBif]** after repairs; conditional on [PRE 2606.28253] including its proof, and on a change of slice for boosted ends [OUT]. Unrefereed manuscripts (family 264) claim more |
| **5.1.15 new** | In 𝒟 near two-ended Kerr the same follows from (Set₂) | implication [REV Bif Theorem 4; RBif]; (Set₂) open |
| 5.1.6, 5.1.7 | Compact Cauchy horizons: nowhere dense for smooth Ricci-flat extensions on closed Σ; absent for asymptotically flat data | [PROJ DEGENERATE] with [PUB] |
| 5.1.8 | No spacelike contact of positive measure in class C² and C⁰∩W^{3,2}_loc, for every datum | [PROJ] from [PUB 1204.1767, 1807.08306] |
| 5.1.9 to 5.1.12 | Extremal holes: area criterion; exactly extremal exteriors; horizon data; axisymmetric one-ended data | as in [TD2] ([REV], [OUT], [REV], [PROJ]) |

### 5.2 Weak censorship, vacuum

| no. | statement and scope | support |
|---|---|---|
| 5.2.1, 5.2.2 | Definition W: genericity ⇔ density ⇔ no open set with bounded Λ_R. An outer trapped enclosure hides what it encloses | [REV Red; REVIEW_WCC_REDUCTIONS]; abstract step in Lean |
| 5.2.3 | Λ < ∞ needs loss in ≥ 4 directions not in a closed hemisphere | [PROJ S1_WEAK Theorem 1] |
| 5.2.4 | Homothetic vertices with axis, regular center, and a second Killing field: flat, g_ε, or g_j; all nonflat ones hidden | [PROJ HIDDEN], interval check |
| **5.2.4a new** | The same with a discrete scaling map (echoing), if the rotation is twist-free and the second Killing field is spacelike and commuting: flat or g_j | [PROJ TWIST_MODE Theorem 1], step 3 should be read by a second person |
| 5.2.5 | Every vertex of F(ε,c), c < c\*, is hidden | [PROJ FAMILY_SPHERES], computer-assisted |
| **5.2.5a new** | Every vacuum Bianchi II transition is hidden at every stage. A singular end whose limit set contains one hidden germ is hidden | [PROJ Mar Theorems 2, 3]; the second needs (E) |
| 5.2.6 | No smooth or echoing vertex near flat space | [PROJ], ledger 3.3 |
| 5.2.7 | No self-similar loss at a point of null infinity | [PROJ S1_VACUUM Theorem 4] |
| 5.2.8, 5.2.9 | Necks under stated bounds; open sets of complete data near known stable solutions | as in [TD2] |
| **5.2.10 new** | "Complete null infinity is generic" for data in H^s×H^{s−1}: true for s′ implies true for s < s′ (s > 7/2); the smooth statement is equivalent to all large finite s | [PROJ FINITE_SMOOTHNESS Theorem 1], given its standard inputs (I1) to (I3) |

### 5.3 Analytic statements that no longer have to be assumed
| statement | support |
|---|---|
| Trilinear energy estimate near flat space with first derivatives in L²_tL^∞; and its high-frequency part for general vacuum metrics | [PROJ M3A Theorems 1, 2] |
| Persistence of outer trapped balls under weak H²×H¹ convergence | [PROJ Mar Theorem 1] |
| Two-sided focusing criterion ¼, 1 for light cones | [PROJ Unc Theorem 1] |

### 5.4 Matter models (controls)
[TD2] 5.3 is unchanged. New: in the hedgehog family the solution with n = 0 is naked for coupling ≤ 0.0655 and trapped for 0.0725 ≤ coupling < ½ [PROJ STABLE_HIDDEN Theorem 2, computer-assisted]; wave maps ℝ^{1+3} → S³ show that reversibility, symplectic structure, and finite energy do not exclude a stable visible singularity [PROJ INFORMATION Theorem 4, given two PUB theorems].

### 5.5 Machine-checked part
Unchanged against [TD2] 5.4. **No theorem of 5.1 or 5.2 is completely machine-checked.** Nothing of Section 2 here is in Lean.

---

## 6. Plan

### 6.1 The three most valuable next runs, in order

**Run 1. Referee Section 2.2 and write Lemma A completely.** This is the only step in reach that removes an assumed lemma (M3 completely) for both conjectures.
> **First theorem.** *Let σ > ½. For each n and each start box, the set F_n of smooth vacuum data with an n-tower in the box is closed; the space of rescaled n-towers is compact and the shift on it is continuous; and a TIP defined by balls with (T1) to (T3) is singular if and only if (T4) holds for some n′.*

Method: exists (classical local existence, Cauchy stability, compactness). Points to attack first: the convergence of towers at strongly boosted slices; the compactness of D⁺ for flat data on a ball; margins at the edge of U_j; that COMBINE Theorem 2 is used with towers as "end points"; that (T2) is not too strong for vertices with κ\* = 1.
*If it fails:* the list is {M1′, M2, M3 (a′)–(d), M4}, and M3A Section 9 gives the next targets.

**Run 2. M1′ for weak concentrations.** M1′ is one of three statements for weak censorship, and the one with the best partial results.
> **First theorem.** *Let x ∈ X_R, and suppose that null infinity is lost at retarded time u\* < ∞ in the direction ω₀, and that no singular TIP with compact trace is finally unenclosed. Then there is c > 0, independent of v, such that every late incoming cone T_v has, near ω₀ and before u\*, a ball on which mass/radius ≥ c.*

So dispersion of weak vacuum concentrations is proved, and only strong objects remain. Method: partly (S1_WEAK Theorem 2 bounds the energy up to u\* outside solid angle CM/v; stability of Minkowski space treats small data at one scale). The passage from "small mass ratio at every scale" to "small critical norm" is the first failing line; UNCERTAINTY 3.1 shows that it cannot be local. For the strong objects (infinitely many small black holes that run to infinity) there is **no method**.

**Run 3. Problem O₁, one identity.**
> **First theorem.** *For a homothetic vacuum vertex with regular center and (M), there is an identity over P that expresses ∮w|χ̂|² on a section of N, w > 0, by quantities with a sign or by quantities that vanish only for flat space.*

This is what [SI] 8.4 asks for. Tests before any proof: Kasner; g_ε; formal exteriors with sup|χ̂| = 2.31 and 2.44 (no center, so the identity must fail); the sigma model. **There is no method**, only the list of failures in 3.3. The run is justified because M4 occurs in every theorem, and not because success is near.

### 6.2 Smaller tasks with a method
| task | effect |
|---|---|
| change of slice for boosted ends with smallness in J derivatives ([RBif] 3.2) | removes the outline from 5.1.14; the preprint stays |
| (Set₂): settling at both ends for a dense set of data with r^{−1} tails near Kerr | closes near two-ended Kerr in 𝒟. First failing line: data with cut tails are not small in the norms of the known theorems. No method for this part |
| M3 (a′) by a second normal form | useful only if Run 1 fails |
| M11, comparison of affine lengths on incoming cones | needed for the per-direction definition only |

### 6.3 What has no method
- **M4** for homothetic, echoing, and chaotic limit sets.
- **(C_σ)**, as M2: creation of high frequency from bounded first derivatives. The fixed-background linear case is not an obstacle; the nonlinear case is.
- M1′ for strong objects; M6 for large data; M8′ for one-ended interiors; M9 in class X.
- Each assumed statement can be false. A stable naked vacuum end with a tower refutes M4 and weak censorship [HERE, by Theorem A, if its visibility and the bound on Λ persist]. No result here excludes it.

---

## 7. Limits of this file

**Read in full:** ESTABLISHED, TOP_DOWN_2, REVIEW_TWO_LINKS, INFORMATION, STABLE_HIDDEN, DIMENSION_DIAL, FINITE_SMOOTHNESS, CONE_HIDDEN, RELATIVE_PHASE, KASNER_MODE, MARGIN, SHEAR_INEQUALITY, HIGHER_SPIN, CENTER_MASS, UNCERTAINTY, TWIST_MODE, BIFURCATION, REVIEW_BIFURCATION, M3A, S1_VACUUM, S1_WEAK, COMBINE, STRAIN_TRAP, L2_L3, EPS_REGULARITY, FULL_WCC_REDUCTION, TOP_DOWN, EXTERIOR, RATE_ONE. "Read" does not mean that I checked each proof.
**Read in part:** SLAB_CAUCHY (Sections 3, 4), REVIEW_WCC_REDUCTIONS (Sections 1 to 3 in part), TRAPPED_TO_SCRI (Sections 3 to 5), HORIZON_LOSS and DIRECTION (search lines only).
**Not read:** all other files. In particular TWIST, HIDDEN, FAMILY, FAMILY_SPHERES, CENTER, VACUUM_VERTEX, BOTH_CONES, INTERFERENCE, INVERSION, PARITY, SLAB_FULL, SCC_DENSITY, FULL_SCC_REDUCTION, NECK2, EXTREMAL, DEGENERATE, the reviews of the independent group, and all scripts. Statements from them are quoted through the files above.
**No external source was opened, and no computation was made.**
**New and not reviewed:** the definition in 2.1; towers, Lemma A, Theorem L; M1′, M7′, M10′; the proofs in 2.5, 2.6; the equivalence of M1′ with Definition W given Theorem L; the remark on σ in 3.1.
**Three places where an error is most likely:** (1) Lemma A (iii), that each U_{j+1} of the limit lies in the maximal development of y; (2) condition (T2), which can hide a part of M3 (d); (3) step 3 of Theorem L, that hidden limit germs give enclosures that meet P at arbitrarily late points.

**Plain meaning.** We looked at everything found so far and asked what is still needed. Generic weak censorship now rests on three unproved statements in place of four, if a new short argument of this file survives a check. They say: (1) if all singular points are covered, then distant observers lose nothing; (2) zoomed pictures of an uncovered singular point stay bounded; (3) an uncovered repeating collapse is never stable. The third is the center of the problem, and nobody has a method for it.
**Implication:** the list is shorter and several statements are weaker, but one is stronger than before. **Verdict: good for the structure, neutral for the conjectures.**
