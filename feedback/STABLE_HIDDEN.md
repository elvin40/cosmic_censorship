# Does "stable" imply "hidden"? (2026-12-31)

One author (AI), one session, no second reader. Scripts, logs: `stable_hidden/`.
Labels: **PROVED** (argument here, not refereed); **PROVED, computer-assisted** (outward-rounded intervals); **PROVED [file]** (in the named project file); **NUMERICAL** (double precision, two resolutions or tolerances unless stated); **CITED**; **CONJECTURE**; **OPEN**; **REFUTED**.
[TC] = TARGET_CURVATURE.md, [SN] = STABLE_NAKED.md, [P] = PARITY.md, [NM] = NAKED_MODE.md, [IF] = INDEX_FORMULA.md, [BW1] = gr-qc/0006034, [BW2] = gr-qc/0201046.
O = singular point, C = its past cone, α = coupling, k = 1/α = target curvature. N = number of growing modes without symmetry modes.
**(SH)** = "a self-similar or echoing solution, regular at the center and at C, with N = 0, is enclosed by trapped spheres".

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Theorem 1.** For each 0 < α < ½ the hedgehog solution with n = 0 (0 < F < π/2 inside C) is unique, and its slope b at C satisfies **1 ≤ (1−2α)b ≤ 1+α** | PROVED (4.2) |
| 1.2 | **Theorem 2.** This solution is naked for 0 < α ≤ 0.0655 (k ≥ 15.27) and trapped for 0.0725 ≤ α < ½ (2 < k ≤ 13.79) | PROVED for α ≥ 0.153 (k ≤ 6.53) by hand plus an interval evaluation of a closed formula; the rest PROVED, computer-assisted (4.3 to 4.5) |
| 1.3 | The switch is at α₀ = 0.0688413092, **k₁ = 14.526162** | NUMERICAL, four computations agree to 9 digits in α₀ (5.1) |
| 1.4 | **(SH) for the hedgehog family, k ≤ 13.79:** holds, if "N = 0 implies n = 0" | Theorem 2 PROVED; the implication is NUMERICAL and published. For k ≤ 2 (SH) is empty ([TC] Theorem A) |
| 1.5 | At the switch no trapped sphere appears on C or at a finite place. **The first marginal sphere comes in from r/r_C = ∞**, with r\*/r_C ~ (α−α₀)^{−0.4995}. The solution at the switch has neither a trapped sphere nor a regular future cone; 2m/r oscillates between 0.5334 and 0.5378 | NUMERICAL (5.2) |
| 1.6 | **"Naked if and only if the blueshift rate κ is below a number" is false.** κ on C is exactly 0 for each self-similar solution of the family, naked or trapped | κ = 0 PROVED ([SN] 3.3); REFUTED |
| 1.7 | The slowest decay rate does not see the switch: −0.542534 there, against −0.542574 at α = 0.01 and −0.542246 at α = 0.09. The balance (gain 3.877, loss 2.877 at the switch) is smooth and has no universal value | NUMERICAL (5.3) |
| 1.8 | **N does not depend on the exterior.** The mechanism "stability needs an exterior that takes up the leak" is false for smooth modes | PROVED (3.2) |
| 1.9 | Positive target curvature does **not** supply decay for the lowest mode. Its term makes the potential less repulsive, and it slows the decay from −1 to −0.5425. It makes the solution exist | sign PROVED, rates NUMERICAL (4.7) |
| 1.10 | **Scalar field, self-similar class: (SH) holds,** and more: each smooth nonconstant solution is trapped, and N = 0 only at K = 1/3 | PROVED [files], computer-assisted (6) |
| 1.11 | Scalar field, echoing class: (SH) is the same statement as "smooth and naked implies N ≥ 1" | OPEN; holds for the ten known solutions |
| 1.12 | Vacuum: no solution with N = 0 is known. Kasner (−1,2,2)/3 has N ≥ 1, so it is hidden and **unstable**. (SH) has no known test case there | 2.3, 7 |
| 1.13 | (SH) **does not close** M4 | 8 |

1.14 **Plain meaning.** We tested the picture "the only way to stay on the top is to cover the top". In the simplest theory with a stable collapse, we followed that collapse while we reduced the curvature of the target. Above curvature 14.5 the singularity is visible, below it is hidden, and it is equally stable on both sides. So hiding does not cause stability. Hiding comes from mass: the amount of mass inside the light cone is fixed by the curvature (2m/r = 2/k), and above a definite amount the outside region closes. We proved the hidden side for all curvatures from 2 to 13.79.

 **Implication:** "stable implies hidden" is a correct description of this family below a threshold, but the proof uses the mass on the cone and not the stability. **Verdict: good (a theorem in the test family), bad for the proposed mechanism, neutral for vacuum.**

## 2. Definitions

2.1 **Rates** are per unit of τ = −log(−t). For each model:

| mode | rate | counted in N? |
|---|---|---|
| shift of O in time, and in space (3 modes) | 1 | no |
| boosts, rotations, scaling, isometries of the target, shift along an echoing orbit | 0 | no |
| shift of the ingoing coordinate | 1−κ | no (coordinate change) |
| every other smooth mode with Re λ > 0 | λ | **yes** |

- "Smooth" = smooth at the center and across C. Rough modes always grow (ledger 2.1).
- **Stable** = N = 0 and no neutral mode except symmetries. Then an open set of smooth data converges to the solution (EXIT_ECHO.md, Addendum, round model; CITED for the others).
- **Hidden** = a sphere with 2m/r > 1 (in general: a closed trapped sphere) in the exterior encloses O. **Naked** = the exterior reaches a regular future cone of O. A third outcome exists (1.5). So "not hidden" is weaker than "naked".

2.2 **The border is 0, not 1−κ and not 1.** A change of the position of O removes only a multiple of the shift modes. A different mode with rate 0 < λ < 1 grows from ε to size one after τ = λ⁻¹log(1/ε). So it empties the open basin.
- The number 1−κ in CENTRAL_K.md Theorem A is the border for one observable: a mode with λ > 1−κ changes the *central blueshift* more than a shift of O does. It is not a stability border.
- The number 1 is the center of the pairing λ ↔ 2−λ and the border for energy methods. The pairing relates a smooth mode to a distribution on C, so it gives no smooth mode.
- LOCAL_DENSITY.md and COMBINE.md need slow supported solutions (slower than e^{2τ}), which corresponds to λ > 0. This agrees with the border 0.

2.3 **Kasner mode 2/3.** It is smooth, and it has a nonzero magnetic Weyl part on a background without one, so it is not a coordinate change (IDEA_DYNAMICS.md 5.5). **It counts: Kasner has N ≥ 1 and is unstable.** On the equator of its cone κ\* = −1/3 (RATE_ONE.md), so 2/3 < 1−κ\* = 4/3. With the border 1−κ one would call Kasner stable. That reading is wrong for M4, because the mode moves the orbit away from Kasner. So "vacuum has a stable hidden vertex" is not supported.

2.4 **"Lowest rung" and "stable" are different.** n = 0 is a count for the background, and N = 0 is a count of modes. They agree in the hedgehog family (numerical) and for self-similar scalar solutions. In vacuum Kasner is the lowest known member and has N ≥ 1.

## 3. What the exterior can and cannot do

3.1 The past cone C is a characteristic surface, and all characteristics leave its interior through it. So the linearized evolution on the closed interior is closed.

3.2 **Proposition 1 [PROVED, given that modes are smooth across C].** *N is a function of the solution on the closed interior of C alone. Two solutions with the same interior have the same N, whatever their exteriors are.* *Proof.* A mode is e^{λτ}ψ with ψ smooth up to C and regular at the center. By 3.1 the eigenvalue problem uses only coefficients there. ∎
- *Consequence.* Perturbations leak through C, and the leak is complete before the exterior matters. A trapped or a naked exterior cannot change the leak.
- The exterior can matter only by correlation: the same interior determines N and, through its smooth continuation, the type of the exterior. (SH) is a statement about such a correlation.

3.3 In the hedgehog family this correlation passes through two numbers. The smooth exterior depends only on α and b ([BW2] (57)–(61)). The interior enters only through b.

## 4. Theorems in the hedgehog family

4.1 **Form with F as variable.** Notation of [SN] 3.2: Φ = dF/dlog ρ, A = 1−2m/r, z = 1 on C. Put
 P = AΦ, B = 1−2α sin²F, d = (A−B)/α = (1−z²)P²/A.
Then the system is closed in (d,P):
 (4.1) **d_F = 2(sin 2F − P), P_F = P sin 2F/d − B − 2αd.**
*Proof.* zP satisfies (zP)′ = z sin 2F/(1−z²), and z′ = z(2A−B)/A by the first integral. A_F = −2αP. Eliminate z with d = (1−z²)P²/A. ∎
- F increases as long as 0 < F < π/2, because (zP)′ > 0. So F is a coordinate inside C for n = 0. Center: d = P = 0 at F = 0. Cone: d = 0 at F = π/2. There P₀ = P(π/2) = (1−2α)b.
- Two consequences: ∫₀^{π/2}P dF = 1 for each α. At α = 0: P = sin F, d₀ = 2cos F(1−cos F).
- Same form for the λ family of [SN] with sin 2F → λ sin 2F, B → 1−2αλ sin²F.

4.2 **Theorem 1 [PROVED].** *0 < α < ½, n = 0, Φ bounded up to C. Then the solution is unique up to scale, d₀ ≤ d ≤ sin²F, d ≤ (1+α)d₀, and 1 ≤ P₀ ≤ 1+α.*
*Proof.* c = cos F, s = sin F, η = d−d₀, δ = P−s, so η_F = −2δ. Subtract the two copies of (4.1):
 (4.2) Lη := −½η″ + (sin 2F/2d)η′ + (V+2α)η = 2α(1−c)², V = s·sin 2F/(d d₀) ≥ 0, η = 0 at 0 and π/2.
1. *Lower bound.* At a negative interior minimum the left side is negative and the right side is not. So η ≥ 0. Then η′(π/2) ≤ 0, so δ(π/2) ≥ 0, that is P₀ ≥ 1.
2. *d ≤ s².* ζ = s²−d = (1−c)²−η solves −½ζ″+(sin 2F/2d)ζ′+(2α+2c²/d)ζ = 0 with ζ(0) = 0, ζ(π/2) = 1. The coefficient of ζ is positive, so ζ ≥ 0.
3. *Upper bound.* Ld₀ = c−2cos 2F+sin²2F/d+2αd₀. By step 2, sin²2F/d ≥ 4c², so Ld₀ ≥ 2+c. And α(2+c)−2α(1−c)² = α(5c−2c²) ≥ 0. So η ≤ αd₀, and δ(π/2) = −½η′ ≤ −½αd₀′ = α.
4. *Uniqueness.* The difference of two solutions solves the same equation with V = sin 2F·P₂/(d₁d₂) ≥ 0 and right side 0. So it is 0. ∎
- Symbolic check of (4.2) and steps 2, 3, and check of all inequalities on computed solutions: `check_max.py`. Examples: P₀ = 1.011731 (α = 0.03), 1.026821 (0.0688), 1.058096 (0.15), 1.1148 (0.3).
- [BW2] Section 4 says that the shooting argument gives "insufficient information about the parameters b_n" to decide the exterior. Theorem 1 gives this information for n = 0.
- **Corollary [PROVED].** The equation linearized in a static perturbation has no nonzero solution (step 4). So the rate 0 is never a mode for n = 0, 0 < α < ½, except the scaling of ρ. *With N = 0 at α = 0 (CITED) and continuity of the finite spectrum in α (outlined in [P] 5.2), N is even on the whole branch:* a real rate cannot cross 0. A nonreal pair is excluded numerically only ([SN] 3.6).

4.3 **Exterior.** Put g = F−π/2, e = −d > 0, w = 1/z (w = 1 on C, w = −1 on the future cone), I = ∫P dg:
 (4.3) e = 2I+2sin²g, P_g = P sin 2g/e − (1−2α) + 2α sin²g + 4αI, A = 1−2α−2αI, P(0) = P₀.
sign P = sign w, since P = wAF_s with AF_s = (eA+P²)^{1/2} > 0. Here ds = w dlog ρ, and w_s = (B−2A)/A.

> **Lemma 1 [PROVED].** *(i) If P > 0 and A < ½−α at one point, the exterior contains a marginal sphere (A = 0), and trapped spheres follow. (ii) If P < 0 and A > ½ at one point, with A, e > 0 before it, the solution reaches w = −1 with 2m/r < ½ there: naked.*

*Proof.* (i) B ≥ 1−2α, so w_s > 0. A_s = −2αw(AF_s)²/A < 0. Both signs persist. α(1−w²)(AF_s)² = A(B−A) ≥ A(½−α), so A_s has a negative upper bound and A reaches 0. (4.1) is regular there. P cannot tend to 0 first, since P_g → B > 0 at P = A = 0. So A_F = −2αP < 0 and A becomes negative. (ii) A_s > 0 for w < 0 and w_s ≤ (1−2A)/A < 0. ∎
- [BW1] calls these types B and A and says of type B, "we believe (but have no proof yet)" that it is open. Both conditions of Lemma 1 are open. So the lemma supplies the proof. (ii) is [BW2] Lemma 11 with ½ in place of 1/3 for 2m/r.
- The common border is 2m/r = ½, as at the equilibria S± of the scalar exterior (SS_EXTERIOR.md).

4.4 **Theorem 2, part 1 [PROVED; closed formula evaluated in intervals]: 0.153 ≤ α < ½ ⇒ trapped.** *Proof.* While P > 0 and g ≤ π/2, the first term of (4.3) is ≥ 0. So I″ ≥ 4αI−(1−2α)+2α sin²g, I(0) = 0, I′(0) = P₀ ≥ 1. By comparison I ≥ J and I′ ≥ J′ with
 J = h+c cos 2g−(h+c)cosh ωg+ω⁻¹sinh ωg, ω = 2√α, h = (1−3α)/(4α), c = α/(4+4α).
J′ ≥ 0.59 on [0,π/2], and 2αJ(π/2) > ½−α (`analytic.py`, margin 0.0026 at α = 0.153). So A < ½−α before g = π/2 with P > 0. Use Lemma 1. ∎

4.5 **Part 2 [PROVED, computer-assisted].** By Theorem 1 it is sufficient to treat every (α,P₀) with 1 ≤ P₀ ≤ 1+α. `iv.py` integrates (4.3) for boxes with outward rounding (Picard box, second-order Taylor step, interval remainder, a priori box at g = 0) until Lemma 1 applies.

| α | type | boxes | boxes left |
|---|---|---|---|
| 0 to 0.0655 | naked | 401 | 0 |
| 0.0725 to 0.16 | trapped | 1624 | 0 |
| 0.068 to 0.0695 (control: must fail) | – | 209 | 145, and 51 of the opposite type |

 Between 0.0655 and 0.0725 the bounds of Theorem 1 are not sharp enough (attempts at 0.0657 and 0.0714 left boxes). An interval enclosure of P₀ would shrink the gap. *Not covered by the rounding control:* the library sine and cosine are assumed correct to 10⁻¹⁵.

4.6 **Statement for (SH) [k₁ enclosed: 13.79 ≤ k₁ ≤ 15.27 if the switch is single].** For 2 < k ≤ 13.79 the only solution with n = 0 is trapped. The solutions n ≥ 1 can be naked there (n = 1 for k > 6.588, n = 2 for k > 4.579). They have N = n ≥ 1 (numerical, published). **First unproved line of (SH) in this family: "n ≥ 1 implies N ≥ 1 for 0 < α < ½".** At α = 0 it is a Sturm argument (math-ph/9910026).

4.7 **What gives the decay?** The linearized self-interaction is 2cos(2F)/r² = (2−4sin²F)/r².
- For k = 0 it is 2/r² (free field with angular number 1). The smooth rates are −1, −2, −3, …
- For n = 0 it is **smaller at each point**, and it is negative for F > π/4, so near C. The rates are 1 (shift), −0.5425, −2.000, −3.398.
- So the positively curved target supplies no decay. It works against the leak. Its role is existence: sin 2F = 0 at F = π/2 allows a regular nonconstant solution at C.
- So the proposed argument "for small k this term is too small to keep N = 0 unless the exterior is trapped" is **REFUTED**: N = 0 on both sides of the switch, with rates that differ by 4·10⁻⁴ between α = 0.05 and 0.09.
- **What does decide the exterior:** F = π/2 on C fixes 2m/r = 2α = 2/k there. Theorem 1 fixes P₀ ≈ 1. A smaller k means more mass on C and stronger focusing, A_F = −2αP. So the threshold is a statement about mass.

## 5. The switch

5.1 **Position [NUMERICAL].**

| solution | α at the switch | k | methods |
|---|---|---|---|
| n = 0 | 0.06884130919 | 14.5261619 | shooting in (4.1), tolerances 1e−10 and 1e−12; collocation 8×10 and 10×14 (0.0688413093, 0.0688413092) |
| n = 1 | 0.1517856306 | 6.5882389 | shooting, 1e−9 and 1e−11 |
| n = 2 | 0.2183683614 | 4.5794180 | same |

 Published: 0.0688 and 0.1518. The rule is P₀ < P₀\*(α), one curve for all n, and P₀\* falls steeply: 2.036 (α = 0.03), 1.0268 (0.0688), 0.690 (0.1). [BW1] reports that near α ≈ 0.42 the border is a narrow set of values and not one value. This is far from P₀ of n = 0, 1, 2 there.

λ family (target dF²+λ sin²F dΩ²; grids 8×10 and 12×12 agree to 3e−7 or better in λ):

| α | λ at the switch | 2m/r on C | b | (1−2αλ)b | largest αΦ² | slowest rate | N |
|---|---|---|---|---|---|---|---|
| 0.0688 | 1 | 0.1377 | 1.1908 | 1.0268 | 0.0976 | −0.5425 | 0 |
| 0.10 | 0.838923 | 0.1678 | 0.9761 | 0.8123 | 0.0953 | −0.5184 | 0 |
| 0.15 | 0.691908 | 0.2076 | 0.7852 | 0.6222 | 0.0925 | −0.4919 | 0 |
| 0.20 | 0.602193 | 0.2409 | 0.6722 | 0.5103 | 0.0905 | −0.4735 | 0 |
| 0.25 | 0.539705 | 0.2699 | 0.5956 | 0.4349 | 0.0903 | −0.4596 | 0 |
| 0.30 | 0.492736 | 0.2956 | 0.5395 | 0.3800 | 0.0908 | −0.4486 | 0 |
| 0.35 | 0.455639 | 0.3189 | 0.4961 | 0.3379 | 0.0921 | −0.4396 | 0 |

 κ = 0 on C in each row. No column is constant. αΦ² (the contraction rate of space on the slices t = const) stays between 0.090 and 0.098. This is close to constant but it is **not** a law: the spread is far above the error.

5.2 **What happens at the switch [NUMERICAL, tolerances 1e−10 and 1e−12].**

| α | 0.3 | 0.15 | 0.1 | 0.08 | 0.07 | 0.069 | 0.06885 | 0.068842 |
|---|---|---|---|---|---|---|---|---|
| r\*/r_C of the first marginal sphere, on an outgoing cone | 1.044 | 1.265 | 1.649 | 2.470 | 7.140 | 19.17 | 81.59 | 291.5 |

- Neither the past cone (2m/r = 0.138, smooth in α) nor the future cone receives the first marginal sphere. It arrives from r/r_C = ∞. In a fixed outgoing cone it goes to large radius. At fixed r it comes from u → 0.
- The exterior at the switch tends to a periodic orbit of (4.3) under g → g+π, of saddle type: multipliers 5.21985 and 0.191576 (product 1), log r increases by 0.825340 per period, 2m/r between 0.53337 and 0.53782. The mean of B/A in s is exactly 2, since w_s has mean 0. The exponent in 1.5 is 0.825340/log 5.21985 = 0.499459. It is near ½ but not equal to it. On the λ curve at α = 0.15 it is 0.498929.
- This solution is of the fourth type of EXTERIOR.md 1.4: neither hidden nor with a regular future cone. EXTERIOR.md Proposition 1 predicts such a member on each connected path from one type to the other. [BW1] conjectured the periodic behavior.

5.3 **Balance and rates along n = 0 [NUMERICAL, grids 8×10 and 10×14].** Energy = ∫W²dV, W = Weyl scalar, slices t = const. Loss = flux through C per unit of log scale, divided by the energy. gain = 1+loss by scaling (analog of CENTER.md Theorem 2; matter contributes to the gain).

| α | exterior | loss | gain | largest αΦ² | slowest rate |
|---|---|---|---|---|---|
| 0.01 | naked | 2.297 | 3.297 | 0.0105 | −0.542574 |
| 0.03 | naked | 2.478 | 3.478 | 0.0348 | −0.542688 |
| 0.05 | naked | 2.675 | 3.675 | 0.0642 | −0.542670 |
| **0.0688** | **switch** | **2.877** | **3.877** | 0.0976 | −0.542534 |
| 0.09 | trapped | 3.127 | 4.127 | 0.1434 | −0.542246 |
| 0.15 | trapped | 3.992 | 4.992 | 0.3427 | −0.54068 |
| 0.20 | trapped | 4.959 | 5.959 | 0.6446 | −0.539 (coarse grid −0.550) |

5.4 **Test of the proposed law.** Within this one family each monotone quantity separates the two types, for example 2/k < 0.137683 or loss < 2.877. This is a change of the parameter and not a law. Across models: κ = 0 is naked or trapped here. In the scalar model κ = 1/3 is trapped, 0.386 (echoing solution 1) is naked, 0.550 is trapped, and 0.661 is naked. **So no threshold in κ separates naked from trapped, with or without N = 0. REFUTED.**
- *Exact criterion that does hold:* naked, if the exterior passes a point with w < 0 and 2m/r < ½; trapped, if it passes one with w > 0 and 2m/r > ½+α (Lemma 1). It is a criterion on the exterior.

## 6. Scalar field

6.1 **Self-similar class [PROVED in the named files; computer-assisted].** *Among smooth self-similar interiors with K = k² ≠ 0:*
- *(a) each has a trapped exterior, for all smooth and all sufficiently regular exterior data* (SS_EXTERIOR.md T1, 1.5; uses Christodoulou 1994);
- *(b) K = 1/3 has N = 0* (GROWTH_A.md 6.2: rates 1 and −4n/3, n ≥ 1);
- *(c) every other member has N ≥ 1, with a rate above 1* ([IF] 5.3, input computer-assisted).
 So "N = 0 only at K = 1/3, which is hidden" is a theorem of the project in this class. (a) does not use N. **So (SH) holds here for a reason that has nothing to do with stability.**

6.2 **What is numerical.** N(K_n) = n: conditional on (A) to (C) of [IF] Theorem 2, which are numerical. The parity needs only c′(K_n) ≠ 0 and its sign ([NM] Theorem 1).

6.3 **Echoing class.** Ten solutions: (n,n) for n = 1 to 4, (n,1) for n = 2 to 6, and (3,2). N = 1, 3, 5, "7 or more"; 2, 3, 4, 5, 6; 4. None has N = 0. The visible ones known are (1,1), (2,2), (3,3). All NUMERICAL. I did not recompute them.
- No solution with N = 0 except K = 1/3 is known, so (SH) has exactly one instance in this model.
- (SH) is the contrapositive of the open statement (*) in [NM]. It is not a reduction of it.

6.4 **Independent definition of the index.** Self-similar: n = floor(κ) is defined by the background alone, since K_n is in κ ∈ (n,n+1). Equality with N is 6.2. The Sturm index counts only the rates above 1. It gives (c) but not N. Echoing: **no independent definition exists.** Eight candidates are refuted ([IF] Section 4). So N = n+m−1 cannot be used as an argument for (SH).

6.5 *Relation to Section 4.* The scalar field with angular number 0 is not the limit k → 0 of the hedgehog family ([TC] 3.1). So Theorem 2 gives nothing for it.

## 7. Vacuum

7.1 **Statement.** *Let g be a nonflat homothetic or echoing vacuum vertex, smooth on C, with regular center and N = 0. Then a closed trapped sphere encloses O.*

7.2 **Rigorous pieces.**

| piece | what it gives | what is missing |
|---|---|---|
| two Killing fields, axis (HIDDEN.md) | all such homothetic vertices are hidden, for every N | the second Killing field |
| one-parameter exact family (ledger 3.7) | hidden below the threshold | other vertices |
| balance law | gain = 1+loss | no link to the exterior; here it is smooth through the switch (5.3) |
| marginal spheres: ∮\|ζ\|²+½∮a\|χ̂\|² = 4π | the exact amount of twist and shear that a marginal sphere needs | a lower bound of these terms from the data on C |

7.3 **First failing line in the transfer of Section 4:** "the smoothness condition on C fixes the focusing". In the hedgehog family, smoothness gives F = π/2 on C, so 2m/r = 2/k and P₀ ∈ [1,1+α]. In vacuum, smoothness on C does not fix a scale-invariant mass or shear. The strain bound "at least 1" (ledger 3.3) is an interior bound and gives no lower bound for ∮a|χ̂|² outside. The second failing line: the exterior is not an ordinary differential equation, so there is no pair (α,b).

7.4 **What the test family says about a vacuum proof.**
- By 3.2 the hypothesis N = 0 restricts only the interior. In 6.1 (a), in HIDDEN.md, and in Theorem 2 the conclusion "hidden" follows without a use of N. So a proof of "hidden" should aim at all vertices (route (T) of M4) or show how N = 0 restricts the data on C. No example of the second type is known.
- The role of N = 0 in Section 4 is only to select n = 0. Its analog in vacuum would be a ladder of vertices. None is known.

## 8. Consequence for M4

8.1 (SH) is the contrapositive of "a naked self-similar or echoing solution has N ≥ 1". If (SH) is true in vacuum, M4 follows for limit sets that are **one** hyperbolic self-similar or echoing orbit without an enclosing trapped sphere: the growing mode removes an open set (route (G)).
8.2 **Not covered:**
- neutral modes that are not symmetries, when N = 0;
- limit sets with more than one orbit: families, connecting orbits, chaotic sets. There N ≥ 1 on each periodic orbit does not make the set of data meager (ledger 1.4; GROWTH_B.md Theorem 1 needs a uniform growing direction and small entropy);
- sets that are stable but do not attract. An open set of data can stay near them, and N = 0 is not the correct notion;
- ends without bounded rescaled geometry (M2).

8.3 **The single statement that extends (SH):**
> **(SH′)** *Let Λ be a compact, connected, chain-recurrent invariant set of rescaled smooth vacuum germs that contains a nonflat germ. Suppose that for each neighborhood V of Λ there is a nonempty open set of smooth data with a singular end point whose rescaled orbit finally stays in V. Then Λ contains a germ with an enclosing closed trapped sphere.*

- (SH) is the case "Λ = one orbit with N = 0". (SH′) contains no list of types (ledger 1.3).
- *If the limit set contains a hidden germ, the datum is hidden:* being trapped is open, and the orbit comes close to that germ.
- (SH′) is M4 in contrapositive form, up to the choice of the end points q near p. **So it is not easier than M4.** In the sigma model it is false (k = 33).

## 9. One line

**(SH) in the hedgehog family below the threshold: "the n = 0 solution is hidden" is proved for k ≤ 13.79 (computer-assisted for 6.53 < k), numerical up to k₁ = 14.526162, false above; the link "N = 0 implies n = 0" is numerical. It does not close M4.**

## 10. Prior work (short search)
- [BW1](https://arxiv.org/abs/gr-qc/0006034), full text: exterior types A, B, C, the critical value b\*(α), the periodic behavior at the border, the thresholds 0.0688 and 0.1518, the "sonic point" expansion for large b. [BW2](https://arxiv.org/abs/gr-qc/0201046), Section 4: existence for α < ½; naked for *sufficiently small* α, with no number.
- *New relative to these two papers:* the form (4.1), uniqueness for n = 0, the bound 1 ≤ (1−2α)b ≤ 1+α, openness of type B, the explicit ranges in Theorem 2, the arrival of the marginal sphere from infinity. I did not search citing papers one by one, so I claim no novelty.
- Lechner et al. gr-qc/0112008 and Aichelburg et al. gr-qc/0512136 through [P]: N = n, numerical.
- Two web searches, one Zenodo query (first five titles read), and two GitHub queries found no statement "a stable self-similar solution is hidden". Hexagon and Physics Commons were not queried directly.

## 11. Check first
1. Theorem 1: the derivation of (4.1), and steps 2 and 3. Boundary values: η is continuous at F = 0, and P is continuous at C.
2. Lemma 1 (i): regularity of the metric through A = 0 with F as coordinate (the equations are regular; I did not write the metric).
3. `iv.py`: the a priori box at g = 0 and the step acceptance test.
4. Corollary in 4.2: continuity of the finite spectrum is only outlined in [P].
5. Modes are spherical and within the hedgehog ansatz. Nonspherical modes of n = 0 with gravity were not examined.
6. "Naked" means a regular (C⁰, finite curvature) future cone of the exact solution, not an asymptotically flat solution.

## 12. Files (`stable_hidden/`; run inside with `../.venv/bin/python`)
`fsys.py` ((4.1), (4.3), types, two methods for P₀; `fsys.log`), `switch.py a|b` (5.1; `switch.jsonl`, `switch_a.log`, `switch_b.log`), `n12.py` (`n12.log`), `crit.py` (5.2; `crit.log`), `balance.py` (5.3; `balance.log`), `check_max.py` (4.2; `check_max.log`), `analytic.py` (4.4; `analytic.log`), `iv.py`, `cover.py`, `cover2.py` (4.5; `cover.jsonl`, `cover2.log`).
