# Weak censorship for vacuum data of finite smoothness: what becomes easier? (2026-12-31)

Exploratory run. One author (AI), one session, no second reader.
Levels: **PROVED** (argument here, from the named inputs, not refereed); **CITED** (published statement, proof not checked); **REV / PROJ / OUT** (project file: reviewed / not reviewed / outline); **FORMAL** (scaling and rays); **ASSUMED**; **OPEN**.
M1 to M11 = assumed lemmas of TOP_DOWN_2.md. Λ, Λ_R, Definition W as there. [Red] = FULL_WCC_REDUCTION.md, [Nos] = NOSYM_INSTABILITY.md, [Dir] = DIRECTION.md, [Rate] = RATE_ONE.md, [GA] = GROWTH_A.md.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Order of the statements (Theorem 1).** Let W(s) = "complete null infinity is generic for vacuum data in H^s×H^{s−1}". For s < s′: W(s′) ⇒ W(s). The smooth conjecture is equivalent to "W(s) for all large finite s". So each finite-smoothness statement is weaker than the smooth one, and all together are equal to it | PROVED, given Cauchy stability and density of smooth data (4.1) |
| 0.2 | **Threshold.** Exterior perturbations in H^s destroy a round vertex of blueshift rate κ only for **s < 3/2 + κ/(1−κ)** (metric in H^s; metric in C^{1,β}: β < κ/(1−κ)). So the needed rate is κ > 1/3 at H², κ > 1/2 at H^{5/2}, κ > 2/3 at H^{7/2} | exponent REV in the round model; H^s form by scaling, FORMAL without symmetry |
| 0.3 | **In vacuum the threshold is much lower.** On every Kasner cone the exterior mechanism needs s < s_c with **s_c < 2**. For the known rough vacuum examples s_c = 3/2+O(ε²) | FORMAL |
| 0.4 | So **M4 becomes a theorem in no vacuum class in which the reduction works.** Where the mechanism acts, local existence is not available. Where local existence is available, the mechanism does not act at any vacuum example that we know | 0.3 and Section 1.4 |
| 0.5 | A uniform *upper* bound (corrected rate ≤ 1) does not help. A uniform *lower* bound is needed. It is proved in the round model only | REV [GA] Theorem 2; vacuum OPEN |
| 0.6 | For s above all thresholds, the finite-smoothness form of M4 needs a growing *smooth* interior mode, as the smooth form does | linear level, round model: PROJ; otherwise FORMAL |

**Verdict.** The finite-smoothness statement removes **no** assumed lemma in any class with a local theory. It is weaker in logic, but not easier by a known method.

---

## 1. The threshold

### 1.1 Conventions
s = Sobolev order of the metric. Scale-critical: s = 3/2. L² curvature: s = 2. A perturbation ~ v₊^{1+β} of the metric across a cone {v = 0} is in H^s if and only if s < 3/2+β.

### 1.2 Round vertex
- Amplification of an exterior pulse of order β in the first derivative: exp((κ−β(1−κ))t). It grows if and only if β < e := κ/(1−κ) [REV, GA 4.1; ledger 2.1].
- A bump of width h and height h^β in the first derivative has H^{s−1} size h^{β+3/2−s}, for one-dimensional pulses. So density in H^s needs β ≥ s−3/2 and β < e. This gives
 (1.1) **s < s_c = 3/2 + κ/(1−κ), or κ > (s−3/2)/(s−1/2).**
- *Consistency.* κ = 0 gives s_c = 3/2, the scale-critical order at a regular point. IDEA_DYNAMICS.md 2.3 gives the same number.

| class | s | rate needed |
|---|---|---|
| critical | 3/2 | κ > 0 |
| bounded L² curvature | 2 | κ > 1/3 |
| classical local existence | 5/2 | κ > 1/2 |
| metric in C², as used in (X2) of [Red] | 7/2 | κ > 2/3 |
| C^∞ | ∞ | κ\* ≥ 1, which is empty up to equality ([Rate] Theorem 4) |

- *Known round solutions.* Echoing solutions 1 to 5: κ = 0.386, 0.661, 0.768, 0.825, 0.859, so s_c = 2.13, 3.45, 4.81, 6.20, 7.61 [NUMERICAL rates].
- *Christodoulou's naked family* has 0 < k² < 1/3, so its scalar field is in C^{1,e} with e < 1/2. It is **outside H² for every member**, and its threshold equals its own regularity.

### 1.3 Without symmetry
With A, y₁, y₂, W of [Dir] 1.1 to 1.4, a packet of width w = s̃^W (s̃ = local scale) and angles θ₁, θ₂ needs (first-derivative amplitude)²·w·θ₁θ₂ ≥ c·s̃^A. The left side is at most w^{2(s−1)} for data of size one in H^s. The angles cancel. So a necessary condition is
 (1.2) **s ≤ s_c := 1 + A/(2W)** [FORMAL].
- Round: A = 1+κ, W = 1−κ. This is (1.1).
- It is an upper bound, not sharp: for flat space seen from a boosted frame it can exceed 3/2.
- **Vacuum, fixed generator without rotation: W ≥ 1** ([Dir] Theorem 2). Kasner (−1,2,2)/3: A = 5/3, W = 4/3, **s_c = 1.625**. On the axis of the largest exponent p₃: A = 1+p₃, W = 1−p₁, and A < 2W is p₁ < p₂. A scan of all three axes over the Kasner family gives s_c < 2; the value 2 is approached only at the flat member. So no Kasner cone is unstable in H² by this mechanism.
- *Warning.* The rates 0.63 to 0.77 of the exact vacuum family (ledger 5.7) are relative to the scale. They must not be inserted in (1.1). The corrected rate is κ\* ≤ 0 at the fixed generators without rotation.
- *Known naked vacuum examples* (1912.08478): metric in C^{1,cε²}, κ ~ ε². So s_c = 3/2+O(ε²). Their curvature is ~ v^{−1+cε²}, so they are themselves outside the bounded L² curvature class for small ε.
- Twisting generators can have a larger effective rate ([Dir] 1.5). No vacuum vertex with κ\* > 1/3 is known.

### 1.4 One class for all vertices?
- *Needed:* s < inf over all unhidden vertices of s_c. So a **lower** bound of the rate is needed. The bound ≤ 1 of [Rate] is an upper bound and is irrelevant here.
- *Round model.* A universal m₀ > 0 exists for smooth data ([GA] Theorem 2, REV). m₀ ≤ 1/3. So one class works for all: order of the first derivative below m₀/(1−m₀) ≤ 1/2, that is **below H²**. There spherical symmetry supplies the local theory (Christodoulou, BV data).
- *Rough round data:* no uniform bound, since the naked family has κ → 0. The argument uses only smooth data, by density (4.2).
- *Vacuum.* No lower bound is known. In a class of vertices with compact rescaled geometry the shear on N has a positive mean (COMBINE Proposition 6, PROJ). This gives a rate relative to the area that is positive in the mean, with a constant that depends on the class. It gives no positive *corrected* rate. In axisymmetry the rate relative to the area is zero on the two axis generators ([Dir] 1.2).

### 1.5 Comparison with local existence

| order | what is known in vacuum |
|---|---|
| s > 7/2 | the reduction of [Red] holds as written: (X2) asks for C² closeness of the metrics |
| 5/2 < s ≤ 7/2 | maximal developments exist and are unique for integer s > 5/2 (Chruściel, [1112.5779](https://arxiv.org/abs/1112.5779), abstract). The null geometry in [Red] must be adapted. Not written |
| 2 < s ≤ 5/2 | existence in wave coordinates (Klainerman–Rodnianski, [math/0109173](https://arxiv.org/abs/math/0109173); Smith–Tataru). (X2) and the reduction: not written |
| s = 2 | the time of existence of *classical* solutions depends on the L² curvature and the volume radius ([1204.1767](https://arxiv.org/abs/1204.1767)). This is not continuous dependence in H². In wave coordinates local existence in H² is false ([1603.05167](https://arxiv.org/abs/1603.05167)) |
| s < 2 | the 2025 review says that well-posedness at L² curvature "is sharp when regularity is measured in standard Sobolev spaces" (it cites forthcoming work of Luk–Moschidis) |
| s < 3/2 | small data can contain trapped surfaces (2204.09855). Censorship in this topology does not distinguish singular from regular points ([Nos] 7.1) |

*Exception.* Luk–Rodnianski have a local theory for shear that is rough **across one given null foliation** and smooth in angle. It covers perturbations across one given cone. It is not a data space for all vertices, because the past cone of an unknown singular point is not a leaf of the given foliation.

**Result.** In vacuum the two ranges do not meet at present: the mechanism needs s < s_c < 2 at the known vertices; the reduction needs s > 7/2 (perhaps > 2 after more work).

---

## 2. Which assumed lemmas are still needed

| lemma | smooth class | H^s, s > 7/2 | below H² |
|---|---|---|---|
| M1 | needed | needed, for H^s-open sets. A part of the known progress is lost: the necessary condition in S1_WEAK 4.2 uses at least 5 derivatives of the shear | the statement has no meaning without a local theory |
| M2 | needed | needed. H^s bounds the energy at a fixed scale, not at scale → 0 | needed. It can fail at once: the vacuum examples have infinite curvature energy across the cone |
| M3 | needed | needed | open, harder |
| **M4** | needed, no method | **needed.** Its conclusion is weaker (y_k → x in H^s only). No method uses this gain, except at a vertex with s < s_c | at one vertex: follows from the exterior mechanism, if existence in the strip holds (Section 3) |
| M10, M11 | needed for the per-direction definition | needed | – |

- **M4 does not follow from the blueshift in general.** In the round model its analog does, in a rough enough class: [GA] Theorem 3 (REV). There the final sentence, "null infinity is complete", uses one input that the referee did not check (REVIEW_GROWTH_A 5.6). The referee accepts "the untrapped singular data are meagre".
- *A difference in form.* M4 asks that no end point near p keeps its limit set. An exterior pulse does not change the past of p, so p stays singular with the same interior. The pulse *encloses* p by trapped spheres. So in a rough class M4 must be replaced by "p can be enclosed", and all unenclosed end points near p must be treated together (6.2).
- *INFORMATION.md Theorem 3* (H^{1/2}×H^{−1/2}, growth ≥ e^s) does not give M4. It lies one full derivative below scaling. It is linear. It holds for flat space also.
- *Large s.* If s > s_c at a vertex, exterior perturbations in H^s decay. In the round model the C^k modes that do not decay are then smooth (EXIT_ECHO.md Lemma 2.1). So M4 in H^s asks for the same growing smooth mode as M4 itself.

---

## 3. From linear growth to a change of outcome

1. **No linear step is needed for exterior pulses.** The criterion is nonlinear: a pulse traps the section S of N if its energy per solid angle exceeds h = (2/β₀)e^{−t−B}A [Nos (3.3), PROJ]. The vacuum mechanism is published (Luk–Rodnianski 1301.1072, 2009.08968).
2. **What is missing is existence up to that section** for a pulse that is small in the stronger class: statement (Q_ℓ) of [Nos] 6.1, with loss rate ℓ below the effective blueshift. Status: published for spherical cones with matter (1710.02422) and for nearly round self-similar cones (2609.04723); OPEN for general cones. For the vacuum examples: claimed for a class (Zenodo 24355964, unrefereed, mainly AI-written).
3. **Energy norm.** In H¹ the nonlinear statement holds in vacuum at each cone with (H1), (H2) ([Nos] Theorem 1, from the published existence theorem). It holds also at regular points of Minkowski space. So it has no content for censorship.
4. **Dispersal is not a possible outcome of an exterior pulse**, by domain of dependence. Interior perturbations can remove the singularity. For these the linear-to-nonlinear step is the open exit problem. A linear mode with a rate ≥ 1 in a rough space (INFORMATION Theorem 3) gives a residual set of *linear* perturbations and no statement on outcomes.
5. **A dense set of data.** It is sufficient to treat *smooth* bad data (4.2). This is the main technical gain of a finite class.
6. **Trapped surface ⇒ complete null infinity** is not known without symmetry (ledger 6.1). An enclosing outer trapped surface hides what it encloses [REV]. Other singular ends can remain visible.

---

## 4. Logical relation to the smooth conjecture

### 4.1 Theorem 1
Let 𝒳^s be the space of vacuum data in H^s×H^{s−1} that equal a slice of a Kerr metric outside B_R, with the repairs of TOP_DOWN_2 1.1. 𝒳^∞ = the smooth case.
**(I1)** (X1) to (X3) of [Red] hold in 𝒳^s for s > 7/2 [standard; not written here for this space].
**(I2)** For s < s′ ≤ ∞, 𝒳^{s′} is dense in 𝒳^s [expected from standard gluing and implicit-function arguments; not checked].
**(I3)** The maximal development of a datum in 𝒳^{s′} is the same in 𝒳^s [persistence of regularity, standard].

> **Theorem 1 [PROVED, given (I1) to (I3)].** *W(s) = "Λ = ∞ on a residual subset of 𝒳^s". (i) For 7/2 < s < s′ ≤ ∞: W(s′) ⇒ W(s). (ii) W(∞) holds if and only if W(k) holds for all large finite k.*

*Proof.* By [Red] Theorem A, W(s) fails if and only if some closed set F = {Λ_{R′} ≤ m} contains a nonempty open U ⊂ 𝒳^s.
(i) If W(s) fails, U∩𝒳^{s′} is nonempty by (I2), open in 𝒳^{s′}, and Λ_{R′} ≤ m on it by (I3). So W(s′) fails.
(ii) "Only if" is (i). Let W(∞) fail. Then F contains all smooth y with ‖y−x‖_{H^k} < δ, for one smooth x and some finite k; k can be increased. Let z ∈ 𝒳^k with ‖z−x‖_{H^k} < δ. Take smooth z_j → z in H^k. Then Λ_{R′}(z_j) ≤ m for large j. Λ_{R′} is lower semicontinuous on 𝒳^k, so Λ_{R′}(z) ≤ m. So W(k) fails. ∎

This is SYNTHESIS.md Theorem B, transferred to vacuum. Consequences:
- There is one border s_\* ∈ [7/2, ∞] in this range: W(s) holds below it and fails above it. The smooth conjecture is s_\* = ∞ (a failure at one finite s is a failure in C^∞).
- The smooth statement is the **strongest**. A proof for one fixed s says nothing about larger s.
- *Density* has the same direction: density of good data in a finer topology implies density in a coarser one, if smooth data are dense there.

### 4.2 Corollary 2 [PROVED, given (I1), (I2)]
*W(s) holds if and only if each **smooth** datum is a limit, in H^s, of data in 𝒳^s with Λ = ∞.* (If W(s) fails, U contains a smooth datum, and all data in U are bad. Conversely, a residual set is dense.)

### 4.3 Classes in which smooth data are not dense
- *Full Hölder spaces:* **incomparable** with the smooth statement. Zheng ([2605.16235](https://arxiv.org/abs/2605.16235)) claims open sets of naked data in a localized Hölder class for the spherical scalar field. Our file SZ_CONFLICT.md disputes the proof. If the claim holds, the statement fails in that class, and this says nothing on smooth data.
- *BV (Christodoulou 1999):* smooth data are not dense in the BV norm. His theorem is: for each exceptional datum there are f₁ ∈ BV and an absolutely continuous f₂ such that all nonzero combinations give good data. It is stronger than density. It is **incomparable** with the smooth statement.
- *Absolutely continuous data:* a closed subspace of BV in which smooth data are dense. Codimension one holds there (Liu–Li, [1710.02922](https://arxiv.org/abs/1710.02922), Remark 1). There the smooth statement would imply density of good data, not the reverse.

---

## 5. Literature

**For vacuum I found no theorem and no precise conjecture of the form "generic data in a fixed Sobolev or Hölder class".** That the answer depends on the class is well known.

| source | statement (quoted) | read |
|---|---|---|
| Shlapentokh-Rothman, review, C. R. Mécanique 353 (2025), 2.5 | "the validity of the weak cosmic censorship conjecture may depend sensitively on the precise functional framework which is used both to define admissible spacetimes and 'generic' perturbations" | text |
| same, 4.5, open questions | "(1) It will be interesting to study both the stability and instability problems of the solutions produced by Theorem 9" [the vacuum examples]; "(2) Can one construct naked singularities arising from smooth, or even C² initial data?" | text |
| Rodnianski–Shlapentokh-Rothman, [1912.08478](https://arxiv.org/abs/1912.08478), Remark 1.5 | the behavior is stable to outgoing perturbations "which vanish sufficiently quickly"; "without the vanishing condition at v̂ = 0, one expects a generic sufficiently regular asymptotically flat perturbation to create an instability and result in trapped surface formation" | text |
| Liu–Li, 1710.02922 (this number is the *spherical* paper) | "a robust proof of the instability"; exceptional set of codimension at least 2 in BV | introduction |
| Li–Liu, [1710.02422](https://arxiv.org/abs/1710.02422) (the gravitational perturbations; the number in the task was the other paper) | data without trapped surfaces near the singularity are "of first category in the whole space in which the shear tensors are continuous". Scalar field; the incoming cone is spherical | abstract |
| An, [2401.02003](https://arxiv.org/abs/2401.02003), Remarks 6, 7 | "arbitrarily large co-dimensional nonlinear instability"; the approach has "the potential to be generalized to other Einstein field equations", with a reference to the vacuum examples | text |
| Singh, [2402.00062](https://arxiv.org/abs/2402.00062) (linear waves) | "a proper statement of weak cosmic censorship […] may depend on the topology of initial data" | abstract |
| Zheng, 2605.16235 | unstable "strictly below the threshold", stable "at or strictly above the threshold" | text; second part disputed by us |
| Cicortas, [2605.19143](https://arxiv.org/abs/2605.19143), 2+1 dimensions, Λ < 0 | "for any integer k≥2, the maximal development of generic C^k initial data does not contain naked singularities" | abstract |
| Zhou, [Zenodo 24355964](https://zenodo.org/records/24355964), **vacuum** | class of vacuum examples; shear perturbations small in L^∞∩Ḣ^{1/2}; with fixed incoming data "a dense G_δ set of data develops closed trapped surfaces accumulating at the singularity". Unrefereed, mainly AI-written | abstract |
| Christodoulou 1999 (CQG), final conjecture | for generic data, each domain D that contains the compact trace of a terminal past set has a trapped surface in its domain of dependence | text |

- **Closest result:** Cicortas in 2+1 dimensions. It is censorship for generic C^k data, each finite k. It uses a mass gap that forces infinite blueshift with a universal rate. A mass gap is absent in 3+1 (ledger 5.1).
- *Channels:* five web searches, arXiv pages and texts of the papers above, Zenodo (one query refused with code 429, one successful retry: nothing relevant), and PRIOR_WORK_4.md. This is a short search. No novelty is claimed.

---

## 6. The conditional theorem that can be stated today

### 6.1 Version with a local theory
> **Theorem 3 [PROVED, given (I1), (I2), and M1 to M4 in the smooth class].** *For every s > 7/2, vacuum data in 𝒳^s with complete future null infinity (Definition W) form a residual set.*

*Proof.* T-W of TOP_DOWN_2 gives W(∞). Use Theorem 1 (i). ∎ This needs no new estimate, and it saves none.

### 6.2 Version in which the finite class is used
**Assumptions,** for one fixed s.
- **(M1_s)** M1 for open subsets of 𝒳^s.
- **(M3c)** Part (c) of M3: limits of singular end points are singular end points, for end points in a compact set.
- **(Enc_s)** *Let x be smooth, and let B be a closed ball of end points that contains an unenclosed singular end point of x and of all data near x. Then there are data y_k → x in H^s for which every singular end point in B is enclosed by an outer trapped sphere.*

> **Theorem 4 [HERE, given (I1), (I2), M1_s, M3c, Enc_s].** *W(s) holds.*

| step | statement | mark |
|---|---|---|
| 1 | If W(s) fails, there is an open 𝒪 ⊂ 𝒳^s with Λ_{R′} ≤ m | REV [Red] Theorem A, given (I1) |
| 2 | Nonmeagre many x ∈ 𝒪 have a visible end point with compact trace | **ASSUMED** M1_s — **first failing line** |
| 3 | A visible end point is not enclosed by an outer trapped surface | REV [Red] Proposition 3.2 |
| 4 | Z_j = data with an unenclosed singular end point in the closed ball B_j. Z_j is closed: trapping is open, and M3c | **ASSUMED** M3c, else PROVED here |
| 5 | Some Z_j is nonmeagre and closed. So it contains an open set U | Baire, PROVED |
| 6 | U contains a smooth x | (I2) |
| 7 | Data y_k → x in H^s have all end points in B_j enclosed. So y_k ∉ Z_j. Contradiction | **ASSUMED** Enc_s |

- M2, M3 (a), (b), and M4 do not appear by name. **They are not removed.** They are inside Enc_s, which is stronger than M4 in its conclusion: it needs the outcome "enclosed".
- *Enc_s from exterior pulses* needs four things at each smooth unenclosed end point:

| input | status |
|---|---|
| (a) past cone regular up to the end, with bounded rescaled geometry | OPEN (contains M2) |
| (b) s < s_c, with one lower bound of the rate for all end points | round model: s < 3/2+m₀/(1−m₀) ≤ 2, REV. Vacuum: OPEN. All known exact vacuum vertices have s_c < 2, but they are hidden, so they do not refute (b) |
| (c) existence in the strip, loss below the effective blueshift | CITED near round cones with matter; OPEN in general |
| (d) finitely many unenclosed end points in B, or one pulse for all | OPEN. In spherical symmetry there is only one |

- For s > 7/2, (b) asks for an effective rate above 2/3 at *every* unhidden vacuum vertex. I know no reason for this.

### 6.3 Version without a local theory
For s < 2 one can still ask: *is each smooth bad datum a limit, in the H^s norm, of smooth good data?* This has a meaning, and only (a) to (d), M1, and the control of other end points are needed for it. But the good set is not known to be a G_δ set of a complete space. So it gives density and **not** genericity. For s < 3/2 it has no physical content.

---

## 7. Verdict

1. **How much easier?** In logic: strictly not harder, by Theorem 1. In practice: not easier for vacuum with present methods. The gain is Corollary 2: only smooth bad data must be corrected, and the correction may be rough. This gain can be used only at vertices with s < s_c, and in vacuum no example has s_c ≥ 2.
2. **Assumed lemmas removed: none** in a class with a local theory. Below H² the blueshift could replace M4 vertex by vertex, but the reduction is lost there, and M1, M2 stay.
3. **Is it physically more natural?** No clear preference. Real data are not known to be infinitely smooth. But the rough perturbations that act here need structure at arbitrarily small scales next to one exact cone, and classical gravity is not trusted at such scales. A result that depends on the choice of s is less convincing than one for all large s, and that one is the smooth conjecture (Theorem 1 (ii)).

**Plain meaning.** A little roughness helps to destroy a singularity only if light gains energy fast enough near it. In the simplified round model this is always true for sufficiently rough disturbances, so censorship is a theorem there. In pure gravity the known examples gain too little: the disturbance would have to be so rough that Einstein's equations are no longer known to have well-defined solutions.
**Implication:** lowering the smoothness does not remove the stability lemma M4 for vacuum. **Verdict: neutral.** Good: a clean order of all versions. Bad: no shortcut.

## 8. Not checked

1. No second reader. Check first: (I1) and (I2) for 𝒳^s with an exact Kerr exterior, then step 4 of Theorem 4 (convergence of end points).
2. (1.2) is a ray and scaling argument. It gives an upper bound for the exterior mechanism only. It does not exclude other rough instabilities of the interior.
3. The scan of the Kasner family is a double-precision evaluation of (1.2) (20,001 members, three axes). The script was not stored.
4. The proofs of the cited papers were not checked. "Text" in Section 5 means that the quoted passage was read, not the paper.
5. Strong censorship was not studied. The review names it as a case with the same dependence on the class.
