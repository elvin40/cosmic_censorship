# Referee report on BH_SCALAR.md (2026-12-30)

Method. I read the arXiv TeX of 1606.04014 (HV), 1612.04489 (HKN), 2508.06620 (HPV), 2608.25868, 2211.15742 and 2304.08455 (KU), 2611.34542, 2606.28253 (H1), and 2606.28008 (H2). In HV I read Sections 3.5, 5, 9.2, 10, and 11 in full. I did not referee the proofs of mode stability, constraint damping, or the trapping estimate in HV. I did not check the proofs in H1, H2, or HPV. "Label" means a TeX label.

Reruns. `bh_scalar/check.py` runs in 3 seconds. All assertions pass, and the output is identical to `check.log`. I added one independent numerical check, `bh_scalar/ref_gluing_check.py` (item f).

## 0. Verdicts

| item | verdict |
|---|---|
| Theorem 1 (stability, Λ > 0) | **CORRECT**, given HV |
| a. linearization, class of the coupling terms | CORRECT |
| b. scalar resonances | CORRECT |
| c. the constant mode | CORRECT |
| d. constraint propagation | CORRECT |
| e. regularity and tame estimates | CORRECT (same bookkeeping as HV) |
| massive field, m² > 0 | CORRECT |
| Theorem 2 (all subextremal Kerr–de Sitter) | CONDITIONAL. "PROVED" is the wrong mark: one input is an unreviewed, computer-assisted claim |
| Lemma 4.1 (spherical datum) | CORRECT WITH REPAIR (one derivative at the center) |
| Theorem 3 (collapse, Λ > 0) | **CORRECT WITH REPAIR**: the text does not prove that the open set is nonempty, and the definition of the black hole is wrong as written |
| g. Λ = 0 | CORRECT as a description of a program. The list of six checks is not complete |

I found no error that refutes Theorem 1 or Theorem 3.

## 1. The linear theorem of HV: exact hypotheses

Label `ThmAsyExpMain`. The hypotheses are these.
1. E is a stationary complex vector bundle of finite rank: "Let E_X→X be a complex vector bundle of finite rank" (HV 5.1). No use of E = S²T\*M is made.
2. L_w is stationary, second order, with principal symbol |ζ|²_{G_{b(w)}} ⊗ Id: the wave symbol of a Kerr–de Sitter metric, scalar on E.
3. Horizons: a number β̂ is defined from the skew-adjoint part of the subprincipal symbol. The theorem assumes β̂ ≥ −1. The remark after the theorem says that a smaller β̂ only costs derivatives.
4. Trapped set: for each α_Γ > 0 there is an elliptic zeroth order Q such that the skew-adjoint part of QLQ⁻ is < α_Γ (label `EqAsySm3TrappedSubpr`).
5. L̃_{w,w̃} has coefficients in H̄_b^{s,α}, a real scalar principal symbol, and a tame bound in w̃. L̃ = 0 at (w₀,0). Here w̃ takes values in the *same* bundle E.
6. The map z takes values in D^{s,α}(Ω;E). This space contains Cauchy data by definition. Surjectivity is needed "*only on L_{w₀,0} and z(w₀,0,·)*".

The theorem is linear. HV apply it to the linearization at each Nash–Moser step. The report uses it in the same way.

**The decisive precedent is not used by the report.** HKN, proof of `ThmNLKNdS`, applies the same theorem to the direct sum S²T\*M ⊕ T\*M for the coupled nonlinear Einstein–Maxwell system. The perturbation space, the map z, and the Nash–Moser constants (d = 10, H²¹) are the same. So the use of a direct sum bundle with decaying coupling terms is already in print. The Maxwell case is harder, because its coupling does not vanish at the background.

The scalar field remark is quoted correctly (HKN, label `RmkIntroScalarField`): "Using the techniques developed in this paper, one can couple a massless neutral scalar field into the Einstein–Maxwell system and prove the global non-linear stability of the slowly rotating KNdS family with constant scalar field." The same remark covers a nonzero mass with vanishing limit. HKN allow each nondegenerate Reissner–Nordström–de Sitter background, so zero charge is included. **Theorem 1 is therefore a written proof of a published remark, not a new claim.**

## 2. Item a: linearization and coupling. CORRECT

- I linearized by hand. D(−2dφ⊗dφ)(ψ) = −4dφ⊗_s dψ. With □ = −∇^μ∇_μ, D_g□(r)φ = r^{μν}∇_μ∂_νφ + (∇^μ r_{μν} − ½∂_ν tr r)∂^νφ. This agrees with (2.1) and (2.2).
- At constant φ both off-diagonal terms vanish. The gauge 1-form and the damping term do not contain φ.
- At a later step φ̃ ≠ 0. The off-diagonal terms are first order operators with coefficients dφ̃, ∂²φ̃, and Γ(g)dφ̃. They are in H̄_b^{s,α} when φ̃ ∈ H̄_b^{s+2,α}. This is hypothesis 5. The shift by 2 is the shift in HV (`RmkAsyExpDataNumerology`).
- The terms have order one, so the principal symbol stays scalar. They decay, so they do not enter the conditions at the horizons or at the trapped set, which are conditions on L_w only.
- Block diagonality is thus needed only for the stationary operators L_b ⊕ ½□_{g_b}. It holds for each b, not only for b₀.
- For the sum, β̂ is the minimum of 0 and the tensor value, and Q ⊕ 1 is admissible. □_g is symmetric for the volume density, so its skew-adjoint part is zero.
- Minor point: the coefficients on 0 ≤ t\* ≤ 2 are not stationary when b ≠ b₀. They belong to L̃, as in HV.

## 3. Item b: scalar resonances. CORRECT

I derived the statement again, for modes that are smooth on [r₋−ε_M, r₊+ε_M].
1. Im σ > 0: smooth modes decay in r\* at both ends of the static region. The energy identity gives σ² ≥ 0 or v = 0. So v = 0.
2. σ real and nonzero: the flux Im(μr²v′v̄) is constant and has opposite signs at the two horizons. So the leading coefficient vanishes, and v = 0.
3. σ = 0: v is constant and l = 0.
4. No linear growth: a mode Ct\*+f needs r₊²C = −r₋²C. So C = 0, and the zero resonance is simple.
5. The extension past the horizons follows from the regular singular point: a smooth solution that vanishes on one side vanishes on the other.

References that I opened:
- Bony–Häfner 0706.0350 (abstract): "The main term in the expansion is due to a zero resonance", with an exponentially decaying remainder.
- Dyatlov 1003.6128 (abstract): exponential decay for slow rotation "once orthogonality to the zero resonance is imposed".
- Dyatlov 1010.5201, first theorem: u − Π₀f decays exponentially on a domain that extends past both horizons, with Π₀f = (1+α)/(4π(r₊²+r₋²+2a²))∫f. This is a rank one projection on constants. It is the best single citation, because it has the domain of Theorem 1 and includes slow rotation.
- 2608.25868, `ThmI`: all subextremal parameters.

Slow rotation needs no separate argument in the scheme. Label `PropAsySmPert` keeps the total rank near the closed upper half plane constant. Constants solve □_{g_b}1 = 0 for each b, so the one resonance stays exactly at 0.

## 4. Item c: the constant. CORRECT

- The dual space of the scalar block for Im σ > −α has dimension one. The Cauchy data (1,0) have the solution ψ = 1, which does not decay. By `PropAsySmResNoAsy` the pairing is not zero. This gives surjectivity on the scalar block.
- At (b₀,0) the map z is block diagonal, since ½(D_g□)(χg′_b(b′))φ̃ = 0 at φ̃ = 0. So surjectivity on E is the sum of the two statements. Lemma 2.3 holds.
- At a later step the constant is still an exact solution of the coupled linear equation in the direction (0,1), because only dψ occurs. The theorem does not need this fact.
- Comparison with HV and HKN: the Kerr–de Sitter parameters, and in HKN the charge, are treated as parameters of the family of final states. Their z is a compactly supported or decaying source. The report puts c in the Cauchy data. Both are permitted by hypothesis 6. The equivalent form φ = cχ(t\*)+φ̃ gives a compactly supported source and matches HKN literally.
- Difference to the charge: the charge is conserved and can be read from the data. The constant c is not determined by a conserved surface integral at fixed time. It is found by the iteration, like the final mass. This causes no difficulty.
- One missing sentence: the theorem is stated over ℂ. The operators and data are real, so one takes real parts. HKN say this explicitly.

## 5. Item d: constraint propagation. CORRECT

- G_g(2dφ⊗dφ) = 2dφ⊗dφ − abs(dφ)²g. With δ = −div the terms with ∇dφ cancel, and δ_gG_g(2dφ⊗dφ) = 2(□_gφ)dφ. This agrees with (1.4) and with `check.py` 2.
- The matter equation is solved exactly by the scheme. So the gauge quantity η satisfies the same homogeneous equation as in vacuum, with the same damping term.
- On Σ₀ the constraints contain only (h, k, dφ₀, φ₁). So the normal derivative of η vanishes, as in HV.
- Massive case: the source is 2dφ⊗dφ − m²φ²g, and I obtain 2(□_gφ − m²φ)dφ. This is zero on solutions. The sign of the mass term is correct in signature (+,−,−,−).

## 6. Item e: regularity. CORRECT

- The loss is d = 10 and the smallness is in H²¹ × H²⁰, as in HV. The new nonlinear terms are 2dφ̃⊗dφ̃ and g⁻¹∂²φ̃+Γ(g)dφ̃. They have the same differential order and the same product structure as Ric(g).
- The time derivative of φ̃ on Σ₀ is a smooth function of (φ₁, dφ₀, h). It is small in H²⁰.
- The bound `EqAsyExpDecTame` is written in HV without a factor for high norms. The report copies it. In the coupled case it is as true as in HV. The estimate used in the proof is the usual tame one.

## 7. Theorem 2 (all subextremal parameters). CONDITIONAL

- HPV `thm: lambda` allows a general bundle and has the hypotheses of HV. The scalar block satisfies them for each subextremal b.
- HPV use the stationary field T = ∂_{t\*}+c∂_{φ\*}. The result of 2608.25868 uses ∂_{t\*}. For azimuthal number m the frequencies differ by a real shift. Since `ThmI` excludes all real nonzero frequencies, the statement transfers. The report does not say this. It is a one-line repair.
- HPV give no explicit norm. So "the same" cannot include H²¹ × H²⁰. One must write "a sufficiently high Sobolev norm".
- Mode stability of linearized gravity is claimed only in Zenodo 24146364. Its page says that it "has not yet been checked by a human expert". Correct mark: *conditional on Assumption 1.2 of HPV*.
- For a massive field the subextremal range needs 0 < m² ≤ √2Λ.

## 8. Item f: the collapse theorem

### 8.1 Lemma 4.1. CORRECT WITH REPAIR
I derived the steps again.
- Steps 1–3 are the KU proof of Theorem 2A with final value r_v(1) = −η in place of 0. The equation for r r_u gets the factor 1−Λr², which is positive here. The map from a to the transverse derivatives of φ is still odd and continuous. The Borsuk–Ulam theorem applies.
- Step 4. The Hawking mass tends to (R_f/2)(1−ΛR_f²/3) as η → 0, at fixed δ₀. The derivative of 1−2M/r−Λr²/3 at R_f is positive exactly when ΛR_f² < 1. So the horizon close to R_f is the event horizon.
- Step 5, the risk named by the author. On v = 1, ∂_u(r r_v) = −(Ω²/4)(1−Λr²), which is bounded away from zero. So u\*−u_H = O(η). The data on the cone and on v = 1 are bounded in C^{k+1}, uniformly in η, at fixed δ₀. So the local existence time e into the past is uniform. **The step holds.**
- KU used the same device: gluing to a sphere of radius 2−ε, and Cauchy stability, so that the spacetime "contain[s] the full event horizon" (2304.08455, proof of the corollary on spacelike singularities).
- Numerical check for k = 1, Λ = 0.3, R_f = 1, δ₀ = 0.05 (`ref_gluing_check.py`): for η = 10⁻³, 10⁻⁴, 10⁻⁵ the final sphere is inside the event horizon. The mass is 0.46251, 0.45122, 0.45012, with limit 0.45. The leading order estimate of (u\*−u_H)/η is 5.81, 5.72, 5.71. The minimum of r_v(0) over 13 directions of a stays between 0.036 and 0.038.
- **Repair 1.** The spherical wave equation loses one derivative at the center (KU, footnote to the proof of Corollary 1). Glue to order k+1 to obtain C^k. The statement holds for each k, so nothing is lost.
- Step 6 holds. A past-directed causal curve from Σ_T cannot leave through r = r₊+ε_M or through r = r₋−ε_M. For large T, Σ_T is in {u < u\*}, because u−u_H → 0 while u\*−u_H > 0 is fixed. T depends on η.
- Independent support: 2611.34542, Theorem 2, constructs C^k spherical data on S³ that form a subextremal Schwarzschild–de Sitter region of each mass 0 < M < 1/(3√Λ), bounded by both horizons, for scalar mass ≥ 0. It stops at the event horizon. The report needs a little more than the horizon, and the parameter η supplies it.

### 8.2 The most serious gap: the open set may be empty as the text stands
**First failing line:** Section 4.2, "Let 𝒰_ε be the set of all smooth data … ε-close to x₀". The datum x₀ is only C^k. The data in 𝒰_ε are smooth and must satisfy the nonlinear constraints. The text does not show that such data exist close to x₀. It also does not show that some of them have no symmetry. The words "nonempty" and "perturbed freely" depend on this.

**Repair 2 (nonempty; complete in spherical symmetry).**
- On the slice K the function r is a coordinate, since r_v > 0 and r_u < 0 for u < u_H.
- Write h = x⁻²dr²+r²dσ², y = N(r), φ₀, and φ₁ = Nφ. Then x² = 1−2m/r−Λr²/3+y², and x > 0 on K.
- The Hamiltonian constraint is the ordinary differential equation m′ = r²[½(x²φ₀′²+φ₁²) − yφ₀′φ₁], m(0) = 0. The momentum constraint determines the radial component of k algebraically, because x > 0.
- So φ₀, φ₁, and y are free functions. Approximate them by smooth functions with the correct parity at r = 0. The solution m depends continuously on them. This gives smooth constrained data that are arbitrarily close to x₀ in H^{N₀}, if k ≥ N₀+2.

**Repair 3 (data without symmetry, with free φ; outline).**
- Start from such a smooth spherical datum. Prescribe small smooth perturbations of φ₀ and φ₁ without symmetry.
- Solve the constraints by a conformal factor and a vector field (York's form). Do this on a closed manifold that contains K. Remove the finite-dimensional cokernel by sources supported outside K. Unique continuation shows that this is possible.
- HV use exactly this method for their data (`PropKdSStabInConf`), in the time-symmetric case. The coupled case is standard but must be written or cited. It needs unique continuation for the coupled elliptic system.

**Topology.** The correct statement: 𝒰_ε is open in the set of smooth solutions of the constraints on K, in the topology of H^{N₀}(K), with N₀ large but finite. The extension outside K is arbitrary, by domain of dependence. The norm N₀ must exceed 21, and k must exceed N₀. The report has "k ≥ 30" and an unspecified N₀. It should state N₀ first and then k.

### 8.3 The definition of the black hole is wrong as written
- Item 2 of Theorem 3 defines the black hole as a set of points that no future causal curve connects to γ = {r = r_c}. Points beyond the *cosmological* horizon also have this property. So the condition is satisfied by points that are not in a black hole. With this definition some points of K are "in the black hole". This is why item 3 is restricted to r ≤ r_c.
- Line 0.3 of the table says "No point of the initial ball is in the black hole". This is stronger than Theorem 3, and it is false with the definition used.
- **Repair 4.** Define 𝓑 as the set of points of the development of K whose causal future does not meet A = (K ∪ Ω°_T) ∩ {r ≥ r_c}. Then K has no point in 𝓑: points of K with r ≥ r_c are in A, and points with r ≤ r_c are in the past of γ ⊂ A. The spheres with r₋−ε_M ≤ r ≤ r₋−ε_M/2 at late time are in 𝓑. The report's proof of item 2 gives this without change, since r decreases along each future causal curve there.

### 8.4 The other steps of Theorem 3. CORRECT
- *Closeness of the late slice.* The region of the development between K and Σ_T is compact, and T is fixed. Cauchy stability gives closeness in H²¹ × H²⁰ to exact Schwarzschild–de Sitter data with constant φ. No long-time estimate for the base solution is needed, because the base solution is exactly stationary near Σ_T. This is the reason why the theorem is short.
- *Trapped surfaces.* Both expansions are negative on round spheres with r slightly less than r₋ in g_{b₀}. This is an open condition on the metric in C¹. The perturbed solution satisfies it for all late t\*.
- *Meaning of "forms".* No point of K with r ≤ r_c is in the black hole, so the black hole is a result of the evolution. But K has a sphere with r slightly larger than r₋. That sphere is almost trapped. The report says this in 4.1.2.
- *Visibility of singularities.* γ lies in the domain of dependence of K, and the region J⁻(γ) ∩ J⁺(K) is regular. So the sentence "sees no singularity" is justified for these observers.
- *Incompleteness.* Penrose's theorem needs only Ric(L,L) ≥ 0. This holds for each sign of Λ.

### 8.5 Section 4.3
Corollary 4.2 holds. Its case without symmetry is included. The convergence of all spherical collapse solutions is only an outline, as marked. I did not verify it.

## 9. Item g: Λ = 0

- *Framework.* H1 claims stability of all subextremal Kerr black holes in vacuum. It uses a generalized wave map gauge and a Nash–Moser iteration, and it works "directly with the tensorial equation". H2 gives tame estimates for operators on general bundles, relative to an admissible stationary model. The data in H1 `ThmSt` have a finite expansion with exponents Re z > 1+ε₀ plus a remainder O(r^{−3−ε₀}). The description in the report is accurate. H1 also uses a third paper, on constraint damping, as a black box.
- *Structure at null infinity.* The matrix in `PropExOpLin` has the entries 2∂₁(rh_ab) and 2∂₁²(rh_ab) in the (trace-free, 00) positions, and −½∂₁(rh^{ab}) in the (11, trace-free) position. The new entries for φ, inserted between these two components, keep A_h lower triangular and B_h strictly lower triangular. Lemma 5.1 has the correct form. The source dφ⊗dφ fits `DefExFwSrc`.
- *Admissibility.* □_g is 0-admissible (`ThmA1Adm`) and L_b is 2-admissible (`ThmAdm`). The direct sum is 2-admissible for the common weights. Proposition 5.3 is plausible. I checked its hypotheses only at the level of the definitions.
- *Are the six checks complete?* **Not as listed.** These items are missing or not visible:
  1. The boosted exterior problem (`ThmExBoStab`). H1 pulls the exterior solution back by a boost with an unknown parameter and changes the gauge near null infinity. φ must be pulled back with g, and its smooth dependence on the boost parameter must be shown. Check 3 names only `ThmEx0` and `ThmExPhg`.
  2. The parameter changes and gauge changes of Steps 2, 4, and 5 of H1 Section 11 act on a solution with φ ≠ 0. The terms (D_g□)(L_ωg)φ with *growing* gauge potentials ω must be estimated. Check 5 contains this only implicitly.
  3. A direct-sum version of the efficient parametrization, with φ having its own index set and the term t\*^{−λ}·1. Check 6 mentions the expansion, but not that the constant is a zero energy solution without decay in r.
  4. Completeness of future null infinity is not part of the statement of `ThmSt`. It needs a separate short argument.
- *Verdict.* Statement 5.4 is a credible program. It is not a reduction to a finished list. H1 and H2 are recent preprints.

## 10. The strongest statement that I would sign

**Theorem A (given HV).** Let Λ > 0 and 9ΛM² < 1. Smooth Einstein–massless scalar data on Σ₀, without symmetry, that satisfy the constraints and are sufficiently close in H²¹ × H²⁰ to Schwarzschild–de Sitter data of mass M with constant scalar field, have a solution on [0,∞)_{t\*} × [r₋−ε_M, r₊+ε_M] × S². The metric converges exponentially to a slowly rotating Kerr–de Sitter metric, and φ converges exponentially to a constant. For m² > 0 the same holds with limit φ = 0.

**Theorem B (given HV, the KU gluing method, and Repairs 1–4).** Let Λ > 0. There are a closed ball K, a number N₀, and a nonempty set 𝒰 of smooth Einstein–scalar data on K, open in the H^{N₀} topology among smooth solutions of the constraints. It is a neighborhood of a non-vacuum spherical datum and contains data without symmetry. For each datum in 𝒰:
- no point of K is in the black hole 𝓑 of 8.3;
- 𝓑 is not empty and contains closed trapped surfaces;
- the region between the two horizons, and slightly beyond both, exists for all future time and converges to a slowly rotating Kerr–de Sitter black hole with constant φ.

The part "contains data without symmetry" depends on Repair 3, which I give only in outline.

## 11. Remaining gaps, in order of weight
1. Theorem 3: existence of smooth constrained data near the C^k datum. Closed by Repair 2.
2. Theorem 3: existence of nearby data without symmetry and with prescribed φ. Repair 3, to be written.
3. Theorem 3: definition of the black hole, and line 0.3 of the table. Closed by Repair 4.
4. Lemma 4.1: one derivative at the center, and the order of the choices N₀, k. Closed by Repair 1.
5. Theorem 2: conditional on an unreviewed claim. Change the mark.
6. Λ = 0: the list of checks is incomplete (Section 9).
7. Theorem 1: add the real-part sentence and cite the proof of `ThmNLKNdS` in HKN as the precedent for a direct sum bundle.

## 12. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1 is correct, given HV | 97 % |
| Theorem 3 as written is a complete proof | 10 % (gap 1 is a missing step, although the claim is true) |
| Theorem B, with the repairs, is correct, given HV | 94 % |
| Theorem 2, given its three inputs | 90 % |
| Statement 5.4 is true, given H1 | 93 % |

## 13. What kind of censorship result this is, and is not

**It is:** for Λ > 0, an open set of regular data with matter and without symmetry. Each datum forms a black hole. Observers who stay between the horizons live forever and see no singularity in the development of K.

**It is not:**
- a result for Λ = 0. There is no statement on future null infinity.
- a result for generic data or for all data in a class. It is a neighborhood of a family of special data.
- a result on large collapse with a long dynamical phase. The base solution is exactly Schwarzschild–de Sitter after a finite time. The initial ball already has an almost trapped sphere.
- a result near the threshold of black hole formation, where naked singularities are expected.
- a statement on the region far beyond the cosmological horizon, or on the interior of the black hole.
- a deep new mechanism. The proof combines a published stability theorem, a published gluing method, and Cauchy stability. The stability step was announced as a remark in 2016. Two web searches of mine and the search in the report found no published statement of Theorem B. I did not search more widely, so I make no claim of novelty.

**Plain meaning.** The result is a real example of the behavior that cosmic censorship predicts, and the example is stable under all small perturbations. It does not reduce the general problem.
