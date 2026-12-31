# Is the outcome ordered along amplitude lines? (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. Scripts, tables, and logs: `scan/`.

## 1. Protocol (written before any scan run)

1.1 **Symbols.** u = proper time at the center, r = area radius, φ = field, h = ∂_r(rφ), θ = h − φ, g = exp∫₀^r θ²dr/r, ḡ = (1/r)∫₀^r g dr, μ = 2m/r = 1 − ḡ/g, m = mass function. Data: h = s·h₀(r) on 0 ≤ r ≤ R₀. The domain is bounded by the ingoing ray that starts at (0,R₀). R(u) is its radius.

1.2 **Hypothesis H.** On each line {s·h₀, s > 0}, if s collapses then every s′ > s collapses, and if s disperses then every s′ < s disperses.

1.3 **Code.** `scan/ev.py`: ingoing rays as grid lines, second order. It is adapted from the evolve routine of `examples/thrmap.py` (copied, that folder is not touched). Reason: `evo.py` cuts the outer part of the domain when resolution is lost, so it can lose an outer pulse. Changes: no cut and no interpolation to a new grid; rays can be clustered near chosen radii; the time step is also limited by the speed of the outer ray. Validation: threshold of φ = p r² exp(−((r−1)/0.35)²), R₀ = 3, against `evo.py` (p* = 0.227777427554514), and p = second family (w = 0.6, R₀ = 3.5, p* = 0.274568455671042).

1.4 **Classifier.**
- 1.4.1 Collapse: max over the grid of μ reaches 0.99. The first crossing of 0.9 is also recorded. A run that crosses 0.9 and later disperses is reported separately, because μ > 0.9 on an outgoing cone is not a proof of trapping.
- 1.4.2 Dispersal: every ray of the domain reaches the center, and μ never reached 0.99. This is stricter than "max μ below a small threshold for some time". A far shell has small μ at first and larger μ later, so a small-μ test can be wrong for multi-pulse data.
- 1.4.3 Undecided: anything else (step limit, non-finite value).

1.5 **Lines.** G(r;c,w) = exp(−((r−c)/w)²) + exp(−((r+c)/w)²), smooth and even. A_i is the threshold amplitude of pulse i alone, computed first. φ₀ is:
- L1 control: r² exp(−((r−1)/0.35)²), scaled to p*; R₀ = 3.
- L2: 0.5A₁G(1,0.3) + A₂G(5,1). Outer pulse first. L3: A₁G(1,0.3) + 0.5A₂G(5,1). Inner pulse first.
- L4: 0.9A₁G(1,0.3) − A₂G(5,1). L5: A₁G(1,0.3) − A₃G(2.2,0.5). Opposite signs.
- L6: 0.9A₁G(1,0.3) − 0.95A₂G(5,1) + A₄G(9,0.8). Alternating signs.
- L7: A₁G(1,0.3) + 0.1A₁cos(5r)·exp(−(r/8)²)·r²/(1+r²). Oscillating tail.
- L8: 0.9A₅G(0,1) + A₆G(15,1). Core and far shell.
- L9, L10: h on two outgoing slices of the threshold run crit_run_200_0.35_3.0, half of a half echo apart.
- L11, L12, L13: φ₀ = exp(−(r/3)²)Σ_{k=0}^{7}a_k cos(0.9kr), a_k normal random numbers, seeds 1, 2, 3; scaled so that the first threshold is near s = 1.
- L14: A₁G(1,0.3) + A₂G(5,1), both pulses near their own threshold.

1.6 **Scan.** 61 values of s, logarithmic, from s_c/10 to 3s_c, s_c = first rough threshold (factor 30). If the ends are not decided as dispersal and collapse, the range is extended. Every change of outcome is bisected to relative width 1e−4 (control 1e−6). All scans and bisections are done with N and 2N rays, N = 1200.

1.7 **Verdict per line.** Refuted: collapse at s₁ and dispersal at s₂ > s₁, both decided, at N and 2N. Supported: one change and no undecided interval.

1.8 **Targeted test near a double threshold (also fixed before the runs).** The inner pulse evolves without influence from outside. So collapse of the inner pulse forces collapse. A violation of H must therefore come from s below the inner threshold s_i. There the inner pulse disperses, and what it radiates changes the threshold of the outer pulse. When s → s_i, the inner pulse makes structure at scale λ ~ (s_i−s)^0.374. The effect on the outer pulse should be of order λ. It changes faster in s than the direct change of the outer amplitude, of order s_i − s.
- Quantity: φ = sA₁G(1,0.3) + bA₂G(5,1). For fixed s < s_i, b*(s) = threshold in b. q*(s) = b*(s)/s. On the line with fixed ratio b/s = q, collapse at s is q > q*(s).
- Prediction: H fails on lines with q in an open interval if and only if q* increases somewhere below s_i. H holds near this point if q* is nonincreasing.
- Runs: s = s_i(1 − 10^{−x}), x from 0.3 to 5; both signs of the outer pulse; N and 2N. If q* increases somewhere, one line with fixed q in that range is scanned directly in s, as in 1.6, and this is the decisive test.
- Other centers of the outer pulse may be tried if the first two cases are monotone. Every tried case is reported.

1.9 **Secondary curves.** For each s: max μ over the run, time u and radius r at the stop, mass m at the maximum of μ at the stop. The code stops at the outgoing cone where μ → 1. The mass there includes all matter of the domain that has entered this cone. It is an estimate of the final black-hole mass, not the mass at the first trapped sphere.

## 2. Results

2.1 **No refutation was found. H is supported on all 14 lines**, at 1200 and 2400 rays. One author, no second reader. All numerics are double precision and not certified.

| line | data | changes of outcome (N, 2N) | threshold s*, N | threshold s*, 2N | verdict |
|---|---|---|---|---|---|
| L1 | single pulse (control) | 1, 1 | 1.0000314 | 1.0000082 | supported |
| L2 | two pulses, outer one stronger | 1, 1 | 0.99437 | 0.99433 | supported |
| L3 | two pulses, inner one stronger | 1, 1 | 1.00022 | 1.00007 | supported |
| L4 | two pulses, opposite signs | 1, 1 | 0.98343 | 0.98340 | supported |
| L5 | same, close together | 1, 1 | 0.86412 | 0.86409 | supported |
| L6 | three pulses, alternating signs | 1, 1 | 0.88114 | 0.88110 | supported |
| L7 | pulse and oscillating tail | 1, 1 | 1.01533 | 1.01508 | supported |
| L8 | core and far shell | 1, 1 | 0.99460 | 0.99454 | supported |
| L9 | slice of the threshold run, first phase | 1, 1 | 1.00007 | 1.00003 | supported |
| L10 | slice, half of a half echo later | 1, 1 | 1.00018 | 1.00006 | supported |
| L11 | random, seed 1 | 1, 1 | 0.050744 | 0.050738 | supported |
| L12 | random, seed 2 | 1, 1 | 0.035752 | 0.035749 | supported |
| L13 | random, seed 3 | 1, 1 | 0.045204 | 0.045200 | supported |
| L14 | two pulses, each near its own threshold | 1, 1 | 0.96836 | 0.96829 | supported |

- 2.1.1 s = 1 is the exact threshold for L1 and, nearly, for L9 and L10. The bracket width is 1e−4 or less (L1: less than 1e−6). The difference between N and 2N is the discretization error.
- 2.1.2 Each bisection round tested 8 interior values. No round showed a second change.
- 2.1.3 No run inside the scan range was undecided. No dispersing run ever had μ > 0.9.
- 2.1.4 "One change" means at the sampled values. The spacing of the scan is 5.8 % in s, and it is finer only near the threshold. A narrower window elsewhere would be missed.

2.2 **Validation** (`scan/validate.log`). Relative error of the threshold against `evo.py`: 5.6e−5, 1.5e−5, 3.8e−6 at 600, 1200, 2400 rays (first family), and 3.3e−5, 8.4e−6, 1.5e−6 (second family). The order is 2. The peak of μ at the threshold is 0.533, the known value.

2.3 **Near a double threshold** (1.8). The predicted failure does not occur in the tested cases.
- 2.3.1 q*(s) = threshold ratio of outer to inner amplitude. It decreases toward s_i at every step, for x = 0.3 to 5 in steps of 0.1, in 6 cases: outer pulse (c,w) = (7,1), (4.5,0.6), (3.4,0.3), both signs, 1200 and 2400 rays (`dbl_*`).
- 2.3.2 38 further outer packets, plain and oscillating, with centers 2.5 to 8 and several phases, at 1000 and 2000 rays (`sweep_*`). q* increases in none of them.
- 2.3.3 The outer threshold b* itself also decreases when s increases, in all cases: d ln b*/d ln s ≤ −0.005. H fails only if this slope exceeds 1. So the margin is large.
- 2.3.4 The last part of the change of q* behaves as (s_i−s)^p. At 2400 rays p is 0.65 to 0.71 for (3.4,0.3), 0.77 to 0.80 for (4.5,0.6), and 0.88 to 0.93 and still falling for (7,1). My estimate in 1.8 was λ ~ (s_i−s)^0.374. It was wrong. The data agree better with λ² ~ (s_i−s)^0.748: energy of order λ is emitted later by a time of order λ. This is an estimate, not a derivation.
- 2.3.5 p < 1, so this term exceeds the direct change of amplitude near s_i. If its sign were opposite for some outer data, H would fail on an open set of lines. I found one sign only. **This sign is the most specific open point for a counterexample or a proof.**
- 2.3.6 The decisive scan at fixed q was not needed, because no interval with increasing q* exists.

2.4 **Exploratory tests, added after the protocol** (`adv.py`, 600 rays).
- 2.4.1 400 random lines: 8 Gaussian pulses with centers 1 to 4.5, width 0.35, random signs and sizes. 121 values of s per line, half of them within 1e−4 to 0.3 of the threshold. 400 of 400 lines have exactly one change.
- 2.4.2 A search for lines that meet the threshold set at a small angle. The margin is the cosine between the data and the normal of the threshold set, in the 8 normalized amplitudes. It must reach 0 before H fails smoothly. 8 chains of 60 steps reached 0.24 to 0.52. The value depends on the choice of basis; the zero does not. The chains were still slowly improving, so 0.24 is not a minimum.

## 3. Secondary curves

3.1 **Quantities that are monotone in s on every line.** Time of the stop and time of the first μ > 0.9 decrease (collapsing runs). Max μ over the run increases (dispersing runs). L1 to L14 at both resolutions (`curves.log`).

3.2 **Mass at the stop is not monotone on L4, L6, L8, L14** when the run stops at μ = 0.99. Same values at both resolutions:

| line | s/s* | mass at the stop |
|---|---|---|
| L4 | 1.12 → 1.15 | 0.423 → 0.061 |
| L6 | 1.25 → 1.30 | 0.735 → 0.074 |
| L8 | 1.09 → 1.12 | 0.363 → 0.096 |
| L14 | 1.03 → 1.06 | 0.256 → 0.070 |

- 3.2.1 Cause: at the threshold the outer matter collapses first. At a larger s, the inner pulse collapses alone, earlier and with a smaller mass. So the mass and radius of the **first** region with μ near 1 drop discontinuously. The outer matter falls in later.
- 3.2.2 This is not the final mass. The assumption in 1.9 that the stop cone already contains all matter is wrong for μ = 0.99. With the stop at μ = 1 − 1e−4 the drop disappears on L4, L6, and L14, and the mass is monotone at the 16 sampled values (`mass.log`). On L3 it is monotone for both stops.
- 3.2.3 On L8 the drop at s/s* = 1.12 stays at μ = 1 − 1e−7 (0.364 → 0.095). At s/s* = 1.15 the mass jumps from 0.216 to 0.706 between 1 − 1e−5 and 1 − 1e−6 (`mass8.log`). So I expect the same cause, but the final mass at 1.12 is not resolved.
- 3.2.4 For a proof: an argument that follows the mass or the position of the first trapped sphere continuously in s fails. An argument with the final mass is not contradicted.

3.3 **Two further functions, both monotone in all tests** (`mono.py`, exploratory). On the dispersing part of each line, 29 values of s from 0.05s* to 0.9999s*:
- G(s) = sup over u of ḡ(u,R(u)), the largest redshift factor between the outer ray and the center. It increases on L1 to L14 and on 250 of 250 random lines. Smallest relative step: +5e−4.
- U(v;s) = proper time at the center when the ingoing ray v arrives. It decreases in s for every ray that was compared, on the same 264 lines, up to rounding error.
- This does not conflict with PATH.md Section 3: μ at a point is not monotone, but these numbers are.

## 4. Literature on more than one threshold

- 4.1 Gundlach and Martín-García, review, arXiv:0711.4620 [read in part: the section on the threshold]: "It is an empirical fact that typical one-parameter families cross the threshold only once, so that there is every indication that it is a smooth submanifold." Also: generic families behave in this way, "but this is difficult to prove in generality." So H is the common expectation, and it is not a theorem there.
- 4.2 Kelson-Packer and Belz, arXiv:2108.06355 [read in part], two fields, massless and massive. In the plane of the two amplitudes, dispersal occurs where both amplitudes exceed their separate critical values. They say that the fields inhibit each other. This is the behavior that could break H, but the model is different. For our two-pulse data I find the opposite: a stronger inner pulse lowers the outer threshold.
- 4.3 Aichelburg, Bizoń, and Tabor, gr-qc/0512136 [read in part], SU(2) sigma field: fine structure on the supercritical side near a bifurcation, from two competing critical solutions. The authors call the intermediate stage pseudo-dispersion: a horizon still forms, at a larger radius. So the outcome does not alternate there; the horizon radius does change nonmonotonically. L4, L6, L8, and L14 show a similar effect for the first horizon.
- 4.4 Angelopoulos, Kehle, and Unger, arXiv:2603.10378 [abstract]: C¹ foliation of black hole solutions near the Reissner–Nordström family, with the extremal leaf as threshold. This is a structure result near a different kind of threshold.
- 4.5 I found no report of a one-parameter family of this model with more than one threshold or with collapse, then dispersal, then collapse. Five web searches were made. This is not a complete search.

## 5. What a proof needs

Fix h₀ and a closed domain bounded by the ingoing ray v₁. T = set of s with a trapped sphere in the maximal development. D = set of s with a regular solution up to the arrival of v₁ at the center. N = the rest. Naked singularities are in N.

5.1 **Existence of a threshold [standard].** D is open (continuous dependence on a compact regular domain). T is open (2m/r > 1 is a strict inequality at a regular point). D and T are disjoint. D contains all small s > 0. If the line also meets T, then N is nonempty and closed on the line, because (0,∞) is connected. That every nonconstant line meets T for large s is seen in all runs. I did not prove it.

5.2 **H is weaker than uniqueness.** H gives: N on the line is one closed interval, possibly with interior. The scan bounds its relative length by 1e−4 on L2 to L14 and by 2e−7 on L1.

5.3 **Exact missing fact [PROVED].** Suppose the line meets T and D as above. Then the threshold is one point, with D below and T above, if and only if every s₀ in N has an ε > 0 with (s₀−ε, s₀) ⊂ D and (s₀, s₀+ε) ⊂ T.
- Proof. "Only if" is clear. "If": by hypothesis each point of N is isolated, and N is closed. Suppose s₀ < s₁ are neighboring points of N. (s₀,s₁) is connected and covered by the disjoint open sets D and T, so it lies in one of them. The hypothesis at s₀ says T. The hypothesis at s₁ says D. This is a contradiction. So N has one point. ∎

5.4 **Relation to instability.**
- 5.4.1 "One point on every line" implies: each datum h in N is unstable in the direction h itself, and every other datum (1+λ)h, λ > −1, is outside N. This is an exceptional-set statement of the type of Christodoulou, with the data as its own perturbation. The mirror datum λ = −2 is also in N, because φ → −φ is a symmetry.
- 5.4.2 The converse is false as logic. Instability gives isolated points. It permits D, T, D, T. It also permits a point with T on both sides. **The additional fact is the sign:** the growing component of h must be nonzero and must point to collapse for +h, at every threshold datum. ECHOING2.md 6.1 supports this sign for the threshold solution at 12 phases.
- 5.4.3 For the purpose "naked data are exceptional", the sign is not needed. It is enough that N has no interior on the line. Isolation gives more: N is then countable on each line.
- 5.4.4 So H does not avoid the open lemma of ECHOING2.md 6.4. A local proof of 5.3 needs the same lower bound on the growing component of h, together with its sign. Only a global monotone quantity would avoid linearization.

5.5 **Candidates for a global monotone statement.**
- 5.5.1 *On the initial cone [PROVED].* log g = s²∫₀^r θ₀²dr/r, and ḡ/g(r) = (1/r)∫₀^r exp(−s²∫_{r′}^r θ₀²dr″/r″)dr′. So μ and m increase with s at every r. The same formula shows the limits: it compares only cones with proportional data. Later cones do not have proportional data, and pointwise order is lost.
- 5.5.2 *Trapping criterion of 1991.* Its mass ratio is 2(m₂−m₁)/r₂, not m. m₂ and m₁ both grow with s, so this ratio is not proved to be monotone. ECHOING2.md 6.3 also shows that threshold data are far from the criterion. So it does not give H.
- 5.5.3 *Maximal redshift G(s).* This is the best candidate found here. Claim to prove: G, with values in [1,∞], is nondecreasing in s.
  - If s is in D, then G(s) < ∞ [PROVED: compact regular domain].
  - If G(s) < ∞, then no trapped sphere forms at any ray v < v₁ [PROVED]. g increases in r, so (R−r)g(r) ≤ ∫_r^R g ≤ Rḡ(R) ≤ R·G. Hence 1−μ = ḡ/g ≥ 1/g ≥ (R−r)/(R·G) > 0.
  - So monotone G gives: T at s₁ excludes D at every s > s₁, up to an arbitrarily small reduction of v₁. This is H up to the set N.
  - To obtain an interval N and then one point, two more facts are needed: G = ∞ on N, and no interval of N. Neither is proved.
- 5.5.4 *Arrival time U(v;s).* Decreasing in all tests, for every ray. It compares corresponding rays, as asked. By itself it does not give H, because U stays bounded at the threshold.
- 5.5.5 First obstacle for G and U: the derivative in s is a linear perturbation with data h₀. ECHOING2.md 4.3 shows that the response of log g has a kernel of both signs. So a proof cannot use pointwise positivity of the response. It must use that the perturbation starts proportional to the background.

5.6 **Plain meaning.** In these computations, stronger data of the same shape always collapse if weaker data do. The naked-singularity data would then be at most one amplitude for each shape. This is evidence and not a proof. The missing fact is that extra amplitude always pushes toward collapse at the threshold.

## 6. Changes from the protocol

- 6.1 The first partial scan (L1 to L6) had failed runs just above some thresholds: μ jumped past 1 in one step when a very small horizon formed. I added a step control: the step is halved when μ would jump or when rays would cross. All runs were then repeated. The verdicts of L1 to L6 did not change.
- 6.2 In 1.8 the planned outer pulse was (5,1) with normalized amplitude. I used (7,1), (4.5,0.6), and (3.4,0.3), because their tails do not overlap the inner pulse. Amplitudes are not normalized there.
- 6.3 L11 to L13 were not rescaled to s_c near 1. The scan range is relative to s_c, so this has no effect.
- 6.4 The rough search for s_c used 101 values from 0.0032 to 9.3. 70 runs of L11 to L13 there failed at u = 0, from s = 2.1 up, more than 50 times above the threshold: g overflows. These values are outside the scan range.

## 7. Not checked

- 7.1 Windows narrower than the sampling (2.1.4). Values s > 3s_c.
- 7.2 Collapse outside the domain, at rays v > v₁. Data with matter beyond R₀ were not followed.
- 7.3 The time step and the ray number were refined together. No independent code was run on the multi-pulse lines. `evo.py` was compared only on two single-pulse families.
- 7.4 μ ≥ 0.99 was taken as collapse. No trapped sphere is visible in these coordinates. The test with 1 − 1e−4 also ended in collapse at all sampled s on L3, L4, L6, L8, and L14.
- 7.5 The sign in 2.3.5 for general outer data, in particular broad multi-pulse data and data with three simultaneous thresholds.
- 7.6 G and U were tested at one resolution only. G is a maximum over time steps.
- 7.7 Rough data (not smooth) were not scanned. H may behave differently there.

## 8. Files (`scan/`, run inside the folder with `../.venv/bin/python`)

ev.py (evolution; run directly for the validation), lines.py (L1 to L14; `runs.csv`, `changes.json`, `lines.log`), curves.py (Section 3), mass.py and mass8.py (3.2), dbl.py, dbl.sh, and sweep.py (2.3), slope.py (2.3.3, 2.3.4), adv.py (2.4), mono.py (3.3; full random-line run in `mono.log`), t9.py (step-control test).
