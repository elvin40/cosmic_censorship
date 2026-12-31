# The 2+2 picture against the 3+1 picture: constraints, symplectic pairing, helicity (2026-12-30)

One author (AI), no second reader. Scripts and logs in `twoplustwo/`: `null_form.py`, `kasner_energy.py`, `transfer.py`, `packets.py`.
Labels: **PROVED** (argument here, not refereed); **PROVED, OUTLINE** (standard steps not written); **SYMBOLIC**; **NUMERICAL**; **CITED**; **CONJECTURE**; **OPEN**; **REFUTED**.
[ID] = IDEA_DYNAMICS.md, [HL] = HORIZON_LOSS.md, [Dir] = DIRECTION.md, [VV] = VACUUM_VERTEX.md, [Mod] = MODULI.md, [109], [110], [115] = sections of `../astra/`.

**Notation.** O = vertex, N = its past cone, H = its future cone, P = past of O. K = homothety, L_K g = 2g, pointing away from O. s = −log(scale). A perturbation has rate λ if L_K h = (2−λ)h, so it grows like e^{λs} relative to g toward O. ν = −λ is the rate of [HL]. On N, K = n+Ω with n along the generators and Ω tangent to the sections (the drift). 𝒟² = area density on a generator, X = conformal class of the section metric at a point. X takes values in the hyperbolic plane ℍ (positive 2×2 forms of determinant one), |X′|² = 2|σ|². So Raychaudhuri is 𝒟″ = −¼|X′|²𝒟 = −½|σ|²𝒟.

## 0. Results

| no. | statement | level | does 2+2 change the 3+1 result? |
|---|---|---|---|
| 0.1 | The nonlocal constraint correction is not needed for data on the past cone of a regular point. The amplitude is then not limited to cubic order | PROVED, OUTLINE (Theorem 2) | **Yes.** The cubic limit comes from the demand for compact support |
| 0.2 | The same quadratic obstruction exists on a null cone if one demands compact support there: a perturbation that returns on each generator satisfies ∫𝒟𝒟̃(\|σ̃\|²−\|σ\|²) = 0 | PROVED (Theorem 1) | Restates it. It also shows that it is harmless at a vertex, where the scale-invariant shear has size one |
| 0.3 | The smallness needed in the initial data still fails, by loss of derivatives. The cost is r^{5/2−j} in H^j. This is the exponent of [110] | exponent: flat scaling, FORMAL on curved backgrounds | **No** |
| 0.4 | The pairing is λ ↔ 2−λ, center 1. For two solutions, W = d(i_K W)/(2−λ₁−λ₂). For λ₁+λ₂ = 2 it is a conserved integral over a 2-surface | PROVED (Theorem 3) | Simplifies it; same rates |
| 0.5 | "Regular at N with rate λ pairs with regular at H with rate 2−λ": the conjugacy holds in flat space, by zero backscatter, and fails in general | PROVED for spherical backgrounds without drift | **New relation** (0.6) |
| 0.6 | b(λ)b(2−λ) − a(λ)a(2−λ) = 1, with b = horizon coefficient and a = backscatter. So \|b\| ≥ 1 on Re λ = 1, and b(λ) = 0 forces a(λ)a(2−λ) = −1 | PROVED (Theorem 4), NUMERICAL check | **Yes, new**, but it does not prove b ≠ 0 at the rates of interest |
| 0.7 | On a null cone the symplectic form is (1/16π)∫𝒟²(ζ₁·Dζ₂−ζ₂·Dζ₁) with free ζ, up to corners. The background shear does not couple the two helicities in it | PROVED + SYMBOLIC (Theorem 5) | **Yes**, a real simplification |
| 0.8 | So the canonical energy that leaves through N does not depend on the helicity or on the angle between the polarization and the shear axes | PROVED (Corollary 6) | Answers task 3(b): **no correlation** |
| 0.9 | On each homothetic vacuum vertex with shear on N the canonical energy is indefinite for each helicity | PROVED, OUTLINE (Theorem 7) | Extends [ID] 5.4 step 2 from scalars to gravity |
| 0.10 | d𝓔/ds = 2𝓔−𝓕. Negative energy and 𝓕 ≥ 0 give growth at rate at least 1. In vacuum 𝓕 ≥ 0 for all perturbations holds only if the vertex is flat | PROVED (Theorem 8) | Restates the failing line of [ID], and proves that this criterion cannot apply |
| 0.11 | A single mode with real rate has canonical energy and flux zero. This includes the Kasner mode 2/3 | PROVED | Limits every energy method |

**Plain meaning.** We asked if light-ray coordinates (two light directions and a sphere) remove the obstacles found in the usual space-plus-time picture. One obstacle disappears: on a light cone a gravitational wave can be prescribed freely, and no compensating correction is necessary near it. But a short wave that is sharp near the singular point is still large in the smooth sense at the start. The two handedness types of gravitational waves behave in the same way for the energy test, so they give no preferred unstable direction.

**Implication:** the choice of formulation does not decide the hard case. A smooth slowly decaying or growing mode is still necessary. **Verdict: good for the technique (one obstruction removed, one simpler formula), neutral for the conjecture.**

---

## 1. Constraint obstruction

### 1.1 The question on a null hypersurface
Free data on a null hypersurface: X(λ,ϑ) for affine λ. Raychaudhuri gives 𝒟. Then the torsion, the transversal expansion, and the transversal shear follow from linear transport equations along each generator, with data on one section. Angular derivatives enter as sources, so there is a finite loss of derivatives.

A perturbation of X with support in a segment [λ₀,λ₁]:
- changes nothing on the generators before the segment;
- after the segment leaves X unchanged but changes 𝒟, in general at first order by the term σ·δσ, and at second order by −½∫𝒟|δσ|² with a fixed sign.

So the correction is not zero. It is carried along the generators, in one direction only, with no elliptic equation.

### 1.2 Exact analog of the quadratic obstruction
> **Theorem 1 [PROVED].** *Let σ and σ̃ be two shears on one generator segment, such that 𝒟 = 𝒟̃ and 𝒟′ = 𝒟̃′ at both ends, 𝒟,𝒟̃ > 0. Then*
>  (1.1) **∫𝒟𝒟̃(|σ̃|²−|σ|²)dλ = 0.**
> *If also X = X̃ at the first end, then with M = ∫(𝒟𝒟̃)^{−1}dλ, on the whole segment*
>  (1.2) dist_ℍ(X̃,X) ≤ 2(2M∫𝒟𝒟̃|σ|²dλ)^{1/2}.

*Proof.* (𝒟̃′𝒟−𝒟̃𝒟′)′ = −½𝒟𝒟̃(|σ̃|²−|σ|²), and the bracket is zero at both ends. The distance is at most ∫|X̃′|+∫|X′|. Apply Cauchy–Schwarz to each and use (1.1). ∎ (`packets.py`: one example, integral −7·10⁻¹³.)

- *Flat cone.* σ = 0 forces σ̃ = 0. This is the null form of the negative quadratic form of [109]: a compactly supported change of flat data is zero to second order.
- *Segment of size r on the cone of a regular point at distance r.* There |X′| = O(r), so (1.2) gives amplitude ≤ Cr². [109.4] obtains order r³ in the scaled norm, because it uses all ten constraint charges. The mechanism is the same: the energy charge is quadratic with a sign. (1.1) needs return on each generator. Weaker return conditions use only ten numbers; that is characteristic gluing (Section 5).
- *At a vertex.* The right side of (1.2) is scale invariant. For a nonflat self-similar vertex the shear has size one in each period ([VV] Corollary 1). **So (1.2) gives no smallness there.** The cubic law of [109] is a statement on fixed regular points, as [109] says. It has no analog at the scale of the distance to O.

### 1.3 No return is necessary
> **Theorem 2 [PROVED, OUTLINE].** *Let Σ be a Cauchy surface of a smooth vacuum development, q a regular point to the future of Σ, and suppose that the past cone C of q is a smooth cone down to Σ and J⁻(q)∩J⁺(Σ) is compact. Let ζ be a smooth perturbation of X on C, zero near q.*
> *(i) If ζ is small in C^{k+m} (m a fixed loss), there is a unique vacuum solution on J⁻(q)∩J⁺(Σ) with this cone data. It induces smooth vacuum data on the closed ball B = J⁻(q)∩Σ, with ‖Δ(g,k)‖_{C^k(B)} ≤ C_k(q)‖ζ‖_{C^{k+m}}. No side condition on ζ occurs.*
> *(ii) If an annulus outside B has no local Killing initial data, the change on B extends to smooth vacuum data on Σ that are unchanged outside the annulus. The extension has the same bounds up to constants.*
> *(iii) Conversely each small smooth change of data on Σ gives a small smooth ζ on C, up to diffeomorphism.*

*Proof, outline.* (i) The vertex is unchanged near q. Local existence from a cone with a regular vertex is Chruściel's theorem; existence near a complete null hypersurface segment is due to Luk and to Cabet–Chruściel–Tagne Wafo [CITED]. The solution is a small perturbation of a known smooth one on a compact region, so linear energy estimates with the source of the known solution continue it down to Σ. (ii) Extend the change by any smooth extension and cut it off in the annulus. The constraint error has support in the annulus, vanishes to infinite order at ∂B, and is removed by the Corvino–Schoen method. (iii) Cauchy stability and restriction to the new past cone of q. ∎

- **Meaning.** The nonlocal correction exists, but it is outside J⁻(q). It does not act on anything that q can see. The charge that [109] must cancel inside the small ball leaves through the outer end of C.
- The cost of a perturbation is now C_k(q)‖ζ‖ only. The constraints give no other limit.
- A cone that is not smooth down to a given initial surface is no problem if Σ is taken later. The slab between two fixed Cauchy surfaces costs one more constant.

### 1.4 What returns: uniformity
Take a wave of length r at distance r from q, dimensionless amplitude δ, over a fixed solid angle. In flat space its amplitude at distance one is δr in a shell of thickness r. So on Σ
 (1.3) ‖Δg‖_{C^k} ~ δr^{1−k}, ‖Δg‖_{H^j} ~ δr^{3/2−j}.
A holonomy change ≥ Kr on a loop of size r needs δ ≥ cKr. This costs **r^{5/2−j}** in H^j and r^{2−k} in C^k: small only for j < 5/2 or k < 2. For j = 2 it is √r, the same as [110]. **Two separate constructions give the same number, so it is a property of linear propagation and not of the constraint method.** Focusing in the 2+2 picture gives no advantage.

- *Fixed smooth size.* If the data change is ≤ ε in C^k, k ≥ 4, then near a fixed regular q the curvature changes by ≤ C(q)ε, and a loop of size r gives ≤ C(q)εr² < Kr. So a success requires C(q_i) → ∞ along points q_i → O or toward H.
- *At a vertex.* For a homothetic background a localized packet near a fixed generator without rotation needs wavelength ≤ Cs to be inside scale s ([Dir] Theorem 2). So C^k-smallness costs at least s^{1−k}, as in (1.3), up to a power of the blueshift that does not depend on k. **The usable size of packets is smaller than every fixed power of s for smooth data.** Only a component on a smooth mode of the scaling flow has a size c·s^{−λ} with c fixed by the data.

### 1.5 Decision
> **The restriction to cubic order is removed, since it is a consequence of localized support in the 3+1 data. The obstruction that remains is that C_k(q) in Theorem 2 is not uniform as q → O.** In terms of the flow: the size at scale s of a perturbation that is ε-small in C^k is ε·e^{λs} on modes, and O(ε s^{Wk−w₀}) on packets with W ≥ 1.

So the independent group's "unresolved question" (can a constrained deformation return inside the original open set?) depends, for the part seen from q, only on C_k(q) and on the direction of ζ. The constraints do not enter. First unproved line: *there is one fixed smooth direction of data whose effect at scale s near O, relative to the background, does not tend to zero.* That is a smooth mode with rate λ ≥ 0.

---

## 2. Symplectic pairing

### 2.1 Homothety and boundary form
Let W[h₁,h₂] be the symplectic current as a closed 3-form (normalization 1/16π).
> **Theorem 3 [PROVED].** *Let h_i have rates λ_i. Then L_K W = (2−λ₁−λ₂)W, so*
>  (2.1) **d(i_K W) = (2−λ₁−λ₂)W.**
> *(i) If λ₁+λ₂ ≠ 2 and the h_i are smooth on P∪N, then on a compact slice Σ of P with boundary S ⊂ N: ∫_ΣW = (2−λ₁−λ₂)^{−1}∮_S i_K W.*
> *(ii) If λ₁+λ₂ = 2, then q(h₁,h₂) = ∮_S i_K W is the same for all homologous S, and q = 0 on N if both are smooth on P∪N.*
> *(iii) If λ₁+λ₂ = 2 and both are smooth in the exterior up to N and H, then q_N = q_H.*
> *(iv) If one of them is L_X g, then W is exact, and on N only corner terms of X remain.*

*Proof.* W(c²g;c²h₁,c²h₂) = c²W(g;h₁,h₂) and naturality give the weight. Then Cartan's formula with dW = 0, and Stokes. ∎
*Check [SYMBOLIC and NUMERICAL], `kasner_energy.py`:* on Kasner (−1,2,2)/3 with the exact cone section at t = 1. Physical modes of rates 2/3 and 0 (the twist modes with ψ = y²+z² and ψ = (y²+z²)²−18t^{2/3}(y²+z²), [Mod] 4.1): both sides 6301.91314. Modes of rates −4/3 and −4 (h = t^{4/3}φ(dy²−dz²), φ = x and x³+(27/32)t^{8/3}x): both sides −11.0178619. The same for the cross polarization.

So **the pairing is again λ ↔ 2−λ with center 1**: the null form ∫𝒟²(ζ₁Dζ₂−…)dλ has weight (length)².

### 2.2 Where is the partner?
On N alone each pair of functions of angle and each rate λ gives cone data ζ ~ 𝒟^{−λ}, smooth away from O. So the pairing on cone data is nondegenerate for **every** λ and contains no information on the spectrum. The spectrum comes from regularity at the center. Near N, without drift, a solution of rate λ has the two branches
 (2.2) h ~ A(ϑ)+…, and B(ϑ)y^{(1−λ)/κ}+…, y = distance to N,
and i_K W gives
 (2.3) q_N = c_N(⟨A,A′⟩−⟨B,B′⟩), c_N ≠ 0 for λ ≠ 1. [PROVED for spherical backgrounds without drift, one l]
- A smooth mode has B = 0 and A ≠ 0. Its partner is regular at the center, so q_N = 0 and **A′ = 0**: the partner has zero trace on N and only the singular branch. This is the supported distribution of [ID] Theorem 2. *So the partner is neither smooth data on the other cone nor data on N that are singular only at O.*

### 2.3 Interior against exterior
Define the exterior solution that is smooth at N with A_N = 1. At H let its smooth and singular branches be a(λ) and b(λ), with each branch normalized by (|c_N|, |c_H|). So b is the coefficient of [HL].
> **Theorem 4 [PROVED: test fields and decoupled master equations on spherical homothetic backgrounds without drift, one l, potential real and regular at both cones].**
>  (2.4) **b(λ)b(2−λ) − a(λ)a(2−λ) = 1.**
> *(i) On Re λ = 1, λ ≠ 1: |b|² = 1+|a|² ≥ 1. So b is not identically zero, and its zeros are discrete.*
> *(ii) b(λ) = 0 only if a(λ)a(2−λ) = −1. So b ≠ 0 at each λ where a, b are finite and |a(λ)a(2−λ)| < 1.*
> *(iii) For Re λ > 1, zeros of b are bound states of a Schrödinger operator on the line, so finite in number for a decaying potential.*

*Proof.* With x = log(v/|u|), F = e^{(1−λ)τ}f(x), τ = ½log|uv|, the equation F_uv = −VF becomes f″ = (¼μ²+U)f, μ = 1−λ, U real, exponentially decaying. Smooth at N is f ~ e^{−μx/2}, x → −∞. At +∞, f ~ a e^{μx/2}+b e^{−μx/2}. The partner has −μ and the same U, so the Wronskian of the two is constant. Its values at ∓∞ give (2.4). On Re μ = 0 the partner is the complex conjugate. For Re λ > 1 smooth at N means decay at −∞, and b = 0 means decay at +∞. ∎
(With κ ≠ 1 at the cones only the normalization changes.)
*Check [NUMERICAL], `transfer.py`:* (2.4) to 10⁻⁷ for 15 cases, with and without backscatter.

**Consequences.**
1. *Flat space:* a = 0 for each l. So the solution smooth at N is purely singular at H, and the reverse. There the partner space of {smooth at N, rate λ} is {smooth at H, rate 2−λ}. **The conjecture in the task is correct in flat space.** With backscatter a ≠ 0 it is false: the correct partner is {zero trace at N}.
2. *Smooth partner.* If the exterior partner of rate 2−λ is smooth at N and also smooth at H (b(2−λ) = 0), then (2.4) gives a(λ) ≠ 0 only. **It gives no information on b(λ).** If the partner is purely singular at H (a(2−λ) = 0), then b(λ) = 1/b(2−λ) ≠ 0.
3. *Decaying modes of [HL].* Rate ν ∈ (0,1) means λ ∈ (−1,0), and partner rates in (2,3). There b(2−λ) is finite, so nonvanishing of b(λ) is exactly a(λ)a(2−λ) ≠ −1.
4. *Limit.* a is not small near integer rates. For the potential −¼s(s+1)sech²(x/2) with s = 2.3, b has zeros at μ = n−s, that is ν = −0.3, 0.7, … [closed form]. As s → 2 they approach integers and cancel against poles. **So b(ν) = 0 for some ν ∈ (0,1) is possible for a small change of the flat potential.** No general theorem "b ≠ 0" follows from the pairing.
5. (2.4) gives a second proof of [HL] Theorem 3 (b not identically zero) in this class, without the Mellin argument.

**With drift or without spherical symmetry:** (2.1), (ii), (iii) of Theorem 3 hold. The formal operator version of (2.4) is bᵀ(λ)b(2−λ)−aᵀ(λ)a(2−λ) = 1. It needs the expansion (2.2) at N and H, which is assumption (E) of [HL]. For echoing backgrounds the Floquet version has the same algebra. Both are FORMAL here.

---

## 3. Helicity and canonical energy

### 3.1 The null symplectic form on a sheared background
In the gauge h(L,·) = 0 on N with κ = 0 the symplectic potential is (1/16π)∫(𝒟²X′·δX−4𝒟′δ𝒟)dλdϑ. The Lagrangian ½𝒟²|X′|²−2𝒟′² gives Raychaudhuri by variation of 𝒟, which confirms the relative factor. Write δ𝒟 = 𝒟′f, δX = ζ+X′f. So ζ is the change of X **at fixed area 𝒟**, a complex number (spin weight 2).

> **Theorem 5 [PROVED].** *Let 𝒟′ ≠ 0. If the linearized Raychaudhuri equation holds, then with D = parallel derivative along the curve X in ℍ,*
>  (3.1) **Ω_N[h₁,h₂] = (1/16π)∫dϑ∫𝒟²(ζ₁·Dζ₂−ζ₂·Dζ₁)dλ + corner terms** *(overall sign: orientation).*
> *ζ is unconstrained. After parallel transport along X no term of the background shear remains.*

*Proof.* Insert f. The linearized equation reduces to 𝒟′f″ = −½𝒟X′·ζ′. For the component along X′, the terms that contain f add to dC/dλ, C = 𝒟²X′·(f₁ζ₂−f₂ζ₁)−4𝒟𝒟′(f₁′f₂−f₂′f₁). The orthogonal component does not enter Raychaudhuri at first order. ∎
*Checks [SYMBOLIC], `null_form.py`:* the identity for general X, 𝒟, ζ, f. Also, separately, the covariant symplectic current of the Einstein equations on −e^{2G}(dT²−dY²)+R(e^ψdx²+e^{−ψ}dz²), pulled back to T−Y = const with both polarizations perturbed: it is R(φ₁Dφ₂−φ₂Dφ₁+c₁Dc₂−c₂Dc₁)/16π up to sign. The perturbation of the conformal factor drops out.

The area as parameter is known from Reisenberger's free null data. I did not find the consequence in 3.3 below.

### 3.2 Coupling of the two helicities
With background shear σ (complex, spin weight 2, NP convention, D = derivative along the affine generator), the linearized Sachs equations are
 (3.2) Dδσ = 2ρδσ+2σδρ+δΨ₀, Dδρ = 2ρδρ+σ̄δσ+σδσ̄.
- δΨ₀ ~ ζ_{+}e^{−iωλ}+ζ̄_{−}e^{iωλ} contains both helicities. In a fixed affine gauge they couple only through δρ. For ω → ∞ the flip of helicity is an effective source −2σ²δΨ̄₀/ω², so relative size 2|σ|²/ω². On the equator of the Kasner cone this is 0.18/(ωλ)².
- **By Theorem 5 this coupling is a change of parametrization.** At fixed area it is absent on N, for every ω. A true coupling occurs off N, in the interior propagation, through the background curvature and both shears. In particular the map from cone data to the solution at the center mixes the helicities on a general background.

### 3.3 Energy through N
E[h] = ∫_Σ W[h,L_Kh]. (With Q of [ID], Q = −E, since the term W[h,h] is zero.) I use the sign for which E > 0 for waves in a region where −K is timelike and future directed.
> **Corollary 6 [PROVED].** *Let h have cone data ζ with compact support on N∖O, and suppose E → 0 on slices that approach O. Then E[h] = E_N[ζ] is a quadratic form in ζ with*
>  (3.3) **E_N[e^{iα}ζ] = E_N[ζ] for each constant α.**
> *So the energy that leaves through N does not depend on the helicity, on the angle between the polarization and the shear axes, or on co-rotation or counter-rotation.*

*Proof.* K preserves N and acts on (𝒟,ϑ) and on X by diffeomorphism and scaling. Diffeomorphisms of the sections act on ℍ by orientation-preserving isometries. So L_K on ζ is complex linear, as is D. (3.1) is invariant under rotation by α. The corner terms vanish by the support of ζ. ∎

*Direct check.* On the Kasner equator (invariant generators, m = 9/10, ½|σ_P|² = 9/100), in the affine gauge, a perturbation λ^z aligned with the shear has the extra terms +|X_P′|²/|z−1+m|² (cross term) and −|X_P′|²/|z−1+m|² (area term). They cancel. The area term alone is negative and dominant at low frequency. **An energy estimate in the affine gauge that drops the cross term finds a false dependence on the shear axes.** [PROVED, by hand] On the polynomial modes of 2.1 the plus and cross polarizations have equal E, and their mixed pairing is zero [SYMBOLIC].

### 3.4 Indefinite for each helicity
> **Theorem 7 [PROVED, OUTLINE].** *Let a homothetic vacuum vertex be smooth on P∪N with nonzero shear on N. For each helicity there are smooth solutions of the linearized vacuum equations, with data of compact support in the interior of a slice of P, with E < 0, and others with E > 0.*

*Proof.* By [ID] Lemma 6, K is spacelike in an open part of P next to N. There a future null covector k with k·(−K) > 0 exists. For a wave packet with phase θ, dθ = k/ε, and circular polarization, the leading energy density is −(k·(−K))(−k·N_Σ)|A|²/(16πε²) times a positive constant, N_Σ = future normal. |A|² = |A₊|²+|A₋|². So the sign is that of −k·(−K), for both helicities. Construct the packet to order ε^M. The linearized constraint error is O(ε^M), has compact support, and is orthogonal to local Killing data because it comes from compactly supported tensors. The Corvino–Schoen operator removes it inside the same region, with a finite loss of powers. ∎
This is the vacuum version of the construction of Green–Hollands–Ishibashi–Wald for ergoregions [CITED for the method].

`packets.py` [NUMERICAL], Kasner cone at t = 1, angle α of the generator from the pole: fraction of null directions with negative energy 0.043, 0.059, 0.045, 0.020, 0.003, 0 at α = 0.05, 0.2, 0.5, 0.9, 1.3, π/2.

*Such packets give no growth [PROVED at ray level].* k·K is constant on null geodesics, since ∇_{(a}K_{b)} = g_ab. A packet that leaves P through N takes its negative energy with it. This is the failing line of [ID], for both helicities.

### 3.5 Balance and criterion
> **Theorem 8 [PROVED].** *Let 𝓔(s) = e^{2s}E(Σ_s), the canonical energy in rescaled units, and 𝓕(s) = the energy flux through N per unit of s in the same units. Then*
>  (3.4) **d𝓔/ds = 2𝓔 − 𝓕.**
> *(i) If 𝓔(0) < 0 and 𝓕 ≥ 0 for all s, then 𝓔(s) ≤ −|𝓔(0)|e^{2s}. So each rescaled norm that bounds 𝓔 grows at least like e^{s}: growth rate ≥ 1.*
> *(ii) If all smooth modes that are excited have Re λ < 1, then E(Σ₀) = ∫₀^∞e^{−2s}𝓕ds.*
> *(iii) For a single real mode with real rate, E = 0 and 𝓕 = 0.*
> *(iv) For a nonflat homothetic vacuum vertex, 𝓕 ≥ 0 for all perturbations is false.*

*Proof.* W is closed and L_Kh is a solution, which gives conservation up to flux. Multiply by e^{2s}. (i) (e^{−2s}𝓔)′ ≤ 0. (ii) E(Σ_s) ~ e^{(2λ−2)s} → 0. (iii) W[h,(2−λ)h] = 0. (iv) N has shear ([VV] Corollary 1). A packet of Theorem 7 near N, with k close to a generator, crosses N and carries negative energy out; for a drift Ω ≠ 0 at p ∈ N take k = n-direction + small multiple of the direction of ±Ω + the null correction. The sign of k·K is that of the term in Ω at leading order. ∎

- *Difference from Friedman–Schutz.* There energy is constant in the absence of flux, and any negative energy with positive flux gives instability. Here the term 2𝓔 is present. So the criterion sees only rates ≥ 1, and also the shift of O has rate 1.
- **Test on the Kasner mode of rate 2/3 [PROVED, SYMBOLIC].** E = 0 and 𝓕 = 0 identically, so (3.4) reads 0 = 0. The energy cannot detect this mode. A nontrivial test: h = h_{2/3}+c·h₀ has 𝓔 = (2/3)c·6301.913 at t = 1 (in units 1/16π, in the gauge of the script, orientation sign not fixed), so both signs occur, and 𝓕/𝓔 = 4/3, d log𝓔/ds = 2−4/3 = 2/3 = λ₁+λ₂. This agrees with (3.4) [NUMERICAL, 9 digits]. The growing mode is compatible with either sign of 𝓔.
- *Caution.* For perturbations that do not vanish at S = Σ∩N, 𝓔 changes with the gauge at N by corner terms (Theorem 3 (iv)). The sign is meaningful for compact support in the slice or with a fixed gauge at N, as in Hollands–Wald. (3.4) holds in each gauge.

---

## 4. Decision

| task | does 2+2 change the result? | strongest theorem | first unproved line | for the hard case |
|---|---|---|---|---|
| 1 constraints | **Yes for the constraint part, no for the final difficulty.** Cubic limit removed; loss of derivatives stays | Theorems 1 and 2 | one fixed smooth direction ζ for which C_k(q)^{-1} is attained as q → O | A recipe can prescribe the shear on the past cone of q freely. It succeeds only through a smooth mode, since packets cost s^{−k} |
| 2 pairing | **Same rates and center.** New: boundary form, relation (2.4) | Theorems 3 and 4 | (E) with drift, then a(λ)a(2−λ) ≠ −1 at the slowest rate | If a visible vertex has a mode with ν below the threshold of [HL], a check of the backscatter decides b. The existence of the mode is not affected |
| 3 helicity | **Restates the failing line, and closes a hope:** no preferred helicity or orientation in E_N | Theorems 5, 7, 8 | a quantity other than the canonical energy that sees rates in (−1,1) | Negative energy exists at each nonflat homothetic vacuum vertex, for both helicities. It does not imply growth |

**Strongest new statement.** Theorem 5 with Corollary 6: *the symplectic form of vacuum gravity on a sheared null cone is that of a free complex field in the area parameter, and the canonical energy of the homothety through the cone is invariant under rotation of the polarization.*

**What does not follow.** No case of censorship. The self-dual split gives no sign, and Theorem 8 (iv) shows that the canonical-energy criterion with nonnegative flux cannot apply to any nonflat homothetic vacuum vertex. This excludes one method; it does not show that such vertices are stable.

**First unproved line for the hard case, unchanged [OPEN].** *Each smooth visible self-similar vacuum vertex has a smooth physical mode that grows, or decays more slowly than the threshold of [HL] with b ≠ 0.*

**Useful next problems.**
1. The operator form of (2.4) for scalar waves on Minkowski space with K = scaling + boost, where all functions are explicit.
2. a(λ) for the axial l = 2 mode on the echoing solution. The known b there ([HL] Section 4) then tests the Floquet form of (2.4).
3. The interior map from ζ on N to the solution at the center on Kasner: its helicity mixing is the first place where the self-dual split can have an effect.

---

## 5. Prior work
Searched on 30 December 2026: seven web searches (one names Hexagon and Physics Commons: nothing relevant, these sites were not searched directly), arXiv API (two answered queries, one without hits on canonical energy with homothety), GitHub repositories (two queries, none). Zenodo refused the query (403). The search is short.

| source | relation | read |
|---|---|---|
| Reisenberger, [1211.3880](https://arxiv.org/abs/1211.3880), [gr-qc/0703134](https://arxiv.org/abs/gr-qc/0703134), [1804.10284](https://arxiv.org/abs/1804.10284) | symplectic form and brackets of free null data in vacuum. **(3.1) should be regarded as contained there**; the use of the area parameter is from my memory | search extracts |
| Ciambelli–Freidel–Leigh, [2608.14449](https://arxiv.org/abs/2608.14449), [2309.03932](https://arxiv.org/abs/2309.03932) | phase space on null hypersurfaces, spin-2 pair, area-related time | titles, extracts |
| Hollands–Wald, [1201.0463](https://arxiv.org/abs/1201.0463); Prabhu–Wald, [1501.02522](https://arxiv.org/abs/1501.02522); Green–Hollands–Ishibashi–Wald, [1512.02644](https://arxiv.org/abs/1512.02644) | canonical energy; negative energy and growth; negative energy in ergoregions | search extracts |
| Friedman–Schutz 1978 | original criterion | memory |
| Aretakis–Czimek–Rodnianski, [2107.02441](https://arxiv.org/abs/2107.02441); Czimek–Rodnianski, [2210.09663](https://arxiv.org/abs/2210.09663) | null gluing up to ten charges; the quadratic shear term is used to match the energy charge, with a sign condition. Theorem 1 is the pointwise version for one generator | abstract; part of the second paper by automatic extraction |
| Chruściel, [1209.1971](https://arxiv.org/abs/1209.1971); Luk 1107.0898; Cabet–Chruściel–Tagne Wafo | existence from a cone or along null hypersurfaces | extract; the last two from memory |
| Nolan and coauthors, for example [gr-qc/0505036](https://arxiv.org/abs/gr-qc/0505036) | Mellin modes between N and H in self-similar backgrounds | search extracts |
| PAIRING.md, STRUCTURAL_CONE.md 6.2 (this project) | the spherical scalar version of the null form and of canonical energy | passages |

Not found: (2.4), (3.3), Theorem 8 (iv). The proofs are short and use standard tools: (2.4) is the usual Wronskian relation of one-dimensional scattering. **No claim of novelty.**

## 6. Points for a second reader
1. Theorem 2: the continuation from the cone down to Σ and the smooth match at ∂B are cited or sketched. The case with local Killing data in the annulus is not covered.
2. (1.3) is flat-space scaling. The curved version uses [Dir], which treats fixed generators without rotation.
3. Theorem 4: normalization of the branches when κ_N ≠ κ_H; integer exponent differences are excluded (logarithms).
4. Theorem 5 is an identity up to corners. Corollary 6 needs compact support in N∖O and decay of E at O. The angular part of K must be complete on the sphere.
5. Theorem 7: the subtraction of the constraint error near the edge of the packet. Only the leading order in ε is used for the sign.
6. Theorem 8 (iv): written for packets; the diffraction error is O(ε) at fixed background scale.
