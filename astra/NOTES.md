# Research log

## 1.0 2026-12-30. Start

HEURISTIC. I will look for local mechanisms in spherical symmetry. For WCC I will examine scalar concentration and focusing. For SCC I will examine transport of rough tails at an inner horizon. I will check both ideas against the literature. No claim of novelty. The files in this directory are the only local inputs.

## 1.1 2026-12-30. First reductions

HEURISTIC. In an untrapped strip the mass difference loses energy through the difference of two squares. Optimizing over the inner transverse scalar derivative seems to cost width times a logarithm. A possible way to beat this is to project off the coherent mode sourced by the inner edge. I will test this.

CITED. Cameron and Sbierski, arXiv:2609.05167, Theorem 1.1 (opened), give a transverse radius obstruction in the strongly spherical, locally topologically equivalent class. HEURISTIC. The mixed radius equation transports the obstruction uniformly. Conversely its failure should give absolute scalar variation by a dyadic estimate. An affine coordinate should remove the derivative of the conformal factor. A direct area and length proof may suffice for necessity.

Search hygiene. One index associated an apparent censorship paper with 2612.01235. The opened arXiv paper was about racks. I discard the index claim.

## 1.2 2026-12-30. Correction and extension strategy

CITED. The direct Hexagon PDF at https://hexagonmath.org/pdf/2612.01235v1 is in fact a separate text attributed to Yangcheng Li. Lemmas 2.1 and 2.2 (opened) give an angular current argument without symmetry of the extension. I will give the calculation and credit it. I do not use the PDF's global conclusions or assume its bibliographic identity is certified.

HEURISTIC. The affine gauge may work even at p=1 with no bounded variation assumption on the scalar. Raychaudhuri bounds the first moment of its squared derivative. This gives at most square root logarithmic growth of total variation up to a cutoff. Only integrable powers of the logarithm appear in the tangential derivatives needed for the new metric.

## 1.3 2026-12-30. A candidate sharp WCC strip problem

HEURISTIC. Write R for inner radius, w for initial v length in kappa=1 gauge. If there is no trapping down to R=w, then with t=log(R/w), D=m_outer-m_inner, differentiating D as an integral of theta squared over twice kappa gives D_t <= Cw by completing a square. Hence F varies by O((1+t) exp(-t)). Variation in kappa can be controlled backwards using the damping kernel for zeta_inner squared. This should bound the initial RMS deviation of theta from the constant integral of kappa_inner F_inner zeta_inner. Its square is at most t_top/2 by the kappa equation. This suggests a sharp 1/4 for D/(w log(R_top/w)). Try to attain it by prescribing zero theta at the small-radius end and evolving backwards with zeta_inner squared equal to 1/(2(t+B)). This tests a local strip, not global collapse.

## 1.4 2026-12-30. Constants and sharpness construction

HEURISTIC. Start at R=16w. The absolute kappa difference is bounded by the tail integral of kappa times the difference of squared scalar terms, thanks to backwards damping. Interpolate with the sum of the two kappas before pairing with zeta_inner. This avoids needing any lower bound on the lapse. For saturation, use v length d fixed and top normalization only afterwards. The top kappa grows like sqrt(log R), so the resulting top width exceeds the bottom radius. The strip can be restricted. I plan to verify characteristic constraints by ordinary differential equations.

## 1.5 2026-12-30. First drafts

HEURISTIC pending review. The pulse proof and a family saturating its leading mass coefficient are in the first two files. I asked for an adversarial audit. The example avoids the problem of accumulating errors over a very long strip by letting the offset B tend to infinity more slowly than its logarithmic length. I have not constructed a regular-center completion.


## 1.6 2026-12-30. Checks and a new width estimate

PROVED. Both audits passed with clarifications to the domains. The auditors rechecked the rigidity criterion, Lipschitz case and nonlinear scalar examples. A sign condition on both components of the scalar gradient lets a vertical-line argument exclude finite energy even in a nonsymmetric crossing, independently of the angular current.

CITED. An and Lim, arXiv:2005.04090, Theorems 1.1–1.2 (opened), distinguish the general logarithmic bound from a linear threshold with a flat inner ray. HEURISTIC. To compare sharply with the general criterion I need physical width. I found a way around arbitrarily small initial expansion. Along each ray use the lapse equation where compactness is small and integrate the expansion equation where compactness is large. The integral of a minus one is bounded by width shrinkage, even if a is unbounded in a sequence of strips.


## 1.7 2026-12-30. Toward a regular center

PROVED. The physical-width estimate and characteristic continuation passed review. CITED. Shen and Wan, arXiv:2611.34283, Theorem A, (1.3), (1.6) (opened), treat small weighted squared derivative integral. HEURISTIC. Applied after time reversal, that norm is too large for my optimal profile. But the pointwise derivative times radius is small. The evolution of the radial derivative of r phi gains a factor of compactness. I will try a uniform bound on its derivative, integrating the incoming velocity exactly in u. If it works, this should allow the entire cone inside the annulus to have a smooth vertex.


## 1.8 2026-12-30. Beyond a finite triangle

PROVED. Theorem 7 passed the audit. HEURISTIC. For a global example I first considered continuing the flat small-radius edge forever. This leaves an uncontrolled difference in scalar values at comparable large radii. Instead reflect the cone about its vertex in time. In the exterior quadrant I expect a uniform bound on the scalar derivative multiplied by radius in the dominant direction. The other derivative may grow logarithmically with the ratio of the coordinates. The key is to average h across both regimes. The axis auditor independently suggested the reflection.


## 1.9 2026-12-30. Reflection and asymptotics

HEURISTIC pending review. The dominant derivative bootstrap closes with the rough logarithmic growth of the other derivative. I wrote the argument in Section 8. For compactly truncated data the auditor suggested a weighted bound for r phi on the exterior quadrant followed by integration of the mass on the diagonal. I will also check smooth conformal null infinity and its affine parameter explicitly.


## 1.10 2026-12-30. Global proof and review

PROVED. The joined solution, weighted bounds for the mass and its derivatives, smooth conformal completion, geodesic energy estimate and sharp global examples passed the subsequent audits. The truncation at the two ends of the logarithmic interval matters. It supplies both a flat corner and the compact support used at infinity. The other incoming ray is flat only for a short distance. I did not continue the artificial flat edge of the first strip example to infinity.

HEURISTIC. The global result is my strongest contribution. It supplies a negative test for candidate WCC mechanisms that try to drop the logarithm based only on smoothness or regularity at the center. It does not contradict a theorem for a whole flat inner ray. The SCC proof is more local. Its necessity direction is specifically indebted to Li.

Search record. See SEARCHES.md. A second conflicting identifier was 2612.09851. I discarded that lead. I opened the two alphaXiv critical-collapse reports through their own PDF links. No certificates were recomputed.


## 2.0 2026-12-30. Second round

HEURISTIC. The leading difficulty in WCC is to force a quantitative oscillation in an annulus along a ray selected by the dynamics. I will look for necessary local regularity of the initial profile at the foot of any naked ray and test the strength of its dependence on the unknown focusing rate. Independent attacks on WCC and charged SCC are running. Local commands are serialized.


## 2.1 2026-12-30. Resumption and division of work

CITED. An and Tan, arXiv:2402.16250, Theorem 9.1 and proof, opened. Their AC theorem supplies a transverse line, a finite first central label and divergence of the terminal Doppler exponent. Junbin Li, arXiv:2508.07655, Remark 1.7, opened, already discusses residual genericity. The point of pursuing Baire category here is openness and density together, also in stronger spaces and constrained slices.

HEURISTIC. A one-solution subtraction loses a power at focusing exponent 1/2. I will subtract TWO extensions of exactly the same terminal past. The coefficient of the difference should be integrable on a wider interval. A rolling maximum in logarithmic radius, rather than a constant power law, measures the admissible width. The subagents are checking the AC topology, charged horizon estimates, and shear.


## 2.2 2026-12-30. Difference estimate and charged crossing

PROVED. The two-continuation calculation in ROUND2_DIFFERENCE.md passed two independent checks. Its width can handle exponents beyond 1/2. I now want the estimate to apply even to limits of incomplete data. This will require stability only to a fixed positive inner radius, where a limit can touch zero expansion only if the next slice violates the sign.

CITED. Van de Moortel, arXiv:1704.05790, opened, Proposition 4.11, Proposition 5.1 and Lemma 5.2. I checked (4.81)–(4.84), (5.21), (5.27) and the late constraints against the sharp charged argument. The polynomial error is integrable at the proposed logarithmic endpoint. The generic construction uses two different dense open requirements, an integrated lower bound and arbitrarily long quiet periods. It has passed a second check.


## 2.3 2026-12-30. A counterexample candidate

HEURISTIC. Use the reflection construction of Sections 7–9 with log bumps cut off at smaller and smaller radii. The reversed triangle is regular away from the limiting vertex. A global derivative estimate costs one constant per log unit, which is fatal across long gaps. A localized envelope transported through the dominant derivative estimate avoids that loss. The outgoing derivative of the radiation profile has an integrating factor equal to the short-direction radial derivative, gaining exponential damping in the number of outer shells. The agents independently checked these mechanisms. I will test whether the resulting singularity is visible in precisely the characteristic AC sense.


## 2.4 2026-12-30. Slow focusing and higher regularity

PROVED. The sparse construction and the cross-seam estimate passed adversarial review. The top profile has an integrable majorant for its variation. Its two traces at equal absolute label distance match to the same damped order. Both facts are needed for the fractional norms. The construction cannot have a positive Hölder exponent there. The compactness test in Section 14 now uses a truncated multiplier, eliminating the assumption of a gap below unit compactness.

PROVED. The charged result and the vacuum shear calculation passed independent checks. In the matter criterion one finite-variation curve controls the supremum over a whole compact strip by integration in the other direction. This removes the loss at $s=2/3$.

## 2.5 2026-12-30. Global step under review

HEURISTIC. Avoid assuming the global AC reduction in An and Tan. Directly test completeness by the integral of the limiting ingoing expansion in the exterior. If finite, the radius on a single sufficiently distant cut is uniformly large, even at the last escaping label. This controls $F$ backwards on every finite rectangle away from the center. I am checking the continuation argument and the radiation limit for the sparse examples.


## 2.6 2026-12-30. Continuation after outage

PROVED. Section 18 passed review, as did the radiation limit. Sections 19.1–19.5 passed an independent audit after recovery. The exterior stability theorem closes with rms initial control. One Gronwall inequality uses radius near the incoming cone. The other uses the ratio of two radial scales farther out. The fixed-past Baire dichotomy and the exact Hölder tests have been checked independently.

HEURISTIC. I am now attacking the past in the same physical label. A robust bad set needs small exterior bump size divided by the terminal lapse. But that same quotient multiplies the incoming variation on each shell when one transports the top data toward the axis. For Sobolev data the shell norm has a further factor tending to zero. A small weighted mass ratio might let this rule out the singularity, without any assumed focusing rate.


## 2.7 2026-12-30. Removing the axis weight

PROVED. The little Hölder argument in Section 22 passed review. It uses oscillations instead of derivatives, so that no differentiability near the axis is needed.

HEURISTIC. A stronger proof may remove the weight entirely. Control the L² distance of j from a constant at fixed x with measure dr. This controls M(x)=sqrt(μ(x,0)) by Hardy's inequality. On x≤w≤4x integrate j_w in L². Use μ≤min(ε²,4x sup M²/r) and split at ρ=4x sup M²/ε². Then a≥c min(1,(r/ρ)^δ), so if w−x≤ρ the possible small denominator r costs a power strictly less than two in r^{-1} after scaling. The integral of ε³/sqrt(r_min) over this near region is O(ε² sqrt(x) sup M). Farther out integrate (sqrt(x) sup M)^3/r_min². For w≥4x estimate variations with mass on the incoming fan from the seam to the label of the x center, using the damped Q equation with p flux. The goal is a small convolution for M, hence no need for axis pointwise decay.


## 2.8 2026-12-30. The unweighted proof and a new endpoint

PROVED. The near-axis split works. The radial energy is exactly a variance. The far-cut estimates have absolute constants on the mass convolution. Sections 22–23 were checked independently. Lipschitz control on only the past side at one label suffices in the small compactness regime.

HEURISTIC. The contraction with a little Hölder modulus first gives vanishing compactness and then power decay. To test whether vanishing alone suffices, I will use amplitudes proportional to the inverse square root of the pulse number. Exact evaluation of the lapse then gives a logarithmic power. This should produce a continuous scalar with vanishing compactness but unbounded invariant curvature and an open ball of naked continuations in a little logarithmic modulus.


## 2.9 2026-12-30. A continuous scalar at the missing point

PROVED. The inverse square root choice works. The weighted majorant for the derivative is integrable for logarithmic exponent above one half. The reviewer checked the profile estimates, the direction of the threshold, the vanishing of the scalar through the whole exterior, and how to interpret the curvature lower bound in regular positive-radius neighborhoods. The logarithmic example shows why a little modulus alone cannot replace the positive Hölder power.


## 2.10 2026-12-30. Through the vertex

HEURISTIC. Use the full reflected finite approximations of the decaying pulses. Choose time equal to radius minus twice the integrated axis derivative on the past-dominated half, with the reflected expression on the other half. These functions and their gradients approach one another in the overlap at rates permitting a cutoff. The metric in radius and this time loses the large transverse factor entirely. The dyadic series for the fourth power of the first derivatives in Cartesian coordinates is summable. I am checking whether the distributional field equations then hold at the center itself.


## 2.11 2026-12-30. The weak extension

PROVED. The reflected decaying pulse construction extends in a common Cartesian chart with metric and scalar in continuous local W^{1,4}. The reviewer checked the cutoff cost at the regular axis, control of both pure derivatives on the overlap, chart invertibility and passage via strong L² convergence. The chart has C¹ identification on the original side. I make no uniqueness claim for the new region.


## 2.12 2026-12-30. Endpoint obstructions

PROVED. On late pulse patches a scalar derivative lower bound excludes local fourth-power times log integrability in every chart attaching the end of the regular axis. A radial timelike homotopy confines the patches to one compact chart. The upper bound in the constructed chart holds below this endpoint.

HEURISTIC. The gradient can be made timelike throughout a smaller pulse patch by starting the short label in the adjacent gap. This may yield the sharp metric obstruction as well. A boost increases the scalar gradient at least as fast as it increases the derivative of the cutoff. Test the positive Euclidean trace of Ricci after establishing that a C¹ coordinate change in the putative extension preserves the weak Ricci identity on compact interior pieces.


## 2.13 2026-12-30. Endpoint proof and closeout

PROVED. Both endpoints in Section 26 passed independent adversarial checks. Inside a late pulse, an adjacent short-label gap ensures the gradient is uniformly timelike. Freezing the coefficient of a difference quotient and integrating the symmetric gradient inequality gives local second weak derivatives of the chart change. This validates the Ricci pairing on original-side patches. No information on the added side is needed for the obstruction.

HEURISTIC. The remaining WCC bottleneck is recurrent large compactness. Small total mass on one cone does not control the scale of a much smaller concentrating core. For SCC the sharp local thresholds do not determine which global extensions can avoid the tested boundaries. I retained these limitations in the report.


## 3.0 2026-12-30. Third round

HEURISTIC. Reopened the mass transfer argument and the cone evolution. I will test amplitude ordering in the label gauge of Section 7. For the mass argument, the loss in the near-axis comparison is the time spent at small radius and the variation of the transverse lapse. A useful test should allow large compactness away from the scales where the estimate must contract. Parallel searches on the three targets are in progress.


## 3.1 2026-12-30. Duration of large compactness

PROVED. The signed derivative estimate and the small-variation contradiction passed review. It is important to keep negative terms and to bound the source using both a cubic and a linear identity. The effective loss includes the inverse radial scale at which high compactness is found.

NUMERICAL. The first tests are in code/amp3.jsonl and code/mass3.jsonl. A single pulse can cost a large positive integrated growth budget despite moderate terminal shift. For lower amplitude the test recovers a net negative sign after the same coordinate time. No ordering failures were detected in 400 mixed profiles at coarse resolution. I will work on the uniform perturbative estimate and attack the leading nonlinear coefficient.


## 3.2 2026-12-30. Amplitude and gravitational changes

PROVED. The relative bound on the derivative in amplitude passed adversarial review. The positive sign is uniform in the sufficiently small scale derivative regime. The sharp sign still needs a higher order estimate. I checked the shell constraint argument, including the factor of two in the scalar correction, the curl and the causal energy argument. The global part keeps the stability input explicit because of the convention issues in the papers.

## 3.3 2026-12-30. Supporting curves

PROVED. Lower semicontinuity of the two lengths allows the use of a penalty on a bad neighborhood. Review suggested using two directions and then following a curve on which the penalty is constant. This yields the rate-free arc test in Section 29.4. A concave quadratic defeats higher order contact on lines.

NUMERICAL. The transferred lapse in Section 27 differs from the amplitude variable. I added both to the output and tested the finite analogue with c equal to one. It fails on a regular finite prefix at high amplitude. The limit on an exceptional solution is still unknown.


## 3.4 2026-12-30. Signed variance transfer

PROVED. The b squared integrating factor yields an exact linear equation after freezing the geometry. I checked the sign and the change of variables against the mass identity. Independent review found a spacetime projection and a serious obstruction for exponents above one third. I audited both proofs, including both packet self terms. The flux identity and the late-increment counterexample also passed review. The positive boundary term in the identity cannot simply be discarded in a lower bound.

NUMERICAL. The signed test has finite-window supremum estimates on three nested grids. Near the largest amplitude even the spacetime projection does not recover a contraction. This motivates using the regularity of the actual incoming profile near the terminal label instead of all square-integrable test functions.


## 3.5 2026-12-30. Removing the concentrating inputs

PROVED. I used the actual scalar source on the terminal band. Each growing Taylor mode must cancel or the scalar would be unbounded in mass norm on a fixed radial interval. The remaining tail in the signed variance equation is exponentially small off resonance. Independent review checked the resonance case. At exponents above one half the formula includes future terms. This is a diagnostic for a proposed singular history.


## 3.6 2026-12-30. Amplitude threshold

PROVED. The continuation argument for local ordering passed review. A uniform comparison loss on finite rectangles can be tolerated if the reference radius beats that loss far out. A separate short pulse calculation gives an unconditional sharp threshold on a finite trapezoid. Using the regular rectangle equations avoided a spurious division by the expansion. The reviewer checked the normalization of every truncated pulse.

NUMERICAL. I explored a redistribution of the fourth coefficient to individual earlier cuts. First two slice scripts integrated against the wrong moving mean. Their outputs are invalid. Corrected code integrates three separate moments. A negative individual contribution can coexist with a positive total. Narrow pulses suggested a regime where a direct nonlinear proof was possible.


## 3.7 2026-12-30. Exterior and horizon

PROVED. The vacuum comparison propagated the sharp sign to arbitrarily large radius with an exterior gap. For last escape an initial mass comparison first gave only an error in the label. Working at fixed radius gave an amplitude derivative estimate even in a collar inside the marginal spheres. The radial energy grows more slowly than the backwards contraction. Two independent readers audited the horizon and late-exit proofs. The moving radial lower endpoint is essential to prevent exponential losses at arbitrarily large observation labels. The same argument gives the finite observation interval in 38.5.

NUMERICAL. The finite escape and trapping brackets converge toward the predicted last label. The narrow pulse gives a centered slope near −0.606 at squared amplitude 0.5. The finite tests of the smooth-data criterion are much less conclusive. The instability scale depends substantially on the grid. Methods, raw results and two invalid preliminary slice computations are identified in ROUND3_NUMERICS.md.


## 3.8 2026-12-30. Single crossing and closeout

PROVED. Combining the small, intermediate and large amplitude regimes gave the whole amplitude-line result for an individual outgoing label in a fixed compact interval inside the pulse. Review suggested comparing the radial separation of a finite marginal ray and the horizon. That gives exponential convergence of the threshold values. The differentiated terminal expansion also gives convergence in one derivative for each fixed profile.

HEURISTIC. The missing regime is the interaction with the center as the pulse width and the transition amplitude shrink together. For general smooth WCC I would return to the supporting-circle argument with moving terminal coordinates. I found no reason to claim a global SCC result from spacelike data.

The final count is 79 keyword queries in this round, with the limitations recorded in ROUND3_SEARCH.md. REPORT_3.md indexes the proofs, conditional inputs and numerical checks. The saved third-round outputs total less than 0.3 MB.


## 4.0 2026-12-30. Starting point

HEURISTIC. A supporting curve forces whole escaping prefixes to persist. The obstacle is estimating an amplitude derivative up to the end of such a prefix. I will look for a contradiction that only requires an integrated or finite variation.

## 4.1 2026-12-30. Revised direction

HEURISTIC. The revised fourth round supersedes 4.0. I stopped the spherical weak censorship project. I compared the sharp exterior asymptotic coefficient with inverse-logarithmic integrability in a general extension. The main missing input for electrically charged matter is an exterior theorem. A first global proof for neutral matter on charged geometry is in review.

PROVED. I checked 44 independently. I tested the acceleration sign with the timelike index raised, the trace-free coefficient by diagonalization, the Lorentzian flux orientation and the scaling of the covariant Bel–Robinson tensor. The no-strain argument needs a generator tangent to the null side, so it cannot exclude twisting.


## 4.2 2026-12-30. Checks and change of method

PROVED under stated inputs. Independent review accepted the global chart and tail argument in 42. I checked the Kerr difference remainder term by separating first, second and higher ordered products. The quantitative input package remains conditional. I checked the slice-volume Jacobian and CMC graph argument in 45.

PROVED. In the closed scalar model I first tried a conformal-time diamond calculation. Almost-null rays threatened the expansion. Projecting errors onto bivectors costs one boost instead of two. This permits a short physical normal-coordinate calculation using the Ricci tensor directly. Independent review of 46 checked boosted estimates and confinement.


## 4.3 2026-12-30. Applications

PROVED under stated inputs. I checked the OGP bounds in (102), (108), the CMC bridge, curvature differentiation and normal coordinate estimates for 45.8. The resulting 46.5 needs no weak derivative at all. I checked 41 against the two separate regions of Luk–Oh Theorem 5.1, the positivity triangle and the normalization in (5.11). It replaces the previously used sketched transmission lemma.

HEURISTIC. The Ricci excess vanishes in vacuum. Instead use every timelike subinterval in the chart diamond to identify a limit of the rescaled spacetime. If that limit must be flat, transverse null curvature can obstruct an exit in vacuum as well.


## 4.4 2026-12-30. Vacuum and two-sided thresholds

PROVED. Review accepted 48 and 49. The inverse images of chart paths cannot leave a fixed boosted ball by compactness. The angular component test misses principal null directions at one point in 3+1. Testing the entire limiting geodesic repairs it for distinct Kasner exponents. The 10+1 case uses the quiescent exponent margin, which I checked for both the spatial scaling and the positive-group curvature. Section 51 passed review subject to clarifying charge reversal and one-end openness. Both are now explicit.

NUMERICAL. I saved 28 tests. Incorrect ball radius on the upper half spoiled my first computed boosted volume. Correcting it brought the coefficients into agreement. No numerical inference enters the proofs.


## 4.5 2026-12-30. Global reduction and closeout

PROVED under cited inputs. The general chart reduction in 42 uses Li's manuscript. In the positive-radius diagram I recovered the reduction directly in 52. Exterior acceleration alone did not control angular speed at unbounded radius. Averaging the geodesic flow first supplies a single exiting geodesic, then its entry gives a chart ball of accelerated verticals in the black hole. Review accepted this argument. I clarified that the corner estimates start on interior past sides.

HEURISTIC. The highest priority for another round is turning the one-sequence condition in 49 into an evolution theorem. The fourth round ran 177 keyword searches for the revised request. REPORT_4.md and ROUND4_SEARCH.md separate external dependencies, estimates proved here and conditional statements.


## 5.0 2026-12-30. Starting point

HEURISTIC. Test the actual spatial derivative losses of inhomogeneous vacuum solutions. Seek a global smooth weak censorship class.

## 5.1 2026-12-30. First reviews

PROVED with cited inputs. I checked the minimum rapidity calculation, moving barriers, ray speeds, and global enlargement test for 57. I checked both spike transformations and chart sizes in 54. The FL hierarchy does give the high derivative bounds after returning to the approximants. The exact locality proof uses a shrinking-ball Bianchi energy. I checked the frame signs, normalization and Killing argument. A separate review checked 53.1–3. For 55 I checked the two different scalar normalizations, finite-slab margins, conformal clock on the perturbed graph and geodesic estimates. The potential has to interpolate between the two regimes.


## 5.2 2026-12-30. Test particles and the spike

PROVED. A separate reviewer checked the exact junction in 56. Two reviewers checked the new massless argument of 58. I removed an incomplete draft with a wrong sign observation for inward velocities. The proof bounds the inward energies by the angular momentum ceiling and a finite-time rapidity floor. A compact test window on the reference metric is the essential step to allow perturbations adding particles in previously empty directions. The original massive theorem alone only gives relative openness on restricted support windows.


## 5.3 2026-12-30. Central continuation

PROVED. The Green formula alone left angular turning terms with indefinite effect on energy. Using unequal positive weights on the two null momenta makes their contribution nonpositive through all turns and center crossings. Section 59 passed independent review. The exterior is sufficient for the affine test. I corrected the Andréasson title. HEURISTIC. The problem left is density of finite central integral for each finite time. A bound on ADM mass alone does not control the integral by direct comparison because the two radial weights differ.

NUMERICAL. Ran a separate local spike calculation at six scales. Sampling at a fixed angle can give a different answer from sampling in a causal strip.

## 5.4 2026-12-30. Final audit

CITED. Located the smooth maximal development statement explicitly in Taylor Theorem 12.1 for the massless application. Added the massive and massless references to 57.5. Cross-checked local file links and mathematical delimiters. The 45 main queries and 63 parallel queries give 108 searches excluding opens and finds. REPORT_5.md contains the final scope and probabilities. HEURISTIC. The mixed vacuum example does not give perturbative control of the spike junction. The remaining smooth weak censorship question is the density inequality in 59.

## 6.0 2026-12-30. Four directions and a quotient

HEURISTIC. Self-similar Vlasov distributions proved a poor first target. Gravity sees a momentum integral and an obstruction to scaling of the full distribution need not obstruct scaling of that integral. I could not derive rigidity at the similarity horizon.

PROVED. In 61 I instead controlled the connection curl by enclosed mass using cancellation and integrated the momentum estimates in the increasing variable W. Moving the split radius down to P to the power minus two controls nearly radial rays. The coefficient of log P passes below one. An independent review checked the signs, the exterior cutoff and radial limits.

PROVED under cited inputs. I checked the algebraic twists, contracting solution, gluing and winding argument in 60. The obstruction is local to a particular Kasner resonance. For 63 I checked the homogeneous formulas, the conformal evolution and the rescaled boxes against Li (3.1)–(3.3) and (5.17). Two checks on 62 covered simultaneous domain embeddings and the Kerr layer. The foliation buffers and initial open exterior needed explicit clarification. Section 64 passes independent review. The one-ended spacetime conclusion is obtained downstairs.

## 6.1 2026-12-30. Removing the topology restriction of the polygon method

PROVED under cited inputs. Section 65 passed two checks. A path through zero for the first conformal Laplacian eigenvalue gives as many almost Schwarzschild collars as there are punctures. Fixed flat balls avoid a derivative loss at the moving scale. The choice of inverse ground-state values as Green weights gives simultaneous normalization. I inserted separate nonspherical scalar-flat annuli after matching the inner mass by dilation. This avoids requiring any symmetry breaking from the initial elliptic family. Section 62 supplies the exterior input. The exact far condition is retained.

NUMERICAL. The polygon calculation, resonance scales and logarithmic margin are saved in code/check6.jsonl, discussed in ROUND6_NUM.md. HEURISTIC. The primary open issue for 61 is the persistence of repeated compactness excursions at arbitrarily small radii.

## 6.2 2026-12-30. Final audit

HEURISTIC. REPORT_6.md distinguishes the exact obstruction to (59.2) from generic censorship. The strongest exterior construction is 65. The key dependency is the exterior layer theorem used in 62.2. I checked all local Markdown links and the review status markers. The search count is 79 including six exploratory follow-up searches on other vacuum resonances. No general conjecture was closed.

## 7.0 2026-12-30. First checks

PROVED under cited inputs. I checked the trapping barriers and the spacetime Killing argument in 68. Review of 69 caught the missing F in the expansion equation. Restoring it also fixes the normalized ODE and Taub verification. I checked 70 against the gas support bound of Andréasson–Rein and a second reviewer checked the argument. The weighted proof needs an explicit convention on the auxiliary form used by KS.

HEURISTIC. Trying to close 61 via phase volume. A single collapsing sphere may use arbitrarily little initial volume. Exact discrete self-similarity of just the metric could still force a recurrence of the whole angular support through an inverse moment calculation in a shear-free radial frame.

## 7.1 2026-12-30. Weighted exteriors and collapse

PROVED under the cited inputs and the convention in 67.1. I checked the conformal strip speeds, the positive-factor argument, and the outgoing transport normalization in 67. The parallel and decaying auxiliary forms in the printed KS formulas must be distinguished. The weighted extension in 72 passed separate review. Repeated gluing with tolerances chosen at the current radius gives genuinely nonstationary ends.

## 7.2 2026-12-30. The phase volume obstruction

PROVED. Section 71 passed review. Adjusting the boost along a spacelike curve removes the unknown fourth moment. The resulting inverse result makes recurrence of the metric alone restrictive. Without recurrence the reduced area argument instead gives 73. I could not bound the shell logarithmic integrals. 

NUMERICAL. The loss of sensitivity at small boost in 75 motivated oscillatory initial populations. PROVED. Section 74 passed review. Stress convergence can coexist with shrinking occupied area even for solutions. A short shell interval may miss the domain of inversion. In 76 I tilted the angular label in initial radius to preserve the Jacobian until both inward light segments can reach the center. This proves instability in the uniqueness region itself. A separate reviewer checked the Jacobian, margins, finite time estimates and failure of strong convergence.

## 7.3 2026-12-30. Final review

HEURISTIC. REPORT_7.md summarizes the results and where their assumptions enter. I checked the local file links and scope statements. The search log counts 73 keyword queries. The new files total about 137 kB excluding these notes. The chief remaining mathematical risk is verifying every high-order exterior layer hypothesis under the stated convention. No decision on the open-ball problem.

## 8.0 2026-12-30. Unrestricted data

PROVED under cited inputs. Sections 77–78 passed review. The choice of an anchor after arbitrary frame boosts was essential. Measuring paths in the initial coordinate norm would give no uniform control when the extension chart moves. The test uses parallel transport instead. Compact diamonds prevent non-Hausdorff gluing.

HEURISTIC. I tried reducing weak censorship to density. The moving angle and changing launch radii lead to nested open tests in 79. An angular comparison with bounded speeds initially lost integrability at cubic power. Allowing the launch parameter to move backwards absorbs the transverse tilt. This leads to the logarithmic test of 80 and the concentrated cost construction in 81.

## 8.1 2026-12-30. First exits

PROVED under stated hypotheses. Independent review of 79–81 passed. For 82 the first approach required a differentiable graph. Compact diamonds exclude returning shortcuts using only a lower support, which upgrades this to every point. Section 82 passed separate review. For 83 bounded curvature was unavailable. Vacuum converts the electric part to spatial entries. Integration by parts then controls the L4 source in the first differentiated energy. I had to use wider smooth cones to get a spacelike lower support for the original metric. Section 83 passed separate review.

## 8.2 2026-12-30. A lifetime test in the absence of an extension

PROVED under cited inputs. I initially failed at the disk embedding step. A causal arc lifted backwards can return to a different sheet of a geodesic family. In 85 I used escape to bound relative boosts. A coframe integral and parallel transport estimate force uniqueness of geodesic germs with a prescribed tangent at the missing tip. Iteration bounds powers of any limiting identification, so it fixes a timelike direction. Shooting in that direction contradicts overlap. An independent reviewer checked 84 and 85, including the constant left inverse in the curvature estimate.

## 8.3 2026-12-30. Final reductions

PROVED under stated hypotheses. A second check on 84–85 and the application 86 passed. The curvature alternative needed a separate full-frame test because the three optical blocks alone do not control the entire connection. Section 87 passed review including the later direct openness proof. Adding bounds from the empty path preserves finite infeasibility under changes in the coefficients, even when the original exact cancellation disappears.

HEURISTIC. The 110 queries are recorded in ROUND8_SEARCH.md. The two generic perturbation obstacles are open. No claimed result assumes a special symmetry or proximity of the original data to a background.

## 9.0 2026-12-30. Differentiating the test

PROVED under cited inputs. Sections 88 and 89 passed independent review. Differentiating an exact cancellation is unreliable at rank changes. I used a compact primal box and then eliminated the meeting equations with a representative frame at each endpoint. A single optimized tolerance has an exact a.e. derivative. Transferring a feasible assignment directly bounds the effect independently of graph size. 

HEURISTIC. The first attempt at applying 85 to a null boundary overlooked that a past nearly null trajectory may travel along the boundary instead of reaching a compact regular set. I am retaining a separate alternative of unbounded boosts between overlapping sheets.

## 9.1 2026-12-30. Boundaries and constrained variations

PROVED under stated inputs. Independent reviews of 90–93 completed. The past endpoint construction in 90 retains a relative boost alternative. In 91 I used a fan at a late point of a maximizing normal. The time separation decreases into a cone wider than light if the relative factors stay bounded. A compact connected nondegenerate smooth full vacuum horizon with the hypotheses of 93 forces both CMC and global symmetry. The finite regularity perturbations on the CMC slice needed smoothing in 92 before changing slices back. This excludes that mechanism on any open, even among data with unrestricted mean curvature.

## 9.2 2026-12-30. Scaling and common windows

PROVED under stated inputs. Independent reviews of 94–95 completed. Undoing every finite observer link backwards kept the observer fixed under rescaling. Exact saturation, including a supremum, gives strict crossing. Interior slack remains possible. In 95 an integrable bound after excluding 86's second alternative made a deterministic angle change sufficient. Countable selection then gives a cap and a common data open. The step excluding the second alternative itself remains missing.

HEURISTIC. The literature screen counted 174 query strings. No numerical simulation was used. The finite-dimensional threshold tests were decided by exact inequalities. Neither open-set question was settled by them.


## 10.0 2026-12-30. Perturbations

PROVED under stated inputs. Sections 96, 97, 102 and 104 passed independent review. The sign minimization must precede selecting the direction. I used complete distance on parameter domains to allow adaptive changes of direction without assuming a common second-derivative bound on a sequence of networks. The necessary integral profile is sharp for the localized scale calculation. The full supported adjoint test needs a high Sobolev comparison domain. Such a domain exists for one regular experiment. Its size is uncontrolled in the limit.

## 10.1 2026-12-30. Opposite outcomes

PROVED under stated inputs. Sections 98–101 and 103 passed independent review. The critical cancellation in 100 is projecting the transported time vector to its initial foot. It removes the large time derivative of a boosted path. A compact quotient in 101 has strict slack, but even one nonlinear measurement destroys it nearby. In 99 the lower comparison uses vacuum contact. Deleting the future of a regular point reproduces the short cap in 103 while losing maximality.

NUMERICAL. The logarithmic scale calculation ran in JavaScript and is saved in code/round10_scale.csv. No PDE simulation or numerical genericity claim. HEURISTIC. 136 searches. Neither stable failure nor universal gain was found.


## 11.0 2026-12-30. Same support and radius

PROVED under the stated inputs. Sections 105, 106, 109 and 110 passed adversarial review. On a small late ball I could kill all prefix variations and transition charges at first order. The necessary correction is uniformly bounded at that order by retaining the flat finite-dimensional errors until selecting the pulse. At second order a negative integrated constraint charge remains for an efficient intrinsic loop direction. The approximate constant lapse with polynomial shift and lapse corrections gives the cubic support loss at a fixed smooth point. Letting the correction extend over a fixed larger region recovers order-r signal at small low Sobolev cost.

NUMERICAL. The sign-switch diagnostic ran in JavaScript with saved CSV. Separate positive directions for each sign did not give positive common gain.

## 11.1 2026-12-30. Consistency tests

PROVED under the stated inputs. Sections 107, 108 and 111 passed adversarial review. The uniform iteration in 107 uses the relative bound along each composite, not repeated accumulation of small errors. Correcting the coframe multiplicatively gives finite-exponent Sobolev extensions. The support estimates on time separation fronts describe how infinite separation could be compatible with finite chart duration. Removing countable compact-shadow tests before choosing the extension gives the all-exits form of 111.

HEURISTIC. 129 search queries. Open failure remains unresolved. No complete smooth solution realizing the full open-set conditions was found.


## 2026-12-30. Round 12.1

**PROVED.** Reviewed 112 including current signs, scaling, boundary trace and commutator. The constraint pulse has a compulsory invariant signature on resolved scales. **HEURISTIC.** Trying to convert this into a contradiction from one observer bound fails. That bound gives no incoming derivative flux control. Working on the constraint cost by resolving all ten adjoint rows separately.

## 2026-12-30. Round 12.2

**PROVED under cited inputs.** Checked 113 against 96, 101 and Beig–Chruściel–Schoen Theorem 8.7 (reopened). The smooth upgrade uses the invariant component of the overlap equations, since an arbitrary lifted exterior may still have Killing data. **HEURISTIC.** Eliminating exterior symmetries does not stabilize the observer.

## 2026-12-30. Round 12.3

**PROVED under stated inputs.** Reviewed 116 including the positive-length endpoint variation, the barrier at arbitrary launch ratio, and the use of 107 before injectivity. **HEURISTIC.** The strong inextendibility input here is at a lower metric regularity threshold than Lipschitz. A smooth exit example will have no bearing on this implication.

## 2026-12-30. Round 12.4

**PROVED under stated inputs.** 114 and 115 reviewed independently for Hamiltonian signs, polynomial rows, support, nonlinear cross terms, and translation bounds. The key was to separate the moment of the pulse error from its full source norm. Necessity uses compactness at the order below the constraint norm. **HEURISTIC.** Uniform jet control may fail precisely on useful late patches.

## 2026-12-30. Round 12.5 and 12.6

**PROVED.** 117 and 118 independently checked. In 117 added the case of a zero weighted sum before normalizing. Unweighted integration at a wall failed because the trace term gave an unabsorbable top integral. Using a decreasing causal weight at successive powers removed that error. In 118 a second interpolation starting with the spatial connection removes the curvature supremum. **HEURISTIC.** Testing whether the rank condition in 114 can be forced densely at regular events.

## 2026-12-30. Round 12.7 and 12.8

**PROVED under stated inputs.** Reviewed 119, added the exact quadratic term in the adjoint calculation, ran the jet diagnostic, and checked the derivative columns by hand. **CONJECTURE pending review.** 120 and 121 seek smooth closed KID exclusion without CMC. The two choices that mattered were to cancel the order-one momentum residual before taking weak limits and to count bad central times using the geodesic's proper time measure.

## 2026-12-30. Round 12.8 checks

**PROVED under cited inputs.** Two independent adversarial readings of 120 and 121 checked the signs, Fredholm projection, exact arc, and complete line argument. Added 120.4 and had it reviewed separately. A pure trace velocity on the flat product slice removes the CMC approximation dependency. Rechecked the compact projected inverse in Chruściel–Delay Theorem 2.2 and the globally hyperbolic version of splitting as stated in García-Parrado–Senovilla Theorem 5.4. No priority claim.

## 2026-12-30. Round 12.9–12.11

**PROVED under cited inputs.** 122–123 passed independent checks of the moment recurrence, sequence norms, smooth orbit estimates and Cauchy transfer. Added the timelike segment argument to exclude stray intersections of the new data surface. 124 passed checks of curl signs, scalar closure and conjugation. 125 checked for order of quantifiers and improved to the enlarged budget less loop cost. **NUMERICAL.** Plane test passed in 1,003 sampled directions including the eigenaxes. **HEURISTIC.** Neither preservation of access nor smooth return is established.

## 2026-12-30. Round 13.1–4

**PROVED under cited inputs.** Reviewed 127 including the orientation of the incomplete flow, transverse tube, Taylor recurrence in Ricci, and support at the artificial bifurcation surface. Reviewed 128 for the cut-locus sign, trace and support terms. The null strip and sky estimates passed independent review including the radial area comparison. **HEURISTIC.** A limit from infinite separation is weaker than the residual divergence alternative if the limiting area measure vanishes.

## 2026-12-30. Round 13.5–6

**PROVED under stated inputs.** The flux proof on overlapping sheets gives a radial area restriction, also on tilted windows. Checked the compact preimage property of the summed test and both directions of the scaled causal comparison. The complete trapped generator case uses an entire uniform tube to make the terminal points exact. Both proofs independently reviewed.

## 2026-12-30. Round 13.7

**PROVED under stated inputs.** Second reading checked averaging through amplitude derivatives, uniform radius ratios and the sign choice in 132. **NUMERICAL.** Saved the two-mesh optical diagnostic for each frequency as it ran. The cross term changes sign and tends to zero. The quadratic effect persists after the free matrix returns.

## 2026-12-30. Round 13.8–9

**PROVED under cited inputs.** Verified the characteristic normalization and used Luk's theorem on smooth sphere completions in 133. In 134 the initial moment argument failed on residual sets of zero measure. Switched to bounded steps and a shrinking-ball iteration. The gain comes from multiplying the support measure by the largest level depth, estimated from the same support. Both proofs passed independent review.

## 2026-12-30. Round 13.10–12

**PROVED under stated inputs.** The corrected sheet need not be Lipschitz in its metric. The frame flow makes the multiplication error linear in flow time up to an independent initial-depth modulus. Logarithmic averaging removes it. The iteration gains precisely when $p>4$. Independent review of 135 and 135.4 led to specifying the asymptotically flat reference slice in the remote initial point test. **HEURISTIC.** The sign of expansion on the missing sheet, control of marked return, and the existence of data realizing the opposite outcome remain unknown. Search count 144.

## 2026-12-30. Round 14.1–2

**PROVED under stated inputs.** Rechecked the electromagnetic sign, power of the boost, inverse multiplicity and seminorm estimate in 137. For 136 the first difficulty was the lack of transverse boundary values at jumps. Taking tangential weak limits and using the adjugate of the induced metric fixes that. The radial variation on dyadic windows then controls angular drift. Independent review noted the smallness threshold depends on the fixed tests. **HEURISTIC.** The test family cannot resolve arbitrarily small scales.

## 2026-12-30. Round 14.3–4

**PROVED.** The attempt to force positive expansion on an open patch fails for artificial boundaries even with exact vacuum transport. Adapted the parallel construction with dense coordinate exclusions on the source sphere. The original metric extends. The phase test uses the null normal connection equation, which avoids the high second affine derivative. Reviewed the Ricci contraction, label factors and corner conditions.

## 2026-12-30. Round 14.5–10

**PROVED under stated inputs.** Reviewed the dyadic estimates and the compact observer diamond of 140. For 141 the unbounded boost leaves two controlled spacelike velocities. First obtained a nonpositive screen form on smooth patches. For 142–143 reviewed the directional differential, the weight commutator, the three-dimensional stabilizer and the Bianchi divergence. For 144 checked the gradient statement of Figalli–Rifford A.5 and the derivative induction. For 145 checked continuation on fixed radial windows and the order count by an independent reader. **NUMERICAL.** Saved ten optical samples at two mesh sizes. **HEURISTIC.** Uniform late smooth continuation and transverse survival at rough points remain unresolved. No stable failure. Searches 144 including both parallel investigations.

## 2026-12-30. Round 15.1–5

**ASSUMED initially.** Wrote both proof outlines before the attacks. **PROVED under the inputs of 77.** Separate reviews checked the terminal beam and Hardy inequality of 146, the velocity averaging, lifetime continuity and tightness of 147 and the closed coding, rational covering and tree arguments of 148–149. **HEURISTIC.** Assuming that a nonmeagre set of Sobolev extensions has a common modulus would lose the C target. A direct countermodel is in 149.1.

## 2026-12-30. Round 15.6–10

**PROVED under the stated inputs.** Sections 151, 152 and 154 test a common spectral criterion on the slice. The persistent subspaces for a genuine extension are independent of later scale. A regular cutoff in any smooth development defeats uniform compactness based only on local evolution. Sections 150, 153 and 155 test the converse. Full terminal records can miss connection energy outside vacuum. Interior difference quotients in one continuous chart detect it. Independent adversarial reviews covered all arguments and the final dependency list. Clarified the graph verticals and the distinction between common indices and common packets.

**NUMERICAL.** Saved the frozen kernel at three resolutions for seven frequencies in code/round15_window.csv. **HEURISTIC.** 138 query strings including independent searches. A3 is still missing and B3 is equivalent to the target. No open vacuum failure was constructed. See REPORT_15.md and ROUND15_FAILURES.md.

## 2026-12-30. Round 16.1–3

**ASSUMED initially.** Saved the three strategies before beginning. **PROVED under cited inputs.** The null ray argument 156 uses a two-branch wave, corrected through the supported vacuum system of 113.2. **HEURISTIC.** The parallel search proposed a positive-area footprint with holes. Using a fresh subdivision before each hit avoids controlling the angular size of a propagated set. Wrote 157 for independent checks.

## 2026-12-30. Round 16.4–9

**PROVED under the stated inputs.** Reviewed the two-branch Gaussian construction and the footprint limit, with explicit margins for the lifetimes and uniformity over all subweights. This breaks the strong form of A3. The two-collision finite certificate, width test and transport form inequality passed separate adversarial checks. **NUMERICAL.** Saved nine beam conditioning rows. **HEURISTIC.** 81 search strings. See REPORT_16.md and ROUND16_FAILURES.md. No stable family or extension of the limit obtained.
