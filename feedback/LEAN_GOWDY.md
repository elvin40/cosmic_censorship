# Lean: generic polarized Gowdy data on T³, velocities ±1 included (2026-12-31, sixth run)

One author (AI). No second reader. Earlier run: LEAN_PERTURBED.md. Paper version: SCC_CASES.md Theorem 5, REVIEW_SCC_CASES.md 2.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic vacuum data cannot be extended in a weak class. Polarized T³ Gowdy is a class of vacuum data in 3+1 dimensions with two commuting Killing fields and one polarization. The C² form is a theorem of Chruściel, Isenberg, and Moncrief (1990). This run concerns the form with continuous metrics. Weak censorship is not touched.

## 0. Result

1. **Part A.** Each field of `GowdyAsym` follows from the published expansion, Ringström 2010 eqs. (30), (31), (35). This derivation is now a Lean theorem (`gowdyAsym_of_expansion`), not a paper step.
2. **Part B.** Angles with v = ±1 are covered in Lean (`no_big_bang_point_gowdy_torus_dense`). The condition is: the angles with v ≠ ±1 are dense. The published generic condition implies this (`dense_of_generic`).
3. **The slab volume criterion (SCC_CASES Theorem 4) is not used.** So the past half of SCC_CASES Theorem 5 has a second proof, checked in Lean from the expansion on.
4. **Two published formulas have a sign that does not agree with the field equations** (1.5). The metric in Lean has the correct sign.

**Implication:** for these data the direction t → 0 depends on quoted theorems, on one Lean theorem, and on one paper step (manifold to chart). **Verdict: good for this class, neutral for the conjecture without symmetry.**

## 1. Published statements

[R] = H. Ringström, "Cosmic Censorship for Gowdy Spacetimes", Living Rev. Relativity 13 (2010) 2 (open access, PMC5253924, opened as XML; so sections and equation numbers, no page numbers). [CIM] = Chruściel, Isenberg, Moncrief, Class. Quantum Grav. 7 (1990) 1671. [IM] = Isenberg, Moncrief, Ann. Phys. 199 (1990) 84. [J] = T. Jurke, Class. Quantum Grav. 20 (2003) 173. [Is] = J. Isenberg, arXiv:1505.06390. [Ann] = H. Ringström, Annals 170 (2009) 1181. [GLS] = Galloway, Ling, Sbierski, arXiv:1704.00353.
**[CIM], [IM], and [J] were not opened** (closed access; only the abstract page of [CIM]). Their content is quoted from [R] and [Is]. In [R] the reference numbers are [21] = [CIM], [50] = [IM], [52] = [J].

### 1.1 Metric and equations
- [R] "The direction towards the singularity": "it is convenient to change the time coordinate to t = e^{−τ}, so that the singularity corresponds to τ → ∞. The metric then becomes" (15), which for Q = 0 is e^{(τ−λ)/2}(−e^{−2τ}dτ²+dθ²)+e^{−τ}(e^P dσ²+e^{−P}dδ²). Same as [Ann] eq. (1).
- [R] "Equations, polarized T³-Gowdy": P_ττ − e^{−2τ}P_θθ = 0 (29), λ_τ = P_τ²+e^{−2τ}P_θ² (30), λ_θ = 2P_θP_τ (31).
- [R] "Working definition, T³-Gowdy": "The values of the constants ℓ and g^a in Equation (1) are of no importance in practice. Consequently, ℓ can be taken to equal 1 and g^a can be taken to equal 0."
- [R] "Areal foliation": the areal time exhausts (0,∞) for vacuum T³-Gowdy ("the answer is yes", Moncrief), and "the foliation covers the entire MGHD".

### 1.2 Expansion
[R] "Asymptotics of the solution to the polarized T³-Gowdy equations": "Inserting this information into Equation (29) and integrating yields two smooth functions v and ϕ such that [(35)] P(τ,θ) = v(θ)τ+ϕ(θ)+u(τ,θ), P_τ(τ,θ) = v(θ)+w(τ,θ), where u and w are functions such that they and all their spatial derivatives are O(τe^{−2τ}). […] The above analysis should be compared with [50, Theorem III.5, pp. 102–103]."
The proof in [R] is by energies on S¹ and Sobolev embedding, so the bounds are uniform in θ. [Is] Section 4 states instead |P−P̃| < Ce^{−2τ} and |λ−λ̃| < Ce^{−2τ}, citing [CIM]. The factor τ is present in general; the difference has no effect here.

### 1.3 Curvature and generic data
- [R] "Curvature blow up, polarized T³-case": let θ₀ be the limit of θ along a past inextendible causal curve. "Then, if v²(θ₀) ≠ 1, v²(θ₀) = 1 but ∂_θv(θ₀) ≠ 0, or v²(θ₀) = 1, ∂_θv(θ₀) = 0 but ∂²_θv(θ₀) ≠ 0, the Kretschmann scalar is unbounded along γ in the direction of the singularity. Otherwise, it is bounded. This result […] is contained in [50, Theorem IV.1, p. 105]."
- [R] "The polarized case" (section on strong cosmic censorship): "the existence of a diffeomorphism between asymptotic data (i.e., v and ϕ in Equation (35)) and ordinary initial data is demonstrated; see [21, p. 1675]. Second, […] it can be shown that there is an open and dense subset of the set of asymptotic data such that the curvature of the corresponding solutions blows up everywhere on the singularity."
- [R] Theorem 7 (from [21, p. 1673]): "Let Σ³ = T³, S³, or S²×S¹, and let P(Σ³) be the space of initial data for the polarized Gowdy spacetimes (with C^∞ topology). There exists an open dense subset P̂(Σ³) ⊂ P(Σ³) such that the maximal development of any set of data in P̂(Σ³) is inextendible."
- [Is] Theorem 4.1 gives the same, with the constraint ∫ v ∂_θφ dθ = 0 on asymptotic data.

So the generic condition is **not** "v² ≠ 1". It is: at each angle with v² = 1, v′ ≠ 0 or v″ ≠ 0.

### 1.4 Expanding direction
- [R]: "Future causal geodesic completeness in the polarized T³-Gowdy case was announced in [21] and proven in [52, Corollary 21, p. 190]."
- [Ann], Remark in 1.4: "All T³-Gowdy spacetimes have the property that every causal geodesic is complete to the future and incomplete to the past".
- [GLS] Theorem 3.6: "Let (M,g) be a smooth (at least C²) globally hyperbolic spacetime. Suppose (M_ext,g_ext) is a C⁰-extension of (M,g). If (M,g) is future timelike geodesically complete, then ∂⁺M = ∅." Lemma 3.2: ∂⁺M ∪ ∂⁻M ≠ ∅ for each C⁰-extension.

### 1.5 Conventions, and two sign errors in the sources
| quantity | [R] (15), [Ann] (1) | Lean `gowdy` | check |
|---|---|---|---|
| time | τ, singularity τ → ∞ | t = e^{−τ}, areal, singularity t → 0 | −e^{−2τ}dτ² = −dt² |
| conformal factor | e^{(τ−λ)/2} | t^{−1/2}e^{−λ/2} | equal |
| orbits | e^{−τ}e^{±P} | t e^{±P} | equal |
| velocity | P = vτ+… | P + v ln t bounded | τ = −ln t |
| λ | λ_τ = P_τ²+…, so λ = v²τ+… | λ + v² ln t bounded | equal |

- [R] eqs. (2) and (4) print t^{−1/2}e^{**+**λ/2}. This is a different convention for λ (λ → −λ). It does not agree with (30).
- [Is] eq. (4.1) prints e^{(τ**+**λ)/2} together with λ_τ = +(P_τ²+…) (4.3). This pair is not a vacuum solution.

I computed the Ricci tensor symbolically with (29) to (31). With e^{−λ/2} all components vanish. With e^{+λ/2} the components tt, tθ, θθ do not vanish. Control: P = τ, λ = τ gives −dt²+dθ²+dx²+t²dy², flat, with v = 1, as [Ann] states. **With the wrong sign the comparison would have given exponents −(v²+1)/4 in place of (v²−1)/4, and v = ±1 would not be exceptional.**

## 2. Field by field
Lean: `PolExpansion` (file `Flrw/GowdyExpansion.lean`) lists the published statement. `gowdyAsym_of_expansion` derives all fields for 0 < t ≤ e^{−τ₀}, each θ₀, each ρ, with B and k that do not depend on θ₀.

| field of `GowdyAsym` | source | status |
|---|---|---|
| `v_lip`, `v_bdd` | v smooth and periodic | implied; Lean |
| `P_bdd` | (35): P−vτ = φ+u, φ periodic, u bounded | implied; Lean |
| `P_lip` | (35) with one spatial derivative: P_θ−v′τ = φ′+u_θ | implied; Lean |
| `lam_bdd` | (30), (35): λ_τ−v² = w(w+2v)+e^{−2τ}P_θ² ≤ K e^{−τ} | implied; Lean |
| `lam_lip` | (31), (35): λ_θ−2vv′τ = 2P_θw+2(φ′+u_θ)v | implied; Lean |
| one T, ρ, B, k for all angles (new hypothesis form) | uniformity in θ of (35) | implied; Lean |

| field of `PolExpansion` | source | status |
|---|---|---|
| `exp_P`, `exp_Pθ`, `exp_Pt` | (35), for u, u_θ, w | quoted statement |
| `lam_τ`, `lam_θ` | (30), (31) | quoted field equations |
| `v_smooth`, `φ_smooth` (C¹) | "two smooth functions" | quoted; weaker than the source |
| `P_per`, `lam_per`, `v_per`, `φ_per` | functions on S¹ × ℝ; ∫P_θP_τ = 0 for λ | part of the definition of the data |
| `P_θ`, all τ | P smooth on ℝ × S¹ | implied |
| `τ₀_ge`: τ₀ ≥ 1 | O(·) for τ → ∞ | one can increase τ₀ |

**No field is missing, and no additional published statement is needed for the direction t → 0.** The wave equation (29) is used only through (35).

## 3. Lean theorems (namespace `Flrw.Gen`)
```lean
theorem no_big_bang_point_generic_polarized_gowdy {P lam Pt Pθ : ℝ → ℝ → ℝ} {v φ : ℝ → ℝ} {Λ : Fin 3 → ℝ} {τ₀ C : ℝ}
    (X : PolExpansion P lam Pt Pθ v φ (Λ 0) τ₀ C) (hgen : ∀ θ, v θ ^ 2 = 1 → deriv v θ ≠ 0 ∨ deriv (deriv v) θ ≠ 0)
    (hΛ : ∀ j, 0 < Λ j)
    (E : TorusChart Λ (Ioi 0) (gowdy (fun t θ => P (-Real.log t) θ) fun t θ => lam (-Real.log t) θ))
    {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε

theorem no_big_bang_point_gowdy_torus_dense {P lam : ℝ → ℝ → ℝ} {v : ℝ → ℝ} {Λ : Fin 3 → ℝ} (hΛ : ∀ j, 0 < Λ j)
    (hP : ∀ t θ, P t (θ + Λ 0) = P t θ) (hlam : ∀ t θ, lam t (θ + Λ 0) = lam t θ) {T ρ B k : ℝ} (hT : 0 < T) (hρ : 0 < ρ)
    (hB : 0 ≤ B) (hk : 0 ≤ k) (h : ∀ θ₀, GowdyAsym P lam θ₀ T ρ B k v) (hv : Dense {θ | v θ ≠ 1 ∧ v θ ≠ -1})
    (E : TorusChart Λ (Ioi 0) (gowdy P lam)) {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε

theorem gowdyAsym_of_expansion {P lam Pt Pθ : ℝ → ℝ → ℝ} {v φ : ℝ → ℝ} {Λ τ₀ C : ℝ}
    (X : PolExpansion P lam Pt Pθ v φ Λ τ₀ C) : ∃ B ≥ 0, ∃ k ≥ 0, ∀ θ₀ ρ,
      GowdyAsym (fun t θ => P (-Real.log t) θ) (fun t θ => lam (-Real.log t) θ) θ₀ (Real.exp (-τ₀)) ρ B k v

theorem dense_of_generic {v : ℝ → ℝ} (hv : Continuous v)
    (h : ∀ θ, v θ ^ 2 = 1 → deriv v θ ≠ 0 ∨ deriv (deriv v) θ ≠ 0) : Dense {θ | v θ ≠ 1 ∧ v θ ≠ -1}
```
`#print axioms` for these four and for `no_big_bang_point_torus_dense`, `SCorner.limit_unique`, `SCorner.capture_theta`, `SCorner.exists_angle`: `[propext, Classical.choice, Quot.sound]`. No `sorry`, no axiom, no `native_decide`. No existing theorem was changed.

### 3.1 The argument at v = ±1
The suggestion "a neighborhood of q contains points over nearby angles" is not sufficient, as the task says. The points of the chart over other angles could all have θ−θ₀ = O(t). The steps are:
1. **Cones** (`coneBd_gowdy`). For every real v the coordinate speeds are at most C/t, and |dθ/dt| ≤ 1. The relative change of the cones is at most L t^{−1/2}|Δθ|. The speed C/t is not integrable at v = ±1, so the horizon argument of `KasnerOn` does not apply.
2. **Equal limits** (`limit_unique`). Let two sequences in the chart have the same times tₖ → 0 and coordinates that differ by at most 2tₖ. Then they have the same limit in the chart. Proof: two timelike curves from these points to a common point high in the chart are joined by a family of timelike curves. Their velocities in space are contracted by 1−εk(t), k = 8Lt^{1/4}. This pays for the change of the cones, and the end moves by at most ε·32LC, because ∫t^{1/4}dt/t converges. The family stays in the chart. So each limit is in the closed cone above the other.
3. **Capture** (`capture_theta`). So for small v the segments ψ(ve₀)+l∂_θ, |l| ≤ 2t, are in a given box of the chart.
4. **Angles** (`exists_angle`). Below the end points of such a segment there are boundary points with angles ≤ θ−t and ≥ θ+t. The angle of the boundary point is continuous along the boundary. So all angles in between occur, and one has v ≠ ±1.
5. At this angle `no_past_point` applies in the same chart (`no_corner_of_dense`).

**Control.** For v = 1 on an interval the set in `hv` is not dense and the theorem gives nothing. This is correct: flat Kasner has an extension.

## 4. The resulting statement
> **For each polarized vacuum Gowdy datum on T³ (metric form [R] (15) with Q = 0, so ℓ = 1, g^a = 0; C^∞) whose asymptotic velocity satisfies "v² = 1 ⇒ v′ ≠ 0 or v″ ≠ 0", the maximal development (0,∞)×T³ has no extension with continuous metric through the singularity t → 0.** The extension need not be symmetric or a solution. By [R] Theorem 7 and the text before it, these data contain an open dense set (C^∞ topology).

Inputs:
1. **Lean:** `no_big_bang_point_generic_polarized_gowdy`.
2. **Published, quoted:** (35) with (30), (31) ([IM] Theorem III.5, through [R]); areal time (0,∞) covers the development (Moncrief, through [R]); open and dense ([CIM], through [R]). REVIEW_SCC_CASES 2.2 has a short paper proof of (35) and of the isomorphism between data and asymptotic data. So a reader need not rely on [CIM].
3. **Paper:** the manifold-to-chart step. An extension with a past boundary point gives a `TorusChart` with a point q outside W that is a limit of points with t → 0. A human must check that `TorusChart` says what is intended.

**Limits of the class.** `TorusChart` uses the rectangular lattice with periods Λ₀, Λ₁, Λ₂. Constants g^a ≠ 0 in [R] (1) correspond to a tilted lattice. They are not covered in Lean. The past-boundary statement is local, so I expect the same proof to apply; this was not worked out. S³ and S²×S¹ are not covered.

## 5. What remains for full strong censorship in this class
The direction t → ∞ is on paper only: [J] Corollary 21 (future completeness) with [GLS] Theorem 3.6 gives ∂⁺M = ∅. By [GLS] Lemma 3.2 each extension then has a point of ∂⁻M. Along a past directed timelike curve that ends there, t → 0. So Section 4 gives a contradiction, and the development is C⁰-inextendible.

**Status:** a case of strong censorship with generic data (within the symmetry class), conditional on quoted published theorems and the paper step 4.3. It is not a Lean theorem about initial data. Not in Lean: the expansion, the map from data to asymptotic data, geodesic completeness, [GLS], and the chart step.
**Novelty:** no search was made in this run. REVIEW_SCC_CASES 2.4 did not find the C⁰ form for generic polarized data; this is a search result, not priority.
**Consequence for the ledger:** SCC_CASES Theorem 5 no longer depends on Theorem 4 (volume criterion). The sentence in REVIEW_SCC_CASES 2.3 that v = ±1 is excluded by "Theorem 4 only" is superseded.

## 6. Build and memory
`/usr/bin/time -l`, `LEAN_NUM_THREADS=2`. `lake build Censorship`: "Build completed successfully (18930 jobs)."

| file | content | lines | largest resident size |
|---|---|---|---|
| `Flrw/PerturbedFamily.lean` | cones, contraction, family of curves | 357 | 3.32 GB |
| `Flrw/PerturbedShift.lean` | the family stays in the chart | 322 | 3.36 GB |
| `Flrw/PerturbedCapture.lean` | `Stay`, equal limits | 330 | 3.31 GB |
| `Flrw/PerturbedAngle.lean` | capture in θ, angles of boundary points | 285 | 3.32 GB |
| `Flrw/PerturbedGowdyCone.lean` | cones of polarized Gowdy | 150 | 3.28 GB |
| `Flrw/PerturbedGowdyDense.lean` | theorem with a dense set of angles | 171 | 3.24 GB |
| `Flrw/GowdyExpansion.lean` | published expansion, final theorem | 243 | 3.37 GB |
| `Censorship/Flrw.lean` | statements and axioms | | 3.53 GB |
| `Censorship/Index.lean` "7795 project declarations; axioms used: [propext, Classical.choice, Quot.sound]" | | 3.74 GB |

**One test exceeded the 4 GB limit:** a first draft of the file with the Gowdy cones reached 6.10 GB in one run of 8 seconds, in a proof that failed. The draft was split into two files, and later tests ran with a memory limit in Lean (`-M 3600`, later 3950). A separate `#print axioms` test reached 3.89 GB.

Commands: `cd lean && LEAN_NUM_THREADS=2 lake build Flrw`, then `LEAN_NUM_THREADS=2 lake build Censorship`.
