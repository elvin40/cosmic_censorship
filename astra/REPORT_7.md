# 7.0 Seventh round on cosmic censorship

30 December 2026

**PROVED under cited inputs.** The strongest result is a continuous strong censorship dichotomy for the full locally Bianchi IX vacuum class specified below. There are also two formation constructions with complete future null infinity, subject to an explicit convention in the exterior theorem. The most physically direct has a regular center and a massive collisionless gas on three-space.

**CONJECTURE.** The open-ball question for smooth spherical massless gas in [61](ROUND6_CONCENTRATION.md) remains unresolved. I obtained an exclusion of exact recurrence for finite occupied phase area, a conditional global theorem, and a counterexample to using smooth stress convergence to control angular concentration. Neither unrestricted censorship conjecture is settled.

**HEURISTIC reading guide.** PROVED denotes a written proof checked in a second pass or by a separate adversarial reviewer, subject to the named inputs. It is not a claim of peer review. The individual files give conventions, precise data spaces, external theorem numbers and opening status, and the proofs. I would prioritize independent checking of the conformal evolution and its translation into the exterior theorem's norms in 67, followed by the continuous extension argument of 48–49 used in 69.

## 7.1 Continuous strong censorship with oscillations

**PROVED under cited inputs.** [69](ROUND7_FOURTH.md) treats $3+1$ vacuum with zero cosmological constant on every finite left quotient $\Gamma\backslash SU(2)$. Allow all smooth vacuum constraint pairs whose lifts are left invariant, with their relative smooth topology. The maximal globally hyperbolic development admits a continuous nondegenerate Lorentzian extension **if and only if the data are Taub**. Taub admits smooth vacuum extensions across either end. All other data form an open dense set and are continuously inextendible in both time directions. The extensions considered have no symmetry or field equation restrictions. For the quaternion quotient the non-Taub examples have no global spacetime Killing vector field.

**CITED, opened.** The dynamical input is [Ringström, The Bianchi IX attractor](https://arxiv.org/pdf/gr-qc/0006035), Proposition 6.1, Lemma 18.1, Theorem 19.2 and the evolution results in §21, with exact conventions in 69.1.

**PROVED.** The proof needs one distinct-exponent Kasner subsequence for every possible exit. Ringström's accumulation results supply one at either end. The crucial issue is whether the normalized spatial charts stay large enough. For expansion $\theta$, lengths $a_i$, normalized brackets $N_i$ and scale $s=1/\theta$, the group chart lengths $d_i=s/a_i$ obey
\[
                   d_i^2=N_jN_k,\qquad d_jd_k/d_i=N_i.
\]
The first identity gives injective charts even on the quotients. The second gives convergence of the normalized coframe with derivatives. The resulting normal charts satisfy [49](ROUND4_TIDAL.md), based on [48](ROUND4_RIGIDITY.md). A continuous exit would force a null segment with identically vanishing screen tidal curvature in a distinct-exponent Kasner metric. Section 49 excludes that segment. Section 69 also checks maximality and both extensions for Taub.

**HEURISTIC gap.** Local homogeneity is essential to this application. Unrestricted vacuum data would require such neighborhoods along every possible exit or another means of excluding exits through exceptional spatial regions. The absence of global Killing fields on a quotient does not supply this stability.

## 7.2 Weighted vacuum exteriors

**PROVED subject to the convention below and the cited inputs.** [67](ROUND7_WEIGHTED.md) replaces exact Schwarzschild behavior outside a fixed radius in [65](ROUND6_TOPOLOGY.md). Let the spatial manifold be any closed connected orientable positive-scalar-curvature three-manifold with any positive finite number of points removed. There are nonempty relatively open sets of smooth complete vacuum data with every future null infinity complete, future trapped surfaces and future null geodesic incompleteness.

In fixed charts use smooth convergence on compact sets, free mass $m$ per end, and weighted $C^N$ convergence of the remainders
\[
       h-(1+m/(2R))^4\delta=O(R^{-P}),\qquad k=O(R^{-P-1}),
\]
with one additional inverse power per derivative, for sufficiently large finite $P,N$. These are strong asymptotic restrictions. The ADM linear and angular momenta vanish. [72](ROUND7_TAILS.md) constructs nearby solutions of the constraints with no stationary neighborhood at any end, using infinitely many disjoint annuli with summable mass changes. Thus the new freedom at infinity is genuine. General slow decay and free spin remain open here.

**CITED, opened.** The global exterior input throughout §§7.2–7.3 is [Klainerman–Szeftel, Kerr stability for small angular momentum](https://arxiv.org/pdf/2104.11857), Main Theorem version 2, Definitions 3.4.2, 3.4.4–5 at background spin zero, in the setting of [62](ROUND6_EXTERIOR.md). Completeness has their Definition 3.4.5 meaning. **The global claims assume the consistent Chapter 2 convention in 67.1.** Equation (3.1.2) duplicates a cosine, and (3.1.3) prints parallel transport for a form whose Chapter 2 decay law is different. Use the three degree-one harmonics and transport $rJ$ parallel, with $J$ the decaying form in the norm. I do not establish a theorem satisfying both conflicting formulas literally.

**PROVED under these inputs.** The difficult step is obtaining high derivative bounds on an entire outgoing layer. I did not find that upgrade in the cited first-order double-null estimates alone. Section 67 uses the conformal wave identities in [Paetz](https://arxiv.org/pdf/1306.6204), §3 including the proof of Theorem 3.7, opened. In logarithmic time on a regular conformal strip, fast spatial decay beats the finite growth exponent in a high-order energy inequality. The positive conformal region lies in the physical domain of dependence. Normalizing the cuts and the affine radial shift then supplies the incoming trace bound as well as outgoing curvature decay. The construction requires no smallness of the hidden core.

## 7.3 Formation from initially untrapped data without symmetry

**PROVED under the above exterior input.** [68](ROUND7_FORMATION.md), [70](ROUND7_STAR.md) and [72](ROUND7_TAILS.md) give nonempty open sets in the weighted smooth constraint spaces of §7.2, with a fixed compact initial phase window for gas. Both time orientations of closed smooth immersed weakly trapped surfaces are absent initially. A strictly future trapped sphere occurs later. Each future null infinity is complete and the development is future null geodesically incomplete. The initial absence and finite-time formation arguments are independent of the global stability theorem.

1. **PROVED.** Vacuum on $\mathbb R\times S^2$ and on $\mathbb {RP}^3$ minus one point. An angularly distorted bridge and a function with strictly positive Hessian trace on relevant two-planes give the barriers. Examples have no global spacetime Killing field.
2. **PROVED.** Massive Einstein–Vlasov on $\mathbb R^3$ with regular center. The reference gas and every trajectory from a slightly enlarged support window pass inside a strict trapping radius in finite time. This persists under small smooth nonsymmetric perturbations by finite-time wave and transport estimates. The exterior of the later slice is vacuum with a margin inside the trapped sphere. This allows the exterior theorem to apply without knowing the entire later history of the gas.

**CITED, opened.** The collapse reference is [Andréasson–Rein](https://arxiv.org/pdf/2410.06701), Theorem 6.1, Proposition 6.2, Lemmas 6.8 and 6.10 and §6.6. The annuli use [Anderson–Corvino–Pasqualotto](https://arxiv.org/pdf/2301.08238), Theorem 1.1 and Proposition 2.1.

**HEURISTIC scope.** Absence of both signs means absence when both future expansions are everywhere nonpositive, or both are everywhere nonnegative. The argument does not exclude a zero outward expansion alone. It gives neither past completeness nor absence of an initial event horizon. The vacuum examples already have a bridge. The massive gas construction does not address the massless open-ball problem.

## 7.4 The massless open-ball obstruction

**CONJECTURE.** In the fixed smooth spherical data space of [58](ROUND5_PHOTONS.md), no nonempty relatively open ball has all polar lifespans bounded above by a common finite time. By [59](ROUND5_INTEGRAL.md) and 61, excluding such balls would yield residual completeness. Even if such a ball exists, finite polar lifespan alone does not establish visible singularities.

**PROVED.** [71](ROUND7_RECURRENCE.md) recovers angular brightness $\int f E^3\,dE$ from the stress throughout the appropriate late central comparison region. Choosing the radial boost so that radial and tangential expansions agree gives a conserved $r^4$ times the third angular moment of a difference. All terminal boosts then give a determining integral transform. Exact discrete rescaling of the metric alone would scale the brightness. Composing a rescaling with backward transport gives an area-preserving injection of the occupied reduced phase set into itself that multiplies a positive transported density by $q^2<1$. Finite occupied area excludes a nonvacuum echo. This covers an angular momentum floor. The area may be infinite when radial directions are populated.

**PROVED.** [73](ROUND7_VOLUME.md) does not require any echo. For every finite-area sector the occupied area in scaled shell radius $u=r/R\in(1/2,1)$ and radial direction cosine $x$ tends uniformly to zero as $R\downarrow0$, over the entire regular lifespan. For the full gas of finite area, uniform integrability of
\[
             D_R=8\pi^2(Ru)^2\int f E^3\,dE
\]
on these rectangles over each bounded time interval implies global polar existence and complete infinity. A bound on $\int D_R\log(2+D_R)$ suffices. Finite breakdown forces divergence along a sequence. With no angular floor, 73 gives the exact additional low-angular-momentum shell condition needed for this sufficient test. I did not prove those bounds from smooth initial data.

**NUMERICAL.** [75](ROUND7_NUM.md) records a quadrature check of angular sensitivity. At degree 24 the third-moment response changes from about $2.82\cdot10^{-12}$ at boost speed 0.6 to $1.65\cdot10^{-5}$ at 0.99. This is a local transform calculation.

**PROVED.** [74](ROUND7_COMB.md) and [76](ROUND7_INTERIOR.md) show why smooth geometric convergence alone is inadequate. Smooth solutions on a common interval can have stress and metric converging smoothly to a nonvacuum limit while occupied reduced area tends to zero and shell logarithmic integrals diverge. Even a uniformly bounded oscillating population can fail strong brightness convergence. A tilted initial angular label places these failures where the inverse in 71 is unique. These sequences vary the initial data. They neither construct nor exclude the open ball.

## 7.5 Next step and confidence

**HEURISTIC.** The single next step I would take is to bound angular concentration for a *single* transported gas on successive central shells. Track the projection derivative at fixed initial angular label through a passage, allowing a new tilt when the derivative degenerates. The missing estimate is a bound on the integrated high-density tail of $D_R$ uniform over small shells and regular times on a bounded interval. Section 76 shows that a proof has to use control of initial labels or their evolution beyond smooth stress bounds. Success for finite-area gas would already imply the conditional conclusion of 73 unconditionally there. The low-angular-momentum remainder is a second obstacle in the full space.

**HEURISTIC probabilities.** For one more comparable round I assign 10% to proving this uniform integrability for a substantial large-data finite-area class, 3% to deciding the full open-ball question, 20% to reaching substantially slower weighted exterior decay, and below 1% to unrestricted vacuum continuous censorship or either general conjecture. These are subjective estimates of progress, not statistical evidence.

**HEURISTIC literature scope.** [Search log](ROUND7_SEARCH.md) records **73 keyword searches** across the independent investigations, excluding document opens and finds. All six requested venues were queried. No priority claim. [Notes](NOTES.md) record corrections and failed routes.
