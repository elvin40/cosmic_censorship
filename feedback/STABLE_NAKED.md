# Search for a smooth naked solution without a growing mode (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center. One author, one session, no second reader. Scripts, logs, and data: `stable_naked/`.
Labels: PROVED (argument here; not refereed), NUMERICAL (double precision, no error bounds), CITED, CONJECTURE, OPEN, REFUTED.
Notation: C = past cone of the singular point O. N = number of growing modes without the time shift. Rates are per unit of −log(u_*−u), so the time shift has rate 1. K_c = blueshift at the center. K = k² for the self-similar scalar solutions; K = 1/3 is the collapsing homogeneous one (N = 0, trapped exterior).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | No smooth naked scalar-field solution with N = 0 was found. Existence is not excluded. | OPEN |
| 1.2 | **The stable naked sigma-model solution does not continue to the scalar field.** Multiply the self-interaction by λ (3.1). The solution n = 0 keeps N = 0 and stays naked, or becomes naked, as λ decreases. It ends at λ\* = 1/(8+2α), before λ = 0. There the central slope tends to infinity, and outside the center the field tends to the constant F = π/2. No fold and no change of N occurs. | NUMERICAL, α = 0, 0.03, 0.15, 0.3, and two paths with fixed 2αλ |
| 1.3 | **Theorem 1.** For every α ≥ 0 and 0 < λ ≤ 1/(8+2α), no nontrivial self-similar solution of this family is regular at the center and C¹ at C. This holds for all n, not only for n = 0. | PROVED (3.4) |
| 1.4 | **Theorem 2.** Along any family of such solutions with λ → 0, the mass ratio 2m/r on C tends to 1, and α → ∞. So no self-similar branch reaches the scalar field with 2m/r bounded away from 1 on C. | PROVED (3.5) |
| 1.5 | The property that the scalar field does not have: a potential λ sin²F/r² above the constant ¼ of the Hardy inequality. It fixes F = π/2 on C, gives blueshift zero on C, and holds the static state F = π/2 in place. | from 1.3 and 3.3 |
| 1.6 | **Evolution of random data.** 4598 collapsing data, two grids each: the blueshift slope at the first singular point tends to the value 1/2 of K = 1/3 in every case. No other attracting limit appears. | NUMERICAL (4.1) |
| 1.7 | **Three new echoing solutions**, all with drift and without the sign symmetry: P = 4.580, 5.15, 9.227, with N = 3, 4, 4. All are trapped outside C. None has N = 0. | NUMERICAL, two formulations (4.2, 4.3) |
| 1.8 | The sign rule of NAKED_MODE.md, Conjecture A (sign of θ near the trapped spheres = (−1)^N), holds for the three new solutions. It was stated before they were known. | NUMERICAL (4.3) |
| 1.9 | All known solutions fit N = n+m−1, where n and m count units of the rise and the fall of the central field in one period. Naked ones have n = m. N = 0 occurs only for K = 1/3. | CONJECTURE, observed on 4.4 |

1.10 **Plain meaning.** In the related theory with a stable visible singularity, an angular term in the field equation makes that singularity possible. We turned this term down step by step. The stable visible singularity stays visible and stable, and then it ceases to exist at a definite positive strength of the term. We proved that below this strength no such steady solution exists. So the scalar field, which has no such term, cannot inherit that solution. A direct test on the computer agrees: every one of 4598 random strong waves formed the same hidden singularity. We also found three new repeating solutions. All are hidden, and all have at least three growing disturbances.

 **Implication:** the only known mechanism for a stable visible singularity in a theory of this type is absent for the scalar field. A counterexample must be echoing, cannot come from a self-similar sigma-model solution along the path 3.1, and must attract a small set of data. **Verdict: good for censorship. It is not a proof.**

## 2. Prior work

2.1 *Channels:* web (3 queries), arXiv full text of gr-qc/0006034, 0708.0513 (first two thirds), passages of gr-qc/0112008; Zenodo (3 queries), GitHub (4 repository queries, 6 code queries with the periods of 4.3, 4 issue queries). The search is short.

| source | content used |
|---|---|
| Bizoń–Wasserman [gr-qc/0006034](https://arxiv.org/abs/gr-qc/0006034), [gr-qc/0201046](https://arxiv.org/abs/gr-qc/0201046) | equations; F = π/2 and A = 1−2α on C; solutions for α < 1/2; naked for n = 0 if α < 0.0688 |
| Lechner et al. [gr-qc/0112008](https://arxiv.org/abs/gr-qc/0112008); Husa et al. [gr-qc/0002067](https://arxiv.org/abs/gr-qc/0002067) | change from echoing to self-similar threshold solutions when the coupling decreases |
| Olabarrieta–Ventrella–Choptuik–Unruh [0708.0513](https://arxiv.org/abs/0708.0513) | multiplets of free scalar fields with angular number l, **also with real l**. Threshold solutions echo for each l tested; period 3.43 (l = 0), 0.460 (l = 1). This is the family (3.1) for large α and small F |
| Hirschmann–Eardley [gr-qc/9511052](https://arxiv.org/abs/gr-qc/9511052), Liebling [gr-qc/9805043](https://arxiv.org/abs/gr-qc/9805043) | targets of constant curvature, without the hedgehog ansatz. The real scalar field is contained for every curvature. This family is not a path from the hedgehog solution |
| Repository [nmoinvaz/choptuik-large-d](https://github.com/nmoinvaz/choptuik-large-d) (unrefereed), files `matter/SIGMA.md`, `SIGMA_DSS.md`, `ELL.md`, parts read | **closest work.** It continues sigma-model solutions in the dimension D. The self-similar solution f₁ ends there at a fold, or by concentration onto the "singular equator cone" (F = π/2), which it explains by the roots at that cone. This is the mechanism of 3.6 with D in place of λ. It confirms N = 0 for f₀ and N = 1 for f₁, and one growing mode for the echoing sigma-model solution |

2.2 I found no continuation in λ, no statement like Theorem 1, and no echoing scalar solution with drift. The drift ansatz is Gundlach's (gr-qc/9604019). The Hardy constant for the equator map is classical (Jäger–Kaul, from memory). I claim no novelty.

## 3. Homotopy from the sigma model

3.1 **Family.** Target metric dF² + λ sin²F dΩ², hedgehog ansatz:
 □F = λ sin(2F)/r², 1 − A = αr²A(F_r² + A^{−2}e^{2δ}F_t²) + 2αλ sin²F + r∂_rA, A = 1−2m/r.
- λ = 1: Einstein–SU(2) sigma model with coupling α. λ = 0: massless scalar field φ = √α·F exactly, for every α.
- Write λ = ℓ(ℓ+1)/2. At a regular center F = r^ℓ·(regular function of r^{2ℓ} and r²). So for 0 < λ < 1 the center is regular only in this adapted sense: F is Hölder of order ℓ there. *This is a limit of the method.* No smooth family with a hedgehog center and 0 < λ < 1 exists.

3.2 **Equations.** x = log ρ, ′ = d/dx, Φ = F′, z = speed variable with z = 1 on C:
 Φ′ = λ sin2F/(A(1−z²)) − Φ + αΦ³(1+z²), A′ = −2αAΦ², z′ = z(1+α(1−z²)Φ²),
 first integral: A(1 − α(1−z²)Φ²) = 1 − 2αλ sin²F. (3.1)

3.3 **On C [PROVED].** If Φ is bounded at C then sin 2F = 0 there. If F_C is a multiple of π, (3.1) gives A = 1 on C, so m = 0 inside and F is constant. If not, F_C = π/2 modulo π and **2m/r = 2αλ on C, exactly.** The blueshift on C, (1−2αλ sin²F)/A − 1 = αΦ²(z²−1), is zero.

3.4 **Theorem 1 [PROVED].** *Let α ≥ 0, λ > 0, and 8λ ≤ 1−2αλ, that is λ ≤ 1/(8+2α). Let (F,A,z) be a self-similar solution with F(0) = 0, A(0) = 1, F_x → 0 at the center, A > 0, and Φ bounded up to C. Then F ≡ 0.*
*Proof.* Suppose not.
1. By 3.3, F_C is an odd multiple of π/2. After F → −F, let z₁ ∈ (0,1] be the first point with F = π/2, and g = π/2 − F. So g(0) = π/2, g(z₁) = 0, g > 0 between.
2. Put β = 2αλ, q = 1+α(1−z²)Φ² ≥ 1. z increases from 0 to 1. With z as variable the equations 3.2 give
 (Aq z² g_z)_z + λ sin(2g)/(q(1−z²)) = 0.
3. By (3.1), A ≥ 1−β sin²F ≥ 1−β. β < 1, since A_C = 1−β > 0. Multiply by g and integrate over (0,z₁). The boundary terms vanish: zg_z = −Φ/q → 0 at the center, and g = 0 at z₁. With sin 2g < 2g and q ≥ 1:
 (1−β)∫z²g_z² dz < 2λ∫g²/(1−z²) dz.
4. *Inequality:* ∫₀^{z₁}z²g_z² ≥ ¼∫₀^{z₁}g²/(1−z²) if g(z₁) = 0. Put z = e^{−s}, g = e^{s/2}k. The left side is ∫(k_s² + k²/4)ds. The right side is ¼∫k²(1 + 1/(e^{2s}−1))ds. Since e^{2s}−1 ≥ s², Hardy's inequality ∫k_s² ≥ ¼∫k²/s² gives the claim.
5. Together: (1−β)/4 < 2λ. This contradicts 8λ ≤ 1−β. ∎

3.5 **Theorem 2 [PROVED].** *If nontrivial solutions as in Theorem 1 exist for parameters (α_j,λ_j) with λ_j → 0, then 1 > 2α_jλ_j > 1−8λ_j → 1. So α_j → ∞, and 2m/r on C tends to 1.* It follows from Theorem 1, A_C = 1−2αλ > 0, and 3.3. ∎
- At λ = 0 itself, self-similar solutions with φ = f(ρ) + kτ and k ≠ 0 exist (K = k²). They have blueshift K > 0 on C. The solutions for λ > 0 cannot have k ≠ 0, because the term sin 2F has no shift symmetry. So the two classes do not meet: one has blueshift zero on C and the other has blueshift K. K = 1/3 is not a limit of the self-similar solutions with λ > 0.

3.6 **Continuation** (`hom.py`, `cont.py`, `beta.py`): Chebyshev elements in x on [−X,0], X unknown, F(−X) = 10⁻⁴, pseudo-arclength in λ. Modes: winding number of the determinant of the perturbation equations, and its real zeros. [NUMERICAL]
- *Controls at λ = 1.* α = 0: F = 2 arctan ρ, rates 1 and −0.5425. The exterior changes from naked to trapped between α = 0.068 and 0.070 (published: 0.0688). Two grids, and the independent code `parity/sigma.py`, agree.

| path | λ from, to | λ\* | N | exterior | largest rate below 1, start and end |
|---|---|---|---|---|---|
| α = 0 | 1, 0.1301 | 0.1250 | 0 | regular | −0.5425, −0.198 |
| α = 0.03 | 1, 0.1287 | 0.1241 | 0 | naked | −0.5427, −0.197 |
| α = 0.15 | 1, 0.1251 | 0.1205 | 0 | trapped; **naked for λ < 0.68** | −0.541, −0.198 |
| α = 0.3 | 1, 0.1256 | 0.1163 | 0 | trapped; **naked for λ < 0.50** | −0.54, −0.205 |
| 2αλ = 0.3, α 1.24 to 1.56 | 0.121, 0.0964 | 0.0875 | 0 | naked | −0.241, −0.206 |
| 2αλ = 0.6, α 2.7 to 4.0 | 0.110, 0.0744 | 0.0500 | 0 | naked | −0.309, −0.252 |
| 2αλ = 0.9, α 5.7 and 8.7 | 0.079, 0.0520 | 0.0125 | 0 | trapped | −0.37, −0.35 |
| n = 1, α = 0.03 | 1, 0.149 | 0.1241 | 1 | naked | growing rate rises from 6.09 (λ = 1) to 7.6 (λ = 0.76) and 1.8·10⁵ (end); not followed between |

- λ decreases strictly on each path (no fold). The blueshift on C is zero on each path (3.3). The slope b = Φ_C tends to 0, from 1.076 to 5·10⁻⁸ for α = 0.03.
- *Law near λ\*.* Static perturbations of F = π/2 have exponents −½ ± iν, ν = ½√(8λ/(1−2αλ) − 1). The (n+1)-th zero needs a logarithmic distance (n+1)π/ν. So the logarithm of the central scale should grow like π/ν for n = 0 and 2π/ν for n = 1. Measured slopes, 1.03 to 1.45 times λ\*: 3.30, 3.31, 3.31, 3.40 (n = 0) and 6.63 (n = 1). Predicted limits: 3.14 and 6.28. The paths end at 1.04 to 1.5 times λ\* (4 times for 2αλ = 0.9); the end at λ\* itself is an extrapolation, in agreement with Theorem 1 from the other side.
- *Accuracy.* The first integral and the equation of step 2 hold on the computed solutions to 1e−14 and 5e−9 (`check1.py`). Rate 1 of the time shift is found to 1e−9 (α = 0, 0.03) and 2e−6 (α = 0.15). For α = 0.3 near λ = 1 it has an error of 2e−2 (steep gradient at C). For α = 0.45 the start failed. Paths with 2αλ = 0.9 have two points only.
- *Range of the mode count.* Box −0.2 < Re < 8, abs(Im) < 30: winding number 1 for each n = 0 state, up to 2e−15 (after the known decaying rate −0.198 that enters at the end is subtracted). Real rates up to 10⁵ were scanned at n = 0, α = 0, 0.03 (λ = 1), and at the ends of the paths α = 0.03, 0.15: only the rate 1, except grid-dependent values above 3·10⁴. In a larger box (60 by 60) there are complex zeros whose number changes with the grid (5, then 3). I treat them as artifacts.

3.7 **Answer to the question of the task.** The branch does not reach λ = 0, has no fold, does not change N, and does not become trapped (the two points with 2αλ = 0.9 are trapped, as the solution at λ = 1 is for α > 0.069). It disappears at λ\* > 0 by concentration at the center. The limit outside the center is F = π/2 with the conical metric A = 1−2αλ\*.

 **Implication:** the stable naked solution exists because of the angular potential. Its removal is a sharp threshold, and it is not connected with trapping. **Verdict: good for censorship in the self-similar class.**

3.8 *Echoing solutions of the family* were not continued here. The threshold solution at l = 1 and at l = 0 echoes with one growing mode in published evolutions (0708.0513), and I know no echoing solution with N = 0 at any λ.

## 4. Direct search at λ = 0

4.1 **Attracting limits** (`census.py`, `csum.py`). An N = 0 solution without other neutral modes attracts an open set of smooth data (EXIT_ECHO.md, Addendum). So it is visible in evolutions without tuning.
- *Data:* h = sum of 1 to 7 Gaussian packets with random center (0 to 3.5), width (0.2 to 1.2), frequency (0 to 5), phase, and size. Amplitude = x times the first threshold. Two classes: x from 1.02 to 30, and x−1 from 10⁻⁵ to 0.1.
- *Method:* `refcode/ref.py`, rays clustered at the ray V that reaches the first singular point. Grids 1201 and 2401. The late slope e of K_c against −log(V−y) is measured. Values: 1/2 for K = 1/3; 0.63, 1.95, 3.30 for the naked solutions 1, 2, 3; e = κ/(1−κ) in general.

| class | data | regular (excluded) | abs(e − 1/2) < 0.06 on both grids | the rest |
|---|---|---|---|---|
| x from 1.02 to 30 | 4000 | 1 | 3995 | 4: longer runs give 0.500 |
| near threshold | 600 | 1 | 587 | 12: longer runs give 0.499 to 0.501 |

- *Exceptions* (`deep.py`, 4801 and 9601 rays, 15 e-folds of V−y): in all 16 cases the local slope reaches 0.499 to 0.501 at 10 to 12 e-folds, on both grids. The approach is exponential, e.g. 0.672, 0.574, 0.529, 0.511, 0.504, 0.501. The slope falls in the last two or three e-folds, where the grid ends; this moves with the grid.
- The two excluded data are regular. The coarse grid had given a wrong threshold. A first version of the script also had 50 runs with overflow on the first cone. They were repeated on a shorter domain and are in the table.
- Each collapsing run also has a trapped sphere, first on a ray with label 1.01 to 6.2 times V.

- *What it excludes:* an attracting limit that receives more than about 0.1 % of these data. *What it does not exclude:* a small basin, or data that need much more structure. The measured range covers about 8.6 e-folds of V−y, that is about 13 units of −log(u_*−u).
- A naked N = 0 solution with mean blueshift exactly 1/3 would have the same e. The local slopes would then oscillate with its period. The slopes over five windows tend to 1/2 without such an oscillation.

4.2 **Newton iteration without the sign symmetry** (`newt.py`, `nref.py`; solver `rising/gen.py`, 12 harmonics, period and drift free).
- *Count [FORMAL, RISING.md 2.3]:* a solution without the symmetry φ → −φ after half a period and without drift has one condition more than unknowns. So asymmetric solutions are expected only with drift.

- *Starts* (359): one period of solution i followed by one of solution j; half periods of two solutions; period doubled or tripled plus subharmonics; known solutions plus even harmonics and drift; windows of the central field from evolutions 10⁻¹ to 10⁻¹³ from threshold (72 each, one missing).
- *Starts from pieces* (61, `words.py`): the central field is built from monotone pieces of solutions 1, 2, 3 with alternating sign, two or four pieces per period, with random stretch.
- *Result.* Known solutions 1, 2, 3, the drift solution P = 3.940, their multiples, and K = 1/3 and 0.576 are found again. Three states are new. Their residual falls with the number of harmonics:

| P | seeds that reach it | residual at 12, 16, 24, 32 harmonics |
|---|---|---|
| 9.227 | 2, with opposite sign of φ | 2e−3, 5.5e−4, 2.1e−4, 8.6e−5 |
| 4.580 | 8 | 5e−3, 9.8e−4, 1.2e−4 |
| 5.15 | 3 | 2.7e−2, 6.6e−3, 1.2e−3 |

- The other end states keep a residual of 1e−3 to 1e−2 under refinement (`nref.jsonl`), or were not refined. They are not solutions at this resolution. Regions near P = 6 to 7.5 with drift 0.51 stay undecided.


4.3 **The drift solutions** (`second.py`: independent collocation in t and r/r_C, C in the interior of the grid; Newton converges to 1e−12). φ → φ + kP after the period P. Rates are per unit of −log r_C; there the time shift has rate 1−⟨a⟩.

| P (harmonics / collocation) | k | ⟨a⟩ | growing rates | N | sign(k)·θ where the exterior march ends | exterior |
|---|---|---|---|---|---|---|
| 3.9404 / 3.9399 (known, RISING.md) | 0.5136 | 0.5497 | 2.564, 0.746 | 2 | + (1.5 to 3.3) | trapped |
| 4.581 / 4.579 | 0.695 | 0.682 | 2.450, 1.056, 0.557 | 3 | − (−3.6 to −1.5) | trapped |
| 5.153 / 5.162 | 0.782 | 0.758 | 2.370, 1.219, 0.735, 0.428 | 4 | + (1.5 to 2.8) | trapped |
| 9.227 / 9.225 | 0.521 | 0.730 | 2.557, 1.471, 1.183, 0.552 | 4 | + (0.2 to 3.2) | trapped |

- *Rates* (`floq.py`): linearized flow over one period on polynomials with 72, 96, 128 nodes. The rates in the table agree to 1e−3 or better (0.552: 0.581, 0.555, 0.552). Complex pairs with rates below 0.25 (P = 9.227: below 0.78) move with the grid and are artifacts. So a further small rate is not excluded for P = 9.227 below 0.5, and for the others below 0.25. The time shift appears at 0.450, 0.316, 0.241 as it must; for P = 9.227 (0.270) it is hidden by artifacts.
- *Check of the parity.* The sign of θ agrees with (−1)^N in all four cases, at all phases, for two resolutions (`thsign.py`).
- *Exterior.* The march from the series at C stops with 2m/r up to 0.57 to 0.63, as for P = 3.940 (`ext.py`). Direct evolution of the cone data finds a trapped sphere at each of four phases, on two grids that agree to 5 %, for the three new solutions (`trap.py`, `trap.log`). The spheres form early (before the scale has decreased by a factor of about 7), so amplified data errors are not the cause.
- *Correction to PARITY.md 6.2 and NAKED_MODE.md 5.4:* a smooth solution with drift and odd N exists (P = 4.580), and it is trapped. So "N odd" does not imply naked.

4.4 **All known smooth solutions.** Label (n,m): n units of rise and m units of fall of the central field per period.

| label | solution | N | exterior |
|---|---|---|---|
| (1,0), (2,0), (3,0), … | self-similar K = 1/3, 0.576, 0.697, … | 0, 1, 2, … | trapped |
| (2,1), (3,1), (4,1) | P = 3.940, 4.580, 5.15 | 2, 3, 4 | trapped |
| (3,2) | P = 9.227 | 4 | trapped |
| (1,1), (2,2), (3,3), (4,4) | solutions 1, 2, 3, 4 | 1, 3, 5, 7 | naked (4: not computed; its N is "7 or more") |

- **N = n+m−1 in every row.** The labels of the first three drift solutions were chosen after N was known. For P = 5.15 I expected N = 4 and the sign + from the position in the sequence before I computed them.
- *Limit.* The label has no independent definition yet. The rise and fall of φ_c are 5.68/3.66, 6.63/3.44, 7.36/3.33 for (2,1), (3,1), (4,1), and 10.96/6.14 for (3,2). They grow with the label but are not multiples of a fixed number.
- If the rule is correct, N = 0 forces n+m = 1, so K = 1/3. And a solution without net drift has n = m, so N = 2n−1 ≥ 1.

 **Implication:** the solutions form a two-parameter list, and the stable one is its first member, which is hidden. The visible ones have equal rise and fall, and then at least one growing disturbance. **Verdict: good for censorship; it is a pattern and not a proof.**

## 5. Conjecture and consequences

5.1 **CONJECTURE 1.** (i) The state K = 1/3 is the only smooth self-similar or echoing scalar solution with N = 0. (ii) Stronger: the solutions with one rise and one fall per period are labeled by (n,m), n ≥ m ≥ 0, n ≥ 1, with N = n+m−1. (iii) Those with n > m are trapped outside C.
- *Support:* 4.1 to 4.4. *What would refute it:* a solution with four or more monotone pieces per period, not a multiple of a shorter one, with small N; or a naked solution with drift. I found none in 30 starts with four pieces.
- (i) implies N ≥ 1 for each smooth naked solution, so data with one such limit are meager. It does not cover limit sets that are not one orbit.
- *First unproved step:* a definition of the label by a quantity that is constant under deformation. NAKED_MODE.md 3.5 has it for m = 0: the number of integers between 0 and κ.

5.2 **CONJECTURE 2.** Outside a meager set, each smooth datum either disperses or has a first singular point at the center whose rescaled interior tends to K = 1/3.
- Such a point is trapped outside C (SMOOTH_CASE.md, SS_EXTERIOR.md). So Conjecture 2 would give the smooth generic statement for the first singular point.
- An open set of data with limit K = 1/3 is PROVED (GROWTH_B.md 4.3). Density is OPEN.

5.3 **Use of Theorem 1 for echoing solutions?** Its proof uses three facts: F is static in similarity variables, F_C is fixed, and the blueshift on C is zero. All three are false for echoing scalar solutions. **First step that fails:** the first integral (3.1). So Theorem 1 gives no information on them. A blueshift argument "κ → 0 for stable naked solutions" is true in this family (κ = 0 always), but it is a property of the self-similar class, not of stability: the solutions n ≥ 1 also have κ = 0.

5.4 **First unproved line:** unchanged. "Let Z be a smooth naked echoing scalar solution. Then N ≥ 1."

## 6. Not checked
1. No second reader. Check first: Theorem 1, step 2 (change of variable) and step 3 (boundary term at the center, where F ~ ρ^ℓ).
2. Theorem 1 assumes 0 < z < 1 inside C and one regular center. It says nothing about solutions that are rough at C.
3. The mode count for λ < 1 uses perturbations with the same center behavior ρ^ℓ.
4. "Naked" for the family means a regular future cone of O, not an asymptotically flat solution. The solution is only C⁰ at that cone for general α (gr-qc/0006034).
5. The census data are sums of Gaussian packets. No proof connects the sampled fraction with a statement on open sets.
6. Two-parameter tuning to codimension-two points was done only through the windows of near-threshold runs. EXAMPLES.md 5.4 and LEAD.md contain a systematic case.
6.1 The new solutions were computed with at most 32 harmonics and 145 × 81 collocation points. Their periods have three digits. No interval arithmetic.
7. Echoing solutions of the family (3.1), and maps into S³ × ℝ (hedgehog plus a free scalar field), were not studied.

## 7. Files (`stable_naked/`, 5 MB; run inside)
With `../.venv/bin/python`: `hom.py` (family, Newton, modes, exterior; run alone = controls), `cont.py AL [n] [Xmax]` (`cont_*.jsonl`, `c*.log`, states in `pts/`), `beta.py BE` (`beta_*.jsonl`), `wide.py` (`wide.log`), `n1.py` (`n1.log`; only its first line is used, the second one is not reliable), `summ.py`, `csum.py`. With `$PY` after `. ../refcode/env.sh`: `census.py` (`census.jsonl`), `deep.py`, `newt.py`, `nref.py` (`newt_*.jsonl`, `nref.jsonl`), `words.py` (`words.jsonl`), `second.py`, `ext.py`, `trap.py` (copies of `rising/` with local paths), `thsign.py`. `floq.py` runs with `../.venv/bin/python`. The new solutions are in `sol/`: `D3_4.json` (P = 4.580), `D4_12.json` (5.15), `D2_34.json` (9.227), and `d*.npz` (second formulation). Census, continuation, and search runs resume.
