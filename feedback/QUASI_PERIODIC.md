# Can a collapse be quasi-periodic or chaotic? Limit sets of the rescaled flow other than echoing solutions (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. The limit set of a collapse in the rescaled flow need not be a periodic (echoing) solution. Nothing is known about which limit sets exist. If only fixed points and periodic orbits (and connections between them) can occur, the stability statement reduces to the echoing solutions; if quasi-periodic or chaotic limit sets exist, the reviewed criteria for general limit sets are needed in full.

**Result.**
1. **No quasi-periodic or chaotic limit set of smooth solutions was found, and none is excluded.** The question stays OPEN.
2. *Structure.* The rescaled flow is dissipative. It obeys a conformally symplectic law only up to a flux through the past cone, and this flux never vanishes identically (PROVED HERE). No KAM theorem found applies.
3. *The drift solutions (p,q) are not resonances.* The drift of φ is a translation in ℝ and not an angle. The labels do not behave like rotation numbers: the drift per period is not a function of p/q, and it is not ordered (REFUTED as a picture, NUMERICAL). They do not accumulate at a compact limit set in the computed range.
4. *Exact position of the question.* Without smoothness at the past cone, quasi-periodic interiors exist (theorem in UNIFORM 2.3). So only smoothness at the past cone can exclude them.
5. *Numerical search.* Newton iteration for a two-torus found none (17 starts between stored solutions; the one start that converged fell back to solution (2,1)). Evolution inside the threshold set from solutions 2 and 3 and from random data was followed for 12 to 34 units of −log r. **It ended at solution 1 in 58 of the 61 runs that started**; the other three are unresolved.
6. *Reduction.* Theorem R names three hypotheses under which only echoing solutions matter. The hypothesis on cycles is supported for solutions 1, 2, and 3: both solutions that leave along the leading direction end in dispersal or in collapse (NUMERICAL).
7. *By-product.* Solution 5 has N = 9 on two grids (it was "8 or 9"), in agreement with 2n−1 (NUMERICAL).

**Implication:** general arguments (KAM, symplectic structure, analyticity, finite dimension, Poincaré–Bendixson theorems) neither produce nor exclude a non-repeating limit set. Chaos in the threshold set has published numerical support in one related model (vacuum in 4+1 dimensions), and chaotic self-similar solutions are reported in a second one (sigma model). So an exclusion must use the scalar field equation. The criteria for general limit sets remain necessary for a proof.
**Verdict: neutral for both conjectures. Good for the working picture (all computed evolutions end at an echoing solution). Bad for the hope that a general theorem removes the other limit sets.**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed; inputs named), **CITED** (text opened, identifier given), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `quasi_periodic/`.
[OP] OPEN_PROBLEM, [TT] TOPOLOGICAL_TOOLS, [RT] its review, [D] DOMINATION, [RD] its review, [EE] EXIT_ECHO, [GB] GROWTH_B, [RS] ROUND_SMOOTH, [CLP] CONE_LONG_PERIOD, [ZN] ZERO_NUMBER, [Uni] UNIFORM, [Ly] LYAPUNOV.

*Class 𝒮.* Compact sets of states, invariant under the rescaled flow, whose members are smooth solutions for all earlier times, with regular centers, uniform gap 1−κ > 0, no flat member, untrapped exteriors, and remaining lifetime 1 (singular time normalized).

---

## 1. Structure of the rescaled flow

Notation of [OP] Section 3: ψ = δh, ψ̄ = δφ = mean of ψ over (0,x), y = ψ̄(1) = δφ_C, ω(ψ₁,ψ₂) = ∫₀¹x²(ψ̄₁∂_xψ̄₂−ψ̄₂∂_xψ̄₁)dx, S = linearized evolution on 0 ≤ x ≤ 1.

> **Proposition 1 [PROVED HERE; input L1].**
> *(i) ω has constant coefficients in the variable φ. So it is a closed (even exact) two-form on the space of states h, constants included. It is weakly nondegenerate.*
> *(ii) S_T\*ω = e^{2T}ω − ∫₀^Te^{2(T−s)}(y₁y₂′−y₂y₁′)ds. The second term is not zero for all pairs. So the flow on the ball inside C is not conformally symplectic. It is conformally symplectic with a boundary flux.*
> *(iii) ω does not descend to states modulo constants, on which the rescaled flow is autonomous and echoing solutions with drift are periodic.*
> *(iv) S_T is not injective, and each compact invariant set in the class has finite box dimension.*
>
> *Proof.* (i) ω is a bilinear form in ψ̄ with coefficients that do not depend on the state. If ω(·,ψ₂) = 0, integration by parts gives 2x²ψ̄₂′+2xψ̄₂ = 0, so ψ̄₂ = c/x, which is not regular unless c = 0. (ii) is L1, integrated. For ψ₁ = 1 we have y₁ = 1 and y₁′ = 0, so the flux is y₂′ = −δζ. A narrow perturbation next to C has δζ ≠ 0 ([D] Proposition 1). (iii) ω(1,ψ) = y−2∫₀¹xψ̄dx, which is not zero for all ψ. (iv) [D] 3.4, from NO_MODE Proposition 1; [RS] Theorem 5, step 5. ∎

**Answer.** The system is a semiflow that loses information through the center and through C. "Dissipative" is the correct word for the dynamics on limit sets: the essential rate of S is negative in C^j for large j. The law c = 2 is a law with flux and not a symplectic structure on the reduced space.

**The pairing λ ↔ 2−λ is not visible in the smooth spectrum [NUMERICAL]** (`spec.py`, two grids). Solution 1 has the rates 2.674, 0.614 (shift), 0, −0.895, −1.738. The partners of the first three would be −0.674, 1.386, and 2. None of them is in the list. For solution 2 the partners −0.877, 0.239, 0.887, 1.661 are also absent. The reason is known: the partner functions are not smooth at C (FLOQUET_COUNT 3.3.6; BRIDGE 2.2 for the shift).

> **Proposition 2 (the symplectic law on a torus) [PROVED HERE].** *Let 𝕋 be a C² invariant two-torus with linear flow θ′ = (ω₁,ω₂), ω₁/ω₂ irrational. Let w = ω(∂₁,∂₂) on 𝕋. Then w is determined by φ_C on 𝕋, and its mean is 0. So the law c = 2 gives no contradiction and no condition on the frequencies.*
> *Proof.* L1 gives (ω₁∂₁+ω₂∂₂)w = 2w−F, F = φ₁Dφ₂−φ₂Dφ₁, φ_i = ∂_iφ_C, D = ω₁∂₁+ω₂∂₂. The bounded solution is unique. The means of φ₁∂₁φ₂, φ₂∂₁φ₁, φ₁∂₂φ₂, φ₂∂₂φ₁ over 𝕋 reduce by integration by parts to ±½ the mean of ∂₂(φ₁²) and ∂₁(φ₂²), which are 0. So ⟨F⟩ = 0 and ⟨w⟩ = 0. A linear drift c·θ in φ_C adds constants to φ_i and changes nothing. ∎

### KAM theorems and their hypotheses

| theorem | hypotheses | status here |
|---|---|---|
| Calleja, Celletti, de la Llave, *Whiskered KAM tori of conformally symplectic systems*, arXiv:1901.06059, Theorem 4.2 [CITED] | finite dimension 2n; **diffeomorphisms** f_μ with f_μ\*Ω = λΩ, 0 < λ < 1; a **family** with drift parameter μ ∈ ℝ^d; Diophantine frequency; real analytic; approximate solution with splitting; center bundle of dimension 2d; nondegeneracy | fails: infinite dimension, not invertible, flux (Proposition 1 (ii)), no parameter. "The existence of invariant tori in conformally symplectic systems needs an adjustment of parameters" (introduction). Also the factor here is above 1 |
| de la Llave, Sire, arXiv:1602.03775 [CITED, definitions of Section 3 read through a page extraction; the main theorem was not in the part read] | Hamiltonian PDE; exact, nondegenerate form Ω and a Hamiltonian; analytic nonlinearity from X to Y; Diophantine; trichotomy with center of dimension 2ℓ; twist. Their Remark 3.9: the splitting results "apply also to dissipative equations", but the Hamiltonian structure is used for the center direction | fails: no Hamiltonian flow on states modulo constants. In the smooth space no center partner exists |
| Kuksin, Wayne, Bourgain, Craig–Wayne [**not opened**] | Hamiltonian PDE near an elliptic equilibrium, discrete imaginary spectrum | fails: no such equilibrium; the spectrum has positive and negative real parts |
| reversible KAM [**not opened**] | an involution that reverses time | fails: time reversal exchanges ingoing and outgoing cones, so it is not a map of the state space. The spectrum of solution 1 is not symmetric under λ → −λ |
| persistence of normally hyperbolic tori [**not opened**, see [RT] Section 8] | a torus is given | gives persistence of the surface and not of the linear flow on it |

**What a KAM theorem would give if one applied.** A torus of dimension d would exist only for special values of d parameters. The model has none (Section 2). So for this single equation a KAM theorem of the conformally symplectic type predicts no torus.

**In a dissipative system a quasi-periodic torus is not robust [HEURISTIC for one given equation].** On a normally hyperbolic invariant two-torus without fixed points the flow is a circle map with suspension. By Peixoto's theorem [known through search summaries] flows with finitely many hyperbolic periodic orbits are open and dense. So even if an invariant torus surface exists, one expects echoing solutions on it. Quasi-periodic flow on it has positive measure in families, but not for one equation without parameters. A compact symmetry group would force quasi-periodic motion. The real scalar field has only ℝ (translation) and the sign. For fields with a compact symmetry the effect is known: RELATIVE_PHASE 0.7 has quasi-periodic fields with an exactly periodic metric.

---

## 2. The drift solutions

### 2.1 The drift is not a second frequency
> **Proposition 3 [PROVED HERE].** *Let Z be an echoing solution with drift c₀ ≠ 0. On states modulo constants its orbit is one circle. On states with constants its orbit is a line and not a dense curve on a torus. If c₀/P varied in a family, no rational value of anything would be distinguished.*
> *Proof.* The symmetry group φ → φ+c is ℝ. It has no compact quotient that the equations select. ∎

One 2026 text uses the word "quasi-periodicity" for this drift: ψ(τ,x) = nτ+ψ_periodic, "n ∈ ℝ that can be interpreted as a winding number if the τ-direction is compactified" (arXiv:2602.10185, Section 3.3 [CITED]). That is a relative periodic orbit in our terms. It is not a two-frequency solution. The authors set n = 0.

### 2.2 No one-parameter family in the model
> **Proposition 4 [PROVED HERE; input [EE] Theorem 3 and its estimates (a), (b)].** *Let γ be an echoing orbit without neutral physical mode, singular time normalized. There is ε > 0 such that γ is the only compact invariant set of the ε-tube of γ in C^k.*
> *Proof.* Use the return map 𝒫 of [EE] 2.4 with fixed point z₀. Let S be compact, invariant, in the tube, z ∈ S. Choose z_{−n} ∈ S with 𝒫ⁿz_{−n} = z. All forward orbits stay in the tube, so (2.5) there bounds the unstable part of D = z_{−n}−z₀ by Lε‖D‖. So D is dominated by the decaying part, and (a), (b) give ‖z−z₀‖ ≤ Ce^{−νn}‖z_{−n}−z₀‖ ≤ Cεe^{−νn}. Let n → ∞. ∎

- So **no torus, and no family of periodic solutions, lies near any stored solution**. The drift c₀, κ, and P are determined by the solution. They are not parameters.
- K = k² is a parameter of self-similar interiors, but smoothness at C selects isolated values. In the rough class it is a true one-parameter family of fixed points.
- Families need a change of the equation: the dimension D (arXiv:2602.10185 constructs such a family from solution 1 [CITED]), or the coupling of a sigma model. In such a family a two-torus is born where a complex pair of rates crosses 0. In four dimensions no stored solution has a complex pair near rate 0 that agrees on two grids [NUMERICAL]. At large D growing complex pairs exist (repository, cited in MODECOUNT 2.6). So a crossing at some D is possible [OPEN, not computed].

### 2.3 Table [NUMERICAL; [CLP] states B, `refs.py`, `spec.py`]

| (p,q) | q/p | P | \|c₀\| | \|c₀\|/P | κ | rise; fall of φ_c | N |
|---|---|---|---|---|---|---|---|
| (1,1), (2,2), (3,3), (4,4), (5,5) | 1 | 3.445, 7.696, 11.325, 15.011, 18.684 | 0 | 0 | 0.386, 0.661, 0.768, 0.825, 0.859 | equal: 4.374, 8.207, 11.779, 15.381, 18.934 | 1, 3, 5, 7, **9** |
| (3,2) | 0.667 | 9.2289 | 4.8114 | **0.5213** | 0.7304 | 11.027; 6.216 | 4 |
| (2,1) | 0.5 | 3.9404 | 2.0236 | **0.5136** | 0.5497 | 5.681; 3.658 | 2 |
| (3,1) | 0.333 | 4.5814 | 3.1847 | 0.6951 | 0.6815 | 6.629; 3.444 | 3 |
| (4,1) | 0.25 | 5.1534 | 4.0314 | 0.7823 | 0.7577 | 7.371; 3.340 | 4 |
| (5,1) | 0.2 | 5.6521 | 4.7041 | 0.8323 | 0.8056 | 7.981; 3.277 | 5 |
| (6,1) | 0.167 | 6.087 | 5.260 | 0.864 | 0.838 | 8.496; 3.236 | 6 |
| (1,0), (2,0), (3,0) (self-similar) | 0 | – | – | 0.577, 0.759, 0.835 | 0.333, 0.576, 0.697 | – | 0, 1, 2 |

**Tests of the resonance picture.**
1. *The ratio q/p does not determine the solution or its drift.* Five solutions have q/p = 1, with five values of κ. Three have q/p = 0, with three drifts. In a family of resonances the ratio determines the frequency ratio.
2. *No order.* A rotation number is monotone along a family. The drift per unit time goes 0, 0.521, 0.514, 0.695 for q/p = 1, 0.667, 0.5, 0.333. The step from 0.667 to 0.5 has the wrong sign. It is resolved: two grids agree to 5·10⁻⁵.
3. *No Farey addition.* The mediant of (2,1) and (1,1) is (3,2). In a resonance family the periods add approximately: 3.940+3.445 = 7.386 against 9.229. For (1,1)+(1,1) = (2,2): 6.891 against 7.696. FAMILY_STRUCTURE 2.5 (another run) reports the same failure independently.
4. *Number of laps.* A resonance p/q closes after several turns. Every stored solution has exactly one maximum and one minimum of φ_c per period. So all are one-lap orbits, that is, fixed points of the return map to {φ_c at a maximum}. This is rotation number 0 for all.

**So the picture "(p,q) = phase-locked states of two frequencies" is REFUTED for the stored solutions.** The labels count the size of the pieces and not the number of turns.

### 2.4 Accumulation
- Along (n,n) and along (n,1) κ increases toward 1, and N increases. (n,0) has the same behavior. The gap 1−κ tends to 0, so a limit is outside 𝒮. FAMILY_STRUCTURE describes the limit of (n,n) as a slow motion through self-similar states with k > 1 on the scale of the period. It is not a compact limit set with irrational rotation [NUMERICAL trend].
- > **Proposition 5 [PROVED HERE; input Proposition 4].** *Suppose that infinitely many different echoing solutions have uniform C^m bounds, a uniform gap, regular centers, and untrapped exteriors. Then 𝒮 contains a set that is not one echoing orbit without neutral mode.*
 > *Proof.* The orbits lie in one compact set of states, so a subsequence converges in the Hausdorff distance to a compact invariant set S. If S were one orbit γ without neutral mode, the orbits would finally lie in its tube, so they would be equal to γ by Proposition 4. ∎
- *Use.* An infinite number of echoing solutions with bounded κ and bounded derivatives would prove that other limit sets exist. The stored list gives no such sequence.

### 2.5 The drift solutions are not in the relevant class
All drift solutions tested for it have trapped exteriors: (2,1), (3,1), (4,1), (3,2) with a trapped sphere found; (5,1), (6,1) with a computation that ends as in the trapped cases ([OP] Section 4) [NUMERICAL]. **So they cannot belong to a limit set in 𝒮.** For the stability statement only solutions such as (n,n) matter.

---

## 3. Newton iteration for a two-torus

**Method** (`tori.py`). Unknown: X(θ_j,s_i), 9 angles, 6 sections, 111 nodes in x, the return time P, and the rotation ρ. Equation: Φ_P(X(θ,0)) = X(θ+ρ,0) modulo constants. The flow is Radau collocation with exact derivative. Two phase conditions. The step is damped so that the residual falls. A second mode of the program looks for periodic orbits with 2 or 3 laps, which are the rational approximants of a torus.

**Positive controls.**
- The same code finds the known two-torus of two weakly coupled van der Pol oscillators, from a near start (8 steps) and from a start with 60 % error (21 steps). Residual 3·10⁻¹¹; the rotation number agrees with direct integration to 4·10⁻⁵ (`control.py`).
- One lap from (2,1) returns (2,1) with residual 10⁻¹⁴.

**Starts.** Interpolations between two stored solutions with matched phase.

| starts | number | outcome |
|---|---|---|
| torus, A and B from {(2,1), (3,1), (4,1), (5,1), (3,2), 1}, ρ = 0.618, weight of B up to 1 or up to 0.2 | 17 | **1 converges, to a periodic orbit:** (2,1)–(3,1) with weight 0.2 has residual 4·10⁻⁶, P = 3.9406. All nine angles lie on the orbit of (2,1) to 10⁻³ (`dist.py`), so it is not a torus. 8 end without convergence (residual 0.3 to 0.8, or the flow stops). 8 were stopped by me before the end for lack of computing time (residual 0.09 to 0.95) |
| 2 or 3 laps, pairs A,B and triples A,A,B | 30 | **2 converge, both to known solutions run through three times:** (2,1) with total period 3 × 3.9406 and (3,1) with 3 × 4.5791 (`refine.py`). 28 do not converge (residual 0.02 to 2, or the flow stops) |

- No residual on two resolutions is reported for a torus, because none was found. The three-lap state was repeated on a finer grid (155 nodes, 5 stages) and stayed three times (2,1).
- Planned and not run: ρ = 0.382, further lap starts with solution 1 and (3,2) (`battery.sh`).

**Why the search can fail.**
1. By Proposition 4 there is no torus near a stored solution. So each start is far from any possible solution. Newton iteration is a local method.
2. Two unknowns (P, ρ) and two phase conditions leave a square system. For a dissipative system with a robust torus surface the rotation number is an output, and for most equations it is rational. Then the iteration with a smooth torus does not converge quadratically.
3. The search covers one lap per turn in θ and 9 angles. It is no evidence against tori of other shapes.

---

## 4. Evolution inside the threshold set

**Method** (`edge.py`). The flow in the frame of an ingoing ray 10 % outside C. A one-parameter family of data x(1+p) is bisected between dispersal (max a < 0.03) and collapse (max a > 6). Before the resolution limit is reached, the common state is cut at the new past cone, interpolated, and bisected again. So the threshold orbit is followed for 25 to 34 units of −log r in most runs. One bisection in double precision allows about 13. The orbit is identified by the swings of φ_c between extrema. These do not depend on any frame: 4.374 for solution 1, 8.207 for 2, 11.779 for 3.

*Control:* from solution 1 itself the run gives 14 swings, all 4.373 or 4.374.

| start | runs | end at solution 1 | first swing | length in −log r | rest |
|---|---|---|---|---|---|
| solution 2 + 10⁻³·(cos α v₂+sin α v₃), 12 values of α, 2 phases | 24 | **24** | 6.46 to 8.20 | 25 to 34 | – |
| solution 3 + 2·10⁻³·(random unit combination of v₂ to v₅), 3 phases | 14 | **11** (one of them reached only 4.36) | 4.5 to 9.9 | 11 to 32 | 3 unresolved: the outer ray falls inside C for all domain sizes tried |
| random packets on a cone | 23 (+1 without a threshold in the range of amplitudes) | **23** | 0.01 to 3.9 | 27 to 31 | – |

v_k = k-th growing mode. After the first two to four swings each orbit has swings 4.373 or 4.374 until its end. Typical: 8.187, 5.675, 4.178, 4.410, 4.366, 4.375, 4.373, ….

- *Meaning.* Within these runs solution 1 attracts the threshold set. **Connections 2 → 1 and 3 → 1 exist [NUMERICAL].** No bounded orbit other than an approach to solution 1 was seen.
- *What it does not show.* The method sees sets that attract inside the threshold set (one growing direction). It does not see sets with two or more growing directions, such as a torus or a horseshoe near solution 2. I know of no published threshold evolution of this model with another limit, but I made no systematic search for this point.

### 4.1 The two leading branches [NUMERICAL] (`branch.py`)
Start: solution n plus or minus e times its leading mode, four phases, no tuning, domains 10 % and 35 % outside C.

| solution | e | +e | −e |
|---|---|---|---|
| 1 | 0.1, 0.03, 0.01, 0.003 | collapse, all phases | dispersal, all phases |
| 2 | 0.1, 0.03, 0.01, 0.003 | collapse, all phases | dispersal, all phases |
| 3 | 0.1, 0.03, 0.01 (10 % only) | collapse, all phases | dispersal, all phases |

**So no orbit in 𝒮 leaves solution 1, 2, or 3 along the leading direction**, given these data. For solution 1 this is everything that leaves it.

---

## 5. Obstructions

### 5.1 What excludes a quasi-periodic limit set?

| argument | result | mark |
|---|---|---|
| general facts on limit sets (a_C has mean below 1; no flat or self-similar member; a_C returns to a fixed size) | all are averages or recurrence statements. A quasi-periodic solution satisfies them | no obstruction found |
| symplectic law | Proposition 2: consistent | PROVED HERE |
| interior equation with regular center, without smoothness at C | **quasi-periodic interiors exist.** For small ε and f = cos t+cos √2t there is a weak interior with central field εf(t) ([Uni] 2.3, PROVED there). The whole closure of f gives an invariant two-torus of weak states. For rough interiors the flow contains a full shift ([Ly] Theorem 3) | project theorem, [C] |
| smoothness at C | gives finite dimension of the limit set. This does not exclude tori or chaos | [RS] Theorem 5 |
| analogy with other models | see 5.4: chaos in the threshold set is reported | CITED |

**So smoothness at C is the only known property that can exclude quasi-periodic interiors, and how it could do so is OPEN.** Each smooth solution satisfies conditions at C of every order above κ/(1−κ). For a periodic solution these conditions leave isolated solutions. For a function of two angles nobody has counted them.

### 5.2 Dimension
Rates on two grids [NUMERICAL, `logs/spec.log`]; for solutions 1, 2, 3, (2,1), and (3,1) one or two more grids (`logs/spec_alt.log`). The constant of φ and the phase have rate 0 and are not listed. Rates below the list depend on the grid.

| solution | growing physical rates | shift | next rates below 0 (two grids) | growing rates without the leading one, plus the phase |
|---|---|---|---|---|
| 1 | 2.674 | 0.614 | −0.895, −1.738, −2.53 (four grids) | 1 |
| 2 | 2.877, 1.761, 1.113 | 0.339 | −0.714, −0.791 (three grids) | 3 |
| 3 | 3.092, 2.191, 1.679, 1.128, 0.713 | 0.232 | near −0.43, not resolved | 5 |
| 4 | 3.213, 2.442, 2.014, 1.558, 1.204, 0.828, 0.528 | 0.176 | −0.19 | 7 |
| 5 | 3.289, 2.610, 2.236, 1.841, 1.532, 1.208, 0.940, 0.653, 0.418 | 0.141 | not resolved | 9 |
| (2,1) | 2.564, 0.746 | 0.450 | −1.138, −1.18 | 2 |
| (3,1) | 2.451, 1.054, 0.558 | 0.319 | −0.491 | 3 |
| (4,1) | 2.372, 1.219, 0.735, 0.429 | 0.242 | −0.34 to −0.38 | 4 |
| (5,1) | 2.315, 1.311, 0.872, 0.562, 0.349 | 0.194 | −0.24 to −0.25 | 5 |
| (3,2) | 2.557, 1.474, 1.183, 0.554 | 0.270 | not resolved | 4 |

- *Essential rate.* In C^j it is κ−j(1−κ) (R1 Section 1). It tends to −∞ with j. So there is no fixed "essential radius" for smooth solutions, and the number of rates above a level −ν is finite for each ν. For solution 1 in C³ the essential rate is −1.46, and four rates lie above it (with the shift). For solution 2 in C⁵ it is −1.03, and seven lie above it.
- *Lyapunov dimension of single orbits* (sum of the rates changes sign), physical rates only: 4.0 for solution 1, 9.1 to 9.8 for solution 2, 5.6 for (2,1). Without the leading rate: 1.0, 6.0 to 6.6, 2.7. These numbers are upper bounds for a set only if the same sums hold on the whole set. That is not known [HEURISTIC].
- **Threshold dynamics near solution 1 has dimension one:** the phase, and then a gap to −0.895. **Near solution 2 it has at least dimension three.**

### 5.3 Theorems of Poincaré–Bendixson type

| theorem | hypotheses | status here |
|---|---|---|
| Anikushin, arXiv:2001.08627, Theorem 1.1 (unifies R. A. Smith) [CITED] | a quadratic form with 2 negative directions, a squeezing inequality for **all pairs** of states, ϕ_t **compact** for some t, a smoothing estimate. Conclusion: a limit set is a stationary point, a periodic orbit, or stationary points with connections | **fails, and cannot hold on a set that contains solution 2.** The form forces at most 2 directions with rate above −ν. Solution 2 has 3 growing ones and the phase; without the leading rate still 3. Compactness fails too (transport) |
| Fiedler–Mallet-Paret 1989 [stated in arXiv:1005.3186, Theorem 1.1, read through a page extraction; original not opened] | u_t = u_xx+f(x,u,u_x) on the circle; zero number of differences does not increase | **fails:** the sign-change count increases for all 21 variables tested, and for k ≥ 1 this is proved ([ZN] Theorem 1) |
| van den Berg, Munaò, Vandervorst, arXiv:1604.05241 (abstract read) | flows with a discrete Lyapunov function | the same failure |
| Mallet-Paret–Sell 1996 [through arXiv:2408.06548, Sections 1, 2 read; original not opened] | delay systems with monotone cyclic feedback; the count of sign changes is "non-increasing along phase curves" | **fails:** two feedback loops of different sign pass through one variable ([ZN] 3.4) |
| Czaja–Rocha [stated in arXiv:1005.3186, Theorem 1.2, page extraction] | the same parabolic class: no homoclinic orbit to a hyperbolic periodic orbit; connections are transverse; the index falls strictly | would give (P2) of Section 6, for solutions with distinct N. The hypothesis fails |

*Test of the consequence* [NUMERICAL, `planar.py`]. In the theorems with a sign count a fixed planar projection is injective on limit sets, so different periodic orbits have disjoint simple images. I tested six planes of two scalars, (θ_C,ζ), (θ_C,a_C), (ζ,a_C), (φ_c′,φ_c″), (φ_c′,u_\*−u in units of r_C), (θ_C, max a), on ten solutions. In each plane at least 51 of 105 pairs of different orbits cross. For zero drift alone the plane (θ_C,ζ) is the best one: solutions 1, 2, and 3 are nested without crossings, but 3, 4, and 5 cross each other near the plateau corners, where the curves are close. So no planar order was found. Other planes are not excluded.

**Conclusion.** The numbers suggest no two-dimensional reduction of the threshold set. A Poincaré–Bendixson theorem could at most hold on subsets that contain only solutions with N ≤ 2. For untrapped solutions this is solution 1.

> *A sufficient condition in this language [OUTLINE].* Let S ∈ 𝒮 carry a dominated splitting with a leading bundle of dimension d, and let S contain no two points on one strong stable leaf. Then S should lie in an invariant manifold of dimension d (Bonatti–Crovisier, arXiv:1401.2452, in finite dimension, as cited in [RT] Section 8). For d = 2 the flow on S is planar, and the classical theorem applies. Both hypotheses are statements on perturbations, as (H1) in [D].

### 5.4 Chaos in the threshold set of related models [CITED]
- *Vacuum in 4+1 dimensions, two fields of one radius* (Szybka–Chmaj, arXiv:0711.4612, text read). "We present the numerical evidence for fractal threshold behavior." The threshold set contains three copies of DSS₁ (one unstable mode), and a second echoing solution DSS₂ "with two unstable modes" (Bizoń–Chmaj–Schmidt, gr-qc/0608102). They describe the behavior as "chaotic scattering in a critical surface". "The direct analogy to finite dimensional dynamical systems suggests that the DSS2 solution plays a role of a strange repeller", without sufficient evidence for this. The final state of threshold data is still DSS₁.
- *SU(2) sigma model with gravity, self-similar solutions* (Szybka, gr-qc/0310050, abstract and a page extraction): "numerical evidence for the chaotic solution", explained by "horseshoe-like dynamics and heteroclinic intersections". This is an ODE in the radial variable and not the flow in time.
- *Same model, time evolution:* the DSS solution meets a CSS solution in a homoclinic loop (gr-qc/0112008, gr-qc/0512136; the latter conjectures a bifurcation of Shil'nikov type). Near it the threshold solution repeats CSS episodes and stays approximately DSS (gr-qc/0012043).
- *Threshold solutions that are not exactly periodic:* electromagnetic waves in axisymmetry, "not exactly DSS", with "the presence of different non-commensurate frequencies" as one possible explanation (arXiv:1909.00850). Scalar field with gravitational waves in 4+1: "we cannot decide if the critical solution is periodic (DSS) or only quasiperiodic in T" (arXiv:2209.08404).

**So repeated collapse with one radial variable, a regular center, and a finite number of growing modes does not exclude chaos.** *Difference from our model:* there a Z₃ symmetry gives three copies of the attracting solution, and the boundary between their basins forces DSS₂ and its tangle. Here solution 1 and its negative are one orbit (half a period apart), so this symmetry argument gives no boundary. I found no text on a quasi-periodic or chaotic threshold solution for the massless real scalar field in 3+1 dimensions.

---

## 6. Which limit sets can exist, and the reduction to echoing solutions

> **Theorem R [PROVED HERE; inputs [EE] Theorem 5, R1 Theorem S, Lemma 2.1 and Theorem 2.1 of the notes of Zhao (Hirsch–Smith–Zhao) CITED].** *Assume for the class 𝒮:*
> *(P1) each internally chain transitive set in 𝒮 consists of finitely many echoing orbits and of orbits whose backward and forward limit sets are among them;*
> *(P2) there is no cycle: no sequence γ₁ → γ₂ → … → γ₁ of connecting orbits in 𝒮, homoclinic orbits included;*
> *(P3) each echoing orbit in 𝒮 has N ≥ 1.*
> *Then the smooth data whose rescaled orbit is smoothly precompact with limit set in 𝒮 are meagre.*
> *Proof.* The limit set S of a precompact orbit is internally chain transitive. By R1 Theorem S it has no self-similar member. By (P2) some γ₁ ⊂ S has no incoming connection in S. Let S ≠ γ₁. A small neighborhood U of γ₁ contains no other full orbit of S: such an orbit would have both limit sets in U, so it would be homoclinic. *γ₁ is a repeller in S:* otherwise there are points of S∖U whose orbits come arbitrarily close to γ₁; the pieces between the last entry into U and the closest approach have lengths that tend to infinity, and a limit gives a point of ∂U with forward orbit in U, so with forward limit γ₁. This is an incoming connection, a contradiction. So an ε-chain in S that starts outside U does not reach γ₁ if ε is small and its times are large. This contradicts chain transitivity. So S = γ₁. By [EE] Theorem 5 the data that converge to some echoing solution with N ≥ 1 are meagre; that theorem covers all such solutions at once. ∎

- **(P1) is the statement asked for.** It says that no quasi-periodic or chaotic set exists in 𝒮. It is OPEN. It does not mention perturbations or an attracted open set, so it is not a restatement of (R1).
- *(P2) from counting.* If the connection from γ_i to γ_j is transverse, then N_i+1−N_j ≥ 1, so N_i ≥ N_j. **For periodic orbits equality is allowed.** So transversality excludes cycles between solutions with different N, but it does not exclude homoclinic orbits or cycles with equal N. (The parabolic theorems of 5.3 give the strict inequality; their tool is missing here.) The known untrapped solutions have N = 1, 3, 5, 7, 9, all different.
- *Homoclinic orbits.* A transverse homoclinic orbit produces a horseshoe in finite dimension [standard, not opened for semiflows]. So "no homoclinic orbit" and "no chaos" are linked, and (P2) cannot be dropped.

**Attracting cycles (May–Leonard type).** Status:
1. *Solution 1 is in no cycle,* given its two branches: dispersal and collapse (4.1 and published evolutions) [NUMERICAL]. All that leaves it is on these branches.
2. *Solutions 2 and 3 are in no cycle that leaves along the leading direction* (4.1) [NUMERICAL]. A cycle could leave only along slower directions, inside the threshold set. All 35 such orbits that could be followed (24 from solution 2, 11 from solution 3) went to solution 1, which is the end of every chain.
3. *Why this matters for attraction [HEURISTIC].* In an attracting cycle nearby data pass each γ_i again and again and leave along a slower direction only if the leading component stays exponentially small at each passage. The May–Leonard cycle achieves this with invariant planes. Here the only symmetries are translation and sign, and their invariant subspaces are trivial. So I know no mechanism that would keep such a cycle.
4. *Not excluded:* a homoclinic orbit of solution 2 or 3 inside the threshold set; cycles with unknown untrapped solutions; solutions 4 and 5 (branches not computed, exteriors not computed).

**Summary by type of limit set.**

| limit set in 𝒮 | can it exist? | level |
|---|---|---|
| self-similar solution | no | project theorem (R1 Theorem S) |
| one echoing solution | yes | NUMERICAL (1, 2, 3); an unrefereed computer-assisted proof is claimed for 1 |
| finite chain of echoing orbits without return | a limit set of one datum cannot be of this type | PROVED HERE (proof of Theorem R) |
| cycle or homoclinic orbit through solution 1 | no | NUMERICAL |
| cycle or homoclinic orbit through solutions 2, 3 along a slower direction | not seen | OPEN |
| two-torus with quasi-periodic flow, smooth | not seen; not robust without a parameter | OPEN; HEURISTIC against it |
| the same, rough at C | **yes** | project theorem ([Uni] 2.3) |
| chaotic set, smooth | not seen; reported in the threshold set of a related model | OPEN |
| chaotic set, rough at C | yes (full shift) | project theorem ([Ly] Theorem 3) |

**If a quasi-periodic set existed.** Its data would still be meagre if a growing direction dominates on it ([GB] 3.6.4: entropy 0). Condition (F) of Theorem A is then automatic in finite dimension: a complete curve along the leading direction inside the torus would be stretched at a rate above 1, but the derivative of a linear flow on a C¹ torus is bounded, so no such curve exists, and [RT] Proposition R gives F. So the danger is only a set without domination.

---

## 7. Weak points, and search record

### 7.1 Check first
1. *Theorem R:* the claim that γ₁ is a repeller in S. The flow on S may fail to be injective; the proof uses forward limits only. "Finitely many" is used.
2. *Proposition 4:* the use of (2.5) for the pair (z_{−n},z₀) on the section, and the sign change after half a period.
3. *Section 4:* the class of data is one-parameter (amplitude) at each stage. The cut at 10 % outside C depends on an estimate of C. In stages where the outer ray fell inside C the run stopped advancing; these runs (20) were repeated with 35 %, and five of them again with factors 2 and 3 and a finer grid. Three starts from solution 3 failed each time. They leave in directions for which C moves outward by a large factor.
4. *Data outside C* for the starts from solutions 2 and 3 are a tangent continuation and not the true exterior.
5. *4.1* uses "max a > 6" as collapse. It does not identify the later limit. "Dispersal" means that the domain inside the outer ray becomes regular.
6. *Decaying rates.* SPECTRAL_ROUTE 6 reports that rates of solution 1 below about −0.5 depend on its element grids. Here −0.8947 and −1.7384 agree on four grids to four digits, and other values between them move. So the converged ones are taken as true by their stability only. For solutions 3 to 5 the decaying rates are not resolved.
7. *Resonance tests:* in 2.3 item 2 the deciding difference is 0.008 between two solutions.
8. *Newton search:* coarse grid (111 nodes, time steps of P/48). For starts with solution 2 the core is poorly resolved.

9. *Process rules.* One read-only `git status` was run by mistake in the last cleanup command, against the rule. It changed nothing. About 25 unfinished processes of this run were stopped by numeric process id. The memory of the lap runs and of the evolutions was below 0.4 GB when checked. The torus runs were not measured (estimate from the matrix size: about 1 GB).

### 7.2 Prior work
- *arXiv interface (7 queries, working):* "quasi-periodic" with "critical collapse": 0; "quasiperiodic" with "self-similar" in gr-qc: 1 (2601.07769, tilings, irrelevant); "chaotic" with "critical collapse": 0; "heteroclinic" with "collapse" in gr-qc: 4 (one relevant, gr-qc/0112008); "limit cycle" with "critical collapse": 1 (2207.04373, abstract read, no quasi-periodic statement); "conformally symplectic" with "partial differential": 1 (irrelevant); "Poincare-Bendixson" with "infinite dimensional": 0.
- *INSPIRE:* abstract queries for the same words: 0. Four citations of 0711.4612: titles read, none on the scalar field (2305.04873 on Einstein–Rosen waves and chaos, 2507.07636 the review, 2604.27976, 1502.06853).
- *Zenodo:* 1 query, 0 results. *GitHub:* 1 query, 4 repositories, titles only: computer-assisted proofs and continuation in D for solution 1. *Web:* 14 queries.
- *Review of the field,* arXiv:0711.4620 (page extraction of the first part): the critical solution "must be a fixed point or limit cycle" for the standard picture; the possibility of chaos is mentioned for the sigma model only. The 2025 version (2507.07636) was not opened.
- *Opened:* 1901.06059, 2001.08627, 2408.06548 (Sections 1, 2 in part), 0711.4612, 2209.08404 (sentences with the key words), 2602.10185 (Section 3.3 and a page extraction), the notes of Zhao. *Through page extraction:* gr-qc/0608102, gr-qc/0012043, gr-qc/0512136, gr-qc/0310050, 1602.03775, 1005.3186, 1909.00850, 0711.4620, 1604.05241 (abstract).
- *Not opened:* Kuksin, Wayne, Bourgain, Craig–Wayne, reversible KAM; Fiedler–Mallet-Paret; Mallet-Paret–Sell; Mallet-Paret–Smith; Czaja–Rocha; Sanchez; Feng and others (rank-k cones); Peixoto; Hirsch–Smith–Zhao (used through the notes of Zhao); Broer–Huitema.
- **No claim of novelty.** Propositions 1 to 5 and Theorem R are short consequences of project results and standard arguments. No copy of a paper is stored.

### 7.3 Next steps
1. (P1) for sets near solution 2: compute the unstable set of solution 2 inside the threshold set (three dimensions) and look for a homoclinic orbit as a boundary value problem with the solver of [CLP].
2. The branch test 4.1 for solutions 4 and 5, and their exteriors.
3. Continuation of solution 1 or (2,1) in the dimension D, with the complex pairs followed, to find a birth of a two-torus.
4. A count of the smoothness conditions at C for functions of two angles (formal, as RISING 2.3).

### 7.4 Files (`quasi_periodic/`; run inside with `../.venv/bin/python`)
`spec.py` (rates), `planar.py` (planes, Lyapunov dimension), `refs.py` (swings), `tori.py`, `control.py`, `refine.py`, `battery.sh` (Section 3), `edge.py`, `edge.sh`, `edge2.sh`, `edge_list*.txt`, `branch.py`, `branch_wide.sh` (Section 4), `state.py` (copy from `zero_number/`). `logs/`: same names. `data/`: spectra, final states; the programs resume from them. `dist.py` (test of the converged torus run), `spec_alt.sh` (more grids), `edge3.sh` (third pass). The files of modes and the finer lap states were removed; the programs compute them again. Backgrounds are read from `cone_long_period/st/` and `center_tools/st/`.
