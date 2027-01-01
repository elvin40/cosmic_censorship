# Lean: the causal core of the horizon form of weak censorship (`lean/Horizon`) (2027-01-01)

**Link to WCC/SCC:** these results are the campaign's candidate for a true form of weak cosmic censorship (WCC) that extends the external papers. A Lean build is the campaign's standard for the word "theorem". There is no consequence for SCC.

**Result:** `lake build Horizon` passes, with no `sorry` and no new axiom. All items of the task are proved, relative to the listed standard facts.
- [HW] Lemma 2.1, Proposition 2.2, and Proposition 2.3 (i) and (iii).
- [TC] Proposition 3.3, and [TC] Theorem 3.1 with all four steps.
- [HW] Corollary 5.4, with [HW] Theorem 5.1 as an explicit hypothesis.
- Not formalized: [HW] Theorem 5.1 itself, [HW] Proposition 2.3 (ii), [TC] Theorem 3.4, and all of FAR_ZONE.

**Implication:** the causal argument has no logical gap, given standard causal theory. What remains outside Lean is the Lorentzian geometry, null infinity, and the Einstein equations. The main theorem on completeness, [HW] Theorem 5.1, is not machine-checked.

**Verdict: good** for the causal part. **Neutral** for WCC: neither (EX), nor (H1), nor (R) is derived from data.

One author (AI), no second reader. [HW] = HORIZON_WCC.md, [TC] = TRAPPED_COMPLETENESS.md, [EC] = EXTERIOR_CENSORSHIP.md.

**Scope.** This is a formalization of the causal-theoretic argument relative to the standard facts in Section 2. It is not a formalization of the Einstein equations or of null infinity. No Lorentzian metric occurs in the Lean files.

---

## 1. Files

| file | content |
|---|---|
| `lean/Horizon/Basic.lean` | structure `CausalSpace`; consequences, for example that inextendible curves leave compact sets |
| `lean/Horizon/Exterior.lean` | structure `Exterior`; [HW] Section 2, [TC] 3.3, [HW] 5.4 |
| `lean/Horizon/Observers.lean` | structure `Observers`; [TC] Theorem 3.1 |
| `lean/Horizon/Example.lean` | models that satisfy the structures |
| `lean/Horizon/Check.lean` | the `#print axioms` commands; not imported by the library |

`lean/Horizon.lean` is the root file. `lean/lakefile.toml` has one new `[[lean_lib]]` entry. The index `lean/INDEX.md` and the audit library `lean/Censorship` were not changed.

## 2. The assumptions

### 2.1 `CausalSpace M` (M is a topological space)

| field | meaning | standard fact |
|---|---|---|
| `J`, `I`, `Sig` | causal relation, chronological relation, Cauchy surface Σ | data |
| `J_refl`, `J_trans` | J is reflexive and transitive | definition, concatenation of curves |
| `J_antisymm` | no closed causal curve | part of global hyperbolicity |
| `J_closed` | J is a closed relation | global hyperbolicity implies causal simplicity |
| `I_J` | I implies J | definition |
| `I_of_I_J` | I followed by J is I | push-up property |
| `I_future_open`, `I_past_open` | I⁺(p) and I⁻(p) are open | openness of timelike futures and pasts |
| `mem_closure_past` | p is in the closure of I⁻(p) | short timelike curves |
| `future_nonempty` | I⁺(p) is not empty | short timelike curves |
| `Sig_closed` | Σ is closed | property of Cauchy surfaces |
| `past_compact` | J⁻(p)∩J⁺(Σ) is compact for each p | global hyperbolicity with Cauchy surface Σ |

A future inextendible causal curve (`Inext`) is defined, not assumed. It is a continuous map γ from [0,∞) to M that is monotone for J and has no limit at infinity.

**Proved from these fields, and not assumed:** J⁺(Σ) is closed. J⁻(K)∩J⁺(Σ) is compact for compact K. The interior of a future set is a future set. In a locally compact Hausdorff space an inextendible curve finally leaves each compact set (`Inext.leaves`).

### 2.2 `Exterior M` (adds to 2.1)

| field | meaning | standard fact |
|---|---|---|
| `r`, `r_cont`, `r_proper` | radius on Σ, continuous and proper | choice of r on Σ |
| `rho_cont` | ρ(p) = max r on J⁻(p)∩Σ is continuous on J⁺(Σ) | cited in [HW] Section 1 from M1_ATTACK, Lemma 1 |
| `limit_curve` | points p_n ∈ J⁺(K), K ⊂ Σ compact, without accumulation point: causal curves from K to p_n have an inextendible limit curve | limit curve theorem |
| `V`, `V_open`, `V_past` | visible region; open; a past set | V = I⁻(𝓘⁺) is a chronological past |

- ρ is a definition. Its monotonicity along J is proved.
- Definitions: D = J⁺(Σ), F = D∖V, H = ∂F, E_c = {ρ ≤ c}∖int F, (EX), (H1), and (V). They are copies of the definitions in [HW].
- "Compact trace" is expressed as "ρ is bounded on the curve". Their equivalence is cited in [HW] and is not proved in Lean.

### 2.3 `Observers M Sph σ` (adds to 2.1; it does not use 2.2)

| fields | meaning | what they stand for |
|---|---|---|
| `I_of_J_I`, `achronal`, `Sig_conn` | J followed by I is I; Σ is achronal; Σ is connected | push-up property; Cauchy surface; setting [TC] 3.1 |
| `y`, `u`, `y₀`, `y₀_pos`, `y_pos`, `y_cont`, `y_anti`, `u_below` | inverse advanced time, retarded time, and far region; y is positive, continuous, and nonincreasing along J; u is bounded below on {a ≤ y < y₀} | far-region setting [TC] 3.1 |
| `obs`, `obs_zero`, `obs_chron`, `obs_cont`, `obs_cont_start` | integral curves of T_ε from Σ; timelike; continuous in the parameter and in the starting point | ordinary differential equations on M |
| `foot`, `foot_obs`, `foot_mem`, `obs_foot` | the point where the curve through p meets Σ; it exists and is unique | an inextendible timelike curve meets a Cauchy surface once |
| `foot_cont` | `foot ε p` is continuous in (ε,p), up to ε = 0, where the field is null | continuous dependence; transversality to Σ |
| `C`, `C_nonneg`, `drift` | log y decreases along an observer by at most εC times the increase of u, on {y ≤ y₀/2} | integral of T_ε log y ≥ −εC₁ and T_ε u ≥ c₁ |
| `dir`, `dir_foot`, `dir_surj` | the projection Π to the sphere of directions; constant along N; onto from {y = a}∩Σ | setting [TC] 3.1 |
| `σ_ne`, `area`, `c₀`, `c₀_pos`, `area_ge` | the round sphere has nonzero area; c₀·σ(Π A) ≤ a²·Area(A) for A ⊂ {y = a} | the metric bound g ≥ c₀a⁻²Π\*γ |

**No field restates a conclusion.** The fields do not mention F or H. That u is unbounded and that observers enter F are results. The fields `foot_cont`, `drift`, and `area_ge` carry the most content. Each is an integrated or measured form of an assumption in [TC] 3.1.

### 2.4 Consistency

- `Example.line`: the time line satisfies all fields of `Exterior`. With everything visible, (H1) holds and (EX) fails (`h1_not_ex`). Here F is empty, so this model does not show cause 2 of [HW] Corollary 5.4 with a black region.
- With visible region (−∞,1), (EX) holds and F is not empty (`ex_and_black`).
- `Example.plane`: the two-dimensional Minkowski plane satisfies all fields of `Observers`. The sphere is one point, and the area is set to infinity. So (H2) does not hold in this model for a nonempty horizon section.
- These models are not models of gravity. No Lean model with failing (H1) is given. No model is given in which all hypotheses of Theorem 3.1 hold together.

## 3. Theorems and comparison

Topology: the theorems assume that M is metrizable, locally compact, or Hausdorff, as needed. Manifolds have these properties. In the table, "curve" means a future inextendible causal curve in J⁺(Σ).

| Lean theorem | statement in words | informal statement | difference |
|---|---|---|---|
| `CausalSpace.Inext.leaves` | a curve finally leaves each compact set | used in [HW] 2.1 and 2.2 | none |
| `Exterior.ex_iff` | (EX) holds if and only if each curve with bounded ρ enters int F | [HW] Lemma 2.1, first part | bounded ρ in place of compact trace |
| `Exterior.EX.h1` | (EX) implies (H1) | [HW] Lemma 2.1, second part | none |
| `Exterior.not_ex_iff` | let (H1) hold; (EX) fails if and only if a curve λ with bounded ρ exists that does not meet F and finally lies outside J⁻(H∩{ρ ≤ c′}) for each c′ | [HW] Proposition 2.2 | Lean also has the converse |
| `Exterior.ex_of_h1_v` | (H1) and (V) imply (EX) | [HW] Proposition 2.3 (i) | none |
| `Exterior.ex_of_invisible` | if each curve with bounded ρ meets I⁺(T) for some invisible set T of a given class, (EX) holds | [HW] Proposition 2.3 (iii) | invisibility of trapped surfaces ([EC] Theorem 2.3) is a hypothesis |
| `Exterior.exists_curve_of_not_h1` | if (H1) fails, a curve with bounded ρ exists that is a limit of points in the past of H∩{ρ ≤ c}, and whose chronological past in J⁺(Σ) is visible | [TC] Proposition 3.3 | with ρ in place of y; the past is restricted to J⁺(Σ) |
| `Exterior.three_causes` | if (EX) ∧ (R) → complete, and not complete, then: (H1) fails with the curve above, or (H1) holds with the curve of 2.2, or (R) fails | [HW] Corollary 5.4 | [HW] Theorem 5.1 is the hypothesis `main`; (R) and "complete" are arbitrary propositions; F ≠ ∅ is not needed |
| `Observers.step_one` | if u ≤ U, then y has a positive lower bound on the observers from a compact part of Σ | [TC] 3.1, step 1 | uses the integrated inequality `drift` |
| `Observers.all_enter` | if u ≤ U and (H1) holds, each observer enters F | [TC] 3.1, step 2 | none |
| `Observers.null_ray_meets` | the incoming null curve from x ∈ Σ with y(x) = a < y₀/2 meets H∩{y = a} | [TC] 3.1, step 3 | stated by `foot 0 p = x` |
| `Observers.section_covers` | Π maps H∩{y = a} onto the sphere of directions | [TC] 3.1, step 4, first sentence | none |
| `Observers.not_lastTime` | if a nonempty closed future set F ⊂ J⁺(Σ) satisfies (H1) and (H2), u is not bounded above on {y < y₀} | [TC] Theorem 3.1 | area is an abstract set function with `area_ge` |

**No gap in the informal proofs was found.** The correction of [EC] 4.1 is confirmed: H contains F∩Σ. The Lean proof needs that Σ is achronal for this point (`exists_first`).

**FAR_ZONE.** If (R′) of FAR_ZONE Theorem 3.1 is used for the proposition `R`, `three_causes` applies to that theorem too. Again the analytic theorem is the hypothesis.

## 4. What a full formalization would have to prove

1. Lorentzian manifolds, causal curves, and the facts of 2.1 for globally hyperbolic spacetimes.
2. The limit curve theorem and continuity of ρ (2.2).
3. That I⁻(𝓘⁺) is the visible region. This needs a definition of null infinity. Lean uses only that V is an open past set.
4. The flow of T_ε, its limit ε → 0, the integrated inequality, and the area bound (2.3).
5. The far-region setting [TC] 3.1 for a given class of spacetimes.
6. [HW] Theorem 5.1. It needs the far-zone condition (R), the characteristic existence theorem of Li and Zhu, and uniqueness of the maximal development.
7. [EC] Theorem 2.3: closed trapped surfaces are not visible.

The conclusion of `not_lastTime` concerns u on the far region. By [EC] 4.1 it does not say that a generator of null infinity is complete.

## 5. Build and axioms

- Toolchain: `leanprover/lean4:v4.38.0-rc2`. Command: `cd lean && lake build Horizon`.
- Output: "Build completed successfully (18487 jobs)." There is one style warning on `import Mathlib`.
- Command: `cd lean && lake env lean Horizon/Check.lean`. Output (names without the prefix `Horizon.`):

```
CausalSpace.Inext.leaves          [propext, Classical.choice, Quot.sound]
Exterior.EX.h1                    [propext, Classical.choice, Quot.sound]
Exterior.ex_iff                   [propext, Classical.choice, Quot.sound]
Exterior.not_ex_iff               [propext, Classical.choice, Quot.sound]
Exterior.ex_of_h1_v               [propext, Classical.choice, Quot.sound]
Exterior.ex_of_invisible          [propext, Classical.choice, Quot.sound]
Exterior.exists_curve_of_not_h1   [propext, Classical.choice, Quot.sound]
Exterior.three_causes             [propext, Classical.choice, Quot.sound]
Observers.step_one                [propext, Classical.choice, Quot.sound]
Observers.all_enter               [propext, Classical.choice, Quot.sound]
Observers.null_ray_meets          [propext, Classical.choice, Quot.sound]
Observers.section_covers          [propext, Classical.choice, Quot.sound]
Observers.not_lastTime            [propext, Classical.choice, Quot.sound]
Example.h1_not_ex                 [propext, Classical.choice, Quot.sound]
Example.ex_and_black              [propext, Classical.choice, Quot.sound]
Example.plane                     [propext, Classical.choice, Quot.sound]
```
