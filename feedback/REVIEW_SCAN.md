# Referee report on SCAN.md and REDSHIFT.md (2026-12-29)

Scripts, tables, and logs: `review_scan/`. All numerics are double precision and not certified. "Author" = the author of the refereed document.

## 1. Main results

1.1 **WRONG: "if the redshift factor on the outer ray is finite, then no trapped sphere forms at any ray inside" (SCAN 5.5.3, labeled PROVED; REDSHIFT 3.5.1).** The proof and the claim fail. See 3.6.3.
- Counterexample: the control pulse at 1.5 and 2.5 times its threshold. As max μ goes from 0.9999 to 0.999999, ḡ on the outer ray stays at 64.1 to 64.5 and at 44.6 to 44.8 (4000 rays).
- Consequence: a monotone 𝓡(s) = sup ḡ does not give the ordering of the outcome. The three bullets after the claim in SCAN 5.5.3 lose their basis.
- Repair: use the integral K in place of ḡ. K → ∞ where ∂_v r → 0. REDSHIFT 3.2 does this and does not use the wrong claim.

1.2 **The external theorem exists and says what REDSHIFT 3.1 needs.** An, Chen, and He, arXiv:2610.20469, Theorem B [read: statement, definitions, Sections 1, 2, and 8 in part, HTML text]. It covers C¹ data, so it covers our smooth data. The integral is the same K. I did not check its proof. It is a preprint (14 October 2026).

1.3 **Theorems A and B are CORRECT under their assumptions.** Theorem A holds under a weaker assumption: the local inequality ∂_sK ≥ 0 is enough (3.9.4).

1.4 **I found no violation of (M3) or (E), and no second change of outcome.** Every apparent violation vanished after refinement.
- Smallest refined slope d log K/d log s: **2.000** (rays with K → 0). For K ≥ 0.001: 2.0017. For K ≥ 0.3: 2.654. For K ≥ 1.5: 10.8. (M3) needs ≥ 0.
- Smallest refined κ/(2(e^K − 1)): **1.000** (K → 0). For K ≥ 0.02: 1.0081. For K ≥ 0.5: 1.2545. For K ≥ 1.5: 2.337. (E) needs ≥ 1.

1.5 **WRONG number: the minimum of K₄/K₂² is not 0.930 (REDSHIFT 5.3.1).** I found 0.901 (0.90131, 0.90130, 0.90130 at 1000, 2000, 4000 rays). (E) needs 0.5 at this order, so the conclusion 5.3.2 stays.

1.6 **Plain meaning.** The numerical statement "more amplitude never returns to dispersal" survives independent code and harder tests. The proposed proof through K is sound but conditional on an unproved monotonicity. The alternative proof through ḡ is not sound.

## 2. Methods

2.1 **Second discretization** (`dn.py`, new). Unknowns h and K on labels (y,v): y = ray that is at the center, v = initial radius. r = ∫e^{−K}dv is an integral, not an evolved quantity. One Heun step per ray arrival. There is no advection, no dropped ray, and no adaptive step. The author's code evolves r and h in central time with adaptive steps and drops rays.
- Threshold of the control pulse: relative error 4.4e−5, 1.2e−5, 3.1e−6 at 600, 1200, 2400 rays, against the reference 0.227777427554514. The order is 2.

2.2 **Symbols.** K, U, W, κ, v_*, D_R, and s_R as in REDSHIFT.md. s* = threshold on a line.

2.3 **Reuse.** `scan/ev.py`, `scan/lines.py`, `scan/adv.py`, and `redshift/red.py` are the author's. They are used for reproduction and named in each test.


## 3. Verdicts per item

### 3.1 Protocol and classifier (item 1)
- 3.1.1 "Written before any run": **UNCHECKED.** File times cannot show it. SCAN.md has creation time 03:34:42, after all runs, because the file was replaced. The first log dates from 02:58:08. Only the internal evidence supports it: Section 1 contains an estimate and a planned pulse that the results contradict, and Section 6 discloses them.
- 3.1.2 The rows of the first failed scan (SCAN 6.1) are not in `runs.csv`, which was created at 03:03:55. Nobody can inspect them now.
- 3.1.3 Classifier: **CORRECT.** Dispersal means that all rays reach the center. This is complete inside the domain, so a later collapse there is impossible. It is stricter than a test of small μ.
- 3.1.4 Ten runs on each side of the threshold on L1, L5, and L14, at distances 1e−4 to 0.16 (`near1.log`). All 30 dispersing runs also disperse in `dn.py`, with equal max μ (difference ≤ 1e−4). They also disperse on a domain 2.2 times larger. So 7.2 of SCAN.md is not a problem on these lines. All 30 collapsing runs reach 1 − μ = 1e−4 and collapse in `dn.py`. None is a numerical failure.

### 3.2 Reproduction (item 2): CORRECT
- L1, L5, and L14: 151 values of s from 0.07 s* to 4 s*, shifted grid, 1300 and 2600 rays, both codes. One change each, 12 of 12 scans (`scan2.csv`).
- 20 random lines (seeds 0 to 19): both codes, 800 rays, and `dn.py` at 1600. One change each, 60 of 60 scans.

### 3.3 Resolution of the scan (item 3): CORRECT, with a limit
- 3.3.1 *Where a second change can be.* The inner region does not depend on the outer data. If it collapses, the outcome is collapse. So a return to dispersal can occur only below the inner threshold s_i.
- 3.3.2 *Estimate.* From the author's tables, q*(s)/q*(s_i) − 1 = c·ε with ε = 1 − s/s_i. c = 1 is the trivial value (no interaction). Measured c at ε = 0.01 to 1e−4: 3.2 to 11.8 for the pulse (3.4,0.3), and 1.19 to 1.52 for (7,1). With the opposite sign of the interaction, a failure needs c − 1 > 1. The window would be about 3 % wide in s for the near pulse, and below 1e−4 for the far pulse. It would also need a tuned amplitude ratio. A spacing of 5.8 % does not see such windows. The double-threshold test is therefore necessary.
- 3.3.3 *Fine scan.* 681 values, spacing 0.5 %, from 0.1 s* to 3 s*, 1200 rays, both codes: L4, L5, L14, and two new two-pulse lines. One change each, 10 of 10 scans.

### 3.4 Double threshold (item 4): CORRECT
- 3.4.1 *Rederivation.* b*(s) = threshold of the outer amplitude at inner amplitude s. On the line b = qs, the datum collapses if and only if q > q*(s) = b*(s)/s. If q* increases from s₁ to s₂ < s_i, then a q in between gives collapse at s₁ and dispersal at s₂. This is equivalent to d ln b*/d ln s > 1. It assumes one threshold in b at each fixed s. SCAN 1.8 does not state this assumption.
- 3.4.2 *New test* (`dbl2.py`, `dbl3.py`). Direct outcomes on lines with ratio q_p(1 ± 10^{−k}), k = 1 to 7. q_p is the ratio at which both regions are critical. 23 distances to s_i, from 0.5 to 2e−8. 14 new pairs, both signs. In six pairs a packet inside the main pulse is the critical inner packet: centers 0.3 to 0.6, main pulse at 1 or 1.2. At 800 rays: 0 failures on 14 pairs × 14 lines.
- 3.4.3 Three pairs overlap too much: the outer packet (2,0.15) with both signs, and the inner packet (0.6,0.15). They are not clean double thresholds, so 11 pairs count.
- 3.4.4 On every valid pair the outer region becomes critical at a ratio above q_p, and the ratio approaches q_p from above. So q* decreases, as the author found.
- 3.4.5 At 1600 rays: 0 failures on 13 pairs. The run of the pair (0.6,0.15) inside (1,0.3) with opposite sign was stopped; this pair is one of the three that overlap.

### 3.5 Secondary quantities (item 5): CORRECT AFTER REPAIR
- 3.5.1 *Why the code cannot resolve L8 at s/s* = 1.12.* The far shell is 15 length units outside a horizon of radius 0.19. The Bondi time step then needs 1 − μ of order e^{−80}.
- 3.5.2 *Resolution* (`final8.py`). I continued the exterior in double null variables, with λ = ∂_v r and λ/(1−μ) as unknowns. The inner mass is frozen. The mass of the horizon on the outer ray is:

| s/s* | 1.10 | 1.12 | 1.13 | 1.15 |
|---|---|---|---|---|
| mass | 0.382 | **0.564 ± 0.002** | 0.641 | 0.707 |

- 3.5.3 Check: the author's value at 1.15 is 0.706. The mass is monotone at these values. So the author's expectation in SCAN 3.2.3 is correct. The errors come from two ray numbers and two inner boundaries.

### 3.6 Logic of SCAN Section 5 (item 6)
- 3.6.1 (5.3) one-point criterion: **CORRECT.** The proof uses that D and T are open and that N is by definition the complement. N contains every datum that neither disperses nor traps, not only end points.
- 3.6.2 (5.4) relation to instability: **CORRECT.**
- 3.6.3 (5.5.3) finite ḡ excludes trapped spheres: **WRONG.**
  - The bound 1 − μ ≥ (R−r)/(R·𝓡) is correct, but only on outgoing cones where r increases up to the outer ray v₁.
  - ∂_v r divided by the square of the null lapse does not increase in v (Raychaudhuri equation). So on the first cone u₀ that contains a sphere with ∂_v r = 0, this sphere is on the **outer** ray v₁. Christodoulou (1999), text at (2.4), states the same fact: the horizon curve v₀(u) is strictly decreasing.
  - The spheres on rays v < v₁ are trapped later, at u > u₀. The bound says nothing there.
  - At u₀ the outer sphere is a regular point. ḡ(u,R(u)) = −2∂_u r in central time, so it is finite.
  - Numerics (`gcol.log`, the author's code), sup ḡ on the outer ray at 4000 rays:

| line, s | 1−μ = 1e−2 | 1e−4 | 1e−5 | 1e−6 |
|---|---|---|---|---|
| L1, 1.5 | 49.8 | 64.1 | 64.2 | 64.5 |
| L1, 2.5 | 33.3 | 44.6 | 44.8 | 44.8 |
| L5, 1.0 | 239 | 353 | 355 | 362 |
| L14, 1.2 | 6.86e5 | 9.40e5 | 9.43e5 | 9.56e5 |

  - At 1000 and 2000 rays some values at 1e−6 jump by a factor 10 to 20. These jumps are absent at 4000 rays.
  - The claim holds only if one defines 𝓡 = ∞ for every run that does not disperse. Then it is a definition and has no content.
- 3.6.4 (5.5.1) order on the initial cone: **CORRECT.**

### 3.7 Identities (item 7): CORRECT
- ∂_uλ = −λ(g−ḡ)/(2r) with λ = 1 at u = 0 gives λ = e^{−K}.
- r(U(v),v) = 0 with ḡ = 1 at the center gives U′ = 2e^{−K}. Integration of ∂_u r = −ḡ/2 gives ∫ḡdu = 2v.
- (M3) ⇒ (M2) follows from U = 2∫e^{−K}. The label v is the initial radius. In arXiv:2610.20469 the label is 2v. K does not change.

### 3.8 Theorem C (item 8): CORRECT
- K₂(v) = ∫₀^v (v−y)^{−2}∫_y^v θ₀²dw dy ≥ 0. I rederived it from (4.1), and also Q in 5.1. The proof uses smooth dependence on s² without details. That fact is standard for C¹ data.
- K₂ by direct quadrature and by a fit in s² agree to 7 digits on 9 cases (L1, L5, L12, three rays each), at 1000, 2000, and 4000 rays (`small.py`).

### 3.9 Theorem A and the external theorem (item 9): CORRECT under the assumptions
- 3.9.1 *Data class.* ∂_v(rφ)/∂_v r is C¹ on 0 ≤ v ≤ v_* + ε₀, with ∂_v r = 1/2 and max μ < 1 on the first cone. For our data this means h₀ in C¹. Smooth compactly supported data are included. Data with corners in h₀ or data of bounded variation are not.
- 3.9.2 *Integral.* γ₀(u,v) = ∫₀^u (−∂_u r/r) μ/(1−μ) du′. With −∂_u r = ḡ/2 and μ/(1−μ) = g/ḡ − 1, this is K. The supremum is over the triangle 0 ≤ u ≤ v < v_*. K increases in u, so it is the supremum of the arrival values K(v), v < v_*.
- 3.9.3 *Conclusion of the theorem.* The solution extends as a regular C¹ solution to a triangle with v < v_* + ξ and agrees with the given data. "Regular" means ∂_u r < 0, ∂_v r > 0, 0 ≤ μ < 1, and C¹ metric functions, φ, r∂_uφ, and r∂_vφ up to the center. This is exactly the input of Theorem A.
- 3.9.4 *Deduction.* CORRECT. **Strengthening [PROVED under the extension theorem]:** it is enough that ∂_sK(v;s) ≥ 0 wherever all rays up to v arrive.
  - Let (a,b) be a component of D_v with a > 0. Then v_*(a) ≤ v. For v′ < v_*(a), K(v′;·) is nondecreasing on [a,s₂], for any s₂ in (a,b).
  - So K(v′;a) ≤ K(v′;s₂), which is bounded for v′ ≤ v. The theorem extends the solution a beyond v_*(a). This is a contradiction, so a = 0.
  - A proof of (M3) can therefore use only the linearized equations (4.2) to (4.5).
- 3.9.5 The authors state that AI input was "crucial" for their second blow-up analysis. arXiv:2612.33501 [abstract; earlier notes in `papers/gemini/TWO_PREPRINTS.md`] claims a stronger version for absolutely continuous data. It needs K only on the last ray.

### 3.10 Theorem B (item 10): CORRECT under the assumptions
- Strict decrease of v_*, the bound K ≤ −log(1 − (s/s_R)²), and the criterion s²K₂(v) ≥ 1 follow as written. The differential form κ ≥ 2(e^K − 1) is equivalent to (E).
- *Hard test of the bound* (`edge2.log`). K on the outer ray, grid clustered there, s = s_R(1 − ε), ε down to 1e−6. K reaches 6.50. The bound is 13.12 there. Three data sets, 500, 1000, and 2000 rays.
- In these runs K grows like ½log(1/ε). So κ grows like e^{2K}. (E) needs only e^K.
- *Test of the criterion on data with logarithmic profile* (scale repeated from 1e−10 to 1, `elog.py`, `elog1.py`): s_R²max K₂ = 0.32 to 0.50. The author's range, 0.275 to 0.438, is too narrow. The criterion still holds.
- *Extra consequence [PROVED under (E) and the theorem].* v_* is monotone, so it is differentiable at almost every s > s_R. At such s, K(v;s) ≤ log(1/(v_*(s) − v)) + C. For a singular point with mean value ⟨a⟩ of μ/(1−μ) on its past cone, the scaling K = ⟨a⟩/(1−⟨a⟩)·log(1/(v_*−v)) then gives ⟨a⟩ ≤ 1/2. This last step is formal. It does not exclude the known threshold solution (0.386) or the k-family (k² < 1/3).

### 3.11 First variation (item 11): CORRECT
- I rederived (4.2) to (4.5). All agree. The two terms without a sign are −κ_cK_y and the terms with 𝒟. (log g)˙ also contains 𝒟.
- Minimum of κ_y at 0.95 s*: −0.04215, −0.04229, −0.04230 at 1000, 2000, 4000 rays, with `dn.py` and my own differences. At 0.7 s*: −0.00014. The author's values agree.

### 3.12 Attempts to refute (M3) and (E) (item 12): no violation
- 3.12.1 *Minimization over data* (`cma.py`): covariance-adapted random search, 7 bases, 150 generations of 20. Bases: cosines; functions of the log distance to one ray, on one or both sides; the kernel design of 3.12.2; strong core with weak far shells; two groups of pulses; C¹ functions with |r−c|^{1.05}. All minima were evaluated again with `dn.py` at 1000, 2000, 4000 rays and with `red.py` at 2000, 4000. The two codes agree to 4 digits or better in most cases.

| floor on K | smallest κ/K | smallest κ/(2(e^K−1)) |
|---|---|---|
| 0.001 (left), 0.02 (right) | 2.0017 | 1.0081 |
| 0.3 (left), 0.5 (right) | 2.654 | 1.2545 |
| 1.5 | 10.8 | 2.337 |

  The searches with floor K ≥ 3 found no admissible data. At floor 1.5 the bases "far" (both targets) and "rough" (after refinement) also have none.
- 3.12.2 *Designed lines* (`m3.csv`): 73 lines, 140 values of s from 0.05 to 3 s_R, 800 and 1600 rays.
  - Kernel of ECHOING2 4.3, (C/2)[f(r)² + f(y)² − (∫_y^r f ds/s)²]. It is negative when f = φ_r stays constant over a radius ratio above e^{√2} = 4.1. I used a bump at y = 0.05, 0.1, 0.2 and φ linear in r or logarithmic out to about 2. Both signs, several ratios.
  - Strong core and weak far shell at 5 and 9. Lines at 1e−3 and 0.02 from double-threshold ratios. Eight rough C¹ lines. Profiles |1−r²|^p, p = 0.15, 0.4, 0.7 (below C¹). Logarithmic profiles.
  - Smallest slope of K: 2.000. For K > 0.3: 2.77. This includes rays that arrive for s > s*.
- 3.12.3 *Apparent violation that vanished.* For |1−r²|^{0.4} and |1−r²|^{0.7}, the last ray at s = 0.9999 s_R gave d log W/d log s = 0 with K = 104 to 1e4. This would violate (E). It is a discretization error: the singular ray lies between the last two grid rays, and K at fixed s does not converge. A grid clustered at the outer ray gives K = 4.06 at ε = 1e−4 (500, 1000, 2000 rays), and κ/(2(e^K−1)) = 44. The author's `mono2.py` drops the last four rays, so it does not show this effect.
- 3.12.4 *Quartic form* (`quart.csv`). min K₄/K₂² = 0.901 in 8 searches with up to 30 functions. The author has 0.930. (E) needs 0.5.
- 3.12.5 *Heuristic reason for (E).* For weak fields that vary slowly in the log distance ℓ to a ray, the local slope of h is multiplied by e^K. So dK/dℓ = s²q(ℓ)e^{2K} and e^{−2K} = 1 − 2s²K₂. This gives κ = e^{2K} − 1 ≥ 2(e^K − 1), K₄/K₂² = 1, and s_R²K₂ → 1/2. The runs give 0.48 to 0.50. FORMAL.

### 3.13 Pointwise order (item 13): CORRECT
L4, L5, L7, and L12, `dn.py`, 1000 and 2000 rays, 44 pairs, same criterion (`order4.log`).

| quantity | K | r | ḡ | g | μ | m |
|---|---|---|---|---|---|---|
| fixed (u,v): pairs with violation | 0 | 0 | 20 | 20 | 24 | 25 |
| fixed (y,v): pairs with violation | 0 | 0 | 0 | 1 | 1 | 3 |

The one case of ḡ at fixed labels on L7 has relative size 0.8 % here, just below the limit of 1 %. This matches the author's near case.

### 3.14 Logic after (M3) (item 14): CORRECT, and slightly more can be said
- 3.14.1 "An interval of naked data just above s_R is not excluded": correct.
- 3.14.2 What (M3) and the theorem add: D_v is open, so v_* is lower semicontinuous. It is nonincreasing. So it is **continuous from the right**: v_*(s) → v_*(s_R) as s decreases to s_R. The first singular ray does not jump just above s_R. It can jump at s_R from the left.
- 3.14.3 K(v;s_R) is finite for each v < v_*(s_R), and its supremum is infinite. For s slightly above s_R the same is true at v_*(s). This does not decide between trapped and naked.
- 3.14.4 With (E), each ray is the first singular ray for at most one s. The bound in 3.10 holds for almost every s. An interval of naked data stays possible.

### 3.15 Literature (item 15)
- Christodoulou (1999) [Section 1 and Section 2 up to (2.8) read; for the rest, only theorem and lemma statements by text search]. It has the same integral γ. Lemmas 1 and 2 bound μ on the cone by γ. His perturbations have the past cone fixed, so they do not change γ. Nothing there implies or contradicts (M3).
- No published monotonicity of K or of the central redshift in the amplitude was found. I made two web searches and five arXiv queries. The arXiv queries returned nothing at all, so they are not evidence. arXiv:2209.06134 [search summary only] says that an extension principle at the center is needed to conclude unbounded blueshift.

## 4. Smaller corrections
- 4.1 SCAN 5.5.3 and the header of `mono.py`: "finite exactly for dispersal" is wrong for ḡ.
- 4.2 REDSHIFT 3.5.1 must be deleted. 3.5.2 to 3.5.5 do not use it. I checked 3.5.2 and 3.5.3, and they are correct.
- 4.3 REDSHIFT 1.5 is correct, and 3.6.3 above gives a second, stronger reason against (M1).

## 5. Not checked
- 5.1 The proof of the extension theorem.
- 5.2 The time of writing of the protocol, and the deleted rows of the first scan.
- 5.3 (E) for K above 6.5, and searches with floor K ≥ 3. (M3) at K below 1e−7.
- 5.4 The margin search of SCAN 2.4.2, the exponents of SCAN 2.3.4, and REDSHIFT 5.3.3, 6.2.5, and the 124 lines of 6.3.
- 5.5 The table near the threshold in REDSHIFT 3.5.6, and formula (5.2) term by term. The value of K₄/K₂² comes from evolution runs, not from (5.2).
- 5.6 Lines with three simultaneous thresholds.

## 6. Files (`review_scan/`, run inside the folder with `../.venv/bin/python`)
dn.py (second code), near1.py (3.1), scan2.py (3.2, 3.3), dbl2.py and dbl3.py (3.4; `dbl2_first.*` is a first run with a badly placed inner region, superseded), final8.py (3.5), gcol.py (3.6), small.py (3.8, 3.11), elog.py and elog1.py (3.10), edge2.py (3.10, 3.12.3; uses edge.py), cma.py, m3.py, quart.py (3.12), order4.py (3.13).
