# Is all added mass radiated through the past cone? Criterion (c) without smoothness (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `radiated/`.
Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center, 3+1. Notation of NO_MODE 1 and REVIEW_RETURN_MAP.
Levels: **PROVED** (argument here, not refereed, from the named inputs); **NUMERICAL** (double precision, no enclosure); **OUTLINE**; **OPEN**; **REFUTED**.
[NM] = NO_MODE, [RRM] = REVIEW_RETURN_MAP, [EE] = EXIT_ECHO.

**Link to WCC/SCC.** Weak censorship for generic smooth data needs that each collapse with an unenclosed tip is unstable under smooth perturbations. In the round model [NM] reduces this, for one echoing limit, to the late mass response of one smooth perturbation. This file tries to prove the response bound. It does not prove it. It removes the smoothness condition from the criterion. It gives nothing on strong censorship.

## 0. Results

**One line: neither (c) nor (b) is proved. The failing line of [NM], "no estimate connects smoothness at C with the late response", is no longer the obstruction: for rates above 1 an L^p norm, any p > 1, is sufficient. A lower bound for the growth of one L^p perturbation remains open.**

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** On L^p(0,1), 1 < p < ∞, the period map has essential growth rate ≤ ρ_p = κ+(1−κ)/p < 1. So one *rough* perturbation (jumps and poles (1−x)^{−s}, s < 1, permitted) whose mass response has a rate above ρ_p gives a *smooth* mode with at least this rate. Any drift | PROVED (2) |
| 0.2 | Criterion (c) holds for each ψ ∈ L^p, p > 1. A response rate above 1 always gives a physical growing mode | PROVED (2.3) |
| 0.3 | **Theorem 2.** A mode with rate above ρ_p exists only if the perturbations that vanish after a finite time are *not* dense in L^p. The converse holds up to one named exceptional case | PROVED (3) |
| 0.4 | Lower bound of the relative L^p distance from the amplitude direction to these perturbations: solution 1: 0.71 to 0.77 for p = 2, 1.5, 1.25. K = 1/3: the computed value tends to 0 under refinement for p = 1.5 and 1.25 | NUMERICAL (3.3) |
| 0.5 | **Identity.** q = (θ+ζ)δφ_C − ω(ψ,χ), χ = time translate of the solution, ω = symplectic form of the cone. So the adjoint of the mass response is the partner of the shift mode: rates 1−κ and 1+κ, sum 2 | PROVED (4.1) |
| 0.6 | Two more exact laws: scalar charge, δJ′ = 2δJ+δζ; symplectic form, ω′ = 2ω−(y₁y₂′−y₂y₁′) | first PROVED; second OUTLINE and NUMERICAL to 1e−9 (4.2) |
| 0.7 | **Proposition 3.** All laws on C together, those of 0.5 and 0.6 included, are consistent with "no mode". The flow on perturbations that vanish after a finite time is the same shift of functions for *every* Z, stable or not. Z enters only through the norm | PROVED, given 0.6 (4.3) |
| 0.8 | Candidate 1 ("mass added near the center cannot leave through C before a fixed time") is **REFUTED**. For K = 1/3, 91 % of the normalized response to a central bump is gone after t = 0.25. The central equation has the explicit exponent −1 for every Z | exponent PROVED; loss NUMERICAL (5) |
| 0.9 | Candidate 3: "fully radiated" does not contradict the mass identity. The added mass may still grow like e^{(κ−ε)t} | PROVED (6) |

**Plain meaning.** Before, a change of the wave very close to the last light ray could cancel every later effect, and only high smoothness limited such changes. Now a weak measure of size is enough. For the pulsating solution 1, each change that cancels all later effects has about the size of the wave itself. For the stable solution K = 1/3 arbitrarily small changes suffice.
**Implication:** the instability statement has become an approximation question in a weak norm. This can be tested on each solution. For unknown solutions no lower bound is known. **Verdict: good for the criterion, neutral for the conjecture.**

---

## 1. Setting
Label frame, 0 ≤ x ≤ 1, t = −log r_C, h = ∂_r(rφ), bar = average over (0,x), θ = h−h̄, G = g/ḡ(1), B = ḡ/ḡ(1), S(t,s) = linearized flow, S = map over one period P.
 (1.1) ψ_t = (B−x)ψ_x+((G−B)/x)(ψ−ψ̄)+δB h_x+δ(G−B)θ/x.
y = δφ_C = ∫₀¹ψ dx, δζ = −y′, q = response of log(1+a_C). (1.2) q′ = (1+a)q−2ζδζ. κ = ⟨a_C⟩ < 1 and all rays inside C reach the center ([R2] Corollary 4).
Z is smooth, nonflat, self-similar or echoing, with regular center, untrapped up to C. All spaces are modulo constants. "Rate" of a multiplier z: log|z|/P. *Extinct* = vanishes (modulo constants) after some finite time.

---

## 2. Criterion (c) needs no smoothness

> **Theorem 1 [PROVED; inputs [R2] Corollary 4, [RRM] Lemma A].** *Let 1 < p < ∞, ρ_p = κ+(1−κ)/p.*
> *(i) S is bounded on L^p(0,1), with essential spectral radius ≤ e^{ρ_pP}.*
> *(ii) The multipliers with rate above ρ_p, and their generalized eigenvectors, are the same on L^p and on C^j, j large. In particular they are smooth.*
> *(iii) q is bounded on L^p. If ψ ∈ L^p and limsup t^{−1}log|q_ψ| = ρ > ρ_p, there is a smooth mode with rate ≥ ρ.*

### 2.1 Proof
1. *Integral terms.* By Hardy's inequality ψ ↦ ψ̄ is bounded on L^p, p > 1. δlog g = ∫₀^x2θ(ψ−ψ̄)dx′/x′ with θ/x bounded. So ψ ↦ δg, δḡ, δB maps bounded sets of L^p to bounded sets of a Hölder space. (G−B)/x = O(x), so ((G−B)/x)ψ̄ is a compact operator too. So all terms of (1.1) except (B−x)ψ_x+((G−B)/x)ψ are compact on L^p. By Duhamel's formula Sⁿ = Wⁿ+compact, W = weighted transport.
2. *Transport.* (W_tψ)(x) = w(t,x)ψ(X_t(x)). So ‖W_tψ‖_p^p = ∫w^p|ψ(X)|^p(dx/dX)dX. At x = 1: w = exp∫a, dx/dX = exp∫(1−a). So the factor is e^{(pκ+1−κ)t}, up to constants. Rays that start at 1−x ≥ d leave through the center within a time τ(d). For the others, the coefficients are within ε(d) of their values at x = 1. So ‖W_t‖ ≤ C_εe^{(ρ_p+ε)t}. This is (i).
3. *(ii).* C^j is dense in L^p. For j large the essential radius on C^j is smaller ([RRM] Lemma A). For large |z| the resolvents agree on C^j. Both are meromorphic in |z| > e^{ρ_pP}, and this set is connected, so they agree there. So the Riesz projections agree on C^j. The projection Π on L^p has finite rank, so ΠL^p = ΠC^j.
4. *(iii).* q = 2∫₀¹Bθ(ψ−ψ̄)dx ([RRM] Proposition 2) is bounded on L^p. If no mode with rate ≥ ρ exists, the finite part and the rest are O(e^{(ρ−ε)t}) for some ε > 0. ∎

*Local meaning.* (1−x)^α has the rate κ−α(1−κ) near C, and it is in L^p if and only if α > −1/p. The limit α = −1 is the pulse δ(x−1). It is an exact solution, with rate 1: ψ = e^tδ(x−1), y = e^t, q = 2θ_Ce^t. *Check:* (1.2) gives 2θ′+2θ = 2(1+a)θ+2ζ, which is θ′ = aθ+ζ.

### 2.2 Why the smoothness question arose
In [NM] the rate 0 was the comparison, and there C^j, j > κ/(1−κ), is needed. For the comparison rate 1 no such condition is needed, since ρ_p < 1 for every p > 1. The numerical rates of all known echoing solutions lie between 2.27 and 3.21, so nothing is lost for them.

### 2.3 Criteria for rough perturbations
> **Corollary 1 [PROVED].** *(c) Let ψ ∈ L^p, p > 1. If U = q·exp(−∫(1+a)) does not tend to 0, there is a physical growing mode with rate ≥ 1+κ.* *(c₁) If the rate of q_ψ is above 1, there is a physical growing mode with rate above 1.* *(b) If the rate of q_ψ is above max(1−κ,ρ_p), there is a physical growing mode.*

*Proof.* ρ_p < 1 < 1+κ. The coordinate modes have rates 1−κ < 1 and 0. For (c): without a mode of rate ≥ 1+κ, U = O(e^{−εt}) as in [NM] 3.1 (c). ∎
- (c₁) is weaker than (c) and sufficient for the exit theorem.
- **The number 1/3.** ρ₂ = (1+κ)/2, the rate of the energy norm. ρ₂ > 1−κ if and only if κ > 1/3. So for κ > 1/3 the shift is below the essential rate of the energy norm. K = 1/3 is the case of equality. This is an observation on the borderline position of the control. It is not a proof of instability for κ > 1/3.
- (c) is not a necessary condition for instability. The smooth self-similar solution K = 0.576 has rate 1.06 against 1+κ = 1.58 ([RETURN_MAP] 3.2). (c₁) detects it.

### 2.4 Test [NUMERICAL] (`ids.py`, `ids.log`)
Rates of q in the fifth period:

| perturbation | K = 1/3 (99 / 169 nodes) | solution 1 (graded, 85 / 113 nodes) | solution 2 (96 / 162 nodes) |
|---|---|---|---|
| amplitude h | 0.6667 / 0.6667 | 2.6777 / 2.6777 | 2.8772 / 2.8774 |
| jump at x = 0.9 | 0.6667 / 0.6667 | 2.6872 / 2.6872 (still converging) | 2.8772 / 2.8772 |
| (1−x)^{−0.3} | 0.712 / 0.713 | 2.6777 / 2.6777 | not run |
| (1−x)^{−0.6} | 0.786 / 0.798 | 2.6777 / 2.6777 | not run |
| (1−x)^{−0.9} | 0.880 / 0.922; local rate 0.933 | 2.6776 / 2.6776 | not run |

- **Control:** for K = 1/3 every rate stays below 1. Theorem 1 is silent there, as it must be.
- The matrix rate of solution 1 is 2.6740 on uniform elements. The graded grid gives 2.6777, because its first elements are wide. This error is the same on both graded grids.

---

## 3. Extinct perturbations

### 3.1 Theorem
𝓒 = set of extinct perturbations in L^p. By [NM] Proposition 1 it is large for every Z.
> **Theorem 2 [PROVED; inputs Theorem 1, [NM] Proposition 1, step 1, in L^p].** *Let 1 < p < ∞, 1/p+1/p′ = 1.*
> *(i) Let ℓ be a left eigenvector of a mode with rate above ρ_p. Then ℓ ∈ L^{p′}, ℓ = 0 on 𝓒, and for each ψ ∈ L^p*
>  (3.1) dist_{L^p}(ψ,𝓒) ≥ |ℓ(ψ)|/‖ℓ‖_{p′}.
> *(ii) Suppose that no multiplier has rate ≥ ρ_p and that 𝓒 is not dense in L^p. Then S\* has an eigenvector ℓ ∈ L^{p′} with ℓ = 0 on 𝓒 and rate below ρ_p ("exceptional case").*

*Proof.* (i) ℓ is bounded on L^p by Theorem 1. If S^nψ = 0, then ℓ(ψ) = z^{−n}ℓ(S^nψ) = 0.
(ii) Let A ⊂ L^{p′} be the annihilator of 𝓒, A ≠ 0.
1. Let R be the backward flow over one period with y′ = 0 on C. The rays enter at x = 0. Their boundary value ψ(t,0) is a bounded functional of ψ(t,·), from y′ = 0. So R is bounded on L^p and SR = 1.
2. S\*A ⊂ A. For ℓ ∈ A put Tℓ = ℓ∘R. If e ∈ 𝓒, then Re ∈ 𝓒, so Tℓ ∈ A. RSψ−ψ ∈ ker S ⊂ 𝓒, so S\*Tℓ = ℓ. Also TS\* = 1. So T = (S\*|_A)^{−1}.
3. R = backward transport+compact: the boundary value as a function of t is ⟨k_t,ψ⟩ with k_t continuous in L^{p′}. Backward transport has the factor e^{−ρ_pt} near C, by 2.1 step 2. So the essential radius of R, and of T = R\*|_A, is ≤ e^{−ρ_pP}.
4. If T has an eigenvalue of larger modulus, this is the exceptional case. If not, ‖Tⁿℓ‖_{p′} ≤ C_εe^{(−ρ_p+ε)nP}‖ℓ‖_{p′}.
5. Take p₂ > p so close to p that no multiplier has rate ≥ ρ_{p₂}. (On C^j only finitely many multipliers lie above any fixed rate that exceeds the essential one.) Then ‖S^n‖ ≤ C_εe^{(ρ_{p₂}+ε)nP} on L^{p₂}. Since ℓ = (S\*)ⁿTⁿℓ and L^{p′} ⊂ L^{p₂′},
 ‖ℓ‖_{p₂′} ≤ C_εe^{(ρ_{p₂}+ε)nP}·C_εe^{(−ρ_p+ε)nP}‖ℓ‖_{p′} → 0, since ρ_{p₂} < ρ_p.
 So ℓ = 0. Contradiction. ∎
- *The exceptional case.* Near C a left eigenvector of rate λ has the local exponent −1−(κ−λ)/(1−κ). It is in L^{p′} for λ < ρ_p only if its singular coefficient vanishes. I have no proof that this never happens.

### 3.2 What this changes
- [NM] 8 asked for a lower bound of the C^j cost m_j(T) of cancelling the late response. For rates above ρ_p the L^p cost is sufficient, and by (3.1) it is bounded below uniformly in T if and only if ℓ(ψ) ≠ 0 for some such ℓ, up to the exceptional case.
> **(D) [OPEN].** *For each smooth echoing Z there are p > 1 with ρ_p ≥ 1−κ and ψ ∈ L^p that is not a limit in L^p of extinct perturbations; and the exceptional case does not occur for this p.*
- (D) gives a mode with rate ≥ ρ_p ≥ 1−κ. If ρ_p > 1−κ, it is physical and growing. Conversely, a mode with rate above 1 gives the first part of (D) for every p > 1.

### 3.3 Test [NUMERICAL] (`dist.py`, `dist.log`)
Right side of (3.1) for ψ = h at phase 0, relative to ‖h‖_{L^p} modulo constants. ℓ = left eigenvector of the largest multiplier (for K = 1/3 this is the shift).

| p | K = 1/3: 99, 169, 267 nodes (innermost element 2^{−12}, 2^{−22}, 2^{−36}) | solution 1: 92, 85, 113 nodes |
|---|---|---|
| 2 | 0.285, 0.231, 0.189 | 0.768, 0.773, 0.773 |
| 1.5 | 0.059, 0.019, 0.004 | 0.759, 0.768, 0.768 |
| 1.25 | 0.012, 0.0015, 0.0001 | 0.709, 0.728, 0.728 |

- K = 1/3 fails at the predicted place: the shift has the rate 2/3 = ρ₂. Its density is not in L^{p′} for p ≤ 2, with a logarithm at p = 2.
- For solution 2 the quadrature weights of the stored grids are not positive, so the distance was not computed. Two echoing solutions were tested for 2.4, 4, and 5, and one for this table.

---

## 4. The adjoint of the mass response

### 4.1 The mass functional is the partner of the shift
For two perturbations let ω(ψ₁,ψ₂) = ∫₀¹x²(ψ̄₁∂_xψ̄₂−ψ̄₂∂_xψ̄₁)dx. This is the symplectic form r²δφ∧∂_rδφ dr of the cone, cut at C. Let χ = h_t+xh_x, the derivative of the solution in retarded time at fixed r, in units of r_C.
> **Proposition 1 [PROVED].**
>  (4.1) **q_ψ = 2ζ_C y+2∫₀¹B(θ−ζ)ψ dx = (θ+ζ)_C y−ω(ψ,χ).**

*Proof.* (a) χ̄ = B(θ−ζ)/x, since the derivative of φ along the ingoing ray is −(B/x)ζ and ∂_xφ = θ/x. ψ = ψ̄+xψ̄_x. Integration by parts gives ω(ψ,χ) = (θ−ζ)_Cy−2∫B(θ−ζ)ψ dx. So the two forms in (4.1) agree.
(b) q = 2∫Bθ(ψ−ψ̄)dx. From xB_x = aB and xζ_x = −aζ−θ: x(Bζ)_x = −Bθ. So ∫Bζψ dx = ∫Bζ(xψ̄)_xdx = ζ_Cy+∫Bθψ̄ dx. Insert this. ∎
- *Meaning.* The representative of the mass response is B(θ−ζ)+ζ_C, the outgoing change of the wave itself. e^{b}χ is the shift mode, with rate 1−κ. The symplectic form has weight 2, so its partner has rate 2−(1−κ) = 1+κ. **This is the reason for the number 1+κ in (c).** It agrees with ledger 2.2 (λ ↔ 2−λ).
- *Check:* the defect of (4.1) is 1e−7, 8e−6, 3e−9 for K = 1/3, solution 1, solution 2, at size 0.5 to 0.7.

### 4.2 Two more laws
> **Proposition 2.** *(i) [PROVED] J = ∫₀¹xθ dx satisfies J′ = 2J+ζ on Z, and δJ′ = 2δJ+δζ for perturbations. (ii) [OUTLINE; NUMERICAL] ω′ = 2ω−(y₁y₂′−y₂y₁′).*

*Proof.* (i) The wave equation is ∂_u(r²φ_v)+∂_v(r²φ_u) = 0. Integrate over v ≤ V: r_C²J changes by −r²φ_u du = r_C²ζ dt. The law is linear with constant coefficients in t.
(ii) Outline: the symplectic current of the reduced action is closed on solutions. On each null line, in the gauge δr = 0 along it, the gravitational terms have a factor δr and vanish. A corner term at C contains δ(r²) = 0. This leaves r²(δ₁φ dδ₂φ−δ₂φ dδ₁φ) on the cone and on C. The corner term was not written out in full. *Check:* as an identity between matrices on polynomials of degree ≤ 8 the defect is 1.1e−9 (solution 2, 162 nodes), 3.6e−6 (96 nodes), 8e−5 (solution 1), and 1.1e−4 (K = 1/3). (4.1) and (ii) together reproduce (1.2), which is a second check. ∎

- **Consequence [given (ii)].** If all multipliers have rate < 1, then for all ψ₁, ψ₂ ∈ L^p, p > 1:
 (4.2) ω_{t₀}(ψ₁,ψ₂) = ∫_{t₀}^∞e^{−2(s−t₀)}(y₁y₂′−y₂y₁′)ds.
 So the symplectic form of the cone is the flux form of C. **One pair ψ₁, ψ₂ ∈ L^p that violates (4.2) gives a mode with rate ≥ 1.** For ψ₂ = e^bχ, (4.2) is formula (3.2) of [NM]. For ψ₁ = 1 it is the scalar charge.

### 4.3 Why these laws give no contradiction
> **Proposition 3 [PROVED, given Proposition 2 (ii)].** *(i) For every Z the map ψ ↦ y′ = −δζ is a bijection from smooth extinct perturbations at t₀, modulo constants, onto C_c^∞([t₀,∞)). It turns the flow into restriction to later times. (ii) Let 𝓨 be the space of functions y′ on [t₀,∞) with decay e^{−νt}, plus the two coordinate modes. On 𝓨 define q, J, ω by (3.2) of [NM], by δJ = −∫e^{−2(s−t₀)}δζ ds, and by (4.2). Then (1.2), Proposition 2, and (4.1) hold, and no physical mode with |z| ≥ 1 exists.*

*Proof.* (i) Surjective: [NM] Proposition 1, step 1. Injective: the backward problem from the state 0 with y′ = 0 has only the solution 0. (ii) Differentiate the integrals. For (4.1): with ω(·,e^bχ) from (4.2), both sides solve (1.2) and are O(e^{(1−κ)t}) up to polynomial factors, while the homogeneous solution grows at the rate 1+κ. ∎
- So 4.1 and 4.2 are true laws that the four-dimensional flow of [NM] did not list. They do not exclude (NM) either. **No law on C alone can do this.** The missing property is the *norm*: which functions y′ come from ψ ∈ L^p. This is (D).
- **Failing line of candidate 2.** The backward evolution of B(θ−ζ)+ζ_C is explicit at insertion only. To show: its L^{p′} norm, pulled back from t to t₀, is ≥ ce^{(1+ε)(t−t₀)}. No lower bound for a backward solution with this final state is known. The lower bound from the pulse at C is ce^{t−t₀}, that is, exactly the border, for every Z including K = 1/3.

---

## 5. Candidate 1: the center

1. **Exponent.** Let h = Σh_n(t)xⁿ near x = 0. The coefficient of x in (1.1) gives
  (5.1) δh₁′ = −δh₁+2B(t,0)δh₂+2h₂δB(t,0).
  So the homogeneous equation for the central gradient has the Floquet exponent −1, exactly, for every Z [PROVED]. For δh_n it is −n, with the source (n+1)B(t,0)δh_{n+1} and integral terms.
2. *Consequence.* There is no "central amplitude mode". In units of r_C a fixed physical gradient decays like e^{−t}. Growth comes only from the source terms, that is, from the incoming rays. The central value δφ_c has δφ_c′ = B(t,0)δh₁. In the frame of central time the growth e^{T} at the center is the choice of u_\*, as the task expected.
3. **The delay.** The center and the sphere r_C at the same t lie on one outgoing null cone. So a central change reaches C at the same t, without delay. The delay exists only from C to the center.
4. *Test* (`dist.log`): ψ = exp(−(x/0.15)²). U(t)/U(0), with U as in Corollary 1:

| solution | t = 0.1 | 0.25 | 0.5 | 1 |
|---|---|---|---|---|
| K = 1/3 (same on three grids) | 0.431 | 0.093 | 0.040 | 0.028 |
| 1, range over 8 phases | 0.84 to 1.24 | 0.63 to 1.66 | −0.99 to 2.23 | −6.5 to 6.0 |
| 2, range over 8 phases | 0.97 to 1.33 | 0.75 to 1.89 | −0.20 to 2.99 | −5.0 to 6.0 |

- **REFUTED:** the statement "mass added near the center stays for a fixed time". K = 1/3 loses 91 % by t = 0.25.
- *Observation:* in both echoing solutions at least 63 % is kept at t = 0.25, at all 8 phases. This separates them from K = 1/3 in this test. It is a finite-time fact, so by [NM] Proposition 1 it does not imply a mode. The sign is not kept at later times (phases 0.5 and 0.375).
- **First failing line:** a sign or a lower bound for the source terms in (5.1), that is, for δh₂ on the ray that arrives at the center.

---

## 6. Candidate 3: mass accounting
E = ½e^{−t}μ_C, (log E)′ = −ζ²/a for every solution, echoing or not.
1. δE = ½e^{−t}q/(1+a), and (1+a)exp(−∫a) = const·exp(−∫ζ²). So **U = const·δE·exp(−∫ζ²).** "Fully radiated", U → 0, means δE = o(e^{κt}) up to periodic factors. It does not mean δE → 0.
2. The exact identity, summed over n cycles of the perturbed solution, gives δlog(E(t_n)/E(t₀)) = [q/a]_{t₀}^{t_n}. It telescopes. So it contains (1.2) and nothing else.
3. *Extension criterion.* It concerns the nonlinear solution, after |εq| has reached order one. A rate between 0 and 1+κ also reaches this. A rate below 0 never does. In neither case does U → 0 conflict with the criterion.
4. *Two-ray identity.* Its linear form has no sign ([RETURN_MAP] 2.4). I found no combination with (4.2) that has one.
- **First failing line:** a statement on the perturbed solution that is not its linear response. None of the identities supplies it. **No contradiction follows [PROVED for the mass identity, items 1 and 2].**

---

## 7. Drift, controls, vacuum

**Drift.** Theorems 1 and 2, Propositions 1 to 3, and Corollary 1 hold for each drift. They do not use zeros of θ²−ζ². So for (c₁) the drift is not a separate case.

| control | where the argument stops |
|---|---|
| K = 1/3 | all rates ≤ max(2/3,ρ_p) < 1, so (c), (c₁) are silent. In 3.3 the distance tends to 0 for p < 2 |
| smooth self-similar K = 0.576 | (c) silent, (c₁) detects the mode |
| stable naked sigma-model solution | not in this model. Theorem 1 uses transport with compact integral terms, so I expect the same form there, with all rates below the threshold [not checked] |

**Vacuum form.**
> **(V_E) [OUTLINE].** *Let g₀ be a homothetic or echoing vacuum vertex, regular center, metric smooth across N, (H1), (H2). If a solution of the linearized equations with data of finite energy only has, modulo gauge that fixes O, a growth rate above 1, then a smooth growing mode exists that is not a coordinate mode.*
- The threshold is again 1, since translations have rate 1 and the symplectic form has weight 2 (ledger 2.2). The scalar flux is replaced by the shear flux through N. The model for the norm is p = 2, with ρ₂ = (1+κ)/2 < 1.
- **First missing step:** the essential growth rate of the linearized flow in the energy norm is below 1. In the round model this is step 2 of 2.1, one weighted transport equation. In vacuum it needs an estimate for high angular frequencies, where the generators of N have their own contraction rates. Ledger 5.9 (a) gives decay for smooth data and states that decay fails for rough data. It does not state a bound of the growth for rough data. Ledger 5.7 (d) names the same difficulty.
- *Second:* coordinate modes with rates above 1 must be excluded or counted ([NM] 7). *Third:* a lower bound for one perturbation, as in the model.
- *Form of (4.1):* the pairing of a perturbation with the translate of g₀ is the variation of a quasilocal mass plus a corner term. For sections of N that are not round the corner term was not computed.

---

## 8. Conclusion

| candidate | result | first failing line |
|---|---|---|
| 1, center | explicit exponent −1; no delay toward C | sign of the source in (5.1) |
| 2, adjoint | adjoint identified (4.1); smoothness removed (Theorem 1); equivalent approximation problem (Theorem 2) | lower bound e^{(1+ε)t} for one backward solution |
| 3, mass identity | no contradiction | the identity telescopes |

**Reduced open line.** *For each smooth echoing Z with regular center, untrapped up to C, there is ψ ∈ L^p(0,1), p > 1, whose mass response has a growth rate above 1.* This implies a physical growing mode. Against [NM] the gain is: ψ may be rough at C, a rate above 1 replaces 1+κ, and drift is not a separate case. It asks for a rate above 1, so it does not cover a solution whose modes all have rates in (0,1]. No such echoing solution is known (ledger and INDEX_FORMULA 8.2, NUMERICAL).
**Next step with a definite output:** compute the distance in (3.1) for solutions 2 to 5, (5,1), (6,1) at all phases. A distance bounded below along the list would suggest a uniform statement; a distance tending to 0 would close this route.

## 9. Weak points

| place | risk | check |
|---|---|---|
| Theorem 1, step 2 | uniformity for rays that stay long near C | the ray time τ(d) from [R2] Theorem 2. Local rates agree with the trend in 2.4 for K = 1/3 |
| Theorem 2 (ii) | the backward problem in L^p and the restriction of the essential radius to A | written once; a second reader should check steps 1 and 3 |
| Proposition 2 (ii) | corner term at C | matrix identity to 1e−9, and consistency with (4.1) and (1.2) |
| Table 3.3 | one phase, one echoing solution | three grids |

## 10. Files and limits
- `ids.py` with `ids.log` (identities, rough data), `dist.py` with `dist.log` (distance, central bump). Commands: NAME, steps, grid, as in the scripts. One process at a time. Each batch took less than 10 minutes. Maximum memory: 0.63 GB (`ids.py`); not measured for `dist.py`, which uses the same matrices.
- Backgrounds come from `no_mode/lib.py`, so the runs are not independent of the earlier files.
- *Read:* NO_MODE, REVIEW_RETURN_MAP, RETURN_MAP, R2 in full; ESTABLISHED_2, R1, R2_STAR almost in full; EXIT_ECHO, INDEX_FORMULA, IDEA_DYNAMICS, TWO_PLUS_TWO in part. No literature search. **No claim of novelty.** No existing file was changed. No git command was run.

**Model stability statement for echoing solutions: reduced to [for each such solution one perturbation in L^p(0,1), p > 1, not necessarily smooth, has a mass response with growth rate above 1]; this statement is OPEN.**
