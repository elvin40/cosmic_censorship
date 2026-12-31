# Referee report: REVERSE_ORDER.md (2026-12-31)

One referee (AI), one session. Read in full: ESTABLISHED, REVERSE_ORDER with its scripts and logs, REVIEW_TOWERS, LEAN_TOWERS, `lean/Towers/*.lean`. In part: TOP_DOWN_3 (2, 3.4), COMBINE (2.3 to 3.5), REVIEW_TWO_LINKS (3), MARGIN (0 to 4), FULL_WCC_REDUCTION (1, 3, 4), STABLE_HIDDEN, LOCAL_DENSITY and UNCERTAINTY (quoted statements only).
Files: `review_reverse/Exit.lean` (type-checked against the compiled library; not added to it), `run.sh`, `run.log`, `check.py`, `check.log`.
[Rev] = REVERSE_ORDER, [RT] = REVIEW_TOWERS, [T3] = TOP_DOWN_3, [Red] = FULL_WCC_REDUCTION. E, E_t, Γ, 𝒫, X̂, S as in [RT] 2.4 to 2.6.

## 0. Result

| claim | verdict |
|---|---|
| (1) Theorem 1: E is a countable union of closed sets | **holds after small repairs** (Section 1). No tower, scale, or (C_σ) is used |
| (2) Theorem 2: the limit set is stable, same entry depth | **holds** (Section 2). It is a theorem on closed graphs. It uses no dynamics. Lean-checked |
| (3) M4 → M4′: the chain still closes | **holds**. Lean-checked (Section 3) |
| (3) "M4 becomes weaker" | **holds only datum by datum. Fails as a statement on the assumption list.** At a residual set of data M4′ ⇔ M4 ⇔ "E_t is meagre". Lean-checked |
| (4) Theorem 3 (bounds of all orders) | **holds**, given Lemma A at each level (Section 4) |
| (4) Proposition 4 (interior determines exterior) | **holds given (a) to (c)**. The "Consequence" in [Rev] 4.2 is **not proved** (4.2) |
| (5) Refutations | numbers reproduced; the main one confirmed by a second integration (Section 5) |

**New in this review.** M4′ can be reduced further, to a form that is *equivalent* to what Theorem L needs, at every datum and with no residual set (Section 3.3). It adds one permitted outcome: the perturbed end may also stay near the limit set, if it becomes enclosed by a small trapped region.

**Plain meaning.** The mathematics of the file is correct. The new step asks for less in a proof for one given collapse. But for typical data the old and the new statements say the same thing, so the total difficulty has not changed.
**Implication:** use the new form as the target of a proof. Do not report a weaker assumption list. **Verdict: good for the structure, neutral for the conjectures.**

---

## 1. Theorem 1

### 1.1 Which parametrization replaces an identification of ends
No end of y is identified with an end of x. Closedness needs only three compact objects: the pair (q,q′) in a compact box, the trace in a fixed ball B̄, and one number m. The curve η needs no bound. Its compactness is the limit curve theorem. So (C_σ) is not needed.

"Unenclosed" is a closed condition, because "an enclosure of diameter < 1/m meets I⁻(η)∩I⁺(q)" is open in (y,q,η).

### 1.2 Line by line

| step | verdict | reason or repair |
|---|---|---|
| definition, "singular" | **delete the word or define it** | [Red] 1.5 defines TIP only. Every TIP has no end point in M, and [RT] 3.4 reads "singular" in this sense. Then Z_{β,m} and E match. With any stronger meaning (for example "not a regular point of a Cauchy horizon") part (ii) is not proved |
| definition of Z | holds | I⁻(η) is a TIP for each inextendible *causal* η: it is directed, and strong causality excludes I⁻(η) = I⁻(p), since η would stay in the compact set J⁺(q)∩J⁻(p) |
| (q,q′) with q ≪ q′ | **necessary, correct** | 𝒬(y) is a compact subset of an open relation, so q ≪ q′ survives the limit |
| 1, "copy of K_i, compatible for different i" (named by the author) | **holds after one sentence** | Do not compare different copies. Choose i(k) → ∞ slowly and one embedding ψ_k of K_{i(k)}, equal to the identity on H, with ψ_k\*g_k within 1/i(k) of g in C^{i(k)}. Restrict it to all smaller K_i. Isometries commute with the normal exponential map of H, so the box coordinates of [RT] Lemma 2 agree in the limit |
| 1, η_k leaves K_i | holds | strong causality of M(y_k): no inextendible curve stays in a compact set |
| 1, η passes through q′ | **add one line** | J⁻(q′_k)∩J⁺(H) stays in one compact set. If the lengths from q_k to q′_k were unbounded, the limit would be an inextendible curve in J⁺(q)∩J⁻(q′), which is compact |
| 1, η inextendible | **add one line** | "Infinite length" is not sufficient by itself, since the limit is not parametrized by its own length. If η(s) → p, take a small neighborhood O of p in which causal curves of all metrics near g have length ≤ C (time function on O). A piece of η of parameter length 2C in O forces the same for η_k. Contradiction |
| 2, trace | holds | |
| 3, enclosures | **holds after repair** | Ω can lie partly before H. Use Cauchy stability on J⁻(Ω∪{η(t)})∩J⁺(H) **and** J⁺(Ω)∩J⁻(H), or demand Ω ⊂ J⁺(H). "Diameter" must be the intrinsic diameter in Ω, so that it is continuous in the metric. ψ_k(Ω) is acausal for large k: a causal curve between two of its points converges to one between points of Ω, or shrinks to a point, which spacelikeness excludes |
| 4, countable boxes (named by the author) | **holds** | The set of (y; q,q′) with q ≪ q′ is open in (restricted data)×(H×ℝ)², which is separable and metrizable, so Lindelöf. Closed product neighborhoods inside this set are the boxes. The restriction of data also covers the nonseparable space 𝒟 |
| 4, converse | holds | |
| (iii), (iv) | **hold** | X_R and 𝒟 are Baire and metrizable, so sequences suffice |
| [Rev] 1.1.8, "used in Theorem 1" | wrong pointer | Theorem 1 uses no lifetime |

### 1.3 Statement that I sign
> **Theorem 1.** *Let X be a metrizable Baire space of smooth vacuum data with Cauchy stability on compact regions. The set E of data with a finally unenclosed TIP with compact trace is a countable union of closed sets. So E is meagre if and only if its complement is dense. If E is not meagre, there are a nonempty open 𝒪, a box β, and a number m such that every datum in 𝒪 has such an end in the box β with the number m.*

- **What it gives (C_σ).** (C_σ) is equivalent to: "for each nonempty open 𝒪 ⊂ Z_{β,m}, the set E_t∩𝒪 is nonmeagre". This is a better starting point and not a weaker statement.
- **[Rev] 4.3, item 3 holds.** Theorem L in X follows from (C_σ) and M4′ in one dense Baire space Y with a finer topology. *Check:* if L fails in X, then 𝒪∩Y ⊂ E is open and nonempty in Y; F and Γ stay closed in Y; Theorem 2 in Y gives E∩Y meagre in Y. Contradiction.

---

## 2. Theorem 2

### 2.1 Verdict
**Holds.** The three steps are correct. The compact set C exists automatically: if S^j𝒯 ∈ int V for all j ≥ j₀ and ω(𝒯) ⊂ int V, the closure of this tail is a compact subset of int V. So the condition "in a compact subset" can be deleted.

*The named risk (closed graph only within one β and one 𝐩):* no problem. The theorem is applied to each of the countably many (𝐩,β).

### 2.2 The exact abstract content
> **Theorem 2, abstract form.** *Let X be a topological space, P a compact metric space, Γ: X → subsets of P with closed graph, and D₁, D₂, … closed subsets of P. For x outside a meagre set: if Γ(x) meets D_j, then Γ(y) meets D_j for every y near x.*

*Proof.* {x : Γ(x)∩D_j ≠ ∅} is closed. Remove the countably many boundaries. ∎

This is the usual argument for generic continuity of a semicontinuous set-valued map (Kuratowski, Fort). Theorem 2 is the case D = {𝒯 ∈ B̄_l : S^j𝒯 ∉ 𝒲_i for all j ≥ j₀}. The direction of semicontinuity is the needed one: "stay in a closed set from stage j₀ on" is a closed condition, "enter an open set at some time" is not.

- **Compared with Lean's `stable_limit_sets`:** Theorem 2 implies it. Replace V by a smaller closed neighborhood; then ω(𝒯′) ⊂ V ⊃ C(𝒯). It gives in addition ω(𝒯) in place of C(𝒯), and the same j₀. Attractors, chains, and the open set 𝒪′ are not needed. X can be any topological space.
- **"Stable" means exactly:** *some* 𝒯′ ∈ Γ(y)∩B stays in V from j₀ on. This is what M4′ denies.

### 2.3 What cannot be added (counterexamples)
1. *"Every 𝒯′ ∈ Γ(y)∩B" is false.* P = X̂ = [0,1], S(t) = √t, Γ(y) = [0,1] for all y, 𝒯 = 0. Every neighborhood of 0 contains points with limit 1.
2. *"ω(𝒯′) is close to all of ω(𝒯)" is false.* Full shift, Γ(y) = {y}. For generic x, ω(x) is everything; periodic points are dense, with finite limit sets. So Theorem 2 gives only ω(𝒯′) ⊂ V. The title "the limit set is stable" must be read as upper semicontinuity.
3. *"For all x" is false:* 3.2.

---

## 3. M4′

### 3.1 The chain closes
> **Proposition [holds, Lean-checked].** *Lemma A, (C_σ), M4′ imply Theorem L. With M1′ they imply that data with complete future null infinity are residual.*

*Proof.* If E is not meagre, (C_σ) gives E_t nonmeagre. Remove the meagre exceptional sets of Theorem 2 for all (𝐩,β). A datum x ∈ E_t remains, with a tower 𝒯. Its limit set has no hidden germ ([RT] Theorem L, step 3). M4′ gives y_k → x such that no 𝒯′ ∈ Γ(y_k)∩B stays in V from j₀ on. Theorem 2 says the opposite. So E is meagre. Then [T3] 2.5, unchanged: a nonempty open set with Λ_R ≤ m contradicts M1′. ∎

T-S uses only Theorem L, so the same replacement is valid for strong censorship.

### 3.2 Is M4′ strictly weaker than M4?
**At one datum: yes.** M4 ⇒ M4′ with the same y_k (Lean: `M4.prime`). The converse is false.
- *Shortest example (`check.py`).* P = X = X̂ = a circle, S moves every point forward except one fixed point p, Γ(y) = {y}, x = p. Then ω(p) = {p}, but C(p) is the whole circle. Points just after p leave V = B(p,¼) once and return to p. M4′ holds at p. M4 fails at p, since no limit set leaves the circle.
- *The example of [Rev] (damped Duffing equation) is correct,* and `loop.log` is reproduced. For initial data outside the loop, the chain component is both loops and not one.

**As an assumption of the chain: no.**
> **Fact [Lean: `exists_exit_iff`, with `exists_M4_iff`].** *"M4′ holds for all x in some residual set" ⇔ "M4 holds for all x in some residual set" ⇔ "E_t is meagre".*

*Reason.* Each form implies that E_t is meagre. If E_t is meagre, its complement is residual, and there both statements are empty. In the circle example the difference is visible only at x = p, a nowhere dense set.

[Rev] line 138 itself permits the addition "x is in a given residual set". So lines 14, 21, 211, and 234 of [Rev] must be changed: M4′ is a **weaker sufficient condition at a given datum**. It does not make one of the three assumptions weaker in content.

### 3.3 The form that I sign
Two more reductions are free.
1. *One tower is sufficient.* M4′ demands an exit for every tower of every 𝐩. The proof uses one tower of x. This matters: a tower with a saturated bound n has perturbations with no 𝐩-tower at all, for a trivial reason.
2. *"Or becomes enclosed" is a permitted outcome.* Put

 Γ_{l,m}(y) = {𝒯 ∈ Γ(y) : no enclosure of diameter < 1/m meets P_𝒯∩I⁺(q_l)}, P_𝒯 = ∪I⁻(q_j).

 **Its graph is closed.** *Proof.* Let (y_k,𝒯_k) → (y,𝒯). By Lemma A (iii) q_j^k → q_j for each j. If Ω has diameter < 1/m and a ∈ Ω∩P_𝒯∩I⁺(q_l), then a ≪ q_j for some j. By Cauchy stability, as in Theorem 1 step 3, Ω_k and a_k exist in M(y_k) with q_l^k ≪ a_k ≪ q_j^k. Contradiction. ∎ So Theorem 2 applies to Γ_{l,m}. Also, a tower 𝒯 has a finally unenclosed end if and only if 𝒯 ∈ Γ_{l,m} for some l, m.

> **M4′, signed form [ASSUMED].** *Let x have a finally unenclosed TIP with compact trace that has a tower. Then there are parameters (𝐩,β), numbers l, m, j₀,* **one** *tower 𝒯 ∈ Γ_{l,m}(x), an open V ⊃ ω(𝒯) with S^j𝒯 ∈ V for j ≥ j₀, a neighborhood B of 𝒯 in 𝒫, and data y_k → x, such that each 𝒯′ ∈ Γ(y_k)∩B has one of these properties:*
> *(a) S^j𝒯′ ∉ V for at least one j ≥ j₀; or*
> *(b) an enclosure of diameter < 1/m meets P_𝒯′∩I⁺(q′_l).*
> *(No residual set occurs. One may assume that ω(𝒯) has no hidden germ.)*

> **Theorem [Lean: `badTower_eq`, `badTower_meagre_iff_dense`, `exit_univ_iff`; X a Baire space].** *(i) E_t is a countable union of closed sets, E_t = ∪{y : Γ_{l,m}(y) ≠ ∅}. (ii) The signed form* **at every datum** *⇔ E_t is meagre ⇔ the complement of E_t is dense.*

*Proof of (ii), new direction.* If E_t is meagre, there are y_k → x outside E_t. These y_k have no tower in Γ_{l,m}, so each 𝒯′ ∈ Γ(y_k) satisfies (b). ∎

- So the signed form is exactly as strong as needed. M4 and M4′ at *every* datum are sufficient, and nothing shows that they are necessary.
- (b) joins the two mechanisms: the growing mode (a) and trapping (b). It is strictly weaker than M4′ at one datum. Abstract example: X = P = [0,1], S = identity, Γ(y) = {y}, only y = 0 unenclosed. M4′ fails at 0; the signed form holds by (b).
- **Limit.** By (ii) neighborhoods of limit sets are a tool for a proof, as (C_σ) is by [Rev] 2.2. They are not part of the logical content.

### 3.4 Controls

| control | required | result |
|---|---|---|
| sigma model, stable naked vertex | M4′ and the signed form must fail | **they fail**, wherever Lemma A and towers exist on an open set. E_t is then nonmeagre there, and by Theorem 2 for Γ_{l,m} neither (a) nor (b) is possible at any generic datum of this set. [Rev] states this without proof |
| scalar field FLRW, small balls ([RT] 3.6) | must not refute M4′ | not in scope: the end is enclosed |
| solenoid-type limit set (unstable direction inside the set) | M4′ must fail | fails, as [Rev] says |
| threshold solution with one growing mode | M4′ should hold | expected, conditional on a nonlinear theorem near the limit. The exit must be shown for **every** choice of slices of y_k in B. If one 𝒯′ stays in V, the geometry stays near the limit for all j, so this is the usual exit argument. Not proved |

---

## 4. Bounds of all orders

### 4.1 Theorem 3: holds, given Lemma A at each level
- The replacement of uncountably many sequences (n_k) by finite sequences is correct. x lies in F_σ for every finite part σ of its sequence and in no boundary, so it is interior at **every** level. So the unknown level k in M4_∞ is no obstacle. The box β, m, θ, ρ do not depend on k.
- Lemma A at level k: the proof of [RT] applies with H^{2+k}×H^{1+k} in place of H^{2+σ}×H^{1+σ}. The time of existence depends on n₁ only, by persistence of regularity. The quoted theorems cover integer orders. I found no new difficulty and did not write it out.
- (ii) holds with k = 1; (iii) holds.
- *Reading.* As in 3.2, at a residual set M4_∞ ⇔ "the data with a finally unenclosed end that has a smooth tower are meagre". A weaker second assumption is paid for by a stronger first one. No content is removed.
- *Small correction.* "All RSR examples are outside, for every κ" needs a nonsmooth power w^{1+p}, p = 2κ/(1−2κ). At integer p (first at κ = ¼) the power is smooth. Correct for small κ, the published range.

### 4.2 Proposition 4: what is needed for "the interior orbit determines the exterior"
The argument from (a) to (c) is correct. The threshold M > j+A/W is sharp in the model. Four items are open:
1. **(b) with W > 0, uniformly on ω(𝒯).** This is the substantial item. (T2) gives nested domains with a margin. It does not show that the backward footprints shrink to P, and not at an exponential rate. In the equality case of ledger 5.7, a law w′ = −w² gives w ~ 1/T, and smoothness gives only T^{−M}, which does not balance e^{AT}. C^∞ smoothness is then not sufficient.
2. **P and N of a limit germ.** P is defined by the whole future of the tower. Under limits P is only lower semicontinuous: the limit of the sets P_k can be larger than P of the limit. Given item 1 it is continuous. So N on Λ is well defined only after item 1.
3. **One gauge, fixed from P∪N,** for all orbits in Λ, with uniform constants. The freedom of slices in a tower must be removed first.
4. **(c)** follows from the bounds at each step (Gronwall), but only in the gauge of item 3.

So [Rev] line 195, "With (C_∞), 'ω(𝒯) has no hidden germ' is a property of the interior orbit alone", **fails as written**. Replace "With (C_∞)" by "With (C_∞) and (a) to (c), and for trapped balls inside {w ≤ w₁}". The word OUTLINE in [Rev] 0.6 is correct.

---

## 5. Refutations and numbers

| item | verdict |
|---|---|
| all three scripts | rerun: output identical to the logs |
| 3.3, B(∞) = 0.3074, 0.3691, 0.4297 at α = 0.06, 0.0655, 0.0688413 | **confirmed**: other integrator, and ∫V ds from the metric function only (`check.log`), equal to the digits shown |
| 3.3, exterior naked at α ≤ 0.0655, trapped at α ≥ 0.0725 | agrees with STABLE_HIDDEN Theorem 2. That proof is not refereed by me |
| "(¼,1) is attracting there" | **say "not repelling"**. B at a fixed rescaled place converges to a value in (¼,1) if that place is far enough out. For data that are flat at infinity β(∞) itself is not a limit of the evolution. The refutation stands; the missing growing mode is NUMERICAL |
| y_C in `cone_number.log` changes by up to 1% with the start offset | harmless: y has a free scale (the clock of u), and B does not depend on it |
| Proposition 5 | holds |
| Kasner values 0.0032, 1.29, 144 | formulas for the Jacobi fields rederived by hand: correct |
| 1.2.3, removal of one echo | **holds**: for an exactly echoing solution it is the scaling symmetry, so no second datum arises. For an open stable set both data are naked |
| 1.2.8, multipliers 5.21985 and 0.191576 | agree with STABLE_HIDDEN; product 1 |
| 2.3, table of the short pulse | exponents 1−k(1−κ) and thresholds correct. Row "marginal faster than every power": LOCAL_DENSITY 1.3 is CONDITIONAL there; write this in the table |
| 1.1.2, 1.1.3, 1.1.5, 1.1.7, 1.3.2 | logic holds |
| other rows of Section 1; 4.3 items 1 and 2 (outlines) | not checked beyond the ledger |

---

## 6. Lean

**Yes, all of this can be added to the library as abstract statements.** `review_reverse/Exit.lean` already type-checks against `Towers.Main`: exit code 0, no `sorry`, axioms propext, Classical.choice, Quot.sound; peak memory 1.5 GB. A version with one deliberate error was rejected. I did not run `lake build`, and I changed no library file.

```lean
theorem stable_closed [Countable J] (hΓ : IsClosed {p : X × P | p.2 ∈ Γ p.1})
    {D : J → Set P} (hD : ∀ j, IsClosed (D j)) :
    ∃ G ∈ residual X, ∀ x ∈ G, ∀ j, (∃ T ∈ Γ x, T ∈ D j) → ∀ᶠ y in 𝓝 x, ∃ T ∈ Γ y, T ∈ D j

theorem stable_tails [CompactSpace K] {f : ℕ → P → K} (hf : ∀ n, Continuous (f n))
    (hΓ : IsClosed {p : X × P | p.2 ∈ Γ p.1}) :
    ∃ G ∈ residual X, ∀ x ∈ G, ∀ T ∈ Γ x, ∀ V, IsOpen V → ∀ n₀,
      closure {z | ∃ n ≥ n₀, f n T = z} ⊆ V → ∀ B ∈ 𝓝 T,
      ∀ᶠ y in 𝓝 x, ∃ T' ∈ Γ y, T' ∈ B ∧ ∀ n ≥ n₀, f n T' ∈ V

def unenc (i : ι) (l m : ℕ) (x : X) : Set (P i) := {T | ∃ E : A.End x, A.IsTower i E T ∧
  ∀ Ω : A.Encl x, A.diam Ω < 1 / ((m : ℝ) + 1) →
    ¬ (A.region Ω ∩ A.pts E ∩ A.fut (A.base i x T l)).Nonempty}

def M4Exit (R : Set X) : Prop := ∀ x ∈ R, x ∈ A.badTower →
  ∃ i l m, ∃ T ∈ A.unenc i l m x, ∃ V, IsOpen V ∧ limitSet (A.S i) (A.π i T) ⊆ V ∧
    ∃ n₀, (∀ n ≥ n₀, (A.S i)^[n] (A.π i T) ∈ V) ∧ ∃ B ∈ 𝓝 T, ∃ᶠ y in 𝓝 x,
      ∀ T' ∈ A.unenc i l m y, T' ∈ B → ∃ n ≥ n₀, (A.S i)^[n] (A.π i T') ∉ V
```
Also in the file: `closure_tail_subset` (2.1), `M4.prime` (M4 ⇒ M4′), `M4Prime.exit` (M4′ ⇒ signed form), `badTower_meagre_of_exit`, `exists_exit_iff`, `badTower_eq`, `badTower_meagre_iff_dense`, `exit_univ_iff`, `weak_censorship_exit`.

**New fields for `TowerSetting`,** each a fact about the geometry that Lean does not verify:
- `closed_unenc`: the graph of `unenc i l m` is closed (3.3);
- `fut_trans`: a ∈ I⁺(b) implies I⁺(a) ⊂ I⁺(b);
- `base_mem`: q_l ∈ P for all l.

*Theorem 1 in Lean:* the abstract part is only "a countable union of closed sets is meagre ⇔ its complement is dense". The geometric part (Section 1) would be a hypothesis `bad = ⋃ n, Z n` with `IsClosed (Z n)`. The strictness example (circle) and Theorem 3 are not formalized.

---

## 7. Assumed statements after this review

| conjecture | assumed | number |
|---|---|---|
| weak, Definition W | M1′; (C_σ) ([RT] 2.6, σ ≥ 1); M4′ in the signed form 3.3 | **3** |
| strong, class X | (C_σ); M4′ signed; M6; M7′; M8′; M9 | **6** |
| both | | 7 |

Equivalent short form for weak censorship: {M1′, "the complement of E is dense"}. It restates Theorem L and is not a reduction.
Given Lemma A, (C_σ) and the signed form are together **equivalent** to Theorem L ([RT] Proposition 4 with 3.3 (ii)). Neither is stronger than the conclusion.

**Changes needed in REVERSE_ORDER.md:** lines 14, 21, 211, 234 (3.2); 77 to 86 (repairs of 1.2); 138 (replace by 3.3); 162 ("not repelling"); 184 (integer powers); 195 (4.2); 115 (conditional); 38 (pointer).

**Not checked:** Lemma A itself (taken from [RT]), its written proof at level k, the outline (4.3 item 2), hypotheses (a) to (c) for vacuum, STABLE_HIDDEN Theorem 2, prior work.
**Most likely places for an error in this review:** closedness of Γ_{l,m} (3.3) where enclosures lie partly before H; the meaning of "singular" (1.2).

**Is the hardest lemma weakened? No: for generic data M4′ and M4 are equivalent; only the target at one given datum is weaker.**
