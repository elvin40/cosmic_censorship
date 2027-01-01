# Stable and unstable visible singularities: one frame for the claimed vacuum example and the campaign's criteria (2027-01-01)

**Link to WCC/SCC:** a threshold form of weak censorship (WCC) needs a criterion that separates stable visible singularities (the claimed example in openai/math, family 390) from unstable ones (our criteria). This report looks for that criterion and asks if it can be stated on the data. Strong censorship (SCC) enters only through the same stability statement M4′.

**Result:** does not close a corrected WCC. It closes the comparison:
1. **No contradiction found.** In one normalization, their essential rate and ours are the same function. Their theorem gives physical rates below 0. Our criteria force a physical rate above 1. No solution can satisfy both (Proposition 1, proved here).
2. **The hypothesis that fails is not the cone field.** A strictly invariant cone may exist at their solution, but it must contain the shift of the singular point. So the condition "the shift is not in the cone" fails. The linear mechanism is the same as at the scalar solution K = 1/3.
3. **The blueshift rate alone does not decide stability.** Two numbers of the limit set decide, in the conjecture below: the critical order j_c = ½+1/(1−κ̄), and the largest smooth physical growth rate Λ.
4. **WCC "generic in the C^∞ topology" fails if the claim holds.** A larger order j makes the stable set larger, not smaller. A form "dense in the H^j topology, j below a critical order j_\*" is not contradicted.

**Implication:** a true form of WCC must either use a topology of low order, or exclude limit sets with Λ < 0 by a hypothesis. The first form has a proved model case (scalar field, low Hölder order). In vacuum its nonlinear part is open.

**Verdict: good** for consistency and for the shape of a corrected statement; **bad** for WCC in the C^∞ topology, if the claim holds; **neutral** for the criteria, which stay valid.

One author (AI), one session, no second reader. No search for prior work was made, so no claim of novelty.
Marks: **PROVED HERE** (not refereed) / **SOURCE** (read in the preprint; paper and label or line) / **PROJECT** (statement of a project file, with its level) / **INFERENCE** / **CLAIMED** (reduction or external result without review) / **OPEN**.
[II] to [V] = the preprints at commit a2bbc6fd79, `build/main.tex`; [I] the first one. Their proofs of the absence of growing modes were **not** checked. Line numbers refer to that file.
Script and log: `rate_dichotomy/checks.py`, `checks.log` (all checks pass).
[VB] VACUUM_BRIDGE, [RVB] its review, [CA] CSIGMA_ATTACK, [RC] REVIEW_CLAIMED, [D] DOMINATION, [TT] TOPOLOGICAL_TOOLS, [WG] WHY_GROWTH, [VC] VACUUM_CONE, [EE] EXIT_ECHO, [SW] SCALAR_WCC, [RO] RATE_ONE, [L] ESTABLISHED_2.

---

## 1. What the source states

### 1.1 Operator and space
- Interior: a cylinder with time τ and a closed three-ball D as section. Physical metric e^{−2τ}G. The model G_\* is periodic in τ with period P (an "echo"). [SOURCE: V, Section 3.1, from line 1230]
- Operator U_j: the evolution over one echo of "the full linearized reduced equation about the periodic interior", with all feedback readings free, "on unrestricted Cauchy pairs of order 1 ≤ j ≤ J". The space is H^j×H^{j−1}(D), with restriction at the outflow rim. [SOURCE: V, Proposition `prop:sharp-free`, line 27314]
- Gauge and constraint variables are included and are damped. Only derivatives of the logarithmic scale enter the equation. [SOURCE: V, proof of the same proposition]

### 1.2 Essential spectrum
> [SOURCE: V, `prop:sharp-free`] *"Put κ_min = min_μ(−γ(μ)), j_c = ½+1/κ_min, using the interior trapped invariant probabilities … Then r_ess(U_j) = exp(P[1−(j−½)κ_min]), spr(U_j) < 1 ⟺ j > j_c. At or below j_c the two spectral radii coincide and no compact additive change to U_j can give exponential stability on this space. … The obstruction concerns the full reduced data space. We do not assert instability on the manifold of vacuum data."*

- γ(μ) = mean of d log|ξ|/dτ, ξ = spatial covector in rescaled coordinates. [SOURCE: V, Section 3.1]
- The same law: [III], Theorem `thm:period` (line 16625) and Corollary `cor:exact-rho` (line 16661): r_ess = exp((s−j)κL), s = ½+1/κ. [IV], Section "The cost of trapping", near line 700: rate 1−(j−½)κ.
- Hypotheses of `thm:period`: local equation as in [II] Theorem 3.1 at order j ≥ 1; finitely many delayed channels; coefficient regularity through max(M,⌈j⌉+3).
- Geometry used: every interior trapped measure has −1.05κ < γ(μ) < −.95κ; κ < 10^{−3}; one marked null ray, repelling, with five expanding multipliers. [SOURCE: V, Section `sec:local-geometry`]

### 1.3 Absence of growing modes
- [SOURCE: V, Theorem `thm:regenerate` (2), line 25405] *"At this solution the homogeneous linearized equation has only the zero solution of cap M for every Floquet multiplier exp(λT) of polynomial size with Re λ ≥ 0."* It holds "in the power spaces", that is, modulo errors smaller than each power of the large carrier frequency K.
- [SOURCE: V, Theorem `thm:interior-reduction`] Given this, a finite large K has an exact periodic solution, and differences of two evolutions decay, with a loss of one derivative. This is at a high order N.
- **How the exclusion passes to the data order J.** Smooth perturbations decay by the estimate at N. A spectral value with modulus ≥ 1 outside r_ess(U_J) has a finite-dimensional projection. It vanishes on smooth pairs, so on all pairs by density. [SOURCE: V, proof of `prop:sharp-free`, "Excluding exceptional modes"] This step is the same as Corollary 1 of [VB]. I followed it and agree with it.

### 1.4 Nonlinear theorem
> [SOURCE: V, Theorem `thm:local` (i), line 1462] For every sufficiently large J there is a periodic model G_\* of class C^{⌊1.2J⌋}. Constraint data on the ball D within distance a in H^J×H^{J−1} evolve so that *"the spacetime H^J norm of G−e^{2D₀}G_\* on translated unit windows is O(e^{−στ})"*.

- (ii): the rate satisfies |½+1/κ−.8J| < .01. So **j_c ≈ 0.8J**, and κ → 0 (κ̄ → 1) as J → ∞.
- The theorem uses data on a ball only. No norm at infinity enters. "This argument uses no data at spatial infinity" [SOURCE: V, deduction after `result:interior-criterion`].
- [I], Proposition `prop:calibration`: the same at order j = ⌊1.12S⌋, s ≈ S, for a slowly changing sequence of stations.

### 1.5 [II] and [IV]
- [II] gives the propagation theorem and the stability of the past and the exterior (`main:stability`, line 286). It contains no spectral statement on the collapse.
- [IV], Theorem `main:control` (1): decay *"at fixed incoming profile and frame rates"*, ‖δa(nP)‖_{X^{s+2}} ≤ Ce^{−γnP}‖δa(0)‖_{X^{s+3}}. So [IV] alone gives stability for restricted perturbations, and with a loss. [I] and [V] claim to remove the restriction.

---

## 2. One frame

### 2.1 Dictionary
| quantity | campaign | source | relation |
|---|---|---|---|
| logarithmic scale | τ = −log s | τ | equal |
| frequency | sω ~ e^{−(1−κ_μ)τ} | \|ξ\| ~ e^{γ(μ)τ} | **κ_μ = 1+γ(μ)**; for the extremal ray κ̄ = 1−κ_min |
| essential rate at order k | ω(k) = 1−(k−½)(1−κ̄), modulo gauge ([VB] Theorem 1, [RVB] S1; level [B]) | 1−(j−½)κ_min | **equal** |
| zero of the rate | 2+σ_c = ½+1/(1−κ̄) | j_c = (ν−1)/(ν−2), ν = 4/(2−κ) | equal |
| affine length on the marked ray | s^{1+κ̄} | e^{−(2−κ)τ} | equal; an independent check of the dictionary |
| round model, order β of the first derivative of the field at the cone | κ̄−β(1−κ̄), border β = κ̄/(1−κ̄) | – | equal to ω(3/2+β) |

[PROVED HERE: algebra; script, part 1.] β = 0 is the scale-critical order j = 3/2. There the rate is κ̄, so it is positive for every κ̄ > 0.

### 2.2 Numbers
| solution | κ̄ | j_c | essential rate at its data order | largest smooth physical rate Λ | shift of the tip |
|---|---|---|---|---|---|
| [V], order J | 1−1/(0.8J−½) | 0.8J | −0.25 at J | < 0, CLAIMED | 1 |
| [I], order 1.12S | ≈ 1−1/S | ≈ S | −0.12 | < 0, CLAIMED | 1 |
| scalar K = 1/3 (trapped exterior) | 1/3 | 2 | −∞ for smooth data | < 0 [PROJECT, A] | 1 |
| scalar echoing solution 1 | 0.386 | 2.13 | −∞ for smooth data | 2.674 [external, not refereed] | 1 |
| Kasner (−1,2,2)/3 (hidden) | 2/3 | 3.5 | −∞ for smooth data | 2/3, 3 growing modes [PROJECT, B] | 1 |

*Λ = largest growth rate of a smooth perturbation, modulo gauge, without the shift of the tip and without the phase of the echo.* The phase has rate 0. It is the constant D₀ of 1.4 [INFERENCE].
"−∞": ω(k) → −∞ as k → ∞.
**Consequence: κ̄ does not decide smooth stability.** κ̄ = 1/3 and κ̄ ≈ 1 have Λ < 0. The values between them, 0.386 and 2/3, have Λ > 0.

### 2.3 Why the shift does not grow in their operator
The shift of the tip, E_tr = L_Yg, has size e^{τ} relative to g at a fixed chart. It is pure gauge. Their reduced equation contains damped gauge variables, so the chart follows the tip of the perturbed solution. In our quotient by gauge, X_k, the shift is 0. So spr(U_j) < 1 is the statement "all physical rates are below 0", and it does not contradict the exact rate 1 of E_tr. [INFERENCE from 1.1 and the convergence "after rescaling and alignment" in [V] Theorem A (1)]

---

## 3. Why our criteria do not apply, and the test for a contradiction

### 3.1 The exclusion
Let S be a compact invariant set with full orbits. Let S_T be the linearized flow on a space that contains E_tr, with S_TE_tr(z) = e^TE_tr(Φ_Tz), and 0 < c ≤ ‖E_tr‖ ≤ C on S.

> **Proposition 1 [PROVED HERE].** *Let the flow on the quotient by ℝE_tr satisfy ‖S̄_T‖ ≤ C₀e^{μT} with μ < 1. Then:*
> *(i) every cone field that satisfies (H1) of [D] contains E_tr(z) or −E_tr(z) at every z ∈ S;*
> *(ii) (D1) of [TT] fails.*
> *So Theorem 1 of [D] and Theorem A of [TT] never apply to S. Conversely, if one of them applies, perturbations modulo E_tr do not satisfy such a bound for any μ < 1.*

*Proof.*
1. Choose functionals G_z, uniformly bounded, with G_z(E_tr) = 1. Write S_TD = e^Tc_T E_tr+w_T, G(w_T) = 0. The quotient bound gives ‖w_T‖ ≤ Ce^{μT}‖D‖. One more unit of time gives |c_{T+1}−c_T| ≤ Ce^{−(1−μ)T}‖D‖. So L_z(D) = lim c_T exists. L_z is a bounded functional, L_z(E_tr) = 1, and ‖e^{−T}S_TD−L_z(D)E_tr(Φ_Tz)‖ ≤ Ce^{−(1−μ)T}‖D‖.
2. By the margin in (H1) each cone contains a ball of fixed radius around a vector of norm 1. Move its center by a small multiple of ±E_tr. So each cone contains D with ‖D‖ ≤ 2 and |L(D)| ≥ c_\* > 0, with c_\* uniform.
3. Fix z. Put z_n = Φ_{−T_n}z, T_n → ∞, and take such D_n ∈ 𝒞(z_n). S_{T_n}D_n ∈ 𝒞(z) by (H1). Pass to a subsequence on which L(D_n) has one sign. Then S_{T_n}D_n/(e^{T_n}|L(D_n)|) → ±E_tr(z). 𝒞(z) is closed. This is (i).
4. (D1) has a growing vector v, not parallel to E_tr. As quoted in [TT] 4.1, (D1) forces λ > 1 and E_tr ∈ E^{cs}. So v has rate λ > 1 in the quotient. This contradicts μ < 1. ∎

*Check:* script, part 5 (matrix model). *Test:* K = 1/3 has this property, and [D] finds case (a) of its Proposition 2 there.

### 3.2 Hypothesis by hypothesis at the claimed solution
| criterion | hypothesis | status there |
|---|---|---|
| [D] Theorem 1 | (H1) invariant cones | **can hold**: a narrow cone around E_tr is invariant, since E_tr dominates all other rates |
| | (H2) a decreasing scale | can hold on that cone |
| | (H3), or "E_tr ∉ cone" | **fails**, by Proposition 1 |
| [TT] Theorem A | (D1) | **fails**: the leading direction is E_tr |
| [WG] Theorem 1 | mass response r^{−s}M with a positive lower limit | stated in the scalar model only. For Λ < 0 the response is that of a shift, M ~ r^{κ̄}f, so r^{−s}M → 0 for s < κ̄. The hypothesis fails at its exact border 2κ̄, as for K = 1/3 [INFERENCE] |
| exit theorem (ONE_EXIT) | more growing physical modes than Killing directions, N > m | **fails**: N = 0 |
| entropy criterion ([VC] Theorem E, CLAIMED) | growing part with N ≥ 1 | fails |
| [VC] Theorem V (CLAIMED) | a finite symmetry group that fixes a central geodesic | fails for generic data; (V3) also fails by Proposition 1 |
| regularity class | k > ½ | holds. **It is not the reason:** ω(k) < 1 for all k > ½, so Proposition 1 also covers rough classes H^k |

*Scope.* [D], [TT], and [WG] are theorems of the scalar model. In vacuum their form is [VC], not reviewed. The table uses the structure "E_tr plus quotient", which [VC] 1.6 states for the vacuum case with a center.

### 3.3 Tests for a contradiction
| reviewed or proved statement | regime in which it could conflict | outcome |
|---|---|---|
| [RVB] S1: ω_ess(X_k) = ω(k) | all orders 1 ≤ k ≤ J | agrees exactly |
| [RC] 2.4: below σ_c the bound fails on every closed subspace of finite codimension, *for data that satisfy the constraints* | j < j_c | agrees with their Corollary `cor:rough-launch`. Ours is stronger: they "infer no instability among vacuum constraint data" |
| instability criteria, exit theorem | needs Λ > 1, or N > m | disjoint from Λ < 0, Proposition 1 |
| [RO] Theorem 4: corrected rate κ\* ≤ 1, area rate < 1 | marked generator | satisfied: with the powers p_i = (1−α_iκ)/(2−κ) of [III] `eq:beam-powers`, κ\* = 1−(1−α₁)κ < 1. The area rate is (1−κ+ᾱκ)/(1−ᾱκ), ᾱ = mean of α₁ and α₂. It is < 1 because ᾱ < ½ |
| [RO] (4.2): area rate ≤ 3−2√2 = 0.172 in vacuum | marked generator: their area rate is close to 1 | **looks like a conflict, and is none.** The bound is for a *homothetic* vertex and a fixed nonrotating generator, where the shear is constant. Their shear oscillates |
| ledger 3.5 (a): all known unhidden exact solutions have a growing mode | the new solution | a list, not a theorem; superseded if the claim holds |
| M4′ | stable unenclosed limit set | a *conjecture* of the chain. It fails if the claim holds and the unchecked tower conditions (T2), (T3) hold. (C_σ) with σ ≤ J−2 is then satisfied there [INFERENCE] |

*The check of the line on [RO] (4.2) [PROVED HERE, numerical].* In logarithmic affine time the vacuum Jacobi equation is Y″+Y′ = −k(t)Y, k trace-free.
- Constant k: exponents m₁, m₂ with m₁(1−m₁)+m₂(1−m₂) = 0. The area rate stays ≤ 0.1716.
- k = bΩcos Ωt·diag(1,−1), Ω large: averaging gives m₁ = m₂ = ½+√(¼−b²/2) < 1. The area rate rises to 1 as b²/2 → ¼. Example: b = 0.7 gives m = 0.571 and area rate 0.752 (script, part 3).
- So oscillating shear acts on the generators as a flux of null matter. This is their mechanism "waves act as a gas", and it leaves the range of our homothetic catalogue.

*[IV] and [V] differ in one point that matters here.* The solutions of [IV] can contain trapped periodic rays that "preserve frequency". For them κ_μ = 1, our (H2) fails, and the essential rate is 1 at every order. [IV] then claims only decay with loss of derivatives. This is consistent with S1. [V] removes such rays.

**Answer to question 2: I found no regime in which both a claimed stability theorem and a reviewed instability theorem apply.** This does not confirm their exclusion of growing modes. If a hidden mode with rate > 0 exists, Proposition 1 does not see it.

### 3.4 What both sides give below j_c
> **Proposition 2 [PROVED HERE from `prop:sharp-free`; CLAIMED, since that input is not reviewed].** *Let 1 ≤ j < j_c and ε > 0. There are a smooth pair v with ‖v‖_{H^j×H^{j−1}} < ε and a number n of echoes with ‖U_j^nv‖ ≥ 1. Every such v decays later.*
> *Proof.* spr(U_j) > 1, so ‖U_j^n‖ is unbounded. Smooth pairs are dense and U_j^n is bounded. Smooth pairs decay under U_J. ∎

- Explicitly: a packet of frequency N on the marked ray has frequency 1 after the time log N/κ. Its H^j norm has then grown by **N^{j_c−j}**. [INFERENCE]
- So the basin of [V] contains no ball of a low norm on which the *linear* prediction stays small. Data that are close in H^j, j < j_c, can leave the linear regime. On constraint data the same follows from [RC] 2.4, if (N1), (N2) and the regularity hypotheses hold for their background. (N2) is their rate bound. (N1) is their strict outflow rim. [INFERENCE]
- Is the nonlinear result trapping, dispersal, or return to a visible singularity? **OPEN in vacuum.**

---

## 4. The scalar model and the vacuum case

### 4.1 The premise needs a correction
"The scalar model has no open set of visible singularities" is proved for **low orders only**.

| topology | scalar model | vacuum |
|---|---|---|
| order 0 (bounded variation) | complete null infinity generic: Christodoulou 1999 | open |
| Hölder order β < β₀, β₀ not computed | generic: [SW] Theorem 3, [L] level [B] | open |
| order k < κ̄/(1−κ̄) of one echoing limit | data with this limit are not interior to the bad set, with or without growing modes ([EE] 7.3, PROJECT) | linear part only (3.4) |
| C^∞ | **open** ([SW]; [L]: "no genericity statement in C^∞ or C^k") | an open bad set is CLAIMED |

So the two known results do not disagree. They concern two sides of the same border j_c. In particular the order 0 of Christodoulou is below j_c for every κ̄ > 0. The vacuum example also has the positive rate κ̄ ≈ 1 at this order.
[EE] 7.4 already says: an unhidden echoing scalar solution without growing mode would give an open bad set in C^∞ (conditional on persistence of the exterior). The claim says that vacuum realizes this alternative.

### 4.2 Candidate explanations
| candidate | decision | reason |
|---|---|---|
| finite order j | explains 4.1, not the smooth case | Section 5 |
| weighted norm at infinity | **no** | `thm:local` uses data on a ball only |
| absence of a regular center | **no** | the sections of the interior are full balls |
| size of κ̄ | **no** | 2.2 |
| angular momentum or twist | not shown to be necessary | the sources use high-frequency waves in many directions. A spherically symmetric vacuum collapse does not exist, so some angular dependence is necessary |
| supply of recurrent interiors | **plausible** | see 4.3 |
| a monotone amplitude parameter | **plausible**, conditional | see 4.3 |

### 4.3 The structural difference, as statements
> **(S) [the exact question].** *Does the theory have a compact invariant set of rescaled solutions with regular center, mean blueshift κ̄ < 1, no enclosing trapped surfaces, and Λ < 0?*

- Vacuum: yes, CLAIMED.
- Scalar: **OPEN**. None is known. K = 1/3 has Λ < 0 but is enclosed. The known unhidden ones have Λ > 0 (numerical).
- Two properties of the scalar model point to "no":
 1. *Amplitude order.* The data form a linear space without constraint, so each datum h has the line s·h. Under two hypotheses, (X) cited and (E_c) not proved (monotone central blueshift in s), a limit with nonmonotone central blueshift is reached for countably many s only. So such an echoing solution is not an attractor ([EE] Proposition 7, conditional). This argument has no vacuum form: the constraints are nonlinear, and no order on data is known. At the claimed attractor an open set of data has the same rescaled limit, so no scale-invariant function of the limit can be strictly monotone along curves in this set [PROVED HERE, one line, given the claim].
 2. *Supply.* In the scalar model each interior ray reaches the center and leaves, and the known unhidden solutions are isolated. In the vacuum construction, short waves with two polarizations interact at foci placed by choice. This gives finitely many delayed feedback signs that are chosen to remove finitely many modes. The sources state dense sets of exponents ν on disjoint basins ([V], after Theorem A).
- Neither item is a proof that the scalar model has no such set.

### 4.4 The conjecture
Let x be smooth data with a visible first singularity, and let its rescaled limit set S be compact, unenclosed, with regular center and κ̄(S) < 1. Put j_c(S) = ½+1/(1−κ̄(S)), and Λ(S) as in 2.2 (for general S: the largest physical growth rate over S).

> **Conjecture (dichotomy at order j).**
> *(A) If Λ(S) < 0 and j > j_c(S), a neighborhood of x in H^j×H^{j−1} consists of data with visible singularities and incomplete null infinity.*
> *(B) If Λ(S) > 0, or if j < j_c(S), x is a limit in H^j×H^{j−1} of smooth data with complete null infinity, and the smooth data with limit set S have no interior in this topology.*
> *Border cases Λ = 0 and j = j_c: open.*

In terms of the rate at fixed order j: **range A is κ̄ < 1−1/(j−½) together with Λ < 0; range B is κ̄ > 1−1/(j−½), or Λ > 0.** A statement with κ̄ alone is false for smooth data (2.2).

| part | linear | nonlinear, scalar | nonlinear, vacuum |
|---|---|---|---|
| (A) | follows from S1 at one vertex or echoing orbit [PROJECT, B] | convergence of an open set of interiors: [EE] Addendum (reviewed); persistence of the exterior is conditional | CLAIMED for the solutions of [I], [V]; general S open |
| (B), j < j_c | unbounded growth [PROJECT, B] | proved for one echoing S: trapped spheres by exterior bumps of every order below κ̄/(1−κ̄) ([SW] Theorem 3 (a), PROJECT) | **OPEN** |
| (B), Λ > 0 | definition | data with one echoing limit are meagre ([EE] Theorem 5, reviewed) | meagre-type exit at one vertex if N > m (ONE_EXIT, PROJECT) |
| (B), Λ > 0, "complete null infinity nearby" | – | open in general; solution 1 has two exits, numerical | **OPEN** |

*Scope.* In the scalar rows the order is a Hölder order, β = j−3/2, and not a Sobolev order. The claim Λ > 0 ⇒ instability for general S also needs domination or an entropy bound ([TT], [D], GROWTH_B). For 0 < Λ < 1 the cone criteria of [D], [TT] give nothing. The exit theorem covers one orbit.

### 4.5 Can the criterion be stated on the data?
**Side (A): yes, after finite time.** The condition "the rescaled data on one ball are within a of the model in H^J" is open, and it is checked at one stage. Together with control of the exterior it certifies a visible singularity [INFERENCE from `thm:local` (i)].
**Side (B): no test of finite accuracy exists.** If (B) is right, every neighborhood of such a datum contains data with complete null infinity. So no measurement of finite accuracy in H^j can certify membership [PROVED HERE, one line]. The numbers κ̄(S) and Λ(S) are functions of the solution up to the tip, not of the data directly. κ̄ is a mean blueshift on the past cone. Λ needs the spectrum of the limit.

---

## 5. Regularity

> **Proposition 3 [PROVED HERE, elementary].** *Let X be the smooth data of a fixed decay class, and let 𝓑 ⊂ X be a set of bad data. For j let V_j be the interior of 𝓑 in the topology of order j, and V_∞ its interior in the C^∞ topology with the same weights. Then V_j ⊂ V_{j′} ⊂ V_∞ for j ≤ j′. So "X∖𝓑 is dense at order j" is a decreasing condition in j: if it holds at j, it holds at every smaller order. Put j_\* = sup{j : X∖𝓑 is dense at order j}. If V_J ≠ ∅, then j_\* ≤ J, and density fails in C^∞.*
> *Proof.* A finer topology has more open sets. Density of the complement is V_j = ∅. ∎

**5.1 Is the set open in C^∞? Yes.** [I] Theorem A states openness in the smooth constraint set in a topology of finite order. By Proposition 3 it is open in the C^∞ topology with the same weights, and nonempty. This needs uniform control at infinity. In the topology of convergence on compact sets, without weights, it gives nothing.

**5.2 Does a larger j shrink the set to empty? No.** The direction is the opposite.
- The rate 1−(j−½)κ decreases in j. So a higher order is *more* stable. A fixed basin stays open for all larger orders.
- Loss occurs for *smaller* j: at the fixed model of [V] the linear theory fails for j < j_c ≈ 0.8J.
- The family of models in [V] changes with J (κ ≈ 1/(0.8J)). This is a choice of the construction. It does not shrink a basin that is already found.
- [I] says: "one radius works at every higher order" (line 2813). Smooth data in one ball of order j have bounds at every order in the contracting region, with constants that depend on the datum.

**5.3 Does stability need perturbations of low regularity? No.** It needs perturbations of *high* regularity, j > j_c. Smooth perturbations satisfy this.

**5.4 Decision.** *If the claim holds, "complete null infinity for generic data in the C^∞ topology" fails, in the dense, open dense, and residual forms.* A nonempty open set in a Baire space is not meagre. Only the topology of low order survives.

**5.5 The surviving form.**
> **(WCC_j) [OPEN in vacuum].** *Smooth asymptotically flat vacuum data with complete future null infinity are dense, in the topology H^j×H^{j−1}, in all smooth data of the class.*

- By Proposition 3 there is one critical order j_\*. The claim gives j_\* ≤ J for the least J of the construction. This J is large: [V] fixes M > 10⁴ first, and κ < 10^{−3} forces j_c > 1000.
- The conjecture 4.4 predicts **j_\* = inf{j_c(S) : S unenclosed, Λ(S) < 0}**, if all visible singularities have limit sets as in 4.4. Since κ̄ > 0 gives j_c > 3/2, the prediction is j_\* ≥ 3/2. A uniform lower bound κ̄ ≥ m₀ gives j_\* ≥ ½+1/(1−m₀) > 3/2. In the scalar model such a universal m₀ > 0 is proved (GROWTH_A Theorem 2, PROJECT).
- At j = 2 the prediction needs κ̄ > 1/3 for every unenclosed attractor. All exact vacuum vertices in the catalogue have κ̄ ≥ 2/3, so j_c ≥ 3.5. They are hidden, so this is only an indication.
- **What a proof of (WCC_j) needs in vacuum:** (1) a uniform lower bound for the blueshift on the past cone of an unenclosed tip; (2) that one direction of growth at order j gives trapping or dispersal. In the scalar model (2) is the criterion of 1991. In vacuum a packet grows near one generator only, so a trapping criterion for a narrow set of angles is needed. Both are open.
- WCC_j does not say that visible singularities are rare for smooth data in a physical sense. It says that rough changes of small size remove them.

---

## 6. Limits
- **Read in the source:** the statements quoted, the proof of `prop:sharp-free`, and the passage from exclusion to decay in [V]. **Not read:** the proofs of `thm:regenerate`, of the ray bounds, and nearly all of [IV] and [I]. The claim Λ < 0 rests on them.
- **Weakest points here:** 2.3 (role of their gauge) and 3.4 for constraint data (our hypotheses were not checked line by line for their background, which has finite regularity). In 3.2 the vacuum entries rest on [VC], which has no review.
- Proposition 1 assumes one shift direction. For the four shifts of a vacuum tip without center the same proof shows that the limit directions lie in the span of the shifts [OUTLINE].
- Λ and j_c are defined for limit sets with κ̄ < 1. Ends without compact limit set are not covered by the conjecture.
- Downloads were kept outside the repository, were not executed, and are deleted.
