# Where does the information go? A test of reversibility and symplectic structure against stable naked singularities (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `information/`.
Labels: **PROVED** (argument here, not refereed); **COMPUTATION** (by hand, formal steps named); **NUMERICAL** (double precision, two or more resolutions, no error bounds); **CITED**; **CONJECTURE**.
Notation: O = singular point, C = its past cone, H = its future cone, s = −log(distance to O). A perturbation has rate λ if its dimensionless size grows like e^{λs}. M4 = lemma M4 of TOP_DOWN_2.md (no stable limit set of naked type). Ledger = ESTABLISHED.md.

## 1. Results

| no. | statement | level |
|---|---|---|
| 1.1 | **Exact identity.** In spherical symmetry (scalar field, and sigma model) the symplectic form on an outgoing cone is Ω_u = ∫(ψ₁∂_rψ₂ − ψ₂∂_rψ₁)dr, ψ = r·δF at fixed (u,r). It has constant coefficients. In Bondi time u it changes only by the flux of the radiation field Ξ = lim ψ at null infinity | PROVED (3.2); checked to 10⁻¹² |
| 1.2 | **The premise needs a correction.** The datum is encoded in the radiation before the vertex time u_O **together with the state on H**. The radiation before u_O alone is not injective: in flat space it sees exactly the data inside C | PROVED (3.3) |
| 1.3 | The core near O loses all symplectic form, like e^{−(2−λ₁−λ₂)s}, if all rates are below 1. So an attractor is consistent with the identity, hidden or visible | PROVED (3.4) |
| 1.4 | **Theorem 3.** In each space where the symplectic form is bounded and strongly nondegenerate (energy-type regularity H^{1/2}×H^{−1/2}), the linearized flow to the core grows at least like e^{s}, also after the shift of O is removed. So no attractor of any type exists there, also not flat space | PROVED (5.2) |
| 1.5 | For smooth data the same argument gives only: "contraction by δ forward costs a factor 1/δ in the smooth norm backward". No obstruction | PROVED (5.2) |
| 1.6 | Every set of data bounded in a norm better than H^{1/2} has symplectic width **zero**. So non-squeezing has no content for smooth data | PROVED (5.1) |
| 1.7 | ε-entropy: in flat space the entropy of the signals equals the entropy of the data inside C exactly. No deficit appears | PROVED in flat space; COMPUTATION in general (5.1) |
| 1.8 | **A non-decaying late flux exists for some pairs.** At the visible sigma-model attractor (coupling 0.03) the flux tends to a constant, 0.197 per e-fold, for a pair that shifts O. It is canceled by the state on the cone. It vanishes for pairs that do not shift O | NUMERICAL, mechanism COMPUTATION (5.3) |
| 1.9 | **No-go theorem.** M4 does not follow from reversibility, the symplectic structure with its flux identity, the scaling weight, and finite radiated energy. Wave maps into S³ have all these properties and a proved stable self-similar singularity | PROVED, given two cited theorems (6.2) |

1.10 **Plain meaning.** A singularity that repairs itself must send away the memory of how it was made. We asked if there is enough room for this memory. There is. Part of it goes to distant observers before the singular moment. The rest is in the outer region that has not yet reached them. The bookkeeping is exact, and it balances for a visible stable singularity in the sigma model as it does for ordinary dispersal. If very rough disturbances are allowed, no stable end state of any kind is possible. That excludes flat space too, so it says nothing special about visible singularities.

 **Implication:** "where does the information go" does not exclude a stable naked singularity. **Verdict: bad as a route to M4; good as an exact accounting tool and as a quick test for future arguments of this type.**

## 2. Prior work

Channels: 10 web searches (one restricted to Zenodo, GitHub, arXiv, preprints.org, and engrXiv; one that names Hexagon and Physics Commons, which were not searched directly), GitHub repository search (2 queries, no hits), Zenodo (query refused, code 429). The search is short.

| source | relation | read |
|---|---|---|
| Kuksin, Comm. Math. Phys. 1995 | capacity and non-squeezing for Hamiltonian PDE | search extract |
| Mendelson [1411.3659](https://arxiv.org/abs/1411.3659) | cubic Klein–Gordon on T³: symplectic space H^{1/2}×H^{−1/2}, critical there; only local or conditional non-squeezing | abstract |
| Komech [1409.2009](https://arxiv.org/abs/1409.2009), [1907.06998](https://arxiv.org/abs/1907.06998) | attractors of Hamiltonian PDE: radiation to infinity replaces friction; no proper attractor in finite dimension. **This is the known general answer to the question** | extracts |
| Donninger [1003.0707](https://arxiv.org/abs/1003.0707); Costin–Donninger–Xia [1411.2947](https://arxiv.org/abs/1411.2947) | stable self-similar blowup for wave maps into S³, for data near f₀ in C³×C² (norm of energy type); mode stability proved in the second paper | Theorem 1.1 read; abstract |
| De Lellis–Golse and successors ([1403.5070](https://arxiv.org/abs/1403.5070)) | ε-entropy bounds for conservation laws. There shocks destroy information; here nothing is destroyed | extract |
| Ashtekar–Streubel; Wald–Zoupas | symplectic form and flux at null infinity | memory, extracts |
| Lechner et al. [gr-qc/0112008](https://arxiv.org/abs/gr-qc/0112008), gr-qc/0512136 | gravitating sigma model: generic data form a naked singularity at small coupling | through PARITY.md |

I found no use of non-squeezing, symplectic flux, or ε-entropy for critical collapse or censorship. 1.1 is a reduction of the standard covariant phase space. I claim no novelty.

## 3. Setting and exact identity

### 3.1 Equations
Metric −g ḡ du² − 2g du dr + r²dω², g → 1 at r = ∞, so u is Bondi time. Field F, ψ = rF, Ξ(u) = lim ψ. Coupling α, potential W(F):
 (3.1) ∂_r log g = α r F_r², ∂_r(rḡ) = g(1−2αW), 2ψ_{ur} = r^{−1}∂_r(r²ḡF_r) − gW′(F)/r.
- Scalar field: W = 0, α = 1 (Ric = 2dφdφ). Sigma model: W = sin²F. Flat space and flat wave maps: α = 0.
- Phase space: the profiles ψ(r) with ψ(0) = 0 on one cone. They are free data. δψ is the variation at fixed (u,r).
- Bondi mass: 2M = ∫₀^∞(1 − g(1−2αW))dr.

### 3.2 Theorem 1 [PROVED]
> *For solutions of (3.1) that are regular on the closed cones between u₀ and u, and smooth in 1/r at null infinity:*
>  (3.2) δM = α[Ω_u(∂_uψ, δψ) − Ξ_u δΞ],
>  (3.3) **Ω_{u₀}(1,2) = Ω_u(1,2) + ∫_{u₀}^{u}(Ξ₁∂_uΞ₂ − Ξ₂∂_uΞ₁)du′.**

*Proof.*
1. δ log g(r) = −∫_r^∞2αr′F_rδF_r dr′. Insert this in δ(2M), change the order of integration, and use ∫₀^r g(1−2αW) = rḡ. The result is δ(2M) = 2α∫(r²ḡF_rδF_r + gW′δF)dr.
2. Integrate by parts. The boundary term is zero, since r²F_r → −Ξ and δF → 0. By (3.1), δM = −2α∫ψ_{ur}δψ dr.
3. −2∫ψ_{ur}δψ = ∫(ψ_uδψ_r − ψ_{ur}δψ)dr − Ξ_uδΞ. This is (3.2) for α > 0. For α = 0 divide by α first: then the left side is the variation of the energy ∫(½r²F_r²+W)dr.
4. Take a second variation and antisymmetrize. The left side vanishes. Ω has constant coefficients, so Ω(∂_uψ₁,ψ₂)+Ω(ψ₁,∂_uψ₂) = ∂_uΩ_u(1,2) = −(Ξ₁∂_uΞ₂−Ξ₂∂_uΞ₁). ∎

- δ = ∂_u in (3.2) gives the mass loss dM/du = −αΞ_u². So the mass generates Bondi time, up to the radiation term.
- *Checks* (`flux.py`, spectral; `mass.py`). (3.2) holds to 6·10⁻⁸. (3.3) holds to 10⁻¹² for strong scalar data (minimum of ḡ 0.51) at N = 128, and to 3.5·10⁻¹⁰ for the sigma model at coupling 0.3.

### 3.3 Proposition 2: what carries the information [PROVED]
- *(i)* For each u₁ < u_O the map: datum ↦ (Ξ on [u₀,u₁], ψ on the cone u₁) is injective and preserves the symplectic form. *Reason:* (3.3), and uniqueness for the characteristic problem solved to the past from these two null hypersurfaces [standard].
- *(ii)* Flat space: ψ(u,r) = f(u+2r)−f(u), so Ξ_u = −f′(u). **The news before u_O is the datum f′ on v < u_O. This is exactly the part inside the past cone C.** Data on v > u_O have no effect on it. They are on H.
- *(iii)* So the map F of the task (data to radiation before u_O) is not injective in flat space. With gravity, backscattering and redshift mix the two parts, and I prove only (i).

The conclusion "all data end at the same state, so all information has left the core" is correct. "It has all reached null infinity before u_O" is not. The convergence concerns r ≲ u_O−u only. The state at fixed r does not converge to a universal one.

### 3.4 Loss of symplectic form in the core [PROVED]
If ψ_i = r·δF_i and δF_i, r∂_rδF_i are at most C_i e^{λ_is} for r ≤ Xe^{−s}, then
 (3.4) |Ω on r ≤ Xe^{−s}| ≤ C₁C₂X²e^{−(2−λ₁−λ₂)s}.
*Proof.* Ω = ∫r²(δF₁∂_rδF₂ − δF₂∂_rδF₁)dr. ∎ The weight 2 is the conformal weight e^{2s} of IDEA_DYNAMICS.md 2.1.

## 4. Known attractors and the Choptuik solution

### 4.1 Dispersal [NUMERICAL, agrees with 3.2]
Scalar data at 0.4 of the profile r²e^{−(r−1)²}, two fixed perturbations (`flux.log`):

| u | 0 | 4 | 6 | 8 | 14 |
|---|---|---|---|---|---|
| Ω_u | 1.7394 | 2.2855 | 1.2617 | 0.0871 | −0.0003 |
| flux up to u | 0 | −0.5461 | 0.4777 | 1.6524 | 1.7397 |

All of the form goes to null infinity. The late remainder decays slowly (tail).

### 4.2 Hidden attractor K = 1/3
- *Outside the hole* (collapse run, `collapse.log`, 1000 to 4000 rays): at u = 12.2, when the redshift factor at the center is 0.020, the flux is −0.671 and Ω_u is 2.411; the defect is 3·10⁻⁴. So a definite part goes to null infinity, and the rest stays on the cones that tend to the event horizon [NUMERICAL]. The run is not reliable much later.
- *Accounting:* Ω(data) = flux through null infinity + Ω(event horizon) [formal limit of (3.3)]. u → ∞ at the event horizon, and O is later. So no part of the information near O can reach null infinity.
- *Inside the hole:* the rates at K = 1/3 are 1 (shift) and −4n/3 (GROWTH_B.md Proposition 3). By (3.4) the core share is at most of order s·e^{−(7/3)s}. It leaves through C outward into the trapped region and ends on the spacelike singularity [PROVED from the cited rates for the core; COMPUTATION for the final place].

### 4.3 Choptuik solution [COMPUTATION from (3.4) and ledger 2.2]
Growing mode h₊ with rate 2.674, partner h\* with rate −0.674, supported in the closed past cone and not smooth.
- Ω(h₊,h\*) in the core has rate sum 2. So it is **constant**: this pair never leaves the core in the linear theory. The amplitude of h₊ is the one number that the core does not lose.
- For h₊ and a smooth mode of rate λ_j the core share scales as e^{(0.674+λ_j)s}. For data on the threshold (no h₊, no shift) the core loses everything, as at an attractor.
- For data with p ≠ p\* the information on p−p\* leaves only at the scale |p−p\*|^{0.374}, with symplectic weight |p−p\*|^{0.748}.
- So **in the identity, "one growing mode" means that a partner with rate below 2 exists, and "attractor" means that none exists besides the partner of the shift. The identity does not decide which case occurs.** This is Corollary 3 of IDEA_DYNAMICS.md in other words.

## 5. The three candidate obstructions

### 5.1 (a) Capacity and entropy: no obstruction

**Width zero [PROVED].** *Let U be bounded in a norm such that some symplectic pairs (e_n,f_n), Ω(e_n,f_n) = 1, have sup_{x,y∈U}|Ω(x−y,e_n)|·|Ω(x−y,f_n)| → 0. Then U is contained in symplectic cylinders of arbitrarily small area. So each monotone capacity that is normalized on cylinders is zero on U.* Bounded sets in H^σ, σ > ½ (for ψ), have this property: take e_n, f_n of frequency n and size n^{−1/2}; the pairings are O(n^{1/2−σ}).
- So the inequality "capacity of data ≤ capacity of radiation" reads 0 ≤ something. Non-squeezing for smooth balls is empty.
- For balls in H^{1/2} it is not empty, but the flow is not defined there: the scaling-critical level is H^{3/2}. Even for the cubic Klein–Gordon equation, where H^{1/2} is critical, the known results are local or conditional [CITED].

**Action budget [PROVED for the quadratic form].** For signals on an interval of length τ with δΞ = 0 at the end and ∫(∂_uΞ)²du ≤ E, the symplectic areas of the normal planes are **2Eτ/(2n+1)**, n ≥ 0. *Proof.* With N = ∂_uΞ the Hamiltonian flow of the energy is N_t = N_u with N antiperiodic on τ. The periods are 2τ/(2n+1), and area = period × energy. ∎
- After scale e^{−s} at most energy ~e^{−s} and time ~e^{−s} remain (RELAX.md Theorem 6). So the budget is ~e^{−2s}. The core form (3.4) needs e^{−(2−λ₁−λ₂)s}, which is not more for decaying modes. **The available and the needed amounts have the same weight 2. No contradiction.**

**ε-entropy.**
- *Flat space [PROVED].* The set of news signals before u_O equals the set {−f′} of data inside C. So the entropies are equal for every ε and every class.
- *Size per e-fold.* A ball in C^k on a radial interval of length ℓ has entropy ~ℓε^{−1/k} + O(k log 1/ε) [CITED, Kolmogorov–Tikhomirov, memory]. So the e-fold s carries ~e^{−s}ε^{−1/k} bits. For s > k^{−1}log(1/ε) only the Taylor polynomial at C is left, O(k log 1/ε) bits. Without symmetry the exponent is 3/k.
- *At an attractor with smooth rates −ν_n ≤ −cn [COMPUTATION]:* the core at time s has Σ_n(log(1/ε)−ν_ns)₊ ≲ (log 1/ε)²/(2cs) bits, and none after s = log(1/ε)/ν₁. The missing bits are in the earlier signal and on H, by Proposition 2.
- On each cone before O the map of Proposition 2 is Lipschitz with Lipschitz inverse between suitable norms. So the entropies agree up to a change of ε. The constants diverge at O. This divergence is the convergence to the attractor and not a deficit.

### 5.2 (b) Symplectic volume: a theorem for rough data only

Let S_s = linear map from perturbations of the data to the rescaled core state ψ̂(y) = e^{s}ψ(e^{−s}y), and Ω̂ = the form in rescaled variables, so Ω = e^{−2s}Ω̂. For b with support in the core let B_sb = the data obtained by solving backward from b, with zero radiation and zero outside the core. By (3.3)
 (5.1) Ω̂(S_sh, b) = e^{2s}Ω(h, B_sb), Ω(B_sb₁,B_sb₂) = e^{−2s}Ω̂(b₁,b₂).

> **Theorem 3 [PROVED].** *Let X be a Banach space of perturbations with*
> *(X1) |Ω(h,k)| ≤ C‖h‖‖k‖; (X2) sup_{‖h‖≤1}|Ω(h,k)| ≥ c‖k‖; (X3) |Ω̂(a,b)| ≤ C‖a‖_{core}‖b‖ for smooth b in the core.*
> *Then ‖S_s‖ ≥ c₀e^{s} for all s, along every solution, with c₀ > 0 independent of s. This remains true modulo the shift direction (d/du_O). So for a residual set of h in X the rescaled core perturbation is unbounded, also modulo shifts. No solution is stable in X with perturbations that stay bounded near O.*

*Proof.* Choose smooth b₁,b₂ in the core with Ω̂(b₁,b₂) = 1 and Ω̂(shift,b_i) = 0. (The shift direction varies in a compact set, if the orbit is precompact. So the b_i can be chosen bounded.) By (5.1) and (X1), ‖B_sb₁‖‖B_sb₂‖ ≥ e^{−2s}/C. So ‖B_sb_i‖ ≥ C^{−1/2}e^{−s} for one i. By (X2) choose h, ‖h‖ ≤ 1, with |Ω(h,B_sb_i)| ≥ (c/2)‖B_sb_i‖. Then (5.1) and (X3) give ‖S_sh‖ ≥ c₀e^{s}, and the pairing with b_i does not see the shift. Banach–Steinhaus gives the residual set. ∎

- *Example.* Data with φ in Ḣ^{1/2} and momentum in Ḣ^{−1/2}. In flat space ‖S_s‖ = e^{s} exactly on f ∈ Ḣ^{1/2}: rate 1, the center of the pairing.
- *Which topologies.* (X1) and (X2) together say that X is its own symplectic dual. In the Sobolev scale this holds only at H^{1/2}. In H^σ (for ψ) the known direct bound is rate 1−κ(σ−½) for packets at C, so growth for σ < ½+1/κ (IDEA_DYNAMICS.md 2.3). **The symplectic structure alone gives the statement at σ = ½. The range up to ½+1/κ needs the transport along C.**
- *It is not special to naked states.* Theorem 3 applies to flat space, to K = 1/3, and to the sigma model. So it cannot separate hidden from visible.

**Why smooth topologies escape.**
- Ω restricted to smooth perturbations is still nondegenerate, but only weakly. Smooth perturbations are a dense subspace. They are neither isotropic nor coisotropic in a useful sense: the orthogonal complement of a dense subspace is zero.
- (X2) fails: the functional norm of k on H^σ is the H^{1−σ} norm of k, and it is not bounded below by ‖k‖_{H^σ}. The proof then gives only
 (5.2) **‖S_s‖_X · ‖B_sb‖_X ≥ c.**
 So forward contraction by e^{−νs} requires that a core state of size 1 comes from smooth data of size at least e^{νs}. That is true and harmless: a fine structure at scale e^{−s} costs a large C^k norm.
- The finite-dimensional volume argument (IDEA_DYNAMICS.md Proposition 4) fails here since S_s alone is not symplectic. Only the pair (core, what has left) is.

### 5.3 (c) Flux at late retarded times

**General answer.** For two perturbations that do not shift O, both the signal and the core form decay. The flux in (3.3) converges, and Ω(data) = total flux + Ω on H. The information is carried at early times and on H.

**Test on the visible attractor** (`attract.py`, `three.py`; sigma model, rays clustered at C, 500 to 2000 rays; δ = 2/F_r(center) ≈ u_O−u in units at the center; 9 to 10 e-folds):

| quantity | coupling 0.03 | coupling 0 | expected |
|---|---|---|---|
| F at r = δ/2 (that is C, up to gravity) | 1.61 | 1.53 | π/2 = 1.571 |
| exponent of the core share, general pair | 1.52 to 1.55 | 1.50 to 1.55 | 2−1+0.5427 = **1.543** |
| exponent of the core share, pair without shift | 4.4 to 4.5, rising | 4.4 to 4.6 | 2+0.543+2.04 = **4.59**; 4.54 at coupling 0 |
| Ω_u at late times, pair without shift | −1.2191, converged | −0.5983, converged | converges |
| **flux per e-fold, general pair** | **tends to 0.197** | tends to 0 | see below |

The defect of (3.3) is constant at late times: 3.6·10⁻³ and 9·10⁻⁴ for 1000 and 2000 rays (second order). Values where δ is within a few ray spacings are excluded.

**The non-decaying flux.** The identity does force one, for pairs that contain the shift of u_O.
- *Mechanism [COMPUTATION].* On H the field tends to a constant F_H. The source −gW′(F)/r in (3.1) then gives ψ_u ≈ −½g_H sin(2F_H)·log(r/δ). So the news grows like log(1/δ) if sin 2F_H ≠ 0. A shift is −∂_uψ to leading order. By (3.2) its pairing with h is −(δM/α+Ξ_uδΞ), which grows like the logarithm. The flux and Ω_u diverge linearly in s with opposite signs.
- At coupling 0, F_H = 3π/2, and sin 2F_H = 0. There the flux per e-fold tends to 0, as observed.
- For echoing scalar solutions F has a periodic part on H. The same computation gives news that oscillates without a limit, so Ω(shift, h) oscillates too [COMPUTATION, not tested].
- *It is no obstruction.* It occurs at an existing stable visible attractor. It only shows that data with different singular times u_O are not comparable at u_O. On a hypersurface u_O = const all limits exist.

## 6. The decisive test: sigma model

### 6.1 What the visible attractor does with the information [NUMERICAL]
At coupling 0.03, solution n = 0, pair without shift: the core share falls from 6·10⁻² to below 10⁻¹¹ while δ falls from 1.6 to 6·10⁻³. The total −1.219 at late times is on the cone, and the flux has converged. So the information is (i) in the radiation before u_O, and (ii) on H, in the exterior field. **Nothing remains at O.** The same table at coupling 0 shows the same behavior.

### 6.2 Theorem 4 (no-go) [PROVED, given the cited theorems]
> *Consider the following properties of a field theory in spherical (corotational) symmetry:*
> *(R) time-reversible evolution, well-posed for smooth data on compact regular regions;*
> *(S) a symplectic form of scaling weight 2 with the exact flux identity (3.3);*
> *(E) nonnegative energy, with finite energy radiated to null infinity;*
> *(I) injectivity of data ↦ (radiation before u₁, state at u₁).*
> *These properties do not imply that smooth data with a stable self-similar visible singularity are absent.*

*Proof.* Corotational wave maps from flat space into S³ are (3.1) with α = 0, W = sin²F. They have (R), (S) by Theorem 1, (E), and (I) by Proposition 2. By Donninger's Theorem 1.1 with the mode stability of Costin, Donninger, and Xia, all data near f₀ on the ball (small in a norm that C³×C² controls) become singular at one point and converge there to f₀, at a rate at least |T−t|^{|ω|}. So a set of smooth data with interior in C³×C² converges to one self-similar singular state. In flat space no trapped region exists, so the point is visible from its future. ∎

- *With gravity.* The Einstein–sigma model at small coupling has the same properties. The stable naked state is NUMERICAL and published (ledger 3.1; PARITY.md 5). So the gravitational version of Theorem 4 has that level of evidence.
- *Exterior.* The cited theorem covers the past cone. That the exterior stays regular up to null infinity until u_O is NUMERICAL here (`sigma0.log`).
- *Scope.* The theorem concerns the listed properties. An argument that also uses the vacuum equations is not excluded.

> **Consequence.** *No obstruction to M4-type attractors follows from reversibility, the symplectic structure, and finite radiated energy alone.*

### 6.3 Can the idea distinguish vacuum from the sigma model?
**No.** The weight 2, the pairing λ ↔ 2−λ, the energy sign, and the flux identity at null infinity have the same form in both (IDEA_DYNAMICS.md 2.1, TWO_PLUS_TWO.md 3.1). It also cannot distinguish hidden from visible: K = 1/3 and flat space pass the same tests.

## 7. What survives for vacuum

- 7.1 *Rough data.* Theorem 3 in vacuum: at regularity H^{1/2}×H^{−1/2} for metric perturbations, rate at least 1 for every solution, given a linearized flow on constrained data modulo gauge in that class with (X1) to (X3), and b_i that annihilate translations [CONJECTURE; the algebra is IDEA_DYNAMICS.md Theorem 2]. It adds nothing to ledger 2.1.
- 7.2 *Smooth data.* The only statement with content is the known one: a slow solution supported in the closed past cone exists (route (G) of M4). The information idea gives no reason for it. The **vacuum-specific input** would be an upper bound below 2 for the rate of one such solution. In flat space all partners have rate at least 4, so the bound must use the strain of a nonflat vertex.
- 7.3 *Necessary conditions* on a hypothetical stable vacuum vertex, from (3.4): each pair of smooth perturbations without translations loses its symplectic form through C at a rate above 2. This is a consistency test for numerical spectra and not a contradiction.
- 7.4 *Quick test for later proposals:* an argument that uses only properties (R), (S), (E), (I) of 6.2 is refuted by 6.2.

## 8. Verdict for the project owner

**"Where does the information go" does not close anything, and it removes no assumed lemma. M4 stays assumed.** The information goes to distant observers before the singular moment and into the outer region, and there is room for all of it.

- Good: one exact formula, a clean theorem for rough data, and a proof that a whole class of arguments cannot work.
- Bad: the idea cannot tell vacuum from the sigma model.
- Recommendation: do not continue this line for M4.

## 9. Not checked

1. No second reader. Check first: Theorem 1 step 4 (exchange of limits at null infinity), then Theorem 3 (the choice of b_i modulo the shift, and (X1) to (X3) in the H^{1/2} example on a curved background).
2. Theorem 3 is linear. In the nonlinear problem it says that the derivative of the map data → core has norm ≥ c₀e^{s} at each datum. It does not by itself exclude pointwise convergence of an open set of rough data. That would need nonlinear non-squeezing.
3. The proofs of the cited wave-map theorems were not checked.
4. The Choptuik statements in 4.3 use the published rate and no new run. The oscillating flux in 5.3 for echoing solutions is not tested.
5. Zenodo refused the query. Hexagon and Physics Commons were not searched directly.
6. The computations are in double precision. The exponents 4.4 to 4.6 come from five intervals above the rounding level.

## 10. Files (`information/`, under 0.1 MB; run inside with `../.venv/bin/python`; each run takes seconds)

`flux.py` (spectral code, identity (3.3); `flux.log`), `mass.py` (identity (3.2); `mass.log`), `attract.py` (ray code; `C 1.6 .03 1000 2000` → `sigma03.log`, `C 1.6 0 1000` → `sigma0.log`, `A 0.5 1000 2000 4000` → `collapse.log`), `three.py` (removal of the shift; `three.log`; arguments: amplitude, coupling, rays, V, with V from the last line "V" of the sigma logs).
