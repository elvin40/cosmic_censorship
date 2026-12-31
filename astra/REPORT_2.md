# 1.0 Cosmic censorship, second round, 2026-12-30

**PROVED** means a proof in the linked file with an adversarial check, subject to the stated **CITED** results. It does not imply peer review or priority. The two general conjectures remain open. The main results concern the topology of the exceptional set and the distinction between changing the past of a singularity and changing only its exterior.

## 1.1 Weak censorship in a full data space

**PROVED.** [Theorem 20](ROUND2_AC.md) gives an open dense set of complete data for the spherical real Einstein massless scalar field with zero cosmological constant. The data are on a complete outgoing cone from a regular vertex, $r=v/2$. Fix the vertex value and use $f=r\phi_v$ with $f(0)=0$, locally absolutely continuous, in the norm
\[
                   \|f'\|_1+\|f/v\|_1+\|f\|_2 .
\]
Call this space $X$. One may add any countable list of critical $W^{1/p,p}$ norms for $1<p<\infty$, and fix the scalar limit at infinity. [Theorem 18](ROUND2_ESCAPE.md) also allows a finite radiation limit with the norm in 18.5. The result says that even the closure of incomplete data has empty interior in each stated space.

**PROVED.** Theorem 18 derives the global reduction from the local AC theory. In the escaping exterior completeness is equivalent to divergence of the integral of the limiting $-r_u$ in the outgoing label. Finiteness bounds the last escaping label and gives a single distant cut with uniformly large radius. A backward bound for $1-2m/r$ then forces center breakdown. At the resulting terminal cone the lapse tends to zero. Theorem 20 inserts a smooth bump just outside its foot. At one fixed positive inner radius the bump violates the variance bound from round one, with room to spare. Compact stability excludes a whole neighborhood from the bad set. Smallness of the bump in the smooth topology does not follow.

**PROVED.** [Theorem 15](ROUND2_SLICES.md) gives relative open density on every closed affine section of finite codimension and separately at each fixed initial mass in the spaces specified there. On fixing one exceptional past the bad section is shy. A compact line segment and a full-support Gaussian can each witness this. There are disjoint translated complemented copies of $\ell^1$ through exceptional data, each meeting the ambient exceptional closure only at its base. The directions can depend on the past.

## 1.2 The obstruction in stronger topologies

**PROVED.** [Theorem 12](ROUND2_DIFFERENCE.md) bounds the rms difference of two nontrapping continuations of the same past. Write $t=\log(R_0/R)$ along the terminal cone, $K=\lambda/(1-2m/r)$ there, $G=\log(K(0)/K(t))$ in time notation, $B(t)=\max_{s\le t}(s-G(s))$ for $s\ge0$ and $N=1+t+G$. At initial width proportional to $e^{-B}N^{-5}$ the rms is $O(e^{-G}\sqrt N)$. With the one-sided growth bound (13) the width improves to a small multiple of $R/K$ and the rms to $O(K)$. Subtraction cancels the common incoming forcing.

**PROVED.** [Theorem 14](ROUND2_HIGHER.md) implies that off a closed nowhere dense set an incomplete datum must obey
\[
          G\le\beta B+(5\beta+1/2)\log N+O(1).
\]
Here $\beta=1-1/q$ for local $W^{1,q}$, $1<q<\infty$, and $\beta=k$ for $C^k$, always in addition to $X$. In the smooth topology some finite order must work. The lower time average of $2m/R$ must be at most $\beta/(1+2\beta)$. This is strictly less than $1/2$ even in the smooth case. There is no assumed uniform gap from trapping.

**PROVED.** [Theorem 16](ROUND2_SPARSE.md) refutes a universal divergent lower focusing rate in $X$. For any increasing divergent function, exceptional data can have $G$ and the Doppler exponent eventually below it, yet both diverge. Compactness $2m/r$ is uniformly arbitrarily small, the scalar has no limit at the missing center point, every earlier ray escapes, and the normalized transverse affine lengths remain bounded. [Section 17](ROUND2_CRITICAL.md) puts the same examples in every critical fractional space above. The construction uses pulses at widely spaced logarithmic radii. The derivative estimate gains damping in the number of larger pulses, independent of the gaps. These examples fail every positive Hölder exponent at the foot.

**PROVED.** [Theorem 19](ROUND2_BALL.md) gives a converse under small terminal bounds (19.1). Here $K$ is a function of radius. At widths $y=z/K(z)$ divide the rms of the exterior change from the constant trace by $K(z)$. A small supremum and small total mass suffice for incompleteness. A finite supremum is necessary even for membership in the ambient bad closure. The proof controls the scalar after subtracting the prescribed exterior change. The resulting integral inequality in the ratio $x/z$ has an integrable kernel. This tests a whole family of continuations, including spiky ones.

## 1.3 Strong censorship and vacuum shear

**PROVED with cited inputs.** [The charged theorem](ROUND2_CHARGED.md) starts with smooth subextremal characteristic data of Van de Moortel with $|f|+|f'|\le C v^{-s}$ on the event horizon, $s>1/2$. On an early positive-radius Cauchy-horizon strip a continuous metric crossing with connection in $L\log^a L$ exists exactly when $\int v^a|\phi_v|^2dv$ is finite on one interior ray. The signed-current correction in (2) gives a sufficient obstruction entirely on the event horizon. For a nonempty relatively open class the exact range is $0\le a<2s-1$. This excludes every $L^p$ connection for $p>1$ in the specified crossings.

**PROVED.** [Theorem 13](ROUND2_RESIDUAL.md) gives the same threshold on a residual set of free massless charged horizon profiles in a weighted space with vanishing weighted tail. Along a sequence their remaining derivative energy is smaller than every fixed inverse power. [The matter theorem](ROUND2_MATTER.md) gives a separate one-ray test for scalar $W^{1,1}$ with integrable potential. It can fail even when the metric admits $W^{1,1}$ crossings.

**PROVED with cited inputs.** [The vacuum shear result](ROUND2_SHEAR.md) proves a local nonspherical logarithmic obstruction and realizes it in exact vacuum metrics. For the bifurcate profiles in Section 1.7, conditional on Li's geometric inputs, the connection threshold is $a<\sigma-1$ for radiation of order $1/(|V|\log^\sigma(e/|V|))$. These are singular characteristic models. No asymptotically flat gravitational collapse construction is given.


## 1.4 The precise transition with fixed past

**PROVED.** [Theorem 21](ROUND2_FIBER.md) turns the two-sided estimate into a dichotomy. On any Banach space of exterior changes continuously included in $X$, either some open ball gives incompleteness, or the ambient exceptional closure cuts each line in a suitable fixed direction at most once. For $C^\beta$ and $W^{1,q}$ changes, $\beta=1-1/q$, the first alternative holds exactly when $y(z)^\beta/K(z)$ stays bounded.

For a logarithmically periodic train of pulses with $G(t)=pt+O(1)$ the past is genuinely $C^\beta$ at $\beta=p/(1-p)$. At that exponent incomplete continuations contain an open ball. Below it complete continuations contain an open dense set. The past fails the endpoint Sobolev test. In fact every past in this pulse construction that belongs to $W^{1,q}$ has a shy bad section in the corresponding Sobolev topology.


## 1.5 A stronger full-space genericity result

**PROVED.** [Theorem 23](ROUND2_UNWEIGHTED.md) is the main advance on higher regularity. In $X$ with local $W^{1,q}$, for **every** $1<q<\infty$, there is one closed nowhere dense set outside which any incomplete solution must have $2m/r$ above a universal positive threshold arbitrarily late in its last past triangle. The same holds with local little Hölder regularity of any exponent in $(0,1)$. Little Hölder means the Hölder quotient vanishes uniformly at small distances on each compact interval. There is no imposed rate of focusing and no self-similarity. A one-sided Lipschitz bound at the initial foot rules out the uniformly small geometry deterministically.

The argument has two sides. If the geometry stays small and the initial modulus on the past side is $o(h^\beta)$, the quotient $y(z)^\beta/K(z)$ must be unbounded. Otherwise radial variance and transport give a contraction for the square root of the terminal mass ratio on dyadic scales. A first application forces that ratio to vanish. A second gives power decay, contradicting infinite Doppler shift. On the exterior side an unbounded quotient permits arbitrarily small smooth bumps in the indicated topology that leave the ambient bad closure. The first version, [Theorem 22](ROUND2_PAST.md), needed extra power decay of compactness at the axis. The exact variance identity (23.3) and the split at the mass-dependent radius in (23.4) remove that assumption.


## 1.6 Vanishing compactness is insufficient

**PROVED.** [Theorem 24](ROUND2_LOG.md) constructs a second family. The scalar extends continuously to the missing point as a function and $2m/r\to0$ from the entire determined side. Yet the Ricci contraction is essentially unbounded on the past side and future null infinity is incomplete. The pulses now have amplitudes proportional to the inverse square root of their index. For every $c>1/2$ this realizes $K(x)\asymp(1+|\log x|)^{-c}$. With the past fixed there is a relative open ball of incomplete continuations in $X$ with little modulus $\log^{-c}(e/h)$ near the foot. This counterexample pinpoints where the second use of power regularity in Theorem 23 matters.


## 1.7 Through the naked point

**PROVED.** [Theorem 25](ROUND2_VERTEX.md) uses a reflected member of the decaying pulse construction. There is a Cartesian chart across the missing point in which the metric is continuous and nondegenerate, both metric and scalar belong to $W^{1,4}_{\rm loc}$, and the Einstein and scalar equations hold in distributions. The squared Ricci contraction is essentially unbounded. The identification on the original side is $C^1$. This example has rough initial data. The chart does not preserve the regular characteristic center gauge.

The time coordinate uses areal radius and integrated axis derivatives on the two sides. The large transverse derivative cancels from each metric formula. Fourth powers are summable over logarithmic shells. Strong local $L^2$ convergence of first derivatives passes the nonlinear terms in the equations. Thus failure of the characteristic center criterion can coexist with a local weak Einstein extension.


**PROVED.** [Theorem 26](ROUND2_ENDPOINT.md) makes that extension sharp for suitable pulse shapes. Among continuous metric extensions attaching an endpoint to the regular axis by a $C^1$ isometric identification on the interior, the exact connection range is $L^4\log^d L$ for $0\le d<3$. For the scalar gradient it is $0\le d<1$. Symmetry of the extension is unnecessary. The proof selects regions where the gradient is uniformly timelike. In the new chart the positive Euclidean trace of Ricci controls the same change-of-coordinates factors that occur when differentiating a test function. Section 26.4 proves the weak change-of-coordinates step using difference quotients. The lower bounds at both endpoints give divergent harmonic series. These thresholds concern the naked point. They differ from the charged null-face thresholds of 1.3.

## 1.8 What the results rely on

**CITED.** The following texts were opened. [Christodoulou 1999, Theorem 4.1](https://arxiv.org/pdf/math/9901147) gives disjoint two-parameter planes through exceptional BV data. [An and Tan, Theorem 9.1](https://arxiv.org/pdf/2402.16250) treat AC data with a transverse direction. [Junbin Li, Remark 1.7 and Theorem 1.2](https://arxiv.org/pdf/2508.07655) discusses Baire genericity and the self-similar instability threshold. [Singh, Theorem 2](https://arxiv.org/pdf/2210.11325) constructs exteriors for approximately self-similar interiors. The opening for this work was to control the **closure** of incomplete data using a finite witness, then compare that witness with the regularity forced by the past. The global proof here uses [An, Chen and He, Theorem 1.1, Proposition 7.1 and Appendix A](https://arxiv.org/pdf/2612.33501). Their local existence, stability and finite-Doppler extension arguments remain external inputs. Section 20.2 lists the exact portions. The main WCC conclusions are conditional on this AC theory. [An, Chen and Singh, Theorems 1.1–1.3](https://arxiv.org/pdf/2610.20468) concern a more regular small-mass problem. I have not proved their numerical threshold for rough data.

**CITED.** [Dafermos, Theorems 1.1–1.2](https://arxiv.org/pdf/gr-qc/0307013) treats continuous extendibility and mass inflation in the neutral scalar model with charge. [Luk and Oh I, Theorem 3.14](https://arxiv.org/pdf/1702.05715) gives global generic $C^2$ inextendibility for its two-ended problem. [Van de Moortel, Theorems A–C](https://arxiv.org/pdf/2001.11156) distinguishes the charged interior and the central obstruction. Here the exterior-to-interior transfer uses [Van de Moortel, Proposition 4.11, Proposition 5.1 and Lemma 5.2](https://arxiv.org/pdf/1704.05790), including the estimates before imposing the eventual lower tail bound. The separate scalar obstruction uses [Kehle and Van de Moortel, Theorem III Part 1](https://arxiv.org/pdf/2105.04604). Their Theorem IV discusses a double-null extension restriction. The affine crossing here need not have extendible double-null coordinates.

**CITED.** The current argument credits [Yangcheng Li, Lemmas 2.1–2.2 and Proposition 2.3](https://hexagonmath.org/pdf/2612.01235v1). That direct Hexagon identifier conflicts with an unrelated arXiv record as documented in [the literature notes](LITERATURE.md). For the bifurcate vacuum examples we use [Li, Propositions 5.1–5.3 and 6.3](https://hexagonmath.org/pdf/2612.01346v1) as geometric inputs. The plane-symmetric vacuum example is checked directly. I make no claim about publication status or independent certification of the recent texts.

## 1.9 What failed and what remains

**HEURISTIC.** A single continuation estimate lost control of the constant part of the radiation. Subtracting two with identical pasts solved that problem. Trying to force a universal rate of focusing failed by Theorems 16 and 24. Treating the exterior alone also fails at the critical regularity by Theorem 21. Interior perturbations may change the terminal label itself.

**PROVED scope.** Theorem 23 deals with the regime of uniformly small compactness. It leaves the large or recurrent concentration regime open. Theorem 14 imposes an average bound there but does not preclude arbitrarily narrow episodes of high compactness. The smooth topology tests some finite number of derivatives, which can be arbitrarily large. The fixed-amplitude perturbation of Theorem 20 costs inverse powers of its width in those norms. No smooth generic WCC theorem follows. The first-round $1/4$ is a sharp leading mass bound for nontrapping, not an if-and-only-if test on every individual annulus.

**PROVED scope.** The charged statements concern the crossings defined in Section 1.1 of the charged file. They allow nonsymmetric extensions but require a positive-measure family of timelike chart lines reaching an open face. The open class uses the weighted norm $\sup v^s(|f|+|f'|)$ with compact smooth convergence on the characteristic rays. The residual result uses the smaller space where that weighted quantity tends to zero. Neither gives a map from open spacelike data to these horizon classes or a reduction of all global extensions to those crossings. The weak vertex extension is a separate uncharged example. The shear result does not yield generic vacuum SCC.

**CONJECTURE.** My subjective chances of obtaining the following further results with several months of focused work are about 30% for a version of Theorem 23 allowing isolated intervals of large compactness, 15% for unconditional open dense WCC in at least one fixed local $W^{1,q}$ topology with $q>1$, 3% for full smooth spherical WCC, 15% for producing the sharp charged crossing threshold from an open spacelike class, and below 1% for unrestricted nonspherical WCC or SCC by this strategy on that horizon. These are forecasts for research progress. They do not measure the probability of the conjectures being true.

**HEURISTIC. Single most promising next step.** Try to replace the uniform absorption in (23.8) by a bound accumulated over several consecutive dyadic scales. At a high-mass cut the local transfer constant can be large. The question is whether repeated such losses necessarily force the growth of $G$ that already contradicts Theorem 14. The first test is to charge the near-axis cost in (23.4) to a sum of terminal mass ratios on adjacent scales. Concentration at radius much smaller than $x$ is the unresolved case. This would use the past and exterior estimates together without assuming a lower rate that the examples disprove.

## 1.10 Audit and search record

**HEURISTIC assessment of evidence.** The arguments received second passes and independent adversarial checks, including the time-coordinate change, the axis cutoff, the two Gronwall estimates in Section 19 and the uniform constants in (23.8). The strongest claims still merit independent human review. Priority is unverified. No numerical evidence is claimed. Exact transport calculations and analytic examples decided the tests used here.

The reconstructed second-round count is **107 keyword queries**, counting retries and agent reports and excluding page opens and in-document finds. The running counts were 42 before the first interruption, 37 in the next group, eight further queries on the global and exterior steps, then 20 on the recent endpoint, small-compactness, extension and coordinate-change work. The 45 searches in round one are separate. Searches included arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv, with some combined domain filters. Coverage of recent uploads by those indexes cannot be guaranteed. No external posting or uploading was done. The running history is in [NOTES.md](NOTES.md).
