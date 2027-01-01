# Cones defined by an indefinite quadratic form (2027-01-01)

> **Review (2027-01-01).** See `REVIEW_QUADRATIC_CONES.md`. The theorems stand, with one repair in Theorem 3. The half-period table contains only an overlap statement between the axis and the leading mode and its left vector; it is not support for (H1) on long periods. The inequality (3.3) closes for solutions 1, 2, and (2,1); for solution 3 the sign is undecided. "New obstruction" in item 4 is the spectral gap and holds for every cone. The sentence "kappa < 1" for the essential rate is false for the weights of solutions 3 and 4.

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, everything is reduced to one step, (H1): a strictly invariant cone field for the linearized flow through the passage of the zero of θ. Eight routes with cones defined by signs or linear bounds failed there. The obstruction is a rotation: the diagonal of the kernel winds by −2π, and the leading half-period multiplier is negative for zero drift. This run tests cones defined by an indefinite quadratic form, which tolerate rotation.

**Result. A formula for Q works numerically over one half period, with one set of constants, on all solutions tested. No growing mode is proved, and the invariance is computed, not derived.**
1. **The form** (p = ∂_xδh, label of the center, modulo the shift V; X = x/ρ_c):
 > Q(p) = ⟨h_x,p⟩² − c²⟨h_x,h_x⟩⟨p,p⟩, ⟨p,q⟩ = ∫₀¹w p q dx, w = x^{−2}(X²/(1+X²))²(1−x).

 At each time 0.25 to 0.75 after the minimum of ρ_c, and for each c² from 0.10 to 0.50 on the test grid, the half-period map sends {Q ≥ 0} strictly into itself. This holds for solutions 1 to 5, for six drift solutions, for four second grids, and for the approximate solutions 6 and 7 [NUMERICAL]. The weight was selected on eight of these solutions. The others are held out.
2. **The margin over a half period grows with the period.** The interval of admissible μ in Q(Sp) ≥ μQ(p) has the logarithmic half-width 2.0, 4.0, 4.8, 5.4, 5.9, 6.3, 6.8 for solutions 1 to 7. The upper bound is (λ₁−λ₂)H.
3. **The two old obstructions are absent, with proof** (Theorem 2): the sign of the multiplier and the winding do not enter. For zero drift this cone field changes its orientation in each half period, because h does.
4. **At each instant, the condition is an inequality on the background alone** (Theorem 3, PROVED HERE): one explicit symmetric kernel on one outgoing cone. It closes for solutions 1, 2, 3 with weights that depend on the solution. For solutions 4 and 5 it did not close in the family of weights searched. The best rate margin falls: 0.30, 0.13, 0.04, −0.16, −0.31 for solutions 1 to 5 (negative = no closed family).
5. **New obstruction.** Not a sign, but size: while the zero of θ is inside about 1.3ρ_c, the angle of the cone must open faster than the plateau and the rest of the period can close it. Per unit of time no uniform margin can be expected, since λ₁−λ₂ falls with the period (Proposition 5).
6. **The symplectic form with the generator does not give a Lorentz cone.** The law c = 2 fixes the rate 1, and the number of rates above 1 is 1, 3, 4, 5, 6 (Proposition 4).

**Limits of item 1.** It is a statement on the computed flow. That some Q exists is trivial for a matrix with a simple dominant multiplier. As the period grows the test also becomes easier: at the selected phase 8 % of random axes pass for solution 1 and 46 % for solution 7. So for long periods the content is only that h_x overlaps with the leading left vector.
**This is not the first quadratic cone in this project.** CONE_SEARCH, STRUCTURAL_CONE, and AMPLITUDE_CONE found invariant quadratic cones about the same axis for solution 1. New here: solutions 2 to 7 and the drift solutions, the failure of the earlier weights for long periods and its reason, Theorem 3, and Propositions 4 and 5.

**Implication:** the rotation is no obstruction for quadratic cones, and the axis can be given by the background. What is missing is a proof of one inequality over the passage: either the half-period inequality (4.1) from the equations, or the instant inequality (3.3) on the background with a weight that also works for long periods.
**Verdict: good for the choice of cones and for the reduction to a background inequality; neutral for WCC and SCC (no case is proved).**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `quadratic_cones/`.
[CC1] CONE_SEARCH with REVIEW_CONE, [SC] STRUCTURAL_CONE, [AC] AMPLITUDE_CONE, [CT] CONE_THEOREM, [CE] CONE_FROM_EQUATION, [PS] POSITIVE_SPLIT, [CX] COMPLEX_CONES, [D] DOMINATION, [RD] REVIEW_DOMINATION, [BS] BACKREACTION_SIGN.

---

## 1. The theorem used

**Sources.**
- *Wojtkowski, mp_arc 00-53* (text opened; author's preprint). [CITED] Definition 1.1: S is strictly J-separated if S(C₀∪C₊) ⊂ C₊, and strictly J-monotone if J(Sv) > J(v) for v ≠ 0. Section 1, items 1 and 2: if S is strictly J-separated, the numbers r > 0 for which S/r is strictly J-monotone form an open interval (r₋,r₊). Infinitesimal form: G is J-separated if and only if G\*J+JG ≥ tJ for some real t. Finite dimension; S nonsingular.
- *Araujo–Salgado, arXiv:1201.2550*, Theorem 2.7 (statement read). [CITED] For a cocycle over a flow with generator D(x) and a field of forms J: J-separation is equivalent to J·D+D\*·J (derivative along the flow included) ≥ δ(x)J for some function δ; strict inequality gives strict separation. Finite-dimensional bundle, automorphisms.
- *Anikushin, arXiv:1912.03409* (hypotheses (H1) to (H3) read). [CITED] Hilbert space, constant form with finitely many negative squares, inequality for differences of trajectories integrated with a weight e^{2νt}, and compactness.
- *Not opened:* Lewowicz; Katok–Burns; Potapov; Krein–Shmulyan; Azizov–Iokhvidov. I use no statement from them. The term "plus-operator" was seen in Khatskevich–Senderov (Adv. Pure Math. 3, 2013).

No cited theorem has all properties needed here (not injective, not compact, forms that move with time). I therefore prove the statement.

> **Theorem 1 [PROVED HERE; the argument is that of REVIEW_CONE 2.7, 2.8].** *Let W be a real Hilbert space, S bounded, Q(p) = ℓ(p)²−γ‖p‖², ℓ bounded, γ > 0, with a vector of Q > 0. Assume for some μ > 0, m > 0*
> (1.1) Q(Sp) ≥ μQ(p)+m‖p‖² for all p ∈ W.
> *Then S has a real simple eigenvalue z₁ with z₁² > μ, an eigenvector with Q > 0, and an invariant closed complement N on which the spectral radius is < √μ. The numbers μ for which (1.1) holds with some m form an open interval (μ₋,μ₊), and z₂² ≤ μ₋ < μ₊ ≤ z₁², z₂ = the spectral radius on N.*
> *Proof.* Q(p) ≥ 0, p ≠ 0 implies ℓ(p) ≠ 0. So {Q ≥ 0}∖{0} has two connected halves ±C, and C∪{0} is a closed convex normal cone with interior. By (1.1) S maps C into the interior of C or of −C; by connectedness one sign σ holds. On C, Q(Sp) ≥ m‖p‖² ≥ m‖S‖^{−2}‖Sp‖². So σSC lies in a cone {ℓ²−γ′‖·‖² ≥ 0, ℓ > 0} with γ′ > γ, which has finite projective diameter in C. Birkhoff's theorem gives a unique ray v with σSv = |z₁|v, and a positive functional β with β∘S = z₁β. (1.1) for v gives z₁² > μ. Put N = ker β. N∩C = {0}, since β > 0 on C. If u ∈ N, then Sⁿu ∈ N, so Q(u) < 0, and −Q(Su) ≤ −μQ(u)−m‖u‖². If u_n ∈ N, ‖u_n‖ = 1, and Q(u_n) → 0, then Q(Su_n) ≥ m/2 for large n, a contradiction. So −Q is equivalent to ‖·‖² on N, and the inequality contracts it by a factor < μ. ∎

**Comparison with our setting.**

| hypothesis | here |
|---|---|
| Hilbert space | W = {p ∈ L²(w dx)}/ℝV_x. For w ~ x² at the center and w ~ 1−x at C, the transport and the memory operator are bounded [PROVED HERE by Schwarz's inequality: ∫₀^x\|p\| ≤ (∫₀^xw^{−1}y²dy)^{1/2}‖p‖ with the factor y from the kernel] |
| constants | removed: p = ∂_xδh |
| shift, E_tr | in the label of the center V is E_tr up to a factor, with rate 1 ([CE] Section 1). In the quotient it is 0 |
| growth | (1.1) with μ₊ > e^{2H} gives a rate above 1. By [D] Lemma 4 with the correction of [RD] 4.2, the cone lifts to a cone in the full space that does not contain ±E_tr |
| uniform relative margin of [RD] 2.2 | it is the term m‖p‖². "Q(Sp) > μQ(p) for p ≠ 0" is not sufficient |
| norm of (H1), C⁰ modulo constants | not the norm of W. For one periodic orbit pass through the spectrum: multipliers above the essential radius agree on both spaces, with smooth eigenvectors ([CT] Proposition 2; density of smooth functions). The essential rate on W is κ < 1. Then a narrow cone in the C⁰ norm satisfies (H1) ([RD] 2.3). *For a limit set that is not one orbit this passage is not written* |

---

## 2. Which structure gives candidates

### 2.1 The symplectic form with the generator
On perturbations at the fixed label of C let ω and y = δφ_C be as in [BS]. For any operator A(t),
> (2.1) d/dt ω(u,Au) = 2ω(u,Au)+ω(u,(∂_tA+[A,L])u)−(y[u]·y[LAu]−y[Au]·y[Lu]) [PROVED HERE, from the law c = 2].

For A = L one gets, with F(u) = ω(Lu,u)−y[u]y[Lu]+y[u]²,
> (2.2) F = 2∫₀¹(B−x)τ²dx+2∫₀¹xψ̄²dx−Var_G(Γ[ψ]), **dF/dt = 2F−2(y[Lu]−y[u])²+(∂_tF)(u)**,

where ∂_tF is the derivative of the coefficients. *Proof.* Differentiate and use the law for the pair (Lu,u): the terms are 2ω(Lu,u)−2y[Lu]²+2y[u]y[Lu] and the same expression with ∂_tL. Add d(y²)/dt. The formula for F is [BS] (1.1). ∎ Checked along the flow to 3·10⁻⁶ to 2·10⁻⁴ (`gen2.log`).

So {F ≤ 0} is invariant with rate 1 if ∂_tF ≤ 0 there. The term ∂_tF is the only obstruction. For time-independent backgrounds it vanishes ([AC] 3.2, [BS] Theorem 2).

> **Proposition 4 [PROVED HERE, given the multipliers].** *Let forms Q_t of signature (n,∞), H-periodic, uniformly bounded and nondegenerate, satisfy dQ_t/dt ≥ 2sQ_t+δ‖·‖², δ > 0. Then exactly n multipliers (with multiplicity) have rate > s, and none has rate s. So a form that uses only the law c = 2 (s = 1) has signature (N₁,∞), N₁ = the number of rates above 1. It is a Lorentz form only if N₁ = 1.*
> *(s is assumed above the essential rate.)*
> *Proof.* g(t) = e^{−2st}Q_t(U(t)u) is strictly increasing, g′ ≥ δe^{−2st}‖U(t)u‖². On an eigenvector of rate s, g would be bounded with g′ bounded below, a contradiction. On the finite-dimensional spectral space of the rates > s, g → 0 for t → −∞, so Q > 0. On the complementary space g → 0 for t → +∞, so Q < 0. So n is the dimension of the first space. ∎

N₁ = 1, 3, 4, 5, 6 for solutions 1 to 5 [NUMERICAL, SPECTRAL_ROUTE 1.3]. **So the route "ω(u,Lu) is a Lorentz form" is excluded for solutions 2 to 5.**

*Numerical values* (`gen.log`, 24 phases). The number of negative directions of F is 0 for K = 1/3; 1 to 2 for solution 1; for the others it is 1 to 2 at a few phases and grows with the resolution at the others (up to 57), because B < x occurs there and F is then negative on narrow perturbations. For no real c is 2(y′−y)²−∂_tF+cF ≥ 0 at any of the 24 phases, for solutions 1, 2, 3, 5, (3,2). So −F is not monotone at any phase tested.

**Second variation of the mass at C.** ∂²[−log(1−2m/r)] = 2∫Bτ²dx−Var_G(Γ) ([BS] (1.3)). It is the energy of the wave minus a variance, as L2 says. Its negative index is 0 for K = 1/3, 0 to 1 for solution 1, 1 to 2 for solutions 2, 3, (3,2), and 1 to 4 for solution 5. So minus this form is Lorentzian at many phases, but not for long periods. It has no evolution law with a sign other than (2.2).

*Difference from THREE_INPUTS Section 1.* There P₁ is F modulo constants, and the test was a bound |∂_tP| ≤ cP for a **positive** form. It cannot be a cone. Here F is tested as an indefinite form, and the axis form of Section 3 is not an energy. The two routes share only the failing term ∂_tF.

### 2.2 Forms ℓ²−γN
Let N(p) = ∫w p²dx, w = w(t,x) > 0. The memory kernel of p is K(x,y) for y < x; K_s is its symmetric part in ⟨,⟩. Integration by parts gives exactly
> (2.3) ½dN/dt = ⟨p,(j+K_s)p⟩, **j = (3/2)aB/x−½+½(w_t−(B−x)w_x)/w** (multiplication).

> (2.4) d/dt ℓ(p) = ⟨p, ℓ̇+L\*ℓ⟩.

Checked against finite differences along the flow (`check2.log`: relative 10⁻⁶ to 10⁻³ in most entries, 1·10⁻² in the worst). K agrees with the full Jacobian to 10⁻⁵ (`check.py`).

**The claim "a rotation contributes nothing": half true.**
- In N only K_s enters. An antisymmetric operator drops out. **But the kernel of the passage is not antisymmetric.** A Volterra kernel K(x,y)1_{y<x} has the symmetric part ½K(max,min), and its diagonal 3(B/x²)[(1+a)θ²−a] enters in full. A negative kernel is harmless in N (K ≡ −1 gives −½(∫p)² ≤ 0). Only the largest eigenvalue of j+K_s matters. So the wrong sign for sign cones is the good sign here.
- In ℓ² the antisymmetric part does enter, through L\*ℓ. For the axis h_x it is replaced by an exact background term (Section 3).

**The candidates of the task for ℓ.**
- *Adjoint mode of the shift: excluded* [PROVED HERE, one line]. ℓ_E∘S = z_Eℓ_E gives ℓ_E(v) = 0 for the leading mode v if λ₁ > 1. So Q(v) < 0, against Theorem 1.
- *Mass response at C, m at 3ρ_c, ∫(1+a)m dy/y, and ∂_xθ as axis:* each fails at several phases, already over a half period (`hmap_*.log`).
- *The amplitude axis* ℓ = ⟨h_x,·⟩ is the only candidate that passes (Sections 3 and 4).

**Comparison with the best possible axis.** In a given norm I take the exact leading left vector as reference; it needs the spectrum. For solution 5 with w = x^{−1}X²/(1+X²) it gives W = 4.5 to 6.1 over 8 phases, and h_x gives 2.5 to 5.9. The cosine between them is 0.93 or more there. I did not run a semidefinite program over all Q: [CC1] 4.6 did it for solution 1, and existence is trivial.

---

## 3. The amplitude axis: an inequality on the background

Let Z = h_x, N = N(Ẑ), a hat = the part orthogonal to V_x, u = Ẑ/N^{1/2}. The amplitude identity of [AC] 2.2 reads for p, up to multiples of V_x:
> (3.1) LZ−Z_t = S, **S = KZ−(B/x²)θ[(1+a)θ²−3a]**.

Let A = j+K_s compressed to V_x^⊥. A and S are functionals of h(t,·) on one outgoing cone (w also contains ρ_c(t)).

> **Theorem 3 [PROVED HERE].** *Let γ(t) ∈ (0,1) be H-periodic, and Q_t(p) = ⟨u,p⟩²−γ⟨p,p⟩ on V_x^⊥. Put*
> (3.2) R = 2(1−γ)(Au)_⊥−Ŝ_⊥/N^{1/2}, D_s = 2γ(s−A_⊥⊥)−γ′ (⊥ = orthogonal to u).
> *Q_t satisfies dQ_t/dt ≥ 2sQ_t+δ⟨p,p⟩ with some s(t) and δ > 0 if and only if, for some s(t), with uniform strictness,*
> (3.3) **D_s > 0 and 2(1−γ)(A_uu−s)−γ′ > ⟨R, D_s^{−1}R⟩.**
> *If (3.3) holds over a half period and the mean of s is above 1, then (1.1) holds for the half-period map with μ = e^{2∫s}. So the background has a real, simple growing mode modulo V, with rate ≥ ⟨s⟩ > 1, and (H1) holds on its orbit as in Section 1.*
> *Proof.* By (2.3), (2.4), and LZ = Z_t+S, d/dt⟨Z,p⟩ = 2⟨AZ,p⟩−⟨S,p⟩. The projection on V_x^⊥ changes Z and p by multiples of V_x, which is an exact solution up to a factor; this gives the same formula with hats. Also ½(log N)′ = A_uu−⟨S,u⟩/N^{1/2}. So d/dt⟨u,p⟩ = A_uu⟨u,p⟩+⟨2(Au)_⊥−Ŝ_⊥/N^{1/2},p⟩. Write p = αu+v. The form dQ/dt−2sQ has the entries 2(1−γ)(A_uu−s)−γ′, R, and D_s. Use the Schur complement. The other statements follow by integration in t and from Theorem 1. ∎

Check of the identity in the proof (`ident.py`): defects ≤ 7·10⁻⁴ for A_uu and 10⁻⁴ to 3·10⁻³ for the vector on most backgrounds (8·10⁻³ and 3·10⁻² in two cases with less regular weights).

Check of the implication (`check4.py`): for the instant solutions of Section 3.2 for 1, 2, 3, and (2,1), the half-period map from `hmap.py` satisfies (1.1) with μ = e^{2∫s}. The smallest eigenvalue is 0.71 to 0.83 in units of μγ. The multiplier has the sign σ_b.

**What enters.** No spectrum, no evolution, no computed mode. The amplification is A_uu against A_⊥⊥; the rotation of the axis is R. The field equation of the background enters through (3.1): for a loop S has the additional term ∂_x of the residual.

### 3.1 The plateau decides the weight
> **Lemma [PROVED HERE].** *On an exact plateau (a = 1, θ = σ = ±1, B = x) the generator acts on p = x^{z−1} as 1+3/(1+z). In L²(x^{a₁}dx), a₁ < 3, on a plateau of infinite logarithmic length, the largest value of A is 1+6/(3−a₁).*
> *Proof.* There V = 2θ is constant, so V_x = 0, and 2σ−3θ+θ³ = 0. So Kp = 3x^{−2}∫₀^xy p dy by the kernel formula [CE] (1.1), with symbol 3/(z+1). The local term is 2aB/x−1 = 1. The critical line is Re z = (1−a₁)/2, and Re 3/(1+z) is largest at Im z = 0. ∎

Computed on solution 5 before the front enters: 3.8 to 3.9, 3.1, 2.6 to 2.7, 2.3, 2.0 to 2.1 for a₁ = 1, 0, −1, −2, −3; the formula gives 4, 3, 2.5, 2.2, 2 (`plateau.log`).
- **Consequence.** The weight x(1−x) of [AC] and ECHOING 9.1 (a₁ = 1) gives 4 on the plateau, above all computed rates λ₁ ≤ 3.37. By D_s > 0 the angle then opens during the whole plateau. This explains why this weight fails for solutions 4 and 5 at some phases (table below), and why the better weights have a₁ < 0.
- **Correction of [PS] Proposition 1 [REFUTED].** It uses σ = 0 on the plateau. But xθ_x = σ−θ, so θ = ±1 constant gives σ = θ. Then c₂ = 0, V_x = 0, and **k̃ = 3 > 0**, not 8w/x−5. On solution 5 k̃ is 2.6 to 3.0 on a plateau of logarithmic length 3.4, where 8w/x−5 goes down to −4.7. So the kernel is positive on an exact plateau. This also removes the support for consequence (ii) there and for the sentence on the plateau in [CX] 3.3. The numerical statements of those reports and Proposition 4 of [PS] do not use it. The kernel is still negative for w near the core.

### 3.2 The instant condition on the solutions [NUMERICAL]
`cone.py`, `search.py`, `fine.py`. For given weight, (3.3) is an equation (log γ)′ = M(t,γ) for the largest γ. I look for a periodic solution of (log γ)′ = M−δ; δ > 0 is a rate margin. Weights: w = x^{a₁}(X²/(1+X²))^{(a₀−a₁)/2}(1−x)^β, X = x/(gρ_c).

| solution | best δ found | weight (a₀, a₁, g, β) | c² = γ over the period | mean of s | λ₁ |
|---|---|---|---|---|---|
| 1 | **+0.30** | 1.6, 1.4, 1.1, 2.3 | 0.17 to 0.54 (at δ = 0.2) | 2.04 | 2.674 |
| 2 (three grids) | **+0.13** | 1.97, −1.15, 0.71, 1.84 | 0.18 to 0.58 | 2.45 | 2.877 |
| (2,1) | closes at δ = 0 | the same | 0.23 to 0.54 | 2.06 | 2.564 |
| 3 (three grids) | **+0.04** | 1.95, −1.4, 0.74, 3.15 | 0.12 to 0.56 | 2.74 | 3.093 |
| 4 | −0.16: does not close | near 2.1, −1.8, 0.72, 3.2 | – | – | 3.213 |
| 5 | −0.31: does not close | near 2.0, −2.4, 0.8, 2.2 | – | – | 3.289 |

- For solution 1 with the two weights of [AC] I get ⟨s⟩ = 1.94 and 2.06; [AC] has 1.93 and 2.05. The codes and variables are independent. The weights for solution 2 also close for solution 1 (⟨s⟩ = 2.17). The weight for solution 3 does not close for 1 and 2. *So no single weight was found for solutions 1 to 3.*
- **Where it fails.** While the zero of θ moves from 1.6ρ_c to the center, the top of A is 8 to 13. When the zero is inside about 1.3ρ_c, M is as low as −6 (solution 3, a weight that fails) and −17 (solution 5), and γ falls faster than it recovers later (`id_3.log`, `id_5.log`). While the zero is outside the core, M is between −0.7 and 0 for solution 3.
- *Status for solutions 4 and 5:* the search is local (Nelder–Mead, some tens of evaluations). A closing weight is **not excluded: OPEN.**
- *Other axes* (∂_xθ, m at C, m at 3ρ_c, the redshift functional ∫(1+a)m dy/y): the best δ is −0.48 or less for solutions 2 and 3. For the last one no family exists even at δ = −4.

> **Proposition 5 [PROVED HERE; the numbers are NUMERICAL].** *If dQ_t/dt ≥ 2sQ_t+δ‖·‖² holds with Lorentz forms for all constant s in an interval, its length is at most λ₁−λ₂. Over a half period, ½log(μ₊/μ₋) ≤ (λ₁−λ₂)H.*
> *Proof.* Theorem 1: e^{2λ₂H} ≤ μ₋ < μ₊ ≤ e^{2λ₁H}. ∎

λ₁−λ₂ = 1.12, 0.90, 0.77, 0.68, 0.61, 0.56 for solutions 2 to 7, and (λ₁−λ₂)H = 4.3, 5.1, 5.8, 6.3, 6.8, 7.3. **So a margin per unit of time falls in the computed range for every choice of Q, and a margin per half period does not have to.** With the formal condition of MODECOUNT (λ = 1+νL/H, ν a zero of J_ν(Z), Z ~ cH) the difference tends to 0 like H^{−2/3} [HEURISTIC].

---

## 4. The condition over a finite time

### 4.1 One half period [NUMERICAL]
> (4.1) Q_{t₀}(Sp) ≥ μQ_{t₀}(p)+m⟨p,p⟩, S = half-period map modulo V.

W = ½log(μ₊/μ₋), the logarithmic half-width of the interval of μ. W > 0 means strictly invariant. Data: 26 to 100 smooth splines, images not projected; increasing their number from 60 to 90 (solution 2) and 70 to 100 (solution 3) changes no printed digit. Data below this resolution are carried by rays; their factor is at most exp∫sup_xj, with mean of sup_xj = 1.47 to 1.98 (`plateau.log`). In the table below μ is restricted to values above the square of this number. So narrow data satisfy (4.1), up to compact terms that the splines resolve.

**One rule, one set of constants** (`rule.py`): weight of item 1 (a₀ = 2, a₁ = −2, g = 1, β = 1), c² = 0.25. Entry: W.

| solution | 1 | 2 | 3 | 4 | 5 | 6 (approx.) | 7 (approx.) | (2,1) | (3,1) | (4,1) | (5,1) | (6,1) | (3,2) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| τ = 0.25 | 2.00 | 3.88 | 4.67 | 5.27 | 5.68 | 5.93 | 6.24 | 4.36 | 4.84 | 5.22 | 5.49 | 5.29 | 9.14 |
| τ = 0.50 | 2.00 | 3.88 | 4.71 | 5.32 | 5.87 | 6.22 | 6.58 | 4.36 | 4.84 | 5.22 | 5.44 | 5.29 | 9.06 |
| τ = 0.75 | 2.00 | 4.00 | 4.75 | 5.43 | 5.93 | 6.30 | 6.76 | 4.33 | 4.84 | 5.22 | 5.49 | 5.29 | 9.14 |
| rate bound, τ = 0.75 | 2.64 | 2.85 | 3.07 | 3.19 | 3.27 | 3.32 | 3.35 | 2.52 | 2.43 | 2.35 | 2.30 | 2.25 | 2.54 |
| λ₁ | 2.674 | 2.877 | 3.093 | 3.213 | 3.289 | 3.344 | 3.371 | 2.564 | 2.451 | 2.372 | 2.315 | 2.274 | 2.558 |

- τ = time after the minimum of ρ_c. At this time the zero of θ is close to the center or has reached it (seen for solutions 3 and 5). For c² = 0.10 to 0.50 all entries are positive at these three times (smallest: 1.74). Second grids of 2, 3, 4, 5 agree to 0.06.
- *Held out:* the weight was chosen from 24 weights on solutions 1 to 5, (3,2), (2,1), (5,1). It was then applied to (3,1), (4,1), (6,1), 6, and 7. The time τ and the common c² were chosen after a look at all of them.
- *All phases* (`phases.py`, 20 to 25 phases). With the best c² at each phase the cone is invariant at **every** phase, for all solutions run, also during the whole passage: smallest W = 1.85, 3.56, 3.88, 4.07, 4.42, 4.33, 4.00 for solutions 1 to 7.
- **Warning.** At the worst phase (front midway to the core) the admissible interval of c² becomes shorter: [0.072,0.133] for solution 5 and [0.081,0.104] for solution 7. It may be empty for longer periods. At τ = 0.25 to 0.75 it does not shrink.
- The image of the cone is much narrower: c² = 0.25 → 0.63 (solution 1), 0.79 to 0.81 (2 to 7), that is, a half angle of 60° → 38° and 26° to 28°.
- Without the quotient the cone holds at all 8 phases tested for solution 2 and at 5 of 8 for solution 1.

**The earlier weights.** With w = x(1−x) and the best c², the cone fails at one of 8 phases of solution 3, two of the four valid phases of solution 4, and four of 8 phases of solution 5 (`hmap_*.log`). The logs `hmap_4` and `hmap_32` used a wrong time division at the odd phases; only the even phases count.

**How special is the axis h_x?** (`generic.py`, `fixed.py`)

| at τ = 0.5 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| share of 200 random axes that pass for some c² | 0.08 | 0.17 | 0.24 | 0.32 | 0.34 | 0.36 | 0.46 |
| the same, axes with \|cos\| < 0.6 to h_x | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| axis (1+X)^{−2}: W at c² = 0.25 | 0.64 | 3.95 | 4.80 | 5.44 | 5.79 | 6.31 | 6.48 |

- At τ = 0.5 the fixed profile (1+X)^{−2} is as good as h_x. It has cosine 0.95 to 0.97 with h_x there (0.88 for solution 1).
- Over all 8 phases, no random axis (12 per solution, 13 backgrounds) and none of the axes 1, (1+X)^{−1}, (1+X)^{−2}, ∂_xθ passes on any of them (weight with β = 0). **Of the axes tested only h_x does.** So h_x is a good axis because it follows the rotation of the solution.

### 4.2 Shorter steps [NUMERICAL]
`chain.py`: the half period is divided into K equal steps, with Q_t of the rule above at the division points and free c²(t). Largest margin δH for which a periodic family exists:

| K | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| solution 1 | 2.98 | 1.58 | 0.64 | 0.41 | 0.41 |
| 2 | 2.28 | −0.30 | −0.53 | 1.11 | 0.64 |
| 3 | 2.05 | 1.81 | 1.11 | −0.77 | −0.30 |
| 4 | 2.28 | 1.34 | 1.34 | −0.53 | −1.23 |
| 5 | 2.28 | 1.11 | 1.11 | −0.53 | −2.17 |
| (3,2) | 2.75 | 3.69 | 3.69 | 3.22 | 1.34 |
| (5,1) | 1.34 | 1.81 | 1.58 | 0.64 | 0.17 |

For solutions 3 to 5 this family works for steps of 1.4 to 2.3 units of −log r_C, and fails for steps of 0.6 to 1.2 with this weight. So the passage through the core must be treated as one operator over a time of order 1.5, not instant by instant, unless a better weight is found. The same time scale appears in FRONT_PASSAGE Section 5. The value is not monotone in K, because the forms at the division points are prescribed.

### 4.3 Narrow perturbations (FRONT_PASSAGE Theorem A)
> **Proposition 6 [PROVED HERE].** *Let p_ε = εη^{−1}χ((x−y)/η), y ∈ (0,1): τ has a jump of height ε and width η. If p₀+p_ε ∈ {Q ≥ 0}, then ε² ≤ C(p₀)η. So for fixed ε and η → 0 these data are not in the cone. If exp∫j dt along the ray is below √μ, their contribution to Q(Sp)−μQ(p) is positive for small η.*
> *Proof.* ⟨p_ε,p_ε⟩ ~ w(y)ε²/η, while ℓ(p_ε) = O(ε). The image of the peak is a peak of N-norm multiplied by exp 2∫j, plus terms O(ε) by compactness of K. ∎

The cone of FRONT_PASSAGE contains ψ₀+g for every width, and there the *sign* of the carried peak matters. Here only its squared size enters, with the wrong-sign factor squared too. A cone in sup|τ| also survives, by a bound on both sides; the quadratic cone needs no such pointwise bound, and it admits jumps of height O(η^{1/2}).

---

## 5. The old obstructions

> **Theorem 2 [PROVED HERE].**
> *(i) S and −S preserve the same quadratic cones, and Theorem 1 does not use the sign of z₁. So [PS] Proposition 4 (i), which needs K ∩ (−K) = 0, does not apply to {Q ≥ 0}.*
> *(ii) Let the background have h(t+H) = σ_bh(t)+const, and let the cones of Q_t with ℓ_t = ⟨h_x,·⟩ be strictly invariant in continuous time, as in Theorem 3. Then sign z₁ = σ_b. For zero drift the multiplier must be negative.*
> *(iii) The conditions (1.1) and (3.3) contain no condition on the sign or the argument of the diagonal of the kernel. A background can satisfy them although θ has a zero and the diagonal winds as in [CX] Theorem 3.*
> *Proof.* (i) Q(−p) = Q(p). (ii) On {Q_t ≥ 0}∖0, ℓ_t(p) ≠ 0. So ℓ_t(U(t,0)p) keeps its sign for p in the cone. All coefficients are even in h, so Q_{t+H} = Q_t and ℓ_{t+H} = σ_bℓ_t. For the leading vector ℓ_H(z₁v) = σ_bz₁ℓ₀(v) has the sign of ℓ₀(v). (iii) N contains only K_s, and (3.3) contains only upper bounds of A and the vector R. Solutions 1, 2, and 3 satisfy (3.3) numerically; for solutions 2 and 3 the winding is −2π by [CX]. The implication "winding ⇒ no cone" in [CX] is for kernels in a sector, that is, for complexified sign cones. ∎

(ii) agrees with the computed signs: the multiplier of δh is −100.15, −6.44·10⁴, −4.03·10⁷, −2.97·10¹⁰, −2.22·10¹³ for solutions 1 to 5, and positive for the drift solutions. [PS] Section 7 asks for a cone field with K(t+H) = −K(t) that does not use the computed mode. **The half {Q_t ≥ 0, ⟨h_x,p⟩ > 0} is of this type.**

**What replaces them.**

| new condition | status |
|---|---|
| exactly one multiplier above the rate s of the form (Proposition 4) | holds for λ₂ < s < λ₁. It excludes every form tied to s = 1 for solutions 2 to 5 |
| real leading multiplier | needed. It is a conclusion if (3.3) holds |
| the angle must recover after the zero of θ has passed the core | the obstruction of the instant form for solutions 4 and 5, in the family searched |
| margin per unit of time ≤ λ₁−λ₂ | falls with the period |

**Comparison with the failed routes.** One-sided cones, complexified cones, and P−Q fail by a sign on the real path. The pointwise two-sided cones of [CT] and CENTER_TOOLS have the correct type, and lose cancellations through absolute values. (3.3) keeps them: it uses eigenvalues of a symmetric operator and not absolute values of kernels.

---

## 6. Controls [NUMERICAL]
`noq_*.log`, `ph_k13.log`, `fd.log`; the form of item 1 with the best c², 8 phases.

| control | outcome | correct? |
|---|---|---|
| **K = 1/3**, no quotient | invariant with W = 1.49, rate bound 0.97. E_tr is in the cone (cos² = 0.75 with the axis, c² down to 0.05). Leading rate 1.000 | yes: "contains E_tr, rate at most 1" |
| **K = 1/3**, modulo E_tr | not invariant for any c². The leading multipliers are a complex pair, 0.099 ± 0.099i | yes |
| **loop with both labels below 1** ([CE]) | leading pair −3.62 ± 3.41i; not invariant at any phase | yes. By Theorem 1 no Lorentz cone at all exists there |
| 0.8·(solution 1) | leading pair 0.66 ± 1.62i, no cone | yes |
| 0.5·(solution 1) | leading multiplier real, rate −0.94; the formula fails at all phases | consistent. Some other Q exists |
| **loop3 of DOMINATION**, label of the center | leading multipliers 84.7 and 8.7, real, rates 2.58 and 1.26. **The formula fails at 7 of 8 phases** | informative: a gap as large as that of solution 2 is not sufficient. The axis h_x works for solutions of the field equation; compare the additional term in (3.1) |
| **28 systems of dimension 4** | no radial variable, so h_x and w are not defined. No leading complex pair. The leading multiplier is the shift, rate below 1; modulo the shift all rates are ≤ 0.037 (repeated) | the growth hypothesis fails for every Q |

---

## 7. What a proof needs

> **Conditional statement [PROVED HERE as an implication; hypotheses OPEN].** *Let every zero-drift echoing solution with H ≥ H₀ satisfy (4.1) at one phase with the rule of item 1, c² = 0.25, and some μ > e^{2(1+ε)H}. Then each has a real simple growing mode modulo V of rate ≥ 1+ε, and (H1) holds on its orbit.*

1. *For one solution:* an enclosure of the background and of S on about 60 to 100 data, and the ray bound for the rest. REVIEW_CONE 6.2 shows that a resolvent bound does the same with a larger budget. So for one solution the cone is not the best tool.
2. *For a family:* the passage of the zero through the core as one operator in x/ρ_c over a time of about 1.5 (by CENTER_TOOLS Proposition 1 this problem does not contain ρ_c), and the plateau, where the operator is explicit (Section 3.1). (4.1) then becomes one inequality between two limit objects. The convergence of the core background is OPEN (CENTER_TOOLS 8).
3. *For the instant form:* a weight for which (3.3) closes for solutions 4 and 5. The plateau value 1+6/(3−a₁) suggests a₁ ≤ −2. The Riccati form (3.3) could also be used to construct the weight from the background in place of a power.
4. *Existence* of the solutions is a hypothesis for all but solution 1.
5. "Untrapped" does not enter. As for the other cones, it can only enter through "E_tr is not in the cone".

---

## 8. Weak points and search record

1. No second reader. Check first: the use of V_x^⊥ in Theorem 3, Theorem 1 (the bound on N), and the passage from W to the norm of (H1).
2. Q was found by a search. 24 weights, one axis from [AC], and constants chosen on the same solutions, except for five held-out ones. Solutions 6 and 7 are approximate.
3. For long periods (4.1) is a weak test: the gap e^{(λ₁−λ₂)H} grows, and more and more axes pass. The statement does not explain the mode.
4. The rough data are bounded by exp∫sup_xj and not included in the matrix. The compactness argument is short.
5. The instant condition is sampled at 80 to 600 times per half period with first-order steps for γ. The value δ = 0.04 for solution 3 is small. It closes at δ = 0 on three grids.
6. The searches for solutions 4 and 5 were short and local. "Does not close" means "in the family searched".
7. Two errors were found and corrected during the run: a sign at the end of the half period in the time derivative of ℓ (found by `check2.py`), and a wrong inertia count in M (found by `check3.py`). An early fast search used an unbounded bracket; its log was deleted. All tables use the corrected scripts. `sup_x j` in `rule.py` uses every second time step.
8. `controls_fd.py` repeats existing rates only.

**Prior work** (2027-01-01).
- *In this project:* CONE_SEARCH 4 (quadratic cone with V at one radius), STRUCTURAL_CONE (axis h, weight (1−x)ω, map form at 36 phases of solution 1, refutation of the instant form for that weight; 6.3 excludes ω(u,Su)), AMPLITUDE_CONE 5.4 (instant form for solution 1 with phase-dependent c), ECHOING 9.1 (map form with x(1−x)). The task text does not mention these. Theorem 3 is their equation (2.1) with a Schur complement and a moving weight.
- *Opened:* the texts of Section 1; Liverani's lecture notes (Theorem of Wojtkowski for two-sided cones on surfaces, page extraction). arXiv:2012.03821 (headings and abstract only; squeezing in quadratic cone fields, cocycles in Banach spaces). arXiv:2005.02745, Theorem 1.1 (Pontryagin–Krein: invariant maximal nonpositive subspace for J-dissipative operators with compact corner). It gives an invariant subspace and no gap, so it is not used.
- *Searches:* five web searches; arXiv interface, six valid queries ("critical collapse" with "quadratic form": 0; "Pontryagin space" with instability: 1, on KdV pulses; with "self-similar": 0; "quadratic cone" with cocycles: 1; "plus-operators": 13, those listed unrelated; "indefinite metric" with wave and stability: 0). GitHub: 0. Zenodo: 7 records, those listed are computer-assisted mode counts for solution 1 and related work, by title only. INSPIRE: 0.
- I found no use of Lorentz cones or Pontryagin spaces for the linear stability of self-similar or periodic solutions of the Einstein equations outside this project. The search is limited, and **no novelty is claimed**. The method is standard.
- No copy of a paper is stored.

## 9. Files (`quadratic_cones/`; run inside with `../.venv/bin/python`)
`forms.py` (backgrounds, K, weights), `cone.py`, `search.py`, `fine.py`, `fine3.py`, `ident.py` (instant condition), `hmap.py`, `phases.py`, `rule.py`, `fixed.py`, `generic.py`, `chain.py` (finite time), `gen.py`, `gen2.py` (symplectic and mass forms), `plateau.py`, `controls_fd.py`, `check.py`, `check2.py`, `check3.py`, `check4.py`, `table.py`, `run_*.sh`. `state.py` is a copy from `positive_split/`. Backgrounds are read from `cone_long_period/st/`, `center_tools/st/`, `domination/data/`, `cone_from_equation/data/`. `logs/`: same names.
