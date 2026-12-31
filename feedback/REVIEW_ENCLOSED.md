# Referee report: the repaired notion "enclosed" (TOP_DOWN_4.md 1.4, 1.5) (2026-12-31)

One referee (AI), one session. Read in full: ESTABLISHED, TOP_DOWN_4, `lean/Towers/Main.lean`, `Stability.lean`, `Example.lean`, `review_reverse/Exit.lean`, LEAN_TOWERS. In part: REVIEW_STRONG (1, 2), REVERSE_ORDER (0 to 2.1), REVIEW_REVERSE (1 to 7), REVIEW_TOWERS (1 to 3), MARGIN (1 to 4), GAS_LIMIT (0 to 2), M1PRIME, STRONG_REDUCTION (2.3, 2.4), FULL_WCC_REDUCTION (3).
Script: `review_enclosed/check.py`, `check.log`. Lean: `lean/Towers/Exit.lean`.
[T4] = TOP_DOWN_4, [RS] = REVIEW_STRONG, [RR] = REVIEW_REVERSE, [RT] = REVIEW_TOWERS. ν = the function of [T4] 1.4. **E_A** = data with a near TIP that is unenclosed when every outer trapped region counts (version A); **E_ν** = the same with Definition 2 (this is "E" in [T4]).
**PROVED** = argument here, not refereed.

## 0. Result

**Is the repaired definition sound? Yes, after small repairs of the wording (Section 7). Count for weak censorship: unchanged, 3.**

| item | verdict |
|---|---|
| (a) Definitions 1, 2 | **hold after repair of wording.** Wrinkled regions are excluded. ν causes no problem for openness or closedness |
| (b) Lemma C | **holds after repair** of steps 1 to 4. A stronger form holds: small admissible enclosures do not even **meet** a fixed compact set (2.2) |
| (c) area does not work | **holds** |
| (c′) one fixed n loses the structure "countable union of closed sets" | holds as "not shown" |
| (d) closed sets, one number m | **holds** |
| (e) persistence, Theorem L, closed graph, M1′ and its partial results, hiding results, sigma model | **hold**; two clauses to add: slices in I⁺(Σ), and one clause in M1″ |
| (f) price | individual directions correct. **[T4] omits one consequence:** for weak censorship the three statements *together* become stronger. Version A asks for less there. Use version A for weak censorship and Definition 2 for strong censorship |
| Lean | `Towers/Exit.lean` builds; no `sorry`; standard axioms only |

**Implication:** the word "enclosed at small scales" now has content, and the chain stays valid. **Verdict: good for exactness, neutral for the conjectures.**

---

## 1. Item (a): Definitions 1 and 2

### 1.1 Well defined
All conditions in (e1), (e2) become weaker when n grows. So the infimum is attained and is explicit:
 (1.1) N = max{1, sup λ_max(h), sup 1/λ_min(h), ‖∂h‖_{L⁶}+‖k‖_{L⁶}, 1/min_{∂Ω}(−θ⁺), 1/(2−max_Ω|x|)},
eigenvalues and norms with respect to δ, and N = ∞ if θ⁺ ≥ 0 somewhere on ∂Ω.
- N uses pulled-back data only, so it is invariant under isometries. The chart Φ and the scale s are parts of the enclosure. "There is an admissible enclosure" contains no hidden choice.
- One geometric region can be used with several s. For s far below its size, h is large and N is large. So this gives no loophole.
- Admissible implies physical diameter of the slice ≤ 4√ν(s)·s → 0.

### 1.2 What the wording must say
1. Ω is nonempty. θ⁺ is taken for the future normal plus the normal that points **out of Ω**, on every component of ∂Ω.
2. **E_ν depends on ν and on the unit of length.** A change of unit replaces ν(s) by ν(λs). An end whose best quality numbers follow ν(s) exactly can change its status. This is harmless if ν and the unit are fixed once. All five statements must use the same ν.
3. ν > 1 needs s < exp(−e^{e}) = 2.6·10⁻⁷ (N ≥ 1 always). The definition is purely asymptotic.
4. Φ is only C². For "visible ⇒ unenclosed" smooth Φ slightly; θ⁺ < 0 is strict, and the image stays acausal.

### 1.3 The wrinkled region is excluded
Test in flat space, for the region of [RS] Lemma B: Ω′ has fixed extent d₀, small intrinsic diameter, and points with horizontal tangent plane (the net Z).
> **Fact [PROVED].** *If such a region has an enclosure of scale s with quality number n, then n ≥ c(log(1/s))^{2/3}, c = c(d₀) > 0.*

*Proof.* The slice has h-diameter ≤ 4√n·s and extent ≥ d₀. So the rapidity β satisfies e^β ≥ cd₀/(√n·s) somewhere, and β = 0 at Z. In flat space |dβ(∂_i)| ≤ |k(∂_i,·)|_h ≤ √n|k|_δ. Morrey's inequality gives osc β ≤ Cn^{3/2}. ∎
Explicit family (one fold, best chart, `check.log`): N ≥ 6.3, 9.4, 35.7, 163 at s = 10⁻⁶, 10⁻¹², 10⁻¹⁰⁰, 10⁻¹⁰⁰⁰, against ν(s) = 0.97, 1.20, 1.69, 2.05. So ν could grow like a small power of log(1/s) in flat space. The curvature of M forces the slower ν (2.1, step 3).
The general case is Lemma C.

### 1.4 Is ν harmless?
**Yes.** In the perturbation arguments the enclosure keeps its scale s. So ν(s) is a constant there, and no continuity or monotonicity of ν is used. Persistence needs ν → ∞. Lemma C needs ν ≤ log log log(1/s) (2.1). No other property enters. The Lean version has exactly the property ν → ∞ as hypothesis.

---

## 2. Item (b): Lemma C

### 2.1 Steps

| step | verdict | reason or repair |
|---|---|---|
| 1, inequality | **holds** | N = cosh β e₀+sinh β ν̂. sinh β·dβ(X) = −⟨∇_XN,e₀⟩−⟨N,∇_Xe₀⟩. The first term is ≤ \|k(X,·)\| sinh β. The second uses only the spatial part of N, since ∇_Xe₀ ⊥ e₀, so it is ≤ C_K sinh β·e^β for unit X |
| 1, Morrey | **holds** | osc_{B_r}β ≤ Cr^{1/2}n^p+C_K r n^p·s·sup e^β, for the sum and not term by term |
| 1 to 3, near ∂B₂ | **repair** | the curve of step 2 can leave B₂. Work on B_{2−1/(2n)}, which contains Ω with distance ≥ 1/(2n). The curve has coordinate length ≪ 1/n |
| 2 | **holds**, needs this argument | Put Λ = s·e^{β(z)}. On the coordinate ball of radius r = c/(C_K n^pΛ) β changes by ≤ 1 (for Λ ≥ n^p). Along the boost direction this ball gives e-length ≥ c/(C_K n^p), **independent of Λ**, and Λ falls at most by the factor e. After C_K n^p·L_K such steps the e-length exceeds 2L_K. The radii form a geometric series, dominated by the last one. So Λ ≤ exp(C_K n^p), as claimed |
| 2, "stably causal" | holds | M is globally hyperbolic. This is stable for slightly wider cones, and then causal curves in K have bounded e-length |
| 3, variation of β | **holds** | from steps 1, 2: osc β ≤ exp(C_K n^p) ≤ ⅛log(1/s) |
| 3, "within s^{1/5} of one null geodesic" | **holds, constant not stated** | N/cosh β is transported parallel up to an error exp(C_K n^p)·s^{1/4}. The curves in the slice have e-length ≤ exp(C_K n^p), so Gronwall costs exp(exp(C_K n^p)). **This double exponential is the reason for three logarithms.** With l = log log log(1/s) one needs C l^p ≤ e^l−3, true for small s. With ν = log log(1/s) this proof fails |
| 4, near a point | **holds** | a ≥ 1 at the base point, since ∇w is opposite to the boost: a = cosh β+sinh β. The normals differ by a rapidity ≤ n^p, so a ≥ exp(−n^p) |
| 4, along a segment | **holds** | Take spacelike 2-surfaces S_λ transversal to γ through γ(λ), and w = const on the null hypersurfaces that leave S_λ orthogonally in the direction opposite to γ′. The segments form a compact set, so the tube has a uniform width, ≫ s^{1/5}. There a ≥ c e^β ≥ 1 |
| 4, trace bound for tilted S | holds | Hess w(∇w,·) = ½d\|∇w\|² = 0. So tr_S does not depend on the tilt of S along ∇w |
| 5 | **holds** | At the maximum ∇w = aN+a·(outward normal) = aℓ. With H⃗ = trace of (∇_XY)^⊥ one has ⟨H⃗,ℓ⟩ = −θ⁺. So θ⁺ ≥ −C_K/a. The sign is correct |

**Lemma C holds.**

### 2.2 Stronger form
Lemma C permits enclosures that contain a point of K and run to the edge of M. The area example of [T4] is of this type. This case can be excluded too.
> **Lemma C⁺ [PROVED].** *Let K ⊂ I⁺(Σ) be compact. There is s_K > 0 such that no admissible enclosure of scale s < s_K has Φ(Ω)∩K ≠ ∅.*

*Proof.* Let a = Φ(z₀) ∈ K, z₀ ∈ Ω.
1. *Only the past of a is needed.* For slightly wider cones J⁻(K)∩J⁺(Σ) is still compact. Let K″ be a compact neighborhood of it. By Φ(B̄₂) ⊂ I⁺(Σ), a curve in the slice that starts near K and follows the boost direction **to the past** stays in K″ until it meets Σ, which it cannot do. So step 2 holds at each point of the slice that lies in the neighborhood considered: Λ ≤ exp(C_K n^p).
2. *Chains of balls.* The set used below need not be convex. Cover it by coordinate balls of radius exp(−C_K n^p). There are at most exp(C_K n^p) of them, and β changes by ≤ 1 on each. So steps 1 and 3 hold on each connected set whose image lies in K″, with constants of the same form.
3. *If β ≤ ¼log(1/s) at one point:* the component stays within s^{1/5} of a. Then the whole slice (over B_{2−1/(2n)}) is in K″, and Lemma C applies.
4. *Otherwise:* let γ be the null geodesic through a in the boost direction, extended to the past to Σ and to the future by a fixed small amount. Let w be the function of step 4 on a tube around γ. **w decreases along γ to the future.** Let D be the component of Ω∩{w∘Φ > w(a)−ε₀} that contains z₀. By 2. its image stays within s^{1/5} of γ, so it does not reach the lateral boundary of the tube. The past end of γ is at Σ, which the slice does not reach.
5. So max_{D̄} w ≥ w(a) is not attained on the cut {w = w(a)−ε₀}. It is attained on ∂Ω, and step 5 gives θ⁺ ≥ −C_K. The rescaled expansion is ≥ −C_K s > −1/n. Contradiction. ∎

**Consequences.**
- If P is enclosed, the enclosing regions Φ(Ω) themselves leave every compact set, not only their slices. This is what "enclosed at small scales" was meant to say.
- The condition Φ(B̄₂) ⊂ I⁺(Σ) of Definition 1 is used here. It must not be weakened.
- **Not covered:** regions that leave every compact set. So the limit named in [T4] line 89 stays: for spheres S_{u,v} of a hole at late v nothing is proved. A slice of small scale with such a boundary would have to be nearly an ingoing null cone near it.

---

## 3. Items (c), (d)

**(c) Area. Holds.** Let S = ∂Ω lie in the Schwarzschild part, r < 2M, a ∈ int Ω. The outgoing cone of S is a part of ∂J⁺(Ω) in this symmetry, and r → 0 along it at finite v. If a ≤ p for a later section point p, then p ∈ J⁺(a) with a in the interior of Ω. Small changes of a inside Ω give p ∈ I⁺(Ω), against p ∈ ∂J⁺(Ω). So a and the later section are not causally related. The set Ω∪(cone up to the section) is achronal and can be deformed to an acausal slice through a with the later section as boundary. θ⁺ depends on the section only and is < 0. The area tends to 0. By Lemma C⁺ these regions are not admissible for small s, since they contain the fixed point a.

**(c′) One n for all scales** (version B of [RS]). "Unenclosed" is then "for each n there are q, m such that …". This is a countable intersection inside an existence statement over ends. It is not shown to be a countable union of closed sets, and I see no direct proof. [T4] line 68 says "no longer shown"; this is correct. One has E_A ⊂ E_ν ⊂ E_B.

**(d) Holds.** *Let (y_k,𝒯_k) → (y,𝒯), and let (Φ,Ω) be an admissible enclosure of M(y), scale s < 1/m, a ∈ Φ(Ω)∩P_𝒯∩I⁺(q_l).* Use the embeddings ψ_k of [RR] 1.2. The pairs (ψ_k∘Φ,Ω) have the **same** s. By (1.1) N is continuous for fixed Φ, Ω under C¹ convergence of the metrics. So N_k < ν(s) for large k. Spacelike, acausal, and "in I⁺(Σ)" are open conditions on the compact set Φ(B̄₂). a ≪ q_j for some j, and q_l ≪ a; both are open. So y_k has such an enclosure. ∎
- One number m is sufficient, and the index κ of the Lean instance does not occur in the closed condition (Lean: `mem_unenc_iff`).
- The same proof gives REVERSE_ORDER Theorem 1 for E_ν, with the index for sup_P d(Σ,·). The repair "stability also on J⁺(Ω)∩J⁻(H)" of [RR] 1.2 is no longer needed, since enclosures lie in I⁺(Σ).

**Direction of semicontinuity.** Three facts must be kept apart:

| question | answer |
|---|---|
| admissible in the limit ⇒ admissible nearby? (needed) | **yes**, N is continuous for fixed (Φ,Ω) |
| weak H²×H¹ or C⁰ limits, surface moved (needed for persistence) | N of the approximants is **bounded** by a number n(limit, bounds), and does not converge to N of the limit: ‖∂h‖_{L⁶} can stay larger |
| a limit of admissible enclosures is admissible? (not needed) | **no.** Φ is only W^{2,6} in the limit, Ω_k has no compactness, and N < ν(s) is strict. No proof uses this |

---

## 4. Item (e): theorems that use the notion

| item | verdict | detail |
|---|---|---|
| Visible ⇒ unenclosed | **holds** | admissible enclosures are outer trapped regions in Cauchy hypersurfaces; smooth Φ first (1.2) |
| MARGIN Theorems 1, 2 | **hold** | H¹ ⊂ L⁶ and uniform convergence of h give (e1); margin δ/2. Choose the ball chart in U with Ω ⊂ B_{2−1/n}. In (E3) replace J⁺(H) by I⁺(Σ), and demand it for the whole ball Φ(B̄₂) |
| GAS_LIMIT Theorem 1, Corollary 3 | **hold** | \|∂h\|+\|k\| ≤ C gives (e1); same addition to (E′) |
| Theorem L, step 3 | **holds after one clause** | N ≤ n′(n,κ) at all late stages, and ν(s_j) → ∞. Achronal slices restricted to a smaller ball are acausal. **Missing in [T4]:** U_j⁺ ⊂ I⁺(Σ). Repair: demand Z_β(y) ⊂ I⁺(Σ) in (T5). Then U_j⁺ ⊂ J⁺(U₀⁺) ⊂ I⁺(Σ). [RT] Lemma 2 already treats only J⁺(H). This is a condition on the start of the tower inside (C_σ) |
| Closed graph of Γ_{l,m} | **holds** | Section 3 (d) |
| Signed M4′ | **holds**, well posed | (b) is the negation of the closed condition. Equivalent to "E_t is meagre" as before |
| M1′ | **holds**, weaker | since E_A ⊂ E_ν |
| M1PRIME, M1_SCENARIOS | **hold** | they use only "visible ⇒ unenclosed". "Weak one-center concentrations cause no loss" is a statement on late cones under "no visible TIP with compact trace". No enclosure occurs in it, so it reads as before |
| M1″ ⇒ M1′ | **gap, older than this change** | M1PRIME assumes that generic TIPs with **compact trace** are enclosed. [T4] assumes it for **near** TIPs only. A visible TIP with compact trace is not known to be near ([RS] 1.3). Add to M1″ the case "a visible TIP with compact trace that is not near", as one more case to exclude |
| Kasner sequences (MARGIN Theorem 5) | **hold**, given (E) | numbers below |
| Vertices of HIDDEN, FAMILY_SPHERES, FLRW control | **hold** | the homothety keeps N constant along the scales, if the sphere lies in a spacelike acausal ball |
| Sigma model, stable naked state | **still violates M4′** | the end is visible, so it meets no outer trapped region at all (the null energy condition holds). It is unenclosed for A, ν, and B. Where towers exist on an open set, E_t is not meagre |
| STRONG_REDUCTION Proposition 4 | **holds**, does not cover all admissible enclosures | as [T4] says |

**Kasner numbers** (slice t = 1, sphere of radius R × remaining time, best scale and chart, `check.log`):

| u | R | N |
|---|---|---|
| 1 | 11 | 5.00 |
| (1+√5)/2 | 11 | **6.30** (19.75 in the simplest chart) |
| (1+√5)/2 | 11.52 | 5.14 |
| 3 | 27.3 | 10.0 |
| 10 | 228 | 65.9 |

For 1 ≤ u ≤ (1+√5)/2 the numbers are bounded by those at the right end. So infinitely many epochs give admissible enclosures, and nonterminating sequences stay enclosed. For large u N grows without bound, but Theorem 5 of MARGIN does not use those epochs. The scale at which 6.30 < ν(s) begins is below exp(−exp(exp 6.3)). This has no effect on the limit statement.

---

## 5. Item (f): price and equivalence

**Individual statements** (Lean: `bad_anySize_subset`, `m1'_of_anySize`, `theoremL_anySize`):

| statement | with Definition 2 against version A |
|---|---|
| M1′, M10′, (Enc) | weaker |
| (C_σ) | **not comparable**: hypothesis and conclusion both become easier to satisfy |
| M4′ | stronger: more data, and outcome (b) is harder |
| (C_σ) ∧ M4′ ⇔ Theorem L | stronger |

**The equivalence stays valid.** With one ν everywhere: (C_σ) ∧ M4′ ⇔ E_ν is meagre; given this, M1′ ⇔ generic censorship. So the three statements ⇔ "Theorem L for E_ν, and generic censorship". The Lean theorems apply to the new instance without change.

**What [T4] does not say.** The conclusion on the right side is now stronger.
> **Fact [Lean: `anySize_of_graded`].** *The three statements with Definition 2 imply the three statements with version A* (M4′ at a residual set, or in the signed form at every datum). *The converse is not shown.*

*Reason.* Lean proves this for M1′ and Theorem L; (C_σ) and M4′ follow by `proposition4` and `exit_univ_iff`. Both lists contain generic censorship. The first list contains "E_ν is meagre", the second only "E_A is meagre".
- *What the difference contains.* A near end inside a black hole can be met late by large trapped spheres and by no small one, for example an end at a null boundary with bounded geometry. It is in E_ν and not in E_A. (That such an end has no small admissible enclosure is expected and not proved.) Definition 2 asks (C_σ) and M4′ to exclude such ends for generic data. This belongs to strong censorship. For weak censorship it is an unnecessary demand, since a visible end meets no enclosure of any size.
- **Recommendation.** Weak censorship (2.2, 2.3 of [T4]): version A, every outer trapped region counts. Strong censorship (2.4): Definition 2. The proof of Theorem L is the same for both.
- If "both conjectures" are counted together, Definition 2 can be used for both. The count is then as in [T4].

**Counts.** Weak, Definition W: 3, unchanged, for both versions. Strong: 5 listed, 7 by parts, unchanged. The repair moves content from (Enc) to {(C_σ), M4′}. It removes nothing.

---

## 6. Lean

New file `lean/Towers/Exit.lean` (402 lines). No existing Lean file changed except `Censorship/Index.lean` (one import, headline list). `INDEX.md` has a new Section 5.6.
- *Part 1* = the draft of [RR]: `stable_closed`, `stable_tails` (REVERSE_ORDER Theorem 2), `M4Exit` (signed M4′), `badTower_meagre_of_exit`, `exists_exit_iff`, `exit_univ_iff`, `weak_censorship_exit`.
- *Part 2*, new: `isClosed_unenc` (closed graph from one openness statement, the abstract form of Section 3 (d)); `Grading`, `Grading.setting` (index (i,κ); diameter s if N < ν(s), else 1); `enclosed_iff` (= Definition 2); `mem_unenc_iff`; `bad_anySize_subset`; `theoremL_anySize`; `m1'_of_anySize`; `anySize_of_graded`; `weak_censorship_graded`.

The statement in [T4] line 111, that the field `enclosure` holds with one constant for each (i,κ), is proved in Lean: C = max(1, 1/σ_κ), where ν(s) ≤ κ implies s ≥ σ_κ. "No theorem and no proof changes" is correct for the older chain.
In the library form of M4, "disjoint from `Hid`" is read for each (i,κ). For an unenclosed end this holds by `enclosed_of_hidden`. The signed M4′ does not contain this clause.

**Build.** `lake build Towers.Exit`: "Build completed successfully (3629 jobs)". `#print axioms`: `[propext, Classical.choice, Quot.sound]` for each of the 18 headline declarations. No `sorry`, no `axiom`, no `native_decide`.
**Not done:** `Towers.lean` does not import the new module, since I was told not to change other Lean files. So the plain command `lake build Towers` does not compile it. `Censorship.Index` was changed but **not rebuilt**; I checked the new lines in a separate file.
**Not in Lean:** Definition 1 itself, Lemma C, Lemma C⁺, Cauchy stability. They enter as fields or hypotheses.

---

## 7. Final wording

> **Fixed once:** a unit of length and ν(s) = log log log(1/s) for s < e^{−e}, ν(s) = 0 otherwise. The same ν is used in all statements.
>
> **Definition 1.** *An **enclosure of scale s > 0** in M(x) is a pair (Φ,Ω): Φ: B̄₂ ⊂ ℝ³ → M(x) a C² spacelike embedding with acausal image **contained in I⁺(Σ)**, Ω ⊂ B₂ **nonempty,** compact, with smooth boundary. (h,k) = the pulled-back data of s^{−2}g. θ⁺ = the expansion of ∂Ω, in s^{−2}g, along the future normal of Φ(B̄₂) plus the unit normal that points **out of Ω**. **N(Φ,Ω;s) is the number (1.1)**, that is, the least n ≥ 1 with (e1) and (e2)* (norms and eigenvalues with respect to δ), *and ∞ if there is none. The enclosure is **admissible** if N(Φ,Ω;s) < ν(s).*
>
> **Definition 2.** As in [T4].
>
> **Version A.** *P is **enclosed by some region** if for each q ∈ P an outer trapped region meets P∩I⁺(q).* Used for weak censorship.
>
> **(T5), addition.** *Z_β(y) ⊂ I⁺(Σ).*
>
> **Lemma C⁺** (2.2) in place of Lemma C.

### Lines of TOP_DOWN_4.md to change

| line | change |
|---|---|
| 30, 91, 114, 413 | add: for weak censorship the three statements together become stronger; (C_σ) alone is not comparable |
| 71 | "can be used, but E depends on ν and on the unit; fix both once" |
| 73 to 76 | Definition 1 as above |
| 80 | replace by Lemma C⁺ |
| 82 to 87 | add: smaller ball B_{2−1/(2n)}; the ball argument of step 2; the Gronwall factor exp(exp(C_K n^p)) in step 3, which fixes ν |
| 89 | "says nothing on slices that run to the edge" → "says nothing on regions Φ(Ω) that leave every compact set" |
| 97 | add: smooth Φ first |
| 98, 99 | "(E3), (E′) give acausality; demand also Φ(B̄₂) ⊂ I⁺(Σ)" |
| 100, 128 | add Z_β(y) ⊂ I⁺(Σ) |
| 101 | C¹ convergence is sufficient; quote (1.1) |
| 108 to 112, 511, and "LEAN-X" in 13, 169, 171, 183, 222, 294, 404, 416, 503 | now in the library: `Towers/Exit.lean`; `Grading.setting`, `weak_censorship_graded` |
| 160, 173 to 184, 237, 264, 384 to 386 | weak side: state E with version A |
| 242 | M1″: add the case of a visible TIP with compact trace that is not near |
| 419 | "None is stronger than this conclusion" is correct, but the conclusion contains Theorem L for the chosen notion. With Definition 2 this part is stronger than weak censorship needs |
| 523 | done, by one AI referee |
| 575 to 577 | item 1: holds after repair, ν need not be slower; item 2: checked in Lean; item 3: use (T5), addition |

---

## 8. Where an error in this report is most likely
1. **Lemma C⁺, step 2:** the count of balls on a set that is not convex, and the claim that all constants are at most exp(exp(C_K n^p)). If it fails, Lemma C still holds, and only the stronger form is lost.
2. **Lemma C⁺, step 4:** the tube around γ must reach down to Σ with uniform width for all a ∈ K. I use compactness of the set of such geodesics.
3. The example in Section 5 (ends in E_ν and not in E_A) is described and not constructed. "The converse is not shown" does not mean "the converse is false".

**Not checked:** the claimed inputs of [T4] 3.1, 3.2, MARGIN, and GAS_LIMIT beyond the steps named here; no literature search was made for the lemmas of Section 2.

**Plain meaning.** The old word "small enclosure" could be satisfied by crumpling a large surface. The new definition forbids crumpling, and I found a proof that small enclosures really move into the singular end. The computer check of the logic works with the new definition. For the weak conjecture the old, simpler notion is the better choice, because it asks for less.
**Implication:** keep two notions, one for each conjecture; the number of unproved statements stays the same. **Verdict: good for exactness, neutral for the conjectures.**
