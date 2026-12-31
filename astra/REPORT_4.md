# 1.0 Fourth round. Global strong censorship and vacuum collapse

30 December 2026

**PROVED, subject to the cited inputs in each file.** The strongest result is two-sided $C^0$ inextendibility on an open set of smooth $3+1$ Einstein–scalar data on $S^3$. Perturbations have no symmetry restriction. The sharpest black-hole result is an exact logarithmic extension threshold for charged geometry from two-ended spacelike data. These are different data spaces and different conclusions. Neither full censorship conjecture is resolved.

The labels apply to the paragraphs and proof blocks they introduce. PROVED means a proof here after an adversarial check, with any stated external hypotheses retained. CITED indicates external results. A numbered citation in a linked proof identifies the version used. A preprint dependency is not an independent verification of that paper.

## 1.1 Main results at a glance

| Status | Setting | Conclusion |
|---|---|---|
| PROVED with cited stability inputs | Smooth Einstein–massless scalar, $\Lambda=0$, closed $S^3$ | A neighborhood in the full smooth constraint space is continuously inextendible, both ends. |
| PROVED with cited stability inputs | Vacuum $T^{10}$, $\Lambda=0$ | A neighborhood of specified Kasner data has no continuous past extension. |
| PROVED with cited inputs including preprints | Spherical two-ended Einstein–Maxwell with neutral real massless scalar, $\Lambda=0$ | On the open dense subset of the relative neighborhood in 51, an extension with connection in $L\log^\alpha L$ exists exactly for $0\le\alpha<7$. |
| PROVED conditionally | Rotating Kerr, smooth weighted vacuum topology | A paired holonomy argument reaches weak $L^{4/3}$ with log losses under the quantitative hypotheses of 47. |
| PROVED | Four-dimensional vacuum | Restrictions on repeated smooth concentration, on homothetic collapse, and on continuous exits through regions with a nonflat limiting metric. |

## 2.0 Cosmological strong censorship without symmetry

**PROVED.** In [45.5](ROUND4_VOLUME.md) take the unit round metric $\gamma$, zero second form and scalar data $(0,\sqrt6)$, with $\operatorname{Ric}=d\phi\otimes d\phi$. [46.5](ROUND4_DIAMOND.md) proves continuous inextendibility of the entire maximal globally hyperbolic development for every smooth constraint datum in a sufficiently small neighborhood. Extensions use a smooth isometric open embedding into a connected smooth manifold with a continuous nondegenerate Lorentz metric. No equation is imposed across the boundary. The initial slice of a perturbation need not have constant mean curvature. For instance every sufficiently close smooth spatial metric $h$ occurs with data $(h,0,0,\sqrt{R(h)})$.

**CITED.** The compact-slab input is Ringström, *The Cauchy Problem in General Relativity*, Theorem 15.10 with its proof, Proposition 9.17 and Theorem 16.6, opened. The end estimates use [Oude Groeniger, Petersen and Ringström](https://arxiv.org/pdf/2309.11370), Proposition 70 and Theorem 90, opened, numbering of v3. I use the arXiv text as a research input. The distinction between their comparison frame and actual data matters for the repeated background exponents. Details of the required norms and stability statements are in 45.2–45.4 and [45.8](ROUND4_SCALE.md).

**PROVED.** First I obtained a volume bound using the integrability of observer acceleration, in 45.1. Mere continuity does not give this bound. The second proof uses normal coordinates on a ball whose physical size is proportional to inverse mean curvature. A hypothetical smooth timelike exit can become almost null in these coordinates. The key estimate in 46.2 controls a metric error by a squared bivector norm. A boost amplifies a bivector by at most its largest singular value. This keeps the curvature expansion uniform. A region filled by broken timelike paths has more volume than the extension chart permits. A radial homotopy keeps every path inside the chart, without assuming strong causality of the extension.

**CITED.** The diamond volume comparison has precedent in [Pengyu Le](https://arxiv.org/pdf/2507.23097), Theorem 1.7, opened. Its extension hypotheses are discussed in 46.6. The proof here works with pairs of interior points.

## 2.1 Vacuum and the limit of a rescaled neighborhood

**PROVED.** The Ricci correction vanishes in vacuum. [48](ROUND4_RIGIDITY.md) instead uses every timelike ordered pair in a countable dense subset of a chart diamond. After boosting, rescaling and taking a subsequence, the limiting metric must be flat on an open diamond. The proof recovers a linear Lorentz map from equality of lengths. There is no prior bound on the change of coordinates to the extension.

**PROVED.** [48.5–48.6](ROUND4_KASNER.md) applies this to the open vacuum class in 45.6 with ten spatial dimensions. The two multiplicities of the comparison exponents are three and seven. There is always a transverse direction with a definite tidal component. Only the collapse end is treated.

**PROVED.** In four dimensions the pointwise test can fail in special null directions. [49](ROUND4_TIDAL.md) forces zero transverse tidal curvature along an entire limiting null geodesic if the unboosted limit is nonflat. No such segment exists in vacuum Kasner with distinct exponents. Thus even one sequence of these limiting neighborhoods along a proposed exit rules it out under the stated uniform chart hypotheses. Other scales can behave differently. The missing step for general vacuum developments is obtaining such neighborhoods along every candidate exit.

## 3.0 Charged black holes from spacelike data

**PROVED under the stated inputs.** [51](ROUND4_BOTH.md) gives an open dense subset of a neighborhood of a deformed future-admissible Reissner–Nordström bridge. The topology uses all finite Luk–Oh $d_{k,3}$, relative to smooth two-ended spherical constraints with fixed nonzero Maxwell charge and compact scalar support allowed to vary. A compact change of Cauchy slice allows the two past radiation tests as well as the two future tests. Openness is relative to this class. The initial data need no prescribed interior flux.

**CITED.** [Luk–Oh I](https://arxiv.org/pdf/1702.05715), published in [Annals of Mathematics](https://doi.org/10.4007/annals.2019.190.1.1), Theorems 3.14, 5.1, 5.5, 6.2–6.3 and the proof of Corollary 3.21, opened. The sharp exterior derivative tail uses [Gautam](https://arxiv.org/pdf/2412.17927), Theorems 1.15 and 10.17, opened. [Van de Moortel](https://arxiv.org/pdf/2510.07431), Lemma 7.1 and (7.10), opened, gives related interior estimates. [41](ROUND4_TRANSFER.md) supplies a proof of the needed transmission independent of the sketched lemma.

**PROVED.** If $v^4r\phi_v$ tends to $A_*$ on the event horizon in the specified gauge, the corresponding early interior limit is
\[
       D=\tfrac12(r_+/r_-+r_-/r_+)A_* .
\]
In particular $v^8 r r_v\to-D^2/(2\kappa_-)$ along compact portions of a positive-radius face. The proof controls the entire transition by one integrable kernel in $u+v$. Integrated blow-up by itself does not specify the borderline logarithm.

**PROVED under cited inputs.** For $B_j(t)=1/[t\log^j(1/t)]$ near zero, [42](ROUND4_ORLICZ.md) gives metric extension exactly when $\Phi(c B_8)$ is integrable for some $c>0$ for a finite Young function $\Phi$. At exponent 7 an additional divisor $(\log\log)^\beta$ allows extension exactly for $\beta>1$. [43](ROUND4_FIELD.md) uses $B_4$ for the scalar gradient, with power-log threshold 3 and optimal modulus of order $\log^{-3}(1/t)$. The scalar statement assumes a continuous scalar and a continuous metric with integrable weak first derivatives. The metric-only statement imposes no scalar condition on the added region.

**CITED dependency.** The full reduction to an open Cauchy face uses the proof of Theorem 1.1 of [Yangcheng Li, Hexagon manuscript](https://hexagonmath.org/pdf/2612.01235v1), especially Proposition 4.2, opened. The link identifies the exact source. I have not independently verified its entire zero-radius argument. [52](ROUND4_POSITIVE.md) proves the reduction directly when the entire bifurcate boundary has positive radius, with attribution to Li's methods. [Dafermos](https://arxiv.org/pdf/1201.1797), Theorems 3 and 7, opened, supplies that geometry under his smallness hypotheses. I do not infer those hypotheses from the topology of 51.

**HEURISTIC limit.** The scalar in these theorems is electrically neutral. For a genuinely charged complex field, the real cooperative transport and conserved Maxwell charge used here fail. I found no adequate replacement producing the required tails on both exteriors from an open spacelike class. The earlier characteristic result in ROUND2_CHARGED.md does not close that gap.


## 4.0 Rotating holes

**PROVED conditionally.** [47](ROUND4_KERR.md) gives a Baire category conclusion in a weighted smooth neighborhood of the two-ended bridge for fixed $0<|a|<M$. It excludes continuous extensions with weak-$L^{4/3}$ connection, even with any fixed logarithmic loss as specified in (47.1), on a residual set. It requires the branch selection, matched geodesic observations, metric derivatives and full curvature signal in 47.1. The proof subtracts two holonomies before bounding Taylor errors. Estimating the two errors separately would lose the small amplitude needed at this exponent.

**CITED dependency.** [OpenAI, September 2026 manuscript](https://github.com/openai/math/tree/main/preprints/Generic-Future-Inextendibility-with-Square-Integrable-Connection-Near-a-Fixed-Kerr-Spacetime-September-23-2026), Theorem 1.2 and Sections 2–7, opened in the Kerr investigation. Its stated theorem concerns square integrability. The enhanced estimates needed here are explicit hypotheses. I have not validated the underlying nonlinear vacuum construction. No unconditional generic Kerr result or sharp Kerr threshold is claimed.

## 5.0 Vacuum naked singularities

**CITED.** [Rodnianski and Shlapentokh-Rothman](https://arxiv.org/pdf/1912.08478), Theorem 1, opened, gives the exterior. [Shlapentokh-Rothman](https://arxiv.org/pdf/2204.09891), Theorems 1.1–1.3 and Remark 1.2, opened, gives the interior and gluing. The complete characteristic data have a transverse loss at the past cone. The theorem has $C^{1,s}$ transverse regularity in an adapted coordinate and arbitrarily high prescribed finite tangential regularity. It gives incomplete future null infinity.

**PROVED.** [44](ROUND4_VACUUM.md) gives a lower bound on initial curvature energy required to reproduce a nonflat patch at scale $\tau$. With logarithmic deformation coefficient $c<1$ this cost grows at least as $\tau^{-(1-c)}$. A separate conservation argument proves flatness for a timelike homothety generating a regular null side. It loses its positivity and flux control when the scaling field becomes spacelike.

**CONJECTURE / status.** I found no proof deciding general nonlinear stability of the glued vacuum examples, or smooth regular-center asymptotically flat vacuum naked collapse in four dimensions. The deformation assumptions were not verified for those examples. No claim of instability follows from a lower bound on the cost of smooth approximation. A continuous-extension obstruction does not establish visibility from infinity or completeness of null infinity.

## 6.0 Evidence, uncertainties and next step

**NUMERICAL.** [50](ROUND4_NUMERICS.md) records 28 cases with [script](code/check4.js) and [output](code/check4.jsonl). At coordinate speed $0.999999$ the measured normalized small-step coefficient was $0.05050$ versus a predicted $0.05000$. The first implementation used the wrong upper-half ball radius. I corrected it and reran the tests. Kasner rays initialized with zero tidal signal developed a nonzero signal in each sampled distinct-exponent case. No proof uses these computations.

**HEURISTIC.** [Search record](ROUND4_SEARCH.md) gives 177 keyword searches, including the independent investigations, excluding opens and finds. I make no priority claim. The checks in the linked files are internal mathematical review. They are not peer review.

**HEURISTIC probabilities.** These are subjective chances of making the indicated step in one further round of comparable effort. They are not probabilities that the conjectures are true.

| Open step | Chance |
|---|---:|
| Check the hypotheses of 49 for a nontrivial inhomogeneous four-dimensional vacuum class from existing evolution estimates | 45% |
| Verify the full near-Kerr hypotheses of 47 from independent established estimates | 5% |
| Close the two-exterior charged complex scalar problem from an open spacelike class | 5% |
| Prove instability or smooth realizability of the twisted vacuum naked examples | 3% |
| Resolve either general asymptotically flat conjecture by this program in that time | below 1% |

**HEURISTIC next step.** The most promising target is four-dimensional vacuum strong censorship via 49. Seek normal neighborhoods of fixed rescaled size with a distinct-exponent Kasner limit along just one subsequence of each possible exit. First test this against the actual spatial derivative losses in inhomogeneous vacuum evolution estimates. If the neighborhoods exist, the null-geodesic argument already excludes even continuous exits. A bound just on curvature at the centers cannot replace them.

