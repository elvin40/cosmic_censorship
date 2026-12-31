# The two exact densities, duality rotation, and growing modes (2026-12-31)

One author (AI), one session, no second reader. Scripts, logs: `duality/`.
Levels: **PROVED** (argument here, not refereed); **SYMBOLIC** (sympy, exact); **MODULAR** (exact Taylor coefficients modulo a prime of size 2³¹); **CITED**; **OPEN**; **REFUTED**.
[KM] = KASNER_MODE, [TS] = TWIST_STABILITY, [BC] = BOTH_CONES, [L23] = L2_L3, [OE] = ONE_EXIT, [Fam] = FAMILY, [Lin] = CSIGMA_LINEAR.
Conventions: L_Kg = 2g. A mode h of rate λ satisfies L_Kh = (2−λ)h up to gauge and grows if λ > 0. I = |E|²−|B|², J = E·B, 𝓦 = E+iB, both from the Weyl tensor. Kasner: g = −dt²+Σt^{2p_i}dx_i², c_i = 1−p_i, Π = p₁p₂p₃. N = number of growing physical modes, m = number of Killing fields that move the vertex.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Correction of the premise.** E·B of the Weyl tensor is an exact divergence for *every* metric in D = 4, with or without matter. Only \|E\|²−\|B\|² has a source: with Ric = dφ⊗dφ it is (1/6)(∂φ)⁴ ≥ 0. So the domain of the identities is "D = 4", not "D = 4 and vacuum" | PROVED; SYMBOLIC on Kasner (1) |
| 0.2 | Balance laws: over one unit of log scale, slice terms cancel, and the integral of I or J equals the flux through the boundary cone. The center gives no term | PROVED; checked on Kasner (2) |
| 0.3 | **The varied identities give no information on rates.** They hold for every tensor h of weight 2−λ, for every complex λ, whether or not h solves the linearized equations. They also hold for the stable vertex (7,1,1)/9 | PROVED (3) |
| 0.4 | A rotation of the background Weyl tensor by a *constant* angle has rate exactly 0. A source of rate 0 gives at most powers of τ, never e^{λτ}, λ > 0 | PROVED, second part given the discrete spectrum of [Lin] (4.1) |
| 0.5 | On Kasner (−1,2,2)/3, (−2,3,6)/7, (−3,4,12)/13 no perturbation h, of any rate, rotates 𝓦 by a constant angle | PROVED up to the computer algebra: MODULAR (4.2) |
| 0.6 | **On Kasner (−1,2,2)/3 the growing modes are exactly position-dependent duality rotations.** h rotates 𝓦 by a function ϑ if and only if ϑ is a combination of t^{−2/3}, y t^{−2/3}, z t^{−2/3}, 1−(y²+z²)/(3t^{2/3}). Rates 2/3, 1/3, 1/3, 0. This is the complete growing list of [KM] 1.4, plus the neutral mode ∂_εg_ε | MODULAR (orders 5 and 6 give the same dimension 4) (4.3) |
| 0.7 | **This is special to type D.** On each other vacuum Kasner solution the growing mode turns on B with B_ii/E_ii unequal, so it is no rotation by any function | SYMBOLIC (4.4) |
| 0.8 | The general rule is the Ehlers transformation of a Killing field X (Mars): rotation by an angle ∝ \|X\|², plus a term in the square of the Killing form of X. Rate 2c−2 | CITED; coefficients SYMBOLIC on Kasner (4.4) |
| 0.9 | **The construction does not fail on (7,1,1)/9.** The same modes exist there, with rates −14/9, −2/9, −2/9. Vacuum enters only through the sign of the smallest exponent. In D = 50 the dual of the Killing form is a 48-form and there is no rotation | SYMBOLIC; [KM] (5) |
| 0.10 | On D = 4 Kasner with or without scalar field: Euler density = −16Π t⁻⁴. **Growth of this family of modes ⇔ Euler density > 0.** Vacuum forces it, since there it equals 8\|E\|². For general vertices the sign is not the criterion: g_ε, ε > 1, has I < 0 at the center and the same growing mode | SYMBOLIC; PROVED (5.2, 5.3) |

**Plain meaning.** In weak fields one can rotate the electric part of gravity into the magnetic part. We asked if this rotation always produces the disturbance that destabilizes a collapsing vacuum. For the simplest example the three growing disturbances are such rotations, but the angle must vary from place to place. The varying angle comes from a symmetry direction of the example. A general collapse has no such direction. Rotation by the same angle everywhere never grows.
**Implication:** duality explains the known mode in a new way and gives no mode for a general vertex. **Verdict: bad for this route, good for the understanding of the example, neutral for the conjecture.**

---

## 1. The identities

**1.1 Off-shell form [PROVED, classical].** For every metric in D = 4, with Ω the curvature 2-form,
 Euler: 𝓔 = |Riem|²−4|Ric|²+R² = |W|²−2|Ric|²+⅔R², 𝓔·vol = d(Chern form).
 Pontryagin: Riem·\*Riem = W·\*W (the Ricci part drops out), so 16 E·B·vol = d(Chern–Simons form).
With |W|² = 8(|E|²−|B|²):
 (1.1) **|E|²−|B|² = ⅛𝓔+¼|Ric|²−(1/12)R², E·B = divergence, no source.**
- *Scalar field, Ric = dφ⊗dφ:* |E|²−|B|² = ⅛𝓔+(1/6)(∂φ)⁴. *Vacuum:* ⅛𝓔.
- *Kasner, Σp_i = 1, q² = 1−Σp_i² (so (∂φ)⁴ = q⁴t⁻⁴):* |E|² = (−2Π+q⁴/6)t⁻⁴ and 𝓔 = −16Πt⁻⁴ [SYMBOLIC]. For p_i = 1/3 this gives |E|² = 0, as it must.

**1.2 Foliation frame, vacuum** ([L23] Theorem 2.1; T = unit normal, k > 0 for contraction, a = ∇log n):
 I = ∇_aX^a, X⁰ = k^{ij}E_ij+2det k, Xⁱ = E_ij a_j+(k×B)_i+2(cof k)_ij a_j (signs of the last two terms as in the script of [L23]). X is a tensor.
 For arbitrary scale factors a, b, c in −dt²+a²dx²+b²dy²+c²dz²: √g𝓔 = 8(a′b′c′)′ [SYMBOLIC].

**1.3 One complex current.** Let 𝒜¹ = ω₂₃+iω₀₁ and cyclic (the self-dual connection), F = its curvature. Then, up to the choice of orientation,
 (1.2) d CS = F·F, CS = Σ𝒜^j∧d𝒜^j−2𝒜¹∧𝒜²∧𝒜³, and in vacuum F·F = −2i(I+2iJ)vol.
- *Double null frame,* L = e₀+e₁, L̲ = e₀−e₁, m = e₂+ie₃, P = i g(∇L,m), M = i g(∇L̲,m̄) (up to the sign convention of ω):
 (1.3) **CS = 𝒜¹∧d𝒜¹+½(P∧dM+M∧dP)−i𝒜¹∧P∧M.**
 P contains χ, η, ω of L; M contains χ̲, η̲, ω̲; 𝒜¹ contains the torsion ζ and the rotation of m. CS depends on the frame. Re and Im give the currents of J and I.
- *Densities in null components* (g(L,L̲) = −2) [SYMBOLIC]:
 (1.4) I = (3/2)(ρ²−σ²)+¼α·α̲+2β·β̲, J = −(3/2)ρσ+⅛\*α·α̲+\*β·β̲.
 The convention is β̲_A = ½W(e_A,L̲,L̲,L); the last two signs of J depend on the orientation.
- *Check* (`identities.py`): (1.2), (1.3) on Kasner plus the linear mode of 4.3, and on Kasner in a frame with time-dependent boost. Both give F·F = −2i·(8/27)t⁻⁴ at order zero; the mode adds (8/3)n t^{−14/3}.

**1.4 D ≠ 4.**
- *Pontryagin:* the density is a 4-form, so it is no scalar density.
- *Euler:* ∫𝓔vol has weight D−4 under a constant rescaling of g. So the trace of its Euler–Lagrange tensor is a multiple (D−4)𝓔 ≠ 0. A divergence would have the zero tensor. So for D ≥ 5 𝓔·vol is **not** the divergence of a local current for all metrics [PROVED].

## 2. Balance laws

**2.1 Homothetic vertex [PROVED].** 𝓔vol and J vol are invariant under the flow of K. Let R(s,μs) be the part between two rescaled slices inside a K-invariant hypersurface C. Choose T, and for J a frame, invariant under K (possible, since a section Σ is a ball or a shell). Then the current 3-form is invariant, and the two slice terms are equal. So
 (2.1) **∫_{R(s,μs)}I = ∫_{C(s,μs)}X, the same for J with CS.**
- *Inside the past cone:* C = N. X is smooth at the center, so there is no center term.
- *Exterior region:* flux through the future cone H minus flux through N. Only the difference is fixed.
- *Without frames:* ∫_ΣI dm and ∫_ΣJ dm are ∮_{∂Σ}τ₂ and ∮_{∂Σ}τ₁, up to constants ([BC] Theorem 2).
- *Echoing vertex:* the same with one period in place of an arbitrary μ and with an invariant T and frame.
- *With a scalar field:* the left side of the law for I is ∫⅛𝓔 = ∫(I−(1/6)(∂φ)⁴). The law for J does not change.

**2.2 Check on vacuum Kasner.** X⁰√g = Πt⁻², volume of the slice of P in comoving coordinates V₁t² (Σc_i = 2). The slice term ΠV₁ is constant. The bulk is −2ΠV₁ per unit of log t. With T = ∂_t all Xⁱ = 0, so the flux through N is X⁰ times the loss of comoving volume, 2ΠV₁ in size. The laws agree. J = 0. For (−1,2,2)/3: I = (8/27)t⁻⁴.
- Kasner has no future cone, so the exterior law has no test there.

## 3. Variations

Let 𝓛 be 𝓔vol or J vol, and h any smooth symmetric tensor with L_Kh = (2−λ)h.
> **Proposition 1 [PROVED].** *Θ = 2⟨δω∧Ω⟩ (invariant polarization of the characteristic form) is a tensorial 3-form, δ𝓛 = dΘ, and*
>  (3.1) **i_Kδ𝓛 = −λΘ−d(i_KΘ), so ∫_Σi_Kδ𝓛 = −λ∫_ΣΘ−∮_{∂Σ}i_KΘ.**
> *This holds for all λ ∈ ℂ and all such h, with no field equation. The second variation in directions h₁, h₂ has the same form with λ₁+λ₂ in place of λ.*

*Proof.* δω is a tensor, and δtr(Ω∧Ω) = 2d tr(δω∧Ω) by the Bianchi identity for every metric connection. A form built linearly from h and from g has weight −λ: 𝓛 has weight 0 and h/g has weight −λ. Now L_KΘ = −λΘ = i_KdΘ+d i_KΘ. For the second variation use the polarized form. ∎

> **Corollary [PROVED].** *No statement on the existence, number, sign, or sum of rates follows from (3.1) and its second-order version alone.*

*Reasons.*
1. The Euler–Lagrange tensors of both densities vanish identically in D = 4. So (3.1) contains nothing of the linearized Einstein operator. Every number λ is permitted by it.
2. On vacuum backgrounds and solutions, 𝓔 may be replaced by 8I to second order, because the corrections are quadratic in δRic = 0. This is the only place where the equations enter. The result is a formula for the energy-like integral of a given mode, and that integral has no sign.
3. *Control.* The same laws hold on the stable vertex (7,1,1)/9. A conclusion "some rate is positive" from them would be false there.
- *Pairing.* For λ₁+λ₂ = 0 the bulk side reduces to a boundary term. This relates λ to −λ, not to 2−λ, and it produces no mode. A trace formula does not follow. I did not exclude trace formulas from other sources (compare INDEX_FORMULA.md).
- *Example.* The mode of rate 2/3 has δI = 0 and δJ = ±(2/3)n t^{−14/3} [SYMBOLIC]. So the parity-odd law sees this mode at first order. For (7,1,1)/9 its analog is also seen, and it decays.

## 4. Duality rotation of the background

**Definition.** h *rotates 𝓦 by ϑ* if δ𝓦 = iϑ𝓦 up to a change of the orthonormal frame, that is δRiem[h]_{abcd} = ϑ\*W_{abcd}+(frame terms). The trace gives δRic = 0. ϑ is a function.

### 4.1 Constant angle: the rate is 0
\*W has the same weight as W. So any construction h[W,\*W,ϑ₀] that commutes with the scaling has rate 0. If the rotated field h₀ does not solve the equations, 𝖫h₀ = S ≠ 0, then S also has rate 0. Solve 𝖫h₁ = −S:
- if 0 is not in the spectrum, h₁ has rate 0;
- if it is, h₁ is a polynomial in τ;
- any part e^{λτ} of a solution with λ > 0 solves the homogeneous equation, so it was a mode before. The source does not create it.
So "the source has a sign or a nonzero mean ⇒ growth" is **REFUTED** as a mechanism: a mean value affects only the resonance at rate 0. [PROVED, given the discrete spectrum in Re λ > −δ of [Lin].] The statement includes sources proportional to I or J with an invariant profile. It extends [TS] 2.3 to the case in which the rotated field is not a solution.

### 4.2 Constant angle: no solution on Kasner
`rotation.py` treats the definition as a linear system for the Taylor coefficients at one point: h to degree m+2, the frame rotation and ϑ to degree m. No symmetry and no rate is assumed.

| background | constant ϑ ≠ 0 possible at order m = 2 to 5 |
|---|---|
| flat (0,0,1), m ≤ 3 | yes (trivially, \*W = 0) |
| (−1,2,2)/3, (−2,3,6)/7, (−3,4,12)/13 | **no**, from m = 2 on |

"No" at one order is final. *Reading:* the first obstruction needs two derivatives of the curvature equation. This agrees with the known failure of duality beyond the free theory (Section 8).

### 4.3 Variable angle on (−1,2,2)/3
Let ϑ be an arbitrary Taylor series. The admissible space has dimension 10, 10, 5, 4, 4 for m = 2, …, 6. At order 5 it contains four closed forms, checked one by one:

| ϑ | rate | mode |
|---|---|---|
| t^{−2/3} | **2/3** | Bianchi I → II |
| y t^{−2/3}, z t^{−2/3} | **1/3, 1/3** | its antiderivatives |
| 1−(y²+z²)/(3t^{2/3}) | 0 | ∂_εg_ε, change of the twist parameter |

 Controls: 1, x t^{−2/3}, t^{−1/3}, and 1−(y²+z²)/(2t^{2/3}) are rejected.
- The rates are those of ϑ: Kϑ = −λϑ.
- **These are all growing physical modes of this vertex ([KM] 1.4, given (B)).** The upper bound "dimension ≤ 4 modulo functions that vanish to order 6" is MODULAR. Existence of the four modes is known.
- *Source.* For F(ε,0) and its shifts the complex curvature is ∝ (1+iε)/(r+iS)³, r = (3t)^{2/3} at ε = 0. To first order the phase is ε−3S/r, with S = ε(x²+y²)+linear function+constant in the coordinates of [Fam]. The constant part ε and the part −3S/r cannot be separated. This is the reason that a constant angle fails and a decaying-in-r angle grows.
- *Type.* The Weyl part is **magnetic**: δE = 0, δB = n t^{−8/3}·diag(−1,½,½), E = t⁻²·diag(−4,2,2)/9. So δB = (9/4)n t^{−2/3}E. The new spatial Ricci curvature is of order n².

### 4.4 Other Kasner vertices and the general rule
Let n_k be the structure constant of ∂_k. To first order, for Σp_i = 1, [SYMBOLIC]
 (4.1) δB = n₁t^{2p₁−2}·diag(p₁−½(p₂+p₃), −½(p₁−p₃), −½(p₁−p₂)), and the same after permutation, up to orientation; δE = 0.
- With exponents −u/D, (1+u)/D, u(1+u)/D, D = 1+u+u²: δB₂₂/E₂₂ = (u+2)D/(2u(u+1)) and δB₃₃/E₃₃ = (2u+1)D/(2u(u+1)). They are equal only for u = 1. The ratios are gauge invariant here, since E is diagonal and real, a frame rotation gives only off-diagonal terms, and L_V𝓦 of a real diagonal field has real diagonal part. So for u ≠ 1 the growing mode n₁ is **not** a rotation by a function.
- *General rule (Mars, gr-qc/0101020, Proposition 1).* With 𝓕 = self-dual Killing form of X and σ = −|X|²−i·(twist potential), an infinitesimal Ehlers transformation gives, up to a change of frame,
 (4.2) δ𝓒 = −2iγσ𝓒−6iγ(𝓕⊗𝓕−⅓𝓕²·𝓘).
 On Kasner, X = ∂_k, (4.2) predicts δB_ii ∝ t^{2p_k}E_ii−p_k²t^{2p_k−2}·(2 for i = k, −1 otherwise). The fit of (4.1) gives exactly the relative factor −1 for k = 1, 2, 3 and all u [SYMBOLIC].
- **So the growing mode is a duality rotation with angle ∝ |X|², corrected by the Killing form of X.** The angle has weight 2−2c, thus λ = 2c−2. In type D with 𝓕 aligned to 𝓒 the two terms combine to one rotation. The rate comes from the scale of X, not from the rotation.
- *Without X:* K cannot replace X ([KM] 3.4, [TS] 2). A constant angle has rate 0. A function ϑ on a general vertex must solve an overdetermined system whose only known solutions come from Killing fields or from families of exact solutions.

## 5. Controls

**5.1**

| vertex | Euler density × t⁴ | rates of the three modes n_k, −2p_k | N |
|---|---|---|---|
| vacuum (−1,2,2)/3 | 64/27 | **2/3**, −4/3, −4/3 | 3 |
| vacuum Kasner u | −16Π > 0 | 2u/(1+u+u²) > 0, two negative | ≥ 4 ([OE]) |
| scalar (7,1,1)/9 | −112/729 | −14/9, −2/9, −2/9 | 0 |
| sigma model, self-similar hedgehog, any coupling | **0** (5.4) | no Killing field of this type | 0 for the stable state |
| vacuum, D = 50 | \|Riem\|² > 0, but no divergence | algebra rates ≤ −4/7 | 0 |

- On (7,1,1)/9 δB is again proportional to E (type D), with angle ∝ t^{14/9}. **So the duality construction works there and gives a decaying mode.** The request "it must fail there" is met only through the sign of p_k.
- *What separates vacuum from the scalar field* is Σp_i² = 1 with Σp_i = 1. This forces p_min < 0, as [TS] 5 states. The identities add one equivalent form:

**5.2 [PROVED].** *For D = 4 Kasner with Σp_i = 1, p_i < 1 (vacuum or scalar field): p_min < 0 ⇔ Π < 0 ⇔ 𝓔 > 0.* Proof: two negative exponents would force the third above 1. In vacuum 𝓔 = 8|E|² > 0 for each nonflat member. ∎ So vacuum forces growth in this class because |E|² is positive and has no other source than 𝓔.

**5.3 This does not generalize as a criterion.** On g_ε, 𝓔 ∝ 1−ε² at the center ([TS] 4.1). For ε > 1 it is negative there, and the mode of rate 2/3 remains. J ∝ ε takes every value. In a general vertex B ≠ 0 and I has no sign. The reverse implication "positive mean of 𝓔 ⇒ growth" is not refuted by the D = 4 controls. In vacuum it is a part of the open statement, and no argument for it was found. In D = 50 𝓔 > 0 and N = 0.

**5.4 Sigma model [PROVED].** The self-similar hedgehog map satisfies K(F) = 0, so Ric(K,·) = 0 and d\*dK♭ = 0. In spherical symmetry dK♭ = f·vol₂ with f r² = constant, which is 0 at a regular center. So ∇K = id, i_KRiem = 0, and 𝓔 = J = 0. The metric is a cone. SYMBOLIC check at second order in the coupling for F = 2arctan(r/(−t)). The stable naked vertex is therefore on the trivial side of both laws. It agrees with [BC] 1.2: cones are flat in vacuum only.

## 6. Conclusion

**6.1 Nothing survives for a general vertex. Exact reason.** The two identities are topological: their Euler–Lagrange tensors are zero, so their variations hold for arbitrary tensors and arbitrary rates, and they also hold at stable vertices. The duality rotation commutes with the scaling, so with a constant angle it has rate 0, with or without a source. Growth needs an angle that varies like a positive power of 1/(remaining time). In the known cases this function is |X|² for a Killing field X with [K,X] = −cX, c > 1. So the route returns to the known open statement of [KM] 5.1.

**6.2 What remains.**
- *Conditional theorem for general vertices:* unchanged, [KM] Theorem 4 (needs X). Rate 2c−2.
- *N against m:* on (−1,2,2)/3 the duality rotations give N = 3 = m. The growing angles are combinations of 1, y, z times t^{−2/3}. A shift in y changes y t^{−2/3} by a multiple of t^{−2/3}. So even a complete duality description does not give N > m there.
- *First missing step:* on a nonflat homothetic vertex without Killing field, one nonconstant function ϑ, Kϑ = −λϑ, λ > 0, smooth at the center and across N, and h with δ𝓦 = iϑ𝓦+(correction determined by ϑ). No equation for such a ϑ is known.

**6.3 One line. Does not close.** The affected part of M4′ is the existence half ("each unenclosed limit vertex has N > m"). It is not weakened.
**For the list of refuted routes:** variation of the Euler and Pontryagin balance laws; constant duality rotation, also with a source; sign of |E|²−|B|² as a necessary condition for growth.

## 7. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 7.1 Program for 4.2, 4.3 (index and sign errors, finite field, one point) | a wrong equation would reject true solutions | it accepts the four functions that come from exact solutions, with the right constant 1/3, and rejects 1/2. A permutation of the axes gives the same rates. Flat space accepts everything. A second prime (2147483587) gives the same answers for the constant angle at order 2 and the same dimensions at order 5 (run once, no log kept) |
| 7.2 Sources and coefficients in Section 1 | a wrong factor changes 0.1 and 0.10 | \|E\|² computed directly from the Weyl tensor for general p agrees with (1.1). √g𝓔 = 8(a′b′c′)′ for arbitrary functions. p_i = 1/3 gives zero |
| 7.3 "The variations give nothing" (3) | an on-shell version could contain more | replacement of 𝓔 by 8I changes nothing up to second order, since the difference is quadratic in δRic. The stable control satisfies the same laws. *Limit:* the corollary is on these identities alone, not on combinations with other estimates |

*Not covered:* perturbations that rotate only δ𝓦 (duality of the perturbation, not of the background). If such a symmetry existed and commuted with the scaling, it would relate modes of equal rate and create none. The dimension of the admissible ϑ for u ≠ 1 did not stabilize up to order 5, so only the constant and the known growing mode are excluded there.

## 8. Prior work (short search: three web queries, four pages; Zenodo not used)
- Henneaux–Teitelboim, gr-qc/0408101: duality of linearized gravity on flat space (not opened).
- Deser–Seminara, [hep-th/0503030](https://arxiv.org/abs/hep-th/0503030) (abstract summary): the duality of free gravity fails at the first interacting order, and quadratic changes of variables do not repair it. This agrees with 4.2.
- del Rio–Olmedo–Torres Manso, [2507.22588](https://arxiv.org/abs/2507.22588) (text searched): a duality current for waves on general curved backgrounds. The authors neglect the term Riem·h, which is justified only for short waves. It does not apply to modes at the scale of the background.
- Mars, [gr-qc/0101020](https://arxiv.org/abs/gr-qc/0101020): formula (4.2), read through a page extract; its coefficients agree with the calculation here.
- Not found: 4.3 (the growing modes of Kasner as the complete set of local duality rotations), 5.2. The search is short. **No claim of novelty.**

## 9. Files (`duality/`, run inside with `../.venv/bin/python`)
`kasner.py` (E, B, Euler density, (4.1), fit of (4.2)); `identities.py` (1.3, 1.4, 5.4); `rotation.py N` (4.2, 4.3 to order N; `rotation.log` includes flat space at orders 0 to 3, `rotation2.log` has orders 0 to 5); `angles.py` (order 6, closed forms, 2.2).
