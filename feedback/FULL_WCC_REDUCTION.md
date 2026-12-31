# Reduction of weak cosmic censorship without symmetry to four statements (2026-12-30)

One author, no second reader. Check script: `full_wcc/dust_check.py` with log.
Evidence levels: **PROVED** (argument written here, from standard theorems that are named); **CITED** (read at the source, proof not checked); **CONDITIONAL** (on a named statement); **CONJECTURE**.
C99Q = Christodoulou, "On the global initial value problem and the issue of singularities", Class. Quantum Grav. 16 (1999) A23 (local PDF, read). C99 = Christodoulou, Ann. of Math. 149 (1999) 183.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem A.** Let the data space be a Baire space in which Cauchy stability on compact regions holds. Then "complete future null infinity" is a countable intersection of open conditions. So **weak cosmic censorship for a residual set of data is equivalent to density: every datum is a limit of data with complete null infinity.** It fails if and only if there is an open set of data for which null infinity is lost within a bounded retarded time | PROVED (Section 2) |
| 0.2 | **Proposition 3.** An outer trapped surface S = ∂Ω cannot have any point of Ω in the past of a regular segment of null infinity. No assumption of predictability is made, and nothing is assumed after that segment | PROVED (Section 3) |
| 0.3 | **Christodoulou's implication.** C99Q states without proof that his trapped surface conjecture "would imply weak cosmic censorship". For a single development this does not follow: there is a dust spacetime with his property, stable in its symmetry class, in which null infinity is incomplete. The repair is one extra clause: the trapped surface must enclose a point of the past set P | PROVED, dust example (3.4). For vacuum the clause is needed by the argument; no vacuum example is known |
| 0.4 | **Lemma 4.** Each visible past set P with compact trace contains a *minimal* one. This is the exact replacement of "first singular point on the central line". It is never the past of a point where the metric extends | PROVED (Section 4) |
| 0.5 | **Theorem B.** Statements S1 to S4 (Section 5) imply weak cosmic censorship | PROVED |
| 0.6 | **Attack on S1** (no loss of null infinity without a singularity at finite distance). Reduced to one growth bound for angular derivatives of the radiation. First unproved line: (8.2), a weighted form of a published theorem. First line for which I know no method: the exclusion of (8.4) | CONDITIONAL, then open |

**What this does not do.** It proves no case of censorship without symmetry. S2 contains the main difficulty, and no part of it is known for general cones.

---

## 1. Precise formulation

**1.1 Data space.** X is a set of complete, one-ended, asymptotically flat data x = (H,g,k) on ℝ³, vacuum or Einstein–scalar, with a topology such that:
- (X1) X is a Baire space (for example completely metrizable);
- (X2) *Cauchy stability:* let x₀ ∈ X and let Z be a compact subset of the maximal development M(x₀). For x near x₀ the development M(x) contains a region that is diffeomorphic to a neighborhood of J⁻(Z)∩J⁺(H), and the metrics are close in C²;
- (X3) near spatial infinity each x has an initial segment of regular null infinity, locally uniformly in x (1.4).

*Main example.* X_R = smooth data that agree with a slice of some Kerr metric outside the ball B_R, with the C^∞ topology. The constraints are closed conditions, so X_R is completely metrizable: (X1). (X2) is classical. (X3) is clear, since the exterior is exactly Kerr there. Data of this kind are dense in larger classes of vacuum data (Corvino–Schoen). For general decaying data (X3) is the corollary of Christodoulou–Klainerman and Klainerman–Nicolò quoted in C99Q.

*Warning.* (X2) excludes topologies below the level of local well-posedness, for example the energy norm of NOSYM_INSTABILITY.md. There Theorem A is not available, and this is right: in that norm small black holes are dense near regular points too.

**1.2 Completeness (C99Q, p. A26).** Fix a ball B₀, with C₀⁺ = ∂J⁺(B₀) in the exterior region of (X3). For a domain B ⊃ B₀ with smooth boundary let C_B⁻ be the future boundary of the domain of dependence of B, ruled by null geodesics with initial tangent T−N on ∂B. Let ℓ_B(x) be the infimum over the generators of the affine length of the part after C₀⁺. (I use only B for which C_B⁻ meets C₀⁺ transversally in the region of (X3).) Put
 Λ_R(x) = sup{ℓ_B(x) : B ⊃ B_R}, Λ(x) = lim_{R→∞}Λ_R(x) ∈ [0,∞].
**Definition.** x has complete future null infinity if Λ(x) = ∞. This implies Christodoulou's condition (he asks for one B for each length, I ask for arbitrarily large B).

**1.3 Generic** = on a residual set (a countable intersection of open dense sets). Remarks on codimension and probability: 6.6.

**1.4 Regular segment of null infinity up to u₁.** An open part W(u₁) = {v ≥ V(u₁), u ≤ u₁} of J⁺(H) with smooth functions u, v, whose level sets are outgoing and incoming null hypersurfaces, such that
- (R1) du(k) ≥ 0 and dv(k) ≥ 0 for future causal k. The boundary of W(u₁) in M is contained in H ∪ {v = V(u₁)} ∪ {u = u₁}. The generators of {u = const} reach every v;
- (R2) {v ≤ c} ∩ W(u₁) is compact for every c;
- (R3) r ≥ cv, and there is a unit timelike field T with, for null k and E = −g(T,k): dv(k) ≤ CE and |(L_Tg)(k,k)| ≤ C(r⁻¹E du(k) + r^{−1−δ}E dv(k));
- (R4) for c large, T_c := {v = c} is part of C_B⁻ for some B = B_c ⊃ B_{R(c)}, R(c) → ∞, and u is asymptotically the affine parameter of its generators, counted from C₀⁺, with error → 0 on W(u₁).

(R3) holds for a metric in Bondi form with the usual orders: the worst term is r⁻¹N_{AB}k^Ak^B with |k^A|² ≤ Cdu(k)dv(k). C depends on u₁.
u*(x) := supremum of the u₁ for which this holds. 𝓘(x) := ∪_{u₁<u*}I⁻(W(u₁)), the visible region.
**By (R4), Λ(x) ≥ u*(x).** So u* = ∞ implies complete null infinity.

**1.5 Past sets.** TIP = terminal indecomposable past set = I⁻(η) for a future inextendible causal curve η in M. Its trace is P∩H. P is *visible* if P ⊂ 𝓘(x).

---

## 2. Theorem A: the generic statement is a density statement

**Lemma 2.1 [PROVED].** {x : Λ_R(x) > A} is open, for all R and A.
*Proof.* Let ℓ_B(x₀) > A′ > A, B ⊃ B_R. The null normals from ∂B are defined up to length A′ after C₀⁺, and they stay on C_B⁻. So strictly before that length there are no focal points and no crossings. Let Z be the image; it is compact. By (X2) the null normals of a nearby x exist up to length A″ ∈ (A,A′). The map (z,s) ↦ γ_z(s) is an injective immersion of a compact set, up to its regular beginning. This property is open in C¹. The hitting parameter of C₀⁺ is continuous by transversality in the exterior region. A null normal of ∂B leaves the boundary of the domain of dependence only at a focal or crossing point. So ℓ_B(x) ≥ A″ > A. ∎

**Theorem A [PROVED].** Let (X1), (X2), (X3) hold. The following are equivalent.
- (i) Λ = ∞ on a residual set.
- (ii) Λ = ∞ on a dense set.
- (iii) There is no nonempty open set 𝒪 with Λ_R ≤ n on 𝒪, for any numbers R, n.
- (iv) F = ∅, where F is the set of x with Λ(x) < ∞ at which every Λ_{R′} (R′ integer, Λ_{R′}(x) < ∞) is continuous.

*Proof.* {Λ = ∞} = ∩_{R,n}{Λ_R > n}, and each set is open. (i)⇒(ii): Baire. (ii)⇒(iii): clear. (iii)⇒(i): each {Λ_R > n} is open, and dense by (iii). (ii)⇒(iv): let x ∈ F with Λ_{R′}(x) < ∞. Near x there are points with Λ_{R′} = ∞. This contradicts continuity. (iv)⇒(iii): let 𝒪 be as in (iii). Then Λ_{R′} ≤ n on 𝒪 for all integers R′ ≥ R. A lower semicontinuous real function on a Baire space is continuous on a residual set. So the Λ_{R′}, R′ ≥ R, have a common point of continuity x ∈ 𝒪, and Λ(x) ≤ n. If Λ_{R′}(x) < ∞ also for some R′ < R, restrict F to large R′; the proof of (ii)⇒(iv) needs only one R′. ∎

**Corollary 2.2 (one step is enough) [PROVED].** Censorship is generic if each x ∈ F has a number δ(x) > 0 and a sequence x_k → x in X with Λ(x_k) ≥ Λ(x)+δ(x).
*Proof.* For x ∈ F and R′ large, Λ(x_k) ≤ Λ_{R′}(x_k) → Λ_{R′}(x), and Λ_{R′}(x) → Λ(x). So limsup Λ(x_k) ≤ Λ(x). Hence F = ∅. ∎

**Meaning.**
- One good perturbation near each bad datum is sufficient. A family, a codimension, and a probability law are not needed for the residual statement.
- It is not necessary to control the perturbed solution for all time. It must only survive a definite time δ longer. δ may depend on x, but not on k. If the gain tends to 0 with k, nothing follows.
- One may assume that x lies in an open set of naked data with continuous Λ. All nearby data are then also naked, at almost the same time.
- The hypothesis (X2) is the price. For the class BV or for scale-critical data without symmetry, (X2) is not known.

---

## 3. Trapped surfaces are hidden, up to the first loss of null infinity

Null energy condition: Ric(k,k) ≥ 0 (true for vacuum and scalar field).
**Outer trapped enclosure:** a compact region Ω with smooth boundary S in a Cauchy hypersurface Σ ⊂ J⁺(H), with outgoing null expansion θ⁺ < 0 on S. No condition on the ingoing expansion.

**Lemma 3.1 [PROVED].** Let u₁ < u*(x). Let η be a future inextendible causal curve in J⁻(W(u₁))∩J⁺(H). Then η is finally in W(u₁) and v → ∞ on it. If η is a null geodesic, it is complete.
*Proof.* A causal curve from a point outside W(u₁) into W(u₁) must enter through T := {v = V(u₁)}∩W(u₁), because u increases to the future. T is compact by (R2). So η ⊂ W(u₁) ∪ (J⁻(T)∩J⁺(H)). The second set is compact, since M is globally hyperbolic. An inextendible causal curve finally leaves every compact set. So η is finally in W(u₁), and it leaves each {v ≤ c}. For a null geodesic, (R3) gives d log E ≤ C(r⁻¹du + r^{−1−δ}dv). u is bounded and r ≥ cv. So E is bounded. Then dv/ds ≤ C′, and v → ∞ needs infinite affine length. ∎

**Consequence.** No single W(u₁), u₁ < u*, sees a TIP with compact trace. A visible one is seen only in the limit u₁ → u*.

**Proposition 3.2 [PROVED].** If S = ∂Ω is an outer trapped enclosure, then Ω∩𝓘(x) = ∅.
*Proof.* Let a ∈ Ω∩I⁻(W(u₁)), u₁ < u*.
1. *Points on the boundary of the future of Ω.* There is p ∈ W(u₁)∩J⁺(Ω). Go from p along the generator of {u = u(p)} to the point p_c with v = c. Follow the generator of T_c from p_c to the past, down to a point z_c ∈ H. J⁺(Ω)∩H ⊂ Ω∩H is bounded, and z_c → infinity. So z_c ∉ J⁺(Ω) for c large. J⁺(Ω) is closed. So there is a first point q_c of this generator in J⁺(Ω), with q_c ∈ ∂J⁺(Ω), v(q_c) = c, u(q_c) ≤ u₁, q_c ∉ Ω.
2. *Focusing.* q_c lies on a null geodesic η_c ⊂ ∂J⁺(Ω) that starts on S, orthogonal and outgoing, without focal point before q_c. With fixed normalization on S, θ⁺ ≤ −θ₀ < 0 gives affine length at most 2/θ₀.
3. *Limit.* Let c → ∞. The initial vectors converge on a subsequence. Let η be the maximal geodesic of the limit. If η exists up to parameter 2/θ₀, the q_c have a limit point in M. This contradicts v(q_c) → ∞ and (R2). So η is future inextendible with finite affine length.
4. *Contradiction.* η_c ⊂ J⁻(W(u₁)) ⊂ W(u₁)∪J⁻(T), a set that is closed in J⁺(H). So η is contained in it. The proof of Lemma 3.1 uses only this. So η is complete. ∎

**Comparison.** The textbook theorem (Hawking–Ellis 9.2.1; corrected by Claudel, gr-qc/0005031) assumes the predictability of the region near all of null infinity. This is close to the conclusion of censorship. Here the assumption is only that a segment is regular. The proof idea is the classical one.

**Corollary 3.3 [PROVED].** A visible TIP P has P∩Ω = ∅ for every outer trapped enclosure. In particular it closes NOSYM_INSTABILITY.md 5.3: a trapped sphere around the end of P hides P, with no global hypothesis.

**3.4 Christodoulou's conjecture and its implication.** *Conjecture (C99Q, p. A34):* for generic data, if P is a TIP whose trace has compact closure K, then for any open D ⊃ K the domain of dependence of D contains a closed trapped surface. "This conjecture would imply weak cosmic censorship." No proof is given there. The survey of Luk (ICM) repeats the conjecture; I found no proof of the implication.
- **The gap.** The domain of dependence of K can be larger than the closure of P. A black hole can form inside it without any relation to the end of P. Then the property holds for P trivially, and P can be visible.
- **Example [PROVED for dust].** Spherical dust with an inner ball (mass 1, radius 10, at rest) and two outer layers of very small mass at radius 1000 and 2000, the outer one with inward velocity 0.2 (positive density everywhere, so that a crossing is a singularity). The inner ball is trapped at time 34. The layers cross at time 5039 and radius 987, where 2M/r = 0.002 (`dust_check.log`). Let P be a TIP that ends at the crossing. Its trace contains the ball of radius 1500, because light from there needs at most time 2574. So the domain of dependence of K contains the inner trapped spheres. All TIPs that end at the inner singularity have trapped spheres near them. All later TIPs contain a TIP of these two types. So the development has Christodoulou's property. But the crossing is visible from infinity, and the smooth maximal development has incomplete null infinity. The example is stable under small changes of spherical dust data.
- *What it shows.* The implication is not a theorem of causal geometry with an energy condition. It does not show that the implication is false in vacuum. "One trapped surface implies complete null infinity" is false for dust; it holds in spherical symmetry for matter with an extension principle (Dafermos gr-qc/0403032). Without symmetry it is open.
- **Repair.** Replace "contains a closed trapped surface" by "contains an outer trapped enclosure Ω with Ω∩P ≠ ∅". Then P is not visible, by 3.3. In spherical symmetry this is what C99 proves. The local part is still not enough: S1 is needed too (Section 5).

---

## 4. Minimal past sets replace the central line

**Lemma 4.1 [PROVED].** Let P be a TIP whose trace has compact closure. Then P contains a TIP P₀ that is minimal with respect to inclusion. If P is visible, P₀ is visible.
*Proof.* By Zorn's lemma it is sufficient to find a TIP inside each chain. Let μ be a finite measure on M equivalent to the volume. If P ⊂ Q are TIPs with μ(P) = μ(Q), then Q ⊂ closure of P, so Q ⊂ P, since P is the interior of its closure. So the chain has a minimum, or a decreasing sequence P_k is cofinal in it. Write P_k = I⁻(η_k), with η_k ⊂ P_k timelike, inextendible, starting on H in a fixed compact set. A subsequence converges to a future inextendible causal curve η from H. For k ≥ j, η_k ⊂ P_j. So η ⊂ closure of P_j, and I⁻(η) ⊂ P_j for every j. ∎
(For compact Cauchy surfaces the existence of minimal TIPs is a theorem of arXiv:2403.07782. The proof there uses the same kind of measure.)

**Lemma 4.2 [PROVED].** Let P be minimal. (i) Every future inextendible causal curve η in the closure of P has I⁻(η) = P. (ii) Each point of ∂P∩M lies on a null geodesic in ∂P that is future inextendible, and its past is P. (iii) P is not the past of a point p of a larger smooth spacetime M̂ ⊃ M.
*Proof.* (i) I⁻(η) ⊂ P is a TIP. (ii) Standard for boundaries of past sets, with (i). (iii) Such a p lies on the Cauchy horizon of H in M̂. H has no edge. So a null generator of the horizon goes from p to the past inside the horizon. For a point q ≠ p on it, I⁻(q)∩M is a TIP strictly smaller than P. ∎

**Meaning.** All generators of the past cone of P "end at the same point", in every collapse. Singularities on rings, on null pieces, or on surfaces do not need separate treatment at this step: one takes a minimal element. (iii) says that regular parts of a Cauchy horizon are never minimal. What is lost against spherical symmetry: P can have large size, caustics at all scales, and no preferred world line.

---

## 5. The list, and Theorem B

F is the set in Theorem A (iv).

**S1 (null infinity is lost only through a visible singularity at finite distance).** *For x ∈ X with u*(x) < ∞, there is a visible TIP whose trace has compact closure.*

**S2 (geometry of the cone of one visible minimal TIP).** *For x ∈ F: if x has visible TIPs with compact trace, then one of the minimal ones, P, has this property. Near its end N = ∂P is a smooth incoming null hypersurface with sections S_n that leave every compact set, on which*
 (5.1) sup_{S_n} e^{−t−B}·(−¼Jθ_Lθ_k)⁺ → 0,
 *and the blueshift exponent B on N exceeds the loss of regularity on N in the norm of X.*
(Notation of NOSYM_INSTABILITY.md 3: e^{−2t} = area element, B = accumulated shear and scalar flux. For exterior perturbations in L^∞_v the second condition is e^{ℓt−B} → 0, with ℓ the loss rate of (Q_ℓ) there. For smooth X it must be replaced by a growing direction of the interior, see 6.4.)

**S3 (trapping).** *Let x ∈ F and P as in S2. There are x_k → x in X and TIPs P_k of x_k with traces converging to that of P, such that x_k has an outer trapped enclosure Ω_k with Ω_k∩P_k ≠ ∅.*

**S4 (no second visible singularity at once).** *Let x ∈ F and x_k as in S3. There are δ > 0 and data x′_k → x such that, for infinitely many k, every TIP of x′_k with compact trace in ∪_{u₁<min(u*, Λ(x)+δ)}I⁻(W(u₁)) meets an outer trapped enclosure.* (x′_k = x_k is the natural choice.)

**Theorem B [PROVED].** (X1) to (X3) and S1 to S4 imply: Λ = ∞ on a residual subset of X. So generic data have complete future null infinity.
*Proof.* By Theorem A it is sufficient that F = ∅. Let x ∈ F.
1. u*(x) ≤ Λ(x) < ∞ by 1.4. S1 gives a visible TIP with compact trace. Lemma 4.1 gives a minimal one. S2 gives P with (5.1) and the blueshift condition. S3 gives x_k, and S4 gives x′_k → x and δ.
2. Suppose u*(x′_k) < Λ(x)+δ for one of the infinitely many k in S4. Then S1 for x′_k gives a visible TIP Q of x′_k with compact trace. By S4, Q meets an outer trapped enclosure Ω. By Proposition 3.2, Ω∩𝓘(x′_k) = ∅. But Q ⊂ 𝓘(x′_k). Contradiction.
3. So Λ(x′_k) ≥ u*(x′_k) ≥ Λ(x)+δ for infinitely many k. Corollary 2.2 excludes this for x ∈ F. ∎

**Shorter form.** S2, S3, S4 enter only through one statement: **S\*:** *for x ∈ F there are δ > 0 and x′_k → x with the property in S4.* So S1 and S\* imply censorship.

**What is necessary.**
- S\* and S2, S3, S4 are statements on F. If generic censorship holds, F = ∅, and they are true trivially. So **given S1, S\* is equivalent to generic censorship.** This is the exact content of the local part.
- S1 is not implied by censorship in the weak sense of 1.2. It is necessary if one wants *regular* complete null infinity for every datum without visible singularities.

**In spherical symmetry** (scalar field, BV) all four are theorems: S1 and S4 by the extension principle for r > 0 and Dafermos's argument, S2 by C99 with the 1993 extension theorem, S3 by C99 with the 1991 criterion.

---

## 6. Steps (A) to (F) without symmetry

### 6.1 (A) Extension criterion
- *Analog.* There is ε₀ such that a minimal TIP P does not exist if a scale-invariant norm of the solution in P near its end is below ε₀.
- *Published.* Klainerman–Rodnianski 0801.1709: the solution in a constant mean curvature foliation continues while ‖k‖_∞+‖∇log n‖_∞ is bounded. Wang 1004.2938: the L¹ norm in time of these sup norms is enough. That norm is scale-invariant, but it is global in space, tied to the foliation, and has no small threshold. Shao 1008.1605: scalar and Maxwell fields. Klainerman–Rodnianski–Szeftel 1204.1767: time of existence from the L² norm of curvature. This is half a derivative above scaling, so it does not see concentration at the critical level.
- *Weakest missing statement.* The analog for one minimal P only, with N regular. By Lemma 4.2 (iii), "extends" is a contradiction, so one obtains a lower bound of the norm at each minimal P.
- *Counterexamples to natural forms.* "Mass ratio on the past cone tends to 0 implies regular" is false at absolutely continuous regularity already in spherical symmetry, if the unpublished construction quoted in the October 2026 draft of Cicortas and others is right (PRIOR_WORK_6.md 4.1). The Hawking mass can be negative on distorted spheres, so it cannot be the only quantity.
- *What must be true:* flat space is the only self-similar or scale-recurrent solution with small invariant norm. *If it holds:* S2 needs only the study of non-small cones.

### 6.2 (B) Persistent concentration
- *Analog.* On N the blueshift exponent B → ∞ on each generator (or on enough generators), with bounded geometry on a sequence of scales.
- *Published.* Spherical symmetry only: C99; An–Chen–He 2612.33501. Nothing found without symmetry, not even one bound.
- *Weakest missing statement.* S2.
- *Doubts.* The self-similar vacuum cones of Rodnianski–Shlapentokh-Rothman (1912.08478, 2204.09891) have a generator with no blueshift relative to its area radius (CONE_GENERAL.md 6.3, formal). For strongly concentrated twist, exterior pulses then have no positive exponent there. If such naked solutions existed with regular data, the blueshift clause of S2 would fail for the exterior mechanism. The known vacuum examples have limited regularity across a cone, so they are not in X_R. Oscillating (BKL) behavior and caustics at all scales are not excluded for minimal P.

### 6.3 (C) Trapped surface criterion
- *Analog.* A section of N is trapped if the outgoing energy exceeds (2/β₀)e^{−t−B}·A pointwise.
- *Published.* Christodoulou 0805.3880; Klainerman–Rodnianski 0912.5097; Klainerman–Luk–Rodnianski 1302.5951; An–Luk 1409.6270; for an arbitrary smooth incoming cone in vacuum: Luk–Rodnianski 1301.1072. The exact formula: NOSYM_INSTABILITY.md 3.
- *Missing.* Only uniform existence over infinitely many scales, (Q_ℓ). This is part of S3.

### 6.4 (D) Instability
- *Analog.* S3.
- *Published.* Spherical N: Li–Liu 1710.02422; An 2401.02003. Nearly round self-similar N: An–Wu 2609.04723. Interior perturbations of examples: Li 2508.07655, Li–Li 2609.15107. All N in the energy norm: NOSYM_INSTABILITY.md, Theorem 1 (vacuum input: 1301.1072 and its companion). This norm is too weak for (X2).
- *Weakest missing statement.* S3 for cones that are not nearly round.
- **A conflict between classes.** Exterior pulses work in rough classes (exponent below κ/(1−κ)). There (X2) is not known without symmetry. In smooth classes (X2) holds, and exterior pulses vanish to infinite order at N, so they do not trap. For X = X_R, S3 therefore needs a perturbation of the *interior*. This is open even in spherical symmetry for smooth data (ROUTE_TRAP.md, GROWTH_A.md 7). By Theorem A one needs only one perturbation for each datum, not a family.

### 6.5 (E) From trapped surfaces to null infinity
- *Published.* Spherical symmetry: gr-qc/0403032; 1107.0949. Near Kerr: 2104.11857 with 2205.14808; 2104.08222; preprints 2606.28253 and 2609.40068. Near large dispersing scalar solutions: Luk–Oh 2108.13379. Near every spherical scalar collapse solution: GAUGE_IVP.md (own, given 2606.28253).
- *Here.* The final state conjecture is **not** needed. Proposition 3.2 with Corollary 2.2 replaces it by S1 and S4, which concern a time interval of length δ.
- *Counterexample to the natural form.* "One trapped surface implies complete null infinity" is false for dust (3.4).
- *Cauchy horizons of Kerr type* (Dafermos–Luk 1710.01722) do not matter for this step. They lie inside black holes, and TIPs that end there have non-compact trace or lie in an outer trapped enclosure in the subextremal case. *Angular momentum* enters only in S2 (twist) and through extremal horizons: an extremal black hole can form without trapped surface (2402.10190). So "not enclosed" does not mean "visible". S4 speaks only about visible sets, so it is not in conflict with this.

### 6.6 (F) Genericity
- *Residual:* Theorem A. No separate genericity theorem is needed.
- *Codimension one or two* (C99): stronger than residual. It is not needed.
- *Probability:* WCC.md, Theorem 4 gives "almost surely, the *first* singular label is not naked". It does not treat later visible singularities outside an existing black hole, since "the first visible one" is not a stopping time. The residual version has no such problem. This is a reason to prefer it.
- *2+1 dimensions:* open and dense sets, Cicortas 2605.19143.

---

## 7. Ranking (easiest first)

| rank | statement | published part | first missing step |
|---|---|---|---|
| 1 | S3, rough exterior class | spherical and nearly round cones | (Q_ℓ) with ℓ below the blueshift rate for one cone that is not nearly round |
| 2 | S1 | near Kerr and Minkowski; short retarded time for large data: Li–Zhu 1406.0048, 1502.06257 | (8.4) |
| 3 | S4 | spherical symmetry | uniform δ: the exterior of a black hole of radius → 0 placed at the end of P, for time δ |
| 4 | S3, smooth class | one threshold solution (2026 claims) | a growing direction for an arbitrary smooth interior |
| 5 | S2 | spherical symmetry | any bound on N |

S3 in the rough class was treated in NOSYM_INSTABILITY.md and CONE_GENERAL.md. S3 and S4 are not necessary for regular censorship in the sense that S1 is. So I attack S1.

---

## 8. Attack on S1

**Claim to prove.** x ∈ X_R, no visible TIP with compact trace. Then u*(x) = ∞.
Suppose u* < ∞.

**8.1 Step 1: all late incoming cones survive [PROVED].** *For each c, the set T_c = {v = c, u < u*} has compact closure in M.*
*Proof.* Let γ_ϑ be the generators of C_B⁻ that contain T_c, with affine parameter s, and s*(ϑ) the supremum of s with u < u*. s* is bounded, by Raychaudhuri's equation, since θ̲ < 0 on ∂B. Suppose (ϑ_n,s_n) → (ϑ,s_∞), s_n < s*(ϑ_n), and γ_ϑ does not reach s_∞. Then γ_ϑ is future inextendible on [0,s₁), s₁ ≤ s_∞. Let y ≪ γ_ϑ(s), s < s₁. For large n, y ≪ γ_{ϑ_n}(s) ∈ W(u₁) for some u₁ < u*. So I⁻(γ_ϑ) ⊂ 𝓘. This is a visible TIP. Its trace lies in the closure of B, which is compact. Contradiction. So limits exist in M. ∎
So a counterexample to S1 is regular on each finite cone, and becomes irregular only for v → ∞, u → u*.

**8.2 Step 2: scaling.** Fix v_j large and divide lengths by v_j. Then T_{v_j} is at distance 1, and the interval [0,u*) has length ũ_j = u*/v_j → 0. The cone C₀ is exactly Kerr, with all scale-invariant quantities O(1/v_j) in v ≥ v_j. On T_{v_j} the incoming shear has the invariant size
 (8.1) ε_j := v_j^{−1/2}·‖rχ̲̂‖_{L²_u([0,u*);W^{k,2}(S²))}(T_{v_j}).
The other quantities on T_{v_j} differ from their Kerr values on C₀ by O(ε_j+1/v_j), since they solve ordinary differential equations in u on an interval of length ũ_j (with loss of angular derivatives).

**8.3 Step 3: thin strip up to null infinity [NOT PROVED here; the natural statement].**
 (8.2) *Lemma Z. There are k and ε₀ such that: if the scaled data on C₀∩{v ≥ 1} are ε₀-close to Minkowski data in the smooth weighted norm, ũ ≤ ε₀, and ε_j ≤ ε₀, then the solution is regular on [0,ũ)×[1,∞)×S², up to and including u = ũ, with a regular segment of null infinity.*
- *Input.* On a finite v-interval this is the theorem of Luk–Rodnianski, quoted as Theorem "ext.thm" in 2009.08968, with u and v exchanged: the strip is thin in u, and χ̲̂, ω̲ are only in L²_uW^{3,2}. It does not use α̲, whose invariant size here is large.
- *Reason why v = ∞ should be harmless.* In the thin direction all quantities other than χ̲̂, ω̲ stay within Cũ^{1/2} of their values on C₀, and C₀ is known for all v. Only χ̲̂, ω̲ are transported in v, and ∂_v(rχ̲̂) = O(r⁻²) in terms of the other quantities.
- *What is not done.* Repeating the finite theorem on dyadic blocks fails: each block needs three angular derivatives of η, η̲ in L² on every sphere and returns only two there (the third only in L² of the cone). So one derivative is lost for each block. One must write the energy estimate for (β,(K,σ̌)), ((K,σ̌),β̲) on the whole half-line with weights in r. Li–Zhu 1406.0048 has such weights for large data, but with ε depending on norms of α̲. I see no obstruction in combining the two. I have not written it.

**8.4 Step 4: smallness on one late cone.** By 8.1 each ε_j is finite, once k angular derivatives of the foliation are controlled up to u*. Lemma Z gives the claim if
 (8.3) liminf_{j→∞} ε_j = 0.
Equivalently: S1 can fail only if, for all late cones,
 **(8.4) ‖rχ̲̂‖_{L²_uW^{k,2}}(T_v) ≥ c·v^{1/2}.**

**The first unproved line is Lemma Z (8.2). The first line for which I know no method is the negation of (8.4).** Known input for it:
- k = 0: the radiated energy up to u₁ < u* is at most the initial mass, uniformly in u₁ (positivity of the Bondi mass, not checked for this setting). So the norm with k = 0 is bounded at null infinity, better than needed by v^{1/2}.
- k ≥ 1: no bound. The energy does not control angular derivatives. Linear waves cannot give (8.4): on Minkowski space smooth data on one T_c give bounded angular derivatives of the radiation field. So (8.4) must be a nonlinear effect that is strong at every scale v.

**What a counterexample looks like.** Radiation of bounded energy, concentrated in angles that tend to 0 as v → ∞, in the retarded interval that ends at u*. A sequence of small clumps with rest masses m_i → 0 and Lorentz factors γ_i → ∞, with Σm_iγ_i finite, has this form. Each clump exists at finite distance and forms no visible singularity.
**What must be true for S1:** smooth data in a compact region cannot emit such a sequence. This is again a regularity statement for large data at the critical level (energy m at scale m), so S1 is **not** a soft statement. It is easier than S2 in one respect: the background is flat at the relevant scales.
**What follows if S1 fails for some data:** genericity could still help, because S1 is used in Theorem B only near points of F and for the sequence x′_k. The weaker S1 "for all x in some neighborhood of each point of F" is sufficient.

---

**Evidence level of the attack.** 8.1: PROVED. "S1 holds if (8.3) holds": CONDITIONAL on Lemma Z. (8.3) for all data: open.

---

## 9. Prior work

| channel | object | found |
|---|---|---|
| C99Q | read | formulation of completeness; trapped surface conjecture; implication stated without proof; the need for a dimensionless extension criterion (p. A27) |
| Luk, ICM survey, Section 4.4 | read in part | repeats the conjecture, "far out of reach"; calls C99Q a program |
| Shlapentokh-Rothman, survey, doi 10.5802/crmeca.284 | read in part | the conjecture "remains wide open"; ambiguities of "generic" and of the functional class; no reduction |
| Kommemi 1107.0949 | read in part | in spherical symmetry the trapped surface conjecture and a weaker one imply censorship; remark on TIPs with non-compact trace |
| Dafermos gr-qc/0403032 | TeX read in part | uses C99Q's completeness; spherical |
| Claudel gr-qc/0005031 | abstract | the textbook theorem on invisibility of trapped surfaces has a flaw; new proof under a stronger definition |
| 2403.07782 | TeX read in part | minimal TIPs, compact Cauchy surfaces |
| Li–Zhu 1406.0048 | theorem read | large data, short retarded time |
| Luk–Rodnianski in 2009.08968 | theorems read | thin strip, no symmetry |
| ProofAtlas, page on weak censorship (AI, August 2026) | page read | a route map: "obtain a prompt pointlike finite null tube" from an incomplete end. Same type of extraction problem as S1 and S2. It states that nothing is proved. It has no category argument in the visible text |
| Zenodo 20993243 (AI) | seen in WCC.md | claims a proof from a postulated scale law; no weight |
| arXiv listing (about 14 queries), web (7), Zenodo, GitHub, Physics Commons issues | titles | no reduction theorem without symmetry; no statement of Theorem A; no discussion of the gap in 3.4 |

Hexagon and alphaXiv were reached only through web search. This is weak coverage. The first generic Zenodo queries returned unrelated records; the title query returned three. **No claim of novelty.** Theorem A is short, and experts may know it.

---

## 10. Hostile pass

- 10.1 Theorem A depends on (X2) and on B with C_B⁻∩C₀⁺ in the exterior region. For X_R both are safe. "Residual" is weaker than what C99 proves in spherical symmetry.
- 10.2 Density is not easier than the original problem in its essential part. A dense set still needs one hiding perturbation for each naked datum. The gain: no family, no measure, and only a finite time gain.
- 10.3 S2 to S4 are statements on F, which should be empty. So they are true if censorship is true, and they carry information only as a route to the proof. S\* has the same content as censorship, given S1. This is unavoidable for a sharp reduction.
- 10.4 The second half of S2 ("exceeds the loss of regularity in the norm of X") is precise only for exterior perturbations in L^p_v (NOSYM_INSTABILITY.md, Theorem 3). For smooth X it is a program and not a sharp statement. S3 as written does not depend on it.
- 10.5 S4 permits x′_k different from x_k. With this freedom S3 is not used logically in the proof of Theorem B; it is the way to obtain S4. The logically minimal list is {S1, S\*}.
- 10.6 The dust example: I computed the two crossing layers as test layers and did not write one smooth density profile. Regularity of the metric functions at the crossing depends on the density there. It is assumed positive. The solution concept is "smooth development".
- 10.7 Lemma 3.1 uses that T is compact and lies in M. This holds by (R2) for u₁ < u*. The chart must include the exterior region down to H. This is (X3).
- 10.8 Proposition 3.2 needs Ω compact with boundary S. A trapped surface that does not bound is not covered. On H = ℝ³ every closed embedded surface bounds.
- 10.9 Bound of s* in 8.1: if θ̲ is not negative on all of ∂B, choose B with large round boundary in the Kerr region. This is the case for T_c.

**Verdict.** Good: the genericity step and the step "trapped surfaces hide the singularity" are now complete proofs without symmetry, and the final state conjecture is not needed. Bad: S2 has no known part outside spherical symmetry, and S1 is harder than it looks.

**Plain meaning.** To prove cosmic censorship for almost all collapses, it is enough to show this: near each bad collapse there is one collapse that stays good for a definite time longer. A trapped surface around the singular point always hides it, with no extra assumptions. What nobody can do yet is to show that an arbitrary visible singularity has a past light cone regular enough, and with enough amplification, to make such a trapped surface.
