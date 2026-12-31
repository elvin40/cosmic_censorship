# 1.0 Third round, 2026-12-30

**CONJECTURE.** Smooth generic weak cosmic censorship and unrestricted amplitude ordering remain open in this work. I found no route to global strong cosmic censorship from spacelike data this round.

**PROVED.** The strongest result is [Theorem 40](ROUND3_CROSSING.md). It gives a single escape threshold on the entire amplitude line for each prescribed outgoing label in a fixed compact part of the flat interior of a sufficiently thin pulse. Finite marginal thresholds converge exponentially to this threshold and converge with one derivative. [Theorem 38](ROUND3_ORDER.md) establishes the sharp pointwise amplitude inequality throughout the escaping exterior for compact positive ranges of squared amplitude, including rays arbitrarily close to the event horizon. See 1.11–1.15 for the quantifiers. The width is chosen after the amplitude or outgoing-label interval. These results do not give a single threshold for dispersion of all rays together.

**PROVED conditional reductions.** For smooth genericity see 1.2 and 1.5–1.10. The signed mass-variance equation remains valid through large compactness. A concentration obstruction explains why its simplest norm bound fails. The topological route requires less than a comparison theorem on every amplitude line.

Unless specified otherwise the equations are four-dimensional spherical Einstein gravity with a real massless scalar, $\mathrm{Ric}=2d\phi\otimes d\phi$, and zero cosmological constant. The data are characteristic on a cone. For smooth genericity I use the full space $X$ of [20.1](ROUND2_AC.md) with smooth convergence on compact intervals added, as in [14.1](ROUND2_HIGHER.md). Completeness uses the transverse affine length of [Section 18](ROUND2_ESCAPE.md). The amplitude gauge is $r(0,v)=v$, $u=v$ at the center, $K=-\log r_v$.

## 1.1 First tests

**NUMERICAL.** [The characteristic integrator](code/cone3.js) uses the physical initial radius as label. In 400 six-Gaussian trials and a refined single-pulse run, I found no violation of either proposed ordering beyond roundoff. The nonlinear scans are exploratory. [Raw comparisons](code/amp3.jsonl) include the expressions executed and the amplitudes used.



## 1.2 Intermittent compactness

**PROVED.** [Theorem 27](ROUND3_RATE.md) controls the logarithmic growth of a weighted first radial derivative by a signed function $P_d$ of the mass ratio on each cone. Every smooth incomplete solution must keep $\int_0^T(P_d-1+d)dt$ bounded below, for each $0<d<1$. The proof permits compactness arbitrarily close to one on short intervals. Equation (27.3) gives an explicit minimum fraction of time for large excursions outside a fixed inner core. The uniform exclusion includes all $U$ with $3U-3\log(1-U)<1$. Equation (27.4) is a sufficient condition for open dense smooth WCC. I have not established it universally.

**NUMERICAL.** The time integral with $d=0.9$ on $u\le0.8$, final label 1, Gaussian initial $j=s\exp(-(v-0.5)^2/(2\cdot0.08^2))$, is shown below. The three columns use successively doubled resolutions. [Raw data](code/mass3.jsonl).

| $s$ | 600 | 1200 | 2400 |
|---|---:|---:|---:|
|1.2|−0.14558|−0.14543|−0.14538|
|1.32|3.6186|3.6229|3.6240|
|1.3264|8.2410|8.4092|8.4574|

The simple idea that the exterior focusing term necessarily pays for this cost on each finite interval fails these tests. At the highest amplitude the finest run gives terminal $-\log\lambda=2.2154$ at $T=4.0620$, with positive integrated cost. No inference about singular endpoint limits follows from these finite runs.


## 1.3 Amplitude ordering

**PROVED.** [Theorem 28](ROUND3_AMPLITUDE.md) gives a uniform small-data ordering theorem. In $r(0,v)=v$ gauge take $\partial_v(r\phi)(0,v)=s h(v)$ with smooth $h$ constant near zero. Set $e=s\sup |v h'|$. For sufficiently small absolute $e$ on the triangle,
\[
                 s\partial_s K\ge(2-Ce^2)K,\qquad K=-\log\lambda.
\]
It is strict monotonicity on every nontrivial ray for nonconstant data on the prefix. There is no bound on the number of scales or total variation. The key estimate is a relative energy error even where the leading signal is arbitrarily small. The proposed sharper inequality is equivalent to monotonicity of $(1-\lambda)/s^2$. Coefficient positivity would suffice but is logically stronger.


## 1.4 Gravitational perturbations

**PROVED with explicit stability hypotheses for the global assertion.** [Gravitational family](ROUND3_GRAVITY.md) constructs compact nonspherical changes of the second fundamental form solving the constraints exactly. A relatively open dense subset of this infinite-dimensional parameter ball breaks spherical symmetry, as detected by a spacetime Weyl pseudoscalar. Every parallel line in a specified direction meets its zero set at most once. The perturbations are outside the causal past of a prescribed spherical annulus. Subject to the stated dispersive stability hypotheses, there are future causally geodesically complete nonspherical developments retaining the round-one ratio approaching $1/4$. This concerns a family of exact constraint changes. Completeness of a conformal boundary in a specified compactification is not inferred.


## 1.5 A smooth genericity reduction

**PROVED.** [Theorem 29](ROUND3_SUPPORT.md) shows the incomplete set is $F_\sigma$ and gives a necessary contact property for it to be nonmeagre. In every chosen two-dimensional plane there must be a translate containing a circle arc or segment of incomplete data with no earlier loss of escape than at its midpoint. On a straight line one gets quadratic lower support. The sufficient test using (29.2) asks for growth faster than $(V-u)^{-1/2}$ along some sequence for each direction of a fixed plane. Along the arcs themselves unbounded growth suffices. These are sufficient conditions for residual smooth completeness. They do not require monotonicity.

**NUMERICAL.** [Transfer tests](code/transfer3.jsonl) at the three amplitudes of 1.2 give $G=0.44985,1.07380,1.86644$ for the finest grid. This is $\log(\kappa_{\rm start}/\kappa)$, distinct from $-\log\lambda$. At the largest amplitude the left side of the finite-time analogue of (27.4) at $c=1$ is about $1.62$, well above $-1$.


## 1.6 Extending the mass-variance argument

**PROVED.** [Section 30](ROUND3_OPERATOR.md) rewrites the evolution of the square root of the mass density as a linear integral equation with coefficients obtained from the geometry of all intervening cuts. It tests the symmetric part of a signed operator. Removing the first Taylor terms of the incoming data gives a way to test even fast lapse decay.


The mass-variance test is (30.2), with the Taylor projection in (30.4).

**NUMERICAL.** On finite windows ending at $u=0.8$ the largest estimated eigenvalues of the symmetric part at grid 1600 were $0.1584,0.6635,1.4789$. Removing the leading smooth mode on each cut reduced the third value to $0.7525$ but also removed about 56 percent of the actual mass norm squared. The lower bound in (30.4) is no longer one. [Computations](code/operator3.jsonl).

## 1.7 Two sharp regimes and a counterexample

**PROVED.** [Theorem 31](ROUND3_FLUX.md) proves the sharp differential inequality for short initial segments at arbitrary bounded amplitudes. It also proves it for all sufficiently distant endpoints at fixed outgoing time and sufficiently small amplitudes for compact profiles. The proof uses an exact positive flux correction. Ordering of the additional shift between later cuts is false. A small added signal cancels the cubic tail at twice the amplitude. This does not reverse the total shift from the initial cone.


## 1.8 A failed operator bound

**PROVED.** [Theorem 32](ROUND3_MODES.md) removes the loss from cutwise projection for two-sided power bounds $b\asymp x^\alpha$ in a nonresonant range using a single projection in spacetime. But if $1/3<\alpha<1$, $F$ stays uniformly positive and $H-3\mu$ is nonzero on a fixed terminal-ray segment, the symmetric supremum diverges at least as $x_L^{(1-3\alpha)/2}$, even with either finite polynomial projection. Narrow packets in the trial functions cause this effect. This is a counterexample to the operator strategy as a universal contraction test in that range, conditional on the specified geometry.


## 1.9 Removing the spurious inputs

**PROVED.** [Theorem 33](ROUND3_MEMORY.md) uses the actual field on a narrow band next to the terminal ray. Assume (32.1) and uniform bounds through order $m$ for the rescaled signed cubic source there. Each negative exponent $1-2\alpha+i(1-\alpha)$ gives one exact cancellation at the terminal label. A zero exponent requires a bounded primitive. Off these resonances, data from times $[t-L,t+L]$ reconstruct the mass profile at $t$ with exponentially small error. For $\alpha<1/2$ this uses only a bounded source on the band and only earlier times. The moments constrain smooth naked solutions. Their independence under perturbations is unknown.


## 1.10 From local ordering to dispersion

**PROVED conditionally.** [Theorem 34](ROUND3_INTERVAL.md) needs order only on connected regular components to deduce a global initial interval of unlimited escape. Even the weaker ratio comparison of 34.3 suffices for this interval. With the sharp ordering and the single lapse test (34.2), the incomplete amplitudes have Lebesgue measure zero. If valid universally, this would give both residual smooth WCC and almost every amplitude on every line. The lapse test holds in the two-sided power regime of Section 32 with $\alpha>1/2$ and can fail on the entire past cut for smaller exponents.


## 1.11 A shape-independent sharp theorem

**PROVED.** [Theorem 35](ROUND3_PULSE.md) settles the sharp amplitude question on a finite region for every sufficiently thin smooth pulse, with no restriction on internal oscillations. Fix $0<B<1$, $r(0,v)=v$. Take $j=\partial_v(r\phi)=s h$ initially, or take $r\phi_v=s h$, with $h=0$ through $1-\epsilon$ and $\int_0^1h^2=1$. For $u\le B$, $u\le v\le1$, strict nontrapping is exactly an initial interval of $s^2$ ending at $\log(1/B)+O_B(\epsilon)$. Every larger amplitude produces a trapped sphere there. Up to this threshold
\[
        \partial_{s^2}[(1-\lambda)/s^2]\ge (u/4)(\int_0^v h^2)^2 .
\]
In particular the proposed sharp inequality holds throughout that interval on all those rays. The result uses a uniform two-derivative estimate even through zero expansion and a renormalization on each prefix. The pulse has not yet reached the axis in this region. This remains a finite-region statement.


## 1.12 Last escape and the full exterior

**PROVED.** [Theorem 36](ROUND3_EXTERIOR.md) takes the same pulses with $h$ supported entirely in $[1-\epsilon,1]$. The last escaping label is $U_s=e^{-s^2}+O(\epsilon)$ uniformly over the shapes and squared amplitudes in any compact subinterval of $(0,\infty)$. These developments have complete future null infinity for sufficiently small widths. For $0\le s^2\le Z<\log(1/B)$ sharp amplitude ordering holds for $u\le B$ and **all** $v\ge u$, including arbitrarily large radius. The proof compares the exterior with a vacuum solution through two amplitude derivatives. The approximation of $U_s$ alone cannot distinguish arbitrarily close amplitudes.


## 1.13 Strict ordering of the event horizon

**PROVED.** [Theorem 37](ROUND3_HORIZON.md) improves (36.1) to a derivative estimate. On every fixed compact interval of positive squared amplitudes, for sufficiently small widths,
\[
                \frac{dU_{\sqrt z}}{dz}=-e^{-z}+O(\epsilon).
\]
This orders arbitrarily close amplitudes. In radius coordinates a differentiated scalar energy grows more slowly than the rate of backward contraction of the horizon rays. This allows differentiating the limit defining the horizon. No scattering or horizon stability result is assumed.


## 1.14 Sharp ordering arbitrarily close to the event horizon

**PROVED.** [Theorem 38](ROUND3_ORDER.md) gives the sharp inequality at every point in the escaping region of every sufficiently thin pulse of Section 36 on the prescribed positive compact amplitude interval. In particular no uniform separation from the horizon is needed. Section 38.5 gives a relatively initial interval of strictly untrapped amplitudes for every fixed finite observation with $v\ge1$ in that range. A moving lower endpoint in the scalar energy estimate controls the long exterior after a late exit from the horizon neighborhood. This does not address arbitrary pulse widths or the transition from dispersion as $s\to0$ for a fixed narrow pulse.


## 1.15 A single crossing for each prescribed ray

**PROVED.** Fix $0<A<B<1$ before choosing the width. For all sufficiently thin pulses as in Section 36 and all $u\in[A,B]$, the set of squared amplitudes for which the ray lies in an escaping regular prefix is exactly $[0,Z_H(u))$, including the flat datum. For each $v\ge1$ the finite strictly untrapped prefixes through $(u,v)$ give $[0,Z_v(u))$. [Theorem 40](ROUND3_CROSSING.md) gives
\[
 \begin{aligned}
  Z_H(u)&=-\log u+O(\epsilon),& Z_H'(u)&=-1/u+O(\epsilon),\\
  0\le Z_v(u)-Z_H(u)&\le C\epsilon e^{-\beta_*(v-1)},&
                       Z_v'(u)&=-1/u+O(\epsilon).
 \end{aligned}
\]
Here $\beta_*>0$. For fixed data the finite thresholds converge in $C^1$. The uniformity over shapes follows from controlling integrated energy and the differentiated scalar field at fixed radius. The proof uses the regular pulse rectangle, the backward horizon construction and the moving-interval energy estimate. It requires no assumptions on spectral stability or a radiation law.

**NUMERICAL.** At squared amplitude 0.5, $e^{-0.5}=0.606531$ to six decimals. For the oscillating bump, the two numerical escape and trapping tests bracketed the label at about 0.59751–0.59786 for width 0.02, then 0.60427–0.60436 for width 0.005. These are unvalidated numerical brackets. The narrow-width centered slope was about −0.606. [Section 39](ROUND3_NUMERICS.md) gives the methods and all output keys.

## 1.16 What failed

**PROVED.** The later-segment reversal in 31.5 prevents proving global amplitude order simply by ordering every incremental shift. The positive correction in 31.2 has a boundary term whose sign cannot be dropped when seeking a lower bound for the bulk term. The trial functions in 32.4 show why uniform control on all square-integrable inputs is too strong in part of the power-law range. Smoothness gives moment cancellations, but their effect on nearby solutions with a moving terminal label remains unknown.

**NUMERICAL.** At $s=1.3264$ for the Gaussian, $u=0.92$, $v=1$, the estimated curvature ratio of (29.2) was −1.375 on the finest grid. The measured amplitude length $\lambda/(-\partial_s\lambda)$ was about $7.2\cdot10^{-5}$. The estimates change appreciably under grid refinement. The sampled signs over a short parameter band do not establish the supremum in the test. At $u=0.8$, the squared discarded term of (33.2) for $m=0$ changed from 0.541 at lag 1.89 to 0.00160 at lag 3.77. A short truncation can lose more than the mass norm itself because of cancellation. No computed history here is certified singular. Two incorrect early quadratures in a fourth-order search were superseded as explained in 39.5.

**HEURISTIC.** I favor category for smooth genericity. A nonmeagre bad set would contain a whole neighborhood with a uniform affine-length bound. That allows the supporting-curve construction. A measure argument needs substantially more control on lines. Monotone labels and (34.2) would suffice, but even exact power bounds with exponent at most one half obstruct that simple test on the past cut. The thin-pulse estimates lose uniformity in the small-amplitude regime where the center can interact with the pulse. They consequently cannot be applied to exclude smooth critical collapse.

## 1.17 Next step and probabilities

**HEURISTIC.** The single most promising next step is to control the derivative of the scalar field along a perturbation of the past data with the terminal-label drift removed. Use the quadratic support direction of 29.4. Write its linearized equation in the fixed radial fraction of 30.1, keeping the differentiated outer-band coefficients of 33.1. The test is whether that variation forces a trapped sphere for shifts $o(\sqrt{V-u})$ in the last regular cuts. The difficulty is controlling the sign or the quadratic response after a long interval of large compactness. An argument based solely on time spent at high compactness loses the cancellations.

**HEURISTIC.** Subjective odds of proving the following with another sustained round of similar effort are 25 percent for a transverse instability criterion verified on a restricted family of rescaled histories, 15 percent for extending the single-crossing theorem through some interaction with a regular center, 10 percent for deciding unrestricted amplitude monotonicity or producing a full-ray counterexample, and 3 percent for residual WCC on the full smooth spherical space by these ideas. I put global SCC from the current line of work below 1 percent. These are research judgments without statistical calibration. No global SCC theorem is claimed.

## 1.18 Verification and search scope

**PROVED** labels in the files denote written proofs after an adversarial read, with external inputs and conditional hypotheses retained. They are not claims of independent publication, formal verification or priority. Parallel work included separate amplitude, mass and gravitational attacks. The horizon derivative and full exterior comparison each had two independent adversarial readers. The nonspherical completeness statement retains the precise stability hypotheses in its own file.

**CITED.** The local AC inputs are recorded in Sections 18, 20, 27 and 34. I rechecked [An, Chen and He, Theorem 1.1](https://arxiv.org/pdf/2612.33501) on the terminal Doppler condition. The nonspherical file records the opened statements and convention issues for Luk–Oh and Kilgore. The [search record](ROUND3_SEARCH.md) counts **79 third-round keyword queries**, including agent searches, excluding direct opens and in-paper finds. It covers arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. Some initial combined site filters were unreliable, so I repeated targeted searches with separate domains. Recent indexing remains uncertain. Nothing was posted or uploaded.

