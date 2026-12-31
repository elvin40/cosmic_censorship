# 1.0 Research report, 2026-12-30

**PROVED here.** The strongest result is a sharp mass concentration bound in spherical collapse. It includes smooth, asymptotically flat, causally geodesically complete examples approaching equality. The second result is a necessary and sufficient local test for Sobolev metric extension across a specified kind of null boundary. Neither argument establishes general weak or strong cosmic censorship.

The labels refer to mathematical status. PROVED means that the argument is written in these files and has had a second check. It does not mean external peer review or a certified priority claim. CITED identifies an external result. HEURISTIC and CONJECTURE mark assessments and open proposals. No numerical simulation is used.

## 1.1 The logarithm in the mass criterion

**PROVED.** Use the four-dimensional spherical system $\mathrm{Ric}=2d\phi\otimes d\phi$, $\Box_g\phi=0$, with a real scalar. On one outgoing cone let
\[
 d=r_2-r_1,\quad D=m_2-m_1,\quad \delta=d/r_2,
\]
for two spheres in order of increasing area radius. Here $m$ is Hawking mass. In the complete, everywhere untrapped class of [Theorem 11](LEMMA_11_SHARP_GLOBAL.md),
\[
 \boxed{\displaystyle
     \limsup_{\delta\to0}\frac{D}{d\log(1/\delta)}=\frac14 .}
\]
The limsup varies the solution and the two spheres. The hypotheses include a regular center, global double-null coordinates with the two expansions of opposite signs, and smooth asymptotically flat Cauchy data. In the convention using twice the mass increment divided by $r_2$ and relative width $d/r_1$, the coefficient is $1/2$.

**PROVED.** In the examples approaching this bound, $\sup 2m/r\to0$. Their Cauchy surfaces at the reflection time have zero second fundamental form and zero normal scalar derivative. The solutions are complete for causal geodesics in both directions. Every point can signal a complete future null infinity. In particular $D/d$ can be arbitrarily large without a black hole. This disproves a universal trapping criterion of the form $D>C d$, even with smoothness at the center and infinity. It is not a counterexample to WCC. There is no singularity in these examples.

**PROVED.** There is a matching sufficient condition for formation from two characteristic segments. Fix any $c>0$ and $\alpha>1/4$. For sufficiently small $\delta$, $D\ge\alpha d\log(1/\delta)$ forces strict trapping if the smooth inner data with nonnegative mass are supplied down to radius $cd$ as in [Theorem 6](LEMMA_6_FORMATION.md). This theorem includes a continuation argument. The coefficient is asymptotic. I have not decided a finite-width optimal threshold or a boundary case at exactly $1/4$.

## 1.2 How the two directions work

**PROVED.** [Section 5](LEMMA_5_PHYSICAL_WIDTH.md) normalizes the initial outgoing derivative of radius to one. Let $\lambda=r_v$, $\kappa=\lambda/(1-2m/r)$ where the quotient is nonsingular, and $s$ be the logarithm of the inner radius up to an additive constant. Along a ray the scalar integral splits into two parts. Below $\kappa=1+\epsilon$, the derivative of $\kappa^2$ controls its square. Above that cutoff, the positive difference $\kappa-\lambda$ costs outgoing expansion. Charging that part to the equation for $\lambda_s$ works even when the initial expansion in a different gauge is very small. The first part determines the leading constant.

**PROVED.** A separate [variance estimate](LEMMA_1_STRIP.md) removes the logarithm if one measures the scalar component perpendicular to constants. In the initial gauge $\kappa=1$ with parameter length $w$, the standard deviation of $r\phi_v$ is at most 10 if there is no trapping down to inner radius $16w$. The constant 10 is only sufficient. [Section 2](LEMMA_2_SHARPNESS.md) gives a local sharp family. [Section 2.5](LEMMA_2B_RIGIDITY.md) shows that near saturation in that gauge forces the square of the inner lapse to approach a linear function of rescaled log radius, and characterizes the signed scalar profile in $L^2$.

**PROVED.** The global construction needs more than a long untrapped rectangle. Prescribe the scalar $f$ on two cones through one vertex. On a logarithmic interval of length $T$, take $-r f'(r)$ close to
\[
             [2(\sqrt T+\log r)]^{-1/2}
\]
and cut it off smoothly at both ends as in 11.3. The scalar changes by a large amount, but its change per logarithmic scale is small. The proof has four steps.

1. [Section 7](LEMMA_7_VERTEX.md) fills a regular triangle on either side by time reversal. In the equation for the derivative of the radiation profile, integrating the incoming velocity in retarded time costs only a radius difference.
2. [Section 8](LEMMA_8_REFLECTION.md) fills the spacelike quadrant. When the two coordinates differ widely, the scalar derivative in one direction can grow logarithmically. Averaging the radiation profile bounds the derivative in the other direction. This suffices to control the mass.
3. [Section 9](LEMMA_9_INFINITY.md) bounds the total mass using the diagonal where both derivatives are controlled. It proves asymptotic flatness and constructs smooth conformal null infinity. [Section 10](LEMMA_10_COMPLETE.md) controls general causal geodesics by an energy whose angular terms cancel.
4. [Section 11](LEMMA_11_SHARP_GLOBAL.md) computes the mass increment on an outgoing cone in this spacetime. The center and the entire future belong to the same solution.

## 1.3 A local extension test for SCC

**PROVED.** Use the four-dimensional spherical Einstein–Maxwell system with constant charge, a real neutral massless scalar and arbitrary cosmological constant. On a smooth strip write $g=-H\,du\,dv+r^2d\omega^2$, $-1<v<0$. Assume smooth initial traces at $-1$, positive upper and lower bounds on $H,r$, and $r_u\le0$ late. For any one fixed interior ray define
\[
                    P(v)=\int_{-1}^v|\phi_v(u_*,s)|^2\,ds .
\]
For $1\le p<\infty$ a continuous nondegenerate $W^{1,p}_{\rm loc}$ metric crossing of the type in [Section 3.2](LEMMA_3_HORIZON.md) exists exactly when $P\in L^p(dv)$. The extension may break spherical symmetry. The crossing must admit a positive-measure family of timelike chart lines approaching $v=0$ while staying away from the ends in $u$. The statement concerns this open null face. It does not exclude unrelated extensions through a corner or a different boundary component.

**PROVED.** The positive direction works without the sign on $r_u$. It always gives $W^{1,1}$, even without a scalar trace assumption. The idea is to integrate $H$ along the ray to make an affine coordinate. The radius constraint gives a first moment bound for the scalar energy. This allows logarithmic growth in tangential derivatives of the lapse. The affine coordinate keeps the problematic transverse derivative of the lapse out of the metric estimate. A Lipschitz crossing corresponds to bounded $P$ under the stated sign hypothesis.

**CITED and rederived.** The negative direction uses Yangcheng Li's angular current and crossing argument, [direct text](https://hexagonmath.org/pdf/2612.01235v1), Lemmas 2.1–2.2, opened. The direct text has an identifier conflict described in [the literature notes](LITERATURE.md). I used no global claim from it. Sections 3.5–3.6 give the proof needed here.

**PROVED.** [Section 3.8](LEMMA_3B_BLOCKS.md) translates the test to a parameter with $dv/dt$ comparable to $e^{-kt}$. If unit-interval scalar energies on this interior ray are comparable to $e^{-2sn}n^{-q}$, the $H^1$ metric threshold is $s/k=1/4$, with $q>1/2$ required at equality. The ray's scalar-energy threshold is $1/2$, with $q>1$ at equality. Polynomial lower bounds even on a sparse subsequence obstruct all $p>1$ metric crossings of this type.

**PROVED.** [Section 4](LEMMA_4_EXAMPLES.md) realizes the separation in nonlinear solutions. Prescribe $\phi_v=\varepsilon |v|^{\beta-1}$ on one ray with $1/4<\beta\le1/2$. The mass diverges. A continuous $H^1$ metric crossing exists. No such crossing, even with only a continuous nondegenerate metric, can carry an $H^1$ scalar. Thus a statement about square integrable Christoffels alone must be distinguished from extension as a solution with finite matter energy. These are local characteristic solutions, with no genericity or exterior origin proved.

## 1.4 What failed and what remains

**HEURISTIC.** The initial attempt to remove the logarithm from the full mass bound failed for a structural reason. Almost constant incoming profiles can cancel radiation generated over many scales. The complete examples show why smoothness alone cannot prevent this. Conversely one cannot infer realizability from arbitrary inner data. The first rectangle in Section 2 does not have the regular-center construction. The cutoff and the reflected second cone are essential steps of the later proof.

**HEURISTIC.** For SCC, a calculation of the metric derivative in the original null chart alone gave no invariant obstruction. The affine change and the angular current address opposite sides of that problem. I did not show that a putative arbitrary extension must contain a crossing through this particular face. I also did not propagate an exterior lower bound through a dynamical black hole. In particular the parameter $k$ in Section 3.8 is an assumed coordinate rate on an interior ray.

**CONJECTURE.** My subjective chances for specific next steps are as follows. These are estimates of success of the indicated research directions with several months of work. They are not statistical confidence levels for the proofs.

| Proposed next step | Chance | Main obstacle |
|---|---:|---|
| Prove an analogous physical-width rigidity statement for near optimizers without a uniform compactness gap on the initial cone | 55% | The high-lapse part is small in the integral estimate but can distort the coordinate measure. |
| Use the variance estimate to obtain an instability criterion for a new class of low-regularity spherical singular backgrounds | 30% | One must transmit oscillation to the correct shrinking annuli. |
| Realize the metric and matter threshold separation of Section 4 from a settling charged black hole exterior | 20% | Both upper and lower interior rates and a nondegenerate coordinate gauge must be proved together. |
| Transfer the angular-current obstruction to a genuinely nonspherical interior with shear | 10% | Rotation fields cease to be Killing and the projection acquires shear errors. |
| Resolve either unrestricted generic censorship problem by these arguments alone | below 1% | Neither argument controls generic nonsymmetric evolution. |

## 1.5 Reproducibility and priority

I submitted **45 web keyword searches with 39 distinct queries**, including six attempts repeated because of result-handling errors. [SEARCHES.md](SEARCHES.md) gives the strings. Page opens are separate. [LITERATURE.md](LITERATURE.md) records the numbered comparisons and the status of recent reports. I did not find the same sharp global annulus statement or the full local equivalence in the sources checked. This is a limited search, not a claim of priority.

[NOTES.md](NOTES.md) records the dated progression. I used two subagents for adversarial review. They also suggested the rigidity direction and estimates for the global construction. The short flux-series corollary received a separate direct check. There are no numerical data or proof-assistant certificates. All analytic arguments are in the linked files. The global proof is long enough that an independent human check of Sections 7–11 would be especially valuable.
