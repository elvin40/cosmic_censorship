# Must a naked smooth echoing solution have an odd number of growing modes? (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center. One author, one session, no second reader. Scripts and logs: `parity/`.
Labels: PROVED (argument here, from the named inputs), PROOF OUTLINED, CITED, NUMERICAL (double precision, no error bounds), CONJECTURE, OPEN, REFUTED. PROVED does not mean refereed.
Notation of EXIT_ECHO.md ("EE") and NAKED_MODE.md ("NM"). 𝔅 = echoing solution, smooth at its past cone C. H = half period. κ = mean of a on C, e = κ/(1−κ). N = number of growing modes with multiplicity, without the time shift E_tr. "Alternating": φ → −φ after H. Rates are per unit of −log(u_*−u), so E_tr has rate 1. In Section 3.4 the time is t = −log r_C, and E_tr has rate 1−κ.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | "Naked and smooth at C implies N odd", and also the weaker "implies N ≥ 1". | **OPEN**, not proved here |
| 1.2 | **Theorem 1 (parity formula for echoing solutions).** (−1)^N = −(−1)^{N₋}·sign det′(1−M), M = linearized (half-)period map, N₋ = number of real multipliers below −1. The derivative of the matching determinant at rate 0 is the Jacobian determinant of the boundary value problem that defines (𝔅, H). | PROVED (Section 3) |
| 1.3 | The sign at rate 0 is the *orientation* of 𝔅 as a zero of that boundary value problem. It is not a derivative along a family of exact solutions with an exterior meaning. | PROVED |
| 1.4 | **Theorem 2 (the implication fails in a neighboring model).** In the Einstein–SU(2) sigma model there are self-similar solutions that are smooth at C, naked, and have N = 0, 1, 2. | N = 0 at small coupling: PROOF OUTLINED from published theorems. N = 0, 1, 2: NUMERICAL, and published |
| 1.5 | In that model the exterior changes from naked to trapped at couplings 0.068 to 0.070 (n = 0) and 0.150 to 0.155 (n = 1). **No interior rate crosses zero there**; N does not change. So a formula "sign at rate 0 = sign of an exterior quantity" is false there. | NUMERICAL; REFUTES the proposed identification as a general mechanism |
| 1.6 | A five-dimensional vacuum echoing solution on the threshold of black hole formation has N = 2. So "echoing and on the threshold implies N odd" is not general either. | CITED (gr-qc/0608102, numerical) |
| 1.7 | **Theorem 3 (second route).** Openness of a basin and density of good data hold in topologies with no common member. The route gives no contradiction, and in the sigma model all its soft steps are true and its conclusion is false. | PROVED (Section 4), given the inputs named there |
| 1.8 | **Theorem 4.** N changes parity only when a real multiplier crosses +1 or −1. If a branch of naked solutions of a family of models has a simple fold, both parities occur on naked solutions. | PROVED (3.5) |

1.9 **Plain meaning.** We hoped to show that a visible, perfectly smooth, repeating singularity always has an odd number of growing disturbances, so at least one. We found an exact formula for "odd or even". But the formula looks only at the inside of the light cone, and visibility is decided outside. In a closely related theory the two are independent: there a visible smooth singularity with no growing disturbance exists, and ordinary data form it. So a proof must use a property that the plain scalar field has and that theory does not have.

 **Implication:** the two proposed routes cannot prove the missing statement. Each future argument now has a quick test. **Verdict: bad for the two routes; neutral for the statement itself.**

## 2. Prior work

2.1 *Channels:* web search (7 queries, arXiv, Zenodo, and GitHub included as words), full text of gr-qc/0006034 and gr-qc/0608102, passages of gr-qc/0201046, gr-qc/0112008, gr-qc/0512136, math-ph/9910026. NM Section 2 lists earlier channels. The search is short.

| source | content used |
|---|---|
| Bizoń, math-ph/9910026 | flat space: self-similar wave maps f_n into S³; exactly n growing modes (comparison with the time shift, Sturm) |
| Donninger–Aichelburg math-ph/0702025; Costin–Donninger–Xia, Nonlinearity 29 (2016) 2451 | mode stability of f₀ = 2 arctan. The second paper was found as a reference; I did not read it |
| Bizoń–Wasserman gr-qc/0006034, gr-qc/0201046 | the same family with gravity, coupling α < 1/2. The second paper proves existence and, for small α, a regular future cone ("examples of naked singularities"). Thresholds α₀ ≈ 0.0688, α₁ ≈ 0.1518 |
| Lechner et al. gr-qc/0112008 | "For very small couplings η ≲ 0.1 the stable CSS ground state causes a generic class of initial data to collapse to naked singularities" |
| Aichelburg–Bizoń–Tabor gr-qc/0512136 | with gravity: ground state stable, "CSS_n have exactly n unstable modes" (numerical); η₀ = 0.08 there |
| Bizoń–Chmaj–Schmidt gr-qc/0608102 | five-dimensional vacuum: second echoing solution with two growing modes (6.67, 6.03 estimated), on the threshold |
| Oh–Zumbrun math/0205181; Bronski–Johnson | parity index of periodic waves: Evans function at 0 against infinity. Theorem 1 is this standard method |

2.2 I found no statement "naked and smooth implies N odd" or "implies N ≥ 1" for the scalar field, and no Evans-function parity for echoing solutions. I claim no novelty.

## 3. Parity formula

3.1 **Setting.** Let S_T be the flow linearized at 𝔅 on X^j = C^j([0,X])/constants, j > e. Put M = −S_H if 𝔅 is alternating, and M = S_P otherwise. By EE Lemma 2.1 the essential spectral radius of M is below 1. So the part of the spectrum in abs(z) ≥ ρ₀, for some ρ₀ < 1, is finite, and its modes are smooth. M∂_T𝔅 = ∂_T𝔅. M E_tr = e^H E_tr (e^P in the second case).

3.2 **Theorem 1 (i) [PROVED; input EE Lemma 2.1].** *Let 1 be a simple eigenvalue of M and let no other multiplier have modulus 1. Let det′(1−M) be the determinant on the finite spectral space of abs(z) ≥ ρ₀ without ∂_T𝔅. Then* (−1)^N = −(−1)^{N₋} sign det′(1−M).
*Proof.* 1−z is positive for real z < 1 and negative for real z > 1. Nonreal pairs give abs(1−z)² > 0. So the sign is (−1)^{number of real z > 1}, and this number includes E_tr. Real z < −1 are counted by N₋. Nonreal ones contribute an even number to N. ∎
- For alternating 𝔅 the parity of N is the same for M and for S_P = M², because multiplicities agree.
- N₋ is a second sign. It is not visible at rate 0. For solutions 1 and 2 the winding counts of SECOND.md 6.2 cover all frequencies, so N₋ = 0 [NUMERICAL].

3.3 **Theorem 1 (ii) [PROVED for the finite-dimensional matching problem].** *Let R(b,H) = 0 be the matching equations for a solution b with half period H: regular at the center, smooth at C. Time derivatives enter only through (1/H)∂_τ at fixed x. Let L(λ) = matrix of the linear matching problem for e^{λt}d(τ,x), E = det L, k = ∂_τb. For each linear functional ℓ with ℓ(k) ≠ 0,*
 (3.1) E′(0) = [H²/ℓ(k)]·det [[∂_bR, ∂_HR],[ℓ, 0]].
*Proof.* L(0) = ∂_bR, L(0)k = 0. If the kernel has dimension above 1, both sides are 0. If not, adj L(0) = c k mᵀ, with m the left kernel vector. E′(0) = c mᵀL′(0)k. λ is added to (1/H)∂_τ, so ∂_HR = −H^{−2}L′(0)k. The bordered determinant is −ℓ adj(L(0)) ∂_HR = cH^{−2}ℓ(k) mᵀL′(0)k. ∎
- So E′(0) ≠ 0 exactly when 𝔅 is a nondegenerate zero of its own boundary value problem (time origin fixed by ℓ). In the self-similar class the free parameter is K, and (3.2) of NM is the analog. There a family with rough members exists, and c′(K) has a meaning. For echoing solutions the derivative is taken in all interior unknowns together with H.
- The right side contains interior data only. The exterior does not enter.
- *A pole.* With the unknowns of `second/two.py`, E has a simple pole at rate 1+κ, from the mass equation on C (N′ = (1+φ_C′²)N − 1 has the mean exponent 1+κ). It must be removed: use F = (λ−1−κ)E. Without this step the parity is wrong. This was the case in my first run.

3.4 **Test on the three naked solutions** (`evans_dss.py`; t = −log r_C) [NUMERICAL].

| solution | N | E′(0), difference quotient / (3.1) | sign F(0⁺)·sign F(largest rate tested) | zeros of F on the real axis (sign changes) |
|---|---|---|---|---|
| 1 (10 harmonics) | 1 | 0.99993 | + | 0.61 (shift), 2.67 |
| 2 (24 harmonics) | 3 | 1.00097 | + | 0.34 (shift), 1.11, 1.76, 2.88 |
| 3 (32 harmonics) | 5 | 1.0017 | + | 0.23 (shift), 0.71, 1.13, 1.68, 2.19, 3.09 (known rates; one sign change found next to each) |

 The sign + means: number of zeros even, N odd. The test confirms the formula. It does not explain the sign.

3.5 **Theorem 4 [PROVED].** *Let 𝔅_σ be a continuous curve of smooth echoing solutions of a continuous family of models, with M_σ continuous on the finite spectral part and a uniform gap for the essential spectrum. (i) N changes parity only at σ where a real multiplier crosses +1 or −1. (ii) Suppose that at σ₀ the curve has a fold with a simple real multiplier crossing +1 with nonzero speed, that no other multiplier has modulus 1, and that nakedness is stable under small changes of 𝔅 and of the model. If 𝔅_{σ₀} is naked, then naked solutions with N even and with N odd exist near σ₀.*
*Proof.* (i) Nonreal multipliers cross in pairs. A real one crosses the unit circle at ±1. (ii) One real multiplier crosses, so N changes by one. ∎
- Nakedness is an open condition and "E′(0) ≠ 0" is not. So the statement "naked implies N odd" cannot follow from hypotheses that remain true under small changes of the field equations, unless they also exclude folds and crossings at −1.
- Alternating solutions 1 to 5 were followed in the dimension without a fold or change of parity (THIRD.md Section 5, EXAMPLES.md 4.1.1). This is an observation.

## 4. Second route: an attracting naked solution would have an open basin

4.1 **Theorem 3 [PROVED; inputs: EE Addendum 2.4 and Lemma 6.1; GROWTH_A.md Theorem 3; SYNTHESIS.md Theorem C].** *Let 𝔅 be smooth, echoing, naked, with N = 0 and no neutral mode besides the symmetries. Let 𝒪 be the set of smooth data whose rescaled interior converges to 𝔅.*
- *(i) 𝒪 has nonempty interior in C^k for k > e+2, k ≥ 3.*
- *(ii) Assume that the data in 𝒪 are untrapped. For 0 < β < e₀ (GROWTH_A.md), 𝒪 is contained in a countable union of nowhere dense sets of the closure of smooth data in C^{0,β}.*
- *(iii) In C^k with k < e, no datum of 𝒪 is interior to the untrapped singular data.*

*(i) and (ii) are compatible. So Christodoulou 1999 (BV) and GROWTH_A.md Theorem 3 do not exclude 𝔅.*
*Proof.* (i) is the Addendum. (ii) is the quoted Theorem 3, since 𝒪 lies in the union of the P_R. (iii) is EE 7.3. Compatibility: a C^k ball has empty interior in C^{0,β}. ∎
- **First false line of the route:** "smooth data are dense in the rough class, so the generic set of the rough class meets the C^k ball". Density of smooth data transfers an open set of the *coarse* topology to smooth data. It does not transfer a dense open set of the coarse topology to a set that is dense in the *fine* one. The good rough data near f are f + (bump of width h and size h^β). Its C^k norm is of size h^{β−k} → ∞.
- EE 7.1 and 7.3 contain the same failure for X and BV. New here is the Hölder class of GROWTH_A.md, which is closer to the border, and the test 4.3.
- *What would close the gap?* A space with β > e in which good data are dense. That is a statement about perturbations that decay at C, so about modes only. The route then returns to the original question.

4.2 **Known conditional version.** EE Proposition 7: under (X) and the amplitude ordering (E_c), a smooth echoing solution with non-monotone K_c has a multiplier with abs(z) ≥ 1 besides the symmetries. It uses (E_c), a property of the scalar field that is not proved. So route 2 works if the coarse genericity theorem is replaced by a statement on amplitude lines.

4.3 **Tests.**

| case | N | exterior | what route 2 predicts | true? |
|---|---|---|---|---|
| K = 1/3, scalar field | 0 | trapped | nothing (not naked) | consistent |
| very soft fluid, larson_penston/NOTES.md 2.4.1 | 0 | naked | contradiction | false: the solution exists (CITED) |
| sigma model, n = 0, α < 0.068 | 0 | naked | contradiction | false: the solution exists, and it is an attractor (Section 5) |

## 5. The sigma model: naked, smooth, N = 0

5.1 **Model.** Gravity with a map into S³, corotational ansatz F(t,r). The wave equation is □F = sin(2F)/r². The mass function, the characteristic structure, the scale invariance, and the positivity of energy are as for the scalar field. The differences: the term sin(2F)/r², no symmetry F → F + constant, and singularities already without gravity.

5.2 **Theorem 2 [PROOF OUTLINED; inputs: gr-qc/0201046; mode stability of f₀ (CITED, not read)].** *For all small α > 0 there is a self-similar solution, smooth at the center and at C, with a regular future cone, and with N = 0.*
*Outline.*
1. Existence, smoothness up to C, and the regular future cone for small α: gr-qc/0201046.
2. At α = 0, f₀ = 2 arctan(r/(−t)) has only the rate 1 in Re λ ≥ 0.
3. The linearized flow is transport plus a compact part, as in EE Lemma 2.1, with a = O(α) on C. So in C^j, j ≥ 2, the essential rate is negative, uniformly in α. The finite part is continuous in α if the background converges in C^{j+1}.
4. The rate 1 is the exact time shift for each α. So no other rate reaches Re λ ≥ 0 for small α. ∎
- *Not written:* convergence in C^{j+1} on an interval that contains C, and step 3 for this system.

5.3 **Computation** (`sigma.py`; polynomials in r², exact linearization of the evolution equations, two grids for each row) [NUMERICAL]. b = slope of F at C.

| n | α | largest rates (1 = time shift) | N | exterior |
|---|---|---|---|---|
| 0 | 0 | 1, −0.5425 | 0 | regular |
| 0 | 0.03 | 1, −0.5427, −2.044 | 0 | **naked** |
| 0 | 0.068 | 1, −0.5425, −2.107 | 0 | **naked** |
| 0 | 0.070 | 1, −0.5425, −2.111 | 0 | trapped |
| 0 | 0.15 | 1, −0.5407, −2.282 | 0 | trapped |
| 1 | 0 | 6.3336, 1, −0.5186 | 1 | regular |
| 1 | 0.150 | 5.2627, 1, −0.5592 | 1 | naked |
| 1 | 0.155 | 5.2323, 1, −0.5606 | 1 | trapped |
| 2 | 0.05 | 48.155, 5.879, 1, −0.531 | 2 | **naked** |
| 2 | 0.15 | 32.054, 5.136, 1, −0.564 | 2 | **naked** |

- *Controls.* The rate 1 is found to four digits in each run. α = 0: −0.5425 and 6.3336 are the values that I remember from the literature [memory]; math-ph/9910026 gives λ² ≈ 28.448 for n = 1 and 28.132, 3372.12 for n = 2, with λ = rate − 1. So the rates are 6.3337, and 6.3040, 59.0700. My values are 6.3336, and 6.3041, 59.0701. The changes of the exterior agree with 0.0688 and 0.1518. "Trapped" = A = 1−2m/r falls below 10⁻³ before the future cone.
- *Artifacts.* For n = 2 the matrix also has complex pairs with frequencies of 4500 (70 nodes) and 5900 (90 nodes). They scale with the grid and are not modes. I removed them by hand. n = 0 has none in Re λ > 0.
- Nakedness here means a regular future cone of O in the self-similar solution. It is not asymptotically flat, as for the echoing solutions.

5.4 **Consequences.**
- *(i)* The parity of N is constant in α, and the exterior changes. So no functional of the exterior that decides nakedness has the sign of E′(0) in this model.
- *(ii)* Naked solutions occur with N even and odd.
- *(iii)* Published evolutions agree: generic data form this naked singularity at small coupling. So smooth weak censorship is **false** in this model.
- *(iv)* The interior properties used so far in this project (scaling, smoothness, blueshift κ > 0, essential spectrum, compactness, Lemma 2.1) have direct analogs there. **Test for each candidate proof: it must contain a step that is false for n = 0, α = 0.03.**

5.5 **Which scalar-field facts are not available there?** (a) The shift φ → φ + constant. (b) Without gravity the equation is linear, so all solutions are regular. (c) The wave equation for rφ has mass as its only source, which gives θ_C(t) = e^{γ(t)}(θ_C(0) − I(t)). (d) The conjectured amplitude ordering (E_c). A proof must use at least one of these, or another special property. (d) already gives a conditional result (4.2).

## 6. What the evidence supports

6.1 **CONJECTURE C of NM (naked echoing, smooth at C, implies N odd)** stays open for the scalar field. Support: solutions 1, 2, 3 (N = 1, 3, 5).
6.2 **A confounding property.** The three naked solutions are also the three alternating ones whose exterior is known. All known trapped smooth solutions are not alternating. So the data support equally "alternating implies N odd". No known case separates the two. A smooth naked solution with drift, or a smooth trapped alternating one, would do so.
6.3 For alternating solutions no exterior quantity that is odd in φ, such as the sign of θ, can have a fixed sign over a period. So the rule NM 4.1 (sign of the outgoing field = (−1)^N) has no version for them [PROVED, by the symmetry].
6.4 The weaker statement N ≥ 1 is sufficient for the campaign. Parity asks for more, and Section 5 gives no reason to expect it to be easier.

## 7. Strongest theorem and first unproved line

7.1 **Strongest statement for the scalar field:** Theorem 1 (parity = orientation of the interior boundary value problem) with Theorem 3, and EE Proposition 7 under (X) and (E_c).
7.2 **First unproved line:** "Let 𝔅 be a smooth, naked, alternating solution with N₋ = 0. Then the determinant in (3.1), compared with E at large rates, has the sign of an odd count." No quantity in the project connects this sign, or N ≥ 1, to the exterior.
7.3 **Next step that passes the test 5.4 (iv):** use the amplitude direction h → (1+ε)h, which is special to the scalar field. Prove for one orbit, not for all data, that this change, taken modulo ∂_T𝔅 and E_tr, does not decay under S. This is related to (E_c) linearized at 𝔅. It would give abs(z) ≥ 1, so N ≥ 1 if there are no neutral modes. A decaying response is what happens at K = 1/3, so nakedness or oscillation must enter there too.

## 8. What the statement would give for smooth generic censorship

8.1 Suppose that N ≥ 1 is proved for every naked smooth echoing solution.
- *Then:* smooth data whose rescaled interior converges to **one** such solution are meager (EE Theorem 5; GROWTH_B.md 3.6.2). A parity proof gives exactly this.
- *Not covered:* (a) limit sets without compactness, GROWTH_B.md (K1) to (K3), including failure of the uniform gap; (b) limit sets that are not one orbit. There one needs a dominated growing direction (D) on the whole set and h_top < λ. N ≥ 1 on each periodic orbit does not give (D). (c) Neutral modes.
8.2 So the statement removes the case "one echoing limit" from alternative (2b) of GROWTH_B.md Theorem 3. The alternatives (2a), (2c), and the rest of (2b) remain. **Smooth generic weak censorship does not follow from the parity statement alone.**
8.3 Conversely, one naked smooth echoing solution with N = 0, no neutral modes, and a stable exterior would disprove it (EE 7.4, conditional there). The sigma model shows that this can happen in a theory of this type.

## 9. Check first
1. Section 5.2, steps 2 and 3, and the source of mode stability.
2. The pole at 1+κ and the claim that E has no other real pole. For the alternating class the higher orders at C have no real resonance; the center series has none. I did not count poles by a winding number.
3. The largest tested rates in 3.4 are 9, 6, and 4. That E keeps its sign above them is supported by the winding counts up to 5 (SECOND.md) and not proved.
4. The quoted thresholds in gr-qc/0006034 differ inside the paper (0.1518 and 0.1588 for α₁). My bracket agrees with the first.

## 10. Files (`parity/`)
`sigma.py` (Section 5; arguments: n, grid sizes, couplings; logs `sigma0.log`, `sigma1.log`, `sigma2.log`), `evans_dss.py` (3.4; logs `evans1.log`, `evans2.log`, `evans3.log`; it reads `second/` and `third/`). Run with `../.venv/bin/python`.
