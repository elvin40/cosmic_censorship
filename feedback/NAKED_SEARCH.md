# Direct search for an open set of smooth data with a visible collapse (2026-12-31)

One author (AI), one session, no second reader. Scripts and data: `naked_search/`. Model: spherically symmetric Einstein–massless scalar field, Ric = 2 Σ dφ_a dφ_a, regular center, 3+1; one real field, or two real fields (one complex field).
Labels: **NUMERICAL** (double precision, resolutions given, no error bounds), **CONJECTURE**. Nothing here is proved.

**Link to WCC/SCC.** Weak censorship for generic smooth data is false in this model if an open set of smooth data collapses at the center and no trapped surface forms. This run looks for such a set. No statement here concerns strong censorship.

**One line: none found.** Families: two pulses, slowly decaying tail, cascade, plateau, feeding, random packets, multi-scale pulses, complex two pulses, complex rotating. Depth: 3.7 echoes gained by tuning in single runs; 6.9 echoes resolved without tuning in the control; 19.5 echoes with repeated re-tuning.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | The code reproduces the collapse threshold: exponent 0.3739 (dispersal side) and 0.375 (collapse side), echo period 3.4475 and 3.450, at 3201 rays | NUMERICAL (2.2) |
| 1.2 | 15,120 data without fine tuning, 315 shapes, nine families: 6,407 disperse, 7,863 form a trapped sphere, **0 stay undecided**. 850 very strong data overflow on the first cone and were not evaluated | NUMERICAL, 801 rays, undecided data repeated with 1601 (3) |
| 1.3 | Every zoom that reached a deep point on a grid that resolves it is a threshold with the same cost: one more e-fold of depth costs a factor of about e^{2.67} of tuning, and one more echo costs about 10⁴. No set with interior was found. Some zooms, most of them in the feeding family, stay unresolved at 801 rays (3.1) | NUMERICAL (3, 4) |
| 1.4 | **Cascade.** A first pulse that misses its own threshold by 2·10⁻² to 2·10⁻⁹ does not reduce the tuning cost of the second collapse. The second threshold has slopes 0.371±0.007 and 0.373±0.010 | NUMERICAL, 1601 rays (4.1) |
| 1.5 | **Plateau.** A static core at 2m/r ≈ ½ survives until the outer edge of the plateau arrives. Then the data disperse or collapse. The core does not shrink | NUMERICAL (4.2) |
| 1.6 | **Feeding: positive control.** Data that accumulate at one cone down to a width ε give visible collapse down to depth log(1/ε), **on an interval of amplitudes, without tuning**, up to 23.6 e-folds. So the code detects depth without tuning when it is present. For each fixed ε the data are smooth and the collapse stops at the scale ε | NUMERICAL, 801 and 1601 rays (4.3) |
| 1.7 | Complex field: the same picture. No rotating or charged data gave a deeper untuned collapse | NUMERICAL (3, 5) |

**Plain meaning.** We sent about 15,000 different smooth waves inward and followed each one until it either spread out again or formed a trapped region. All of the evaluated waves did one of the two. The waves that came close to a visible singularity did so only after fine adjustment, and each further repetition of the pattern needed about 10,000 times finer adjustment. We also tried waves that were built to avoid this cost. They did not avoid it.
**Implication:** no counterexample to weak censorship for generic smooth data appears in these families at this depth. **Verdict: good for the conjecture. It is evidence, not a proof.**

## 2. Method

2.1 **Code** (`dn.py`). Double null coordinates, center on u = v, fourth-order Runge–Kutta over two cells, four-point quadrature. It is the scheme of `refcode/ref.py`, rewritten for F fields and with restart from any cone. The outgoing constraint is not imposed after the first cone and is the error monitor. The result agrees with `refcode/ref.py` on four data: relative difference of the central curvature at most 4·10⁻¹¹ (`t0.py`).
- *Classes.* Disperses: all rays up to the end of the domain reach the center, constraint error below 1 %. Trapped: a sphere with ∂_vr < 0 and 2m/r > 1.02, constraint error below 1 % in its past. Otherwise undecided.
- *Refinement.* The rays are clustered again and again at the center label of largest curvature, or of blow-up, until class and depth repeat. A second cluster covers a first pulse or a core.
- *Depth.* D = ½ log max 2Σ(∂_τφ_a)² at the center, over all cones **before the first cone that meets a trapped sphere**. Lengths are in units of the data. A visible singularity has D = ∞. One echo is ΔD = 3.445.
- *Tuning test.* D is followed around each maximum. A threshold gives D = −0.374·log|p/p\*−1|+const, so the set {D > d} has width ∝ e^{−2.674 d}. A stable visible collapse gives a set {D = ∞} of positive width.

2.2 **Validation** (`validate.py`, `validate.jsonl`). Data h = p(v/0.5)²exp(−((v−0.8)/0.25)²). Fit over |p/p\*−1| from 10⁻² to 10⁻¹², slope plus periodic part.

| rays | p\* | exponent, dispersal / collapse | period, dispersal / collapse |
|---|---|---|---|
| 601 | 0.4937054 | 0.3741 / 0.3731 | 3.442 / 3.440 |
| 801 | 0.4937048 | 0.3741 / 0.3718 | 3.449 / 3.435 |
| 1601 | 0.4937047 | 0.3739 / 0.3753 | 3.448 / 3.445 |
| 3201 | 0.4937047 | 0.3739 / 0.3750 | 3.448 / 3.450 |

2.3 **Following many echoes** (`chain.py`, `chain.jsonl`). Double precision limits one tuned run to 4 to 5 echoes. So the run stops on a cone before the deviation from threshold matters. The state on this cone is new data, rescaled to unit size, and its amplitude is tuned again. Nine stages:

| rays | echoes | mean half period | range of half periods | total depth |
|---|---|---|---|---|
| 801 | 18.5 | 1.7217 | 1.677 to 1.762 | 69.8 |
| 1601 | 19.5 | 1.7228 | 1.701 to 1.746 | 71.6 |

The expected half period is 1.7227. The last two half periods are left out, because the end of the run affects them. *Meaning:* the grids can follow many more than 8 echoes. The limit is tuning, not resolution.

## 3. Search over families

`families.py`, `search.py`, `summary.py`. Each shape has random parameters. On each shape 48 amplitudes are run (0.4 to 4 times the first threshold; cascade: −3 to 3). Then the program zooms on up to six places: changes of class, jumps of the first trapped cone, and the two largest maxima of D. "Threshold" = gain of at least 5 in D and a fitted slope above 0.3 on both sides. "Flat" = gain below 1, a smooth maximum. "Open" = neither.

| family | shapes | data | undecided | not evaluated | thresholds | slope, two sides (median ± spread) | largest gain in D | flat | open at 801 |
|---|---|---|---|---|---|---|---|---|---|
| two pulses | 40 | 1920 | 0 | 29 | 79 | 0.372±0.016, 0.369±0.012 | 12.9 | 73 | 5 |
| slowly decaying tail | 30 | 1440 | 0 | 165 | 47 | 0.374±0.010, 0.371±0.013 | 11.4 | 70 | 4 |
| cascade | 25 | 1200 | 0 | 0 | 20 | 0.397±0.033, 0.384±0.036 | 11.0 | 59 | 19 |
| plateau | 25 | 1200 | 0 | 433 | 18 | 0.372±0.014, 0.370±0.015 | 12.4 | 82 | 7 |
| feeding | 30 | 1440 | 0 | 18 | 16 | 0.390±0.033, 0.375±0.057 | 10.2 | 34 | 31 |
| random packets (7) | 50 | 2400 | 0 | 69 | 94 | 0.375±0.020, 0.370±0.020 | 11.9 | 64 | 9 |
| 3 to 7 pulses at geometric distances from one cone | 35 | 1680 | 0 | 0 | 51 | 0.380±0.023, 0.365±0.020 | 11.4 | 41 | 14 |
| complex, two pulses with relative phase | 40 | 1920 | 0 | 15 | 82 | 0.385±0.015, 0.380±0.012 | 12.5 | 64 | 2 |
| complex, rotating | 40 | 1920 | 0 | 121 | 80 | 0.383±0.013, 0.382±0.013 | 12.9 | 52 | 0 |

- The slopes include only a finite range of depth, and the periodic part of the law is not removed. This explains a spread of a few percent. The slightly larger complex values (0.38) were not studied.
- *Untuned samples.* If one evaluated sample had fallen in a stable visible set, it would have been undecided. With none in 14,270, such a set has at most about 0.02 % of the sampling measure (95 %, for independent samples of this measure). The samples on one line are not independent, so the 315 shapes are the better unit: at most about 1 % of shapes with a wide interval.

3.1 **The open zooms** (`retry.py`, 1601 rays; `fine.py`, 3201 rays). They were repeated where time allowed: cascade (14 of 25 shapes), geometric pulses (13), random packets (9), complex (2), plateau (6), tail (1). Open zooms of the feeding family were not repeated.
- At 1601 rays most of them become thresholds. Slopes: cascade 0.371±0.007 and 0.373±0.010 (22 zooms); geometric pulses 0.375±0.009 and 0.369±0.012 (23); packets 0.375±0.007 and 0.372±0.008 (16).
- Four of the open zooms of the pulse families were repeated at 3201 rays:

| case | result at 3201 rays |
|---|---|
| geometric pulses, no. 8 | threshold, slopes 0.376 and 0.370, D up to 19.2; width falls from 1.5·10⁻⁴ to 1.2·10⁻¹¹ over 6 e-folds |
| cascade, no. 14 | threshold, 0.370 and 0.373, D up to 18.5; width falls from 9.5·10⁻³ to 5.3·10⁻¹² over 8 e-folds |
| cascade, no. 5 | threshold of the first pulse, shifted by the tail of the second (p\* = 2·10⁻⁴), 0.366 and 0.407, D up to 17.6 |
| cascade, no. 3 | no deep point: D = 8.42 is constant. The deep point at 1601 rays was a grid error |

- The others are finite maxima of D (3.8 to 8.0), where all data on both sides are trapped (interpretation, not checked in each case: the first trapped sphere changes from one pulse to another). The value repeats on the grids: 6.42 and 6.47 (complex no. 12), 5.47 and 5.46 (packets no. 32). A finite repeated D is not a visible singularity.
- In the plateau family the fitted slope is 0.21 to 0.34 in some zooms, up to 1601 rays. There the curvature of the static core covers the threshold law until |p/p\*−1| is about 10⁻⁹, so the fit includes a flat part. Case no. 17 at 3201 rays, on a smaller interval: slopes 0.40 and 0.38 over 4.9 units of log|p/p\*−1|, D up to 13.0.

## 4. The two scenarios of R2_STAR, and feeding

4.1 **Cascade.** First pulse at distance −d₁ from its own threshold (d₁ from 2·10⁻⁹ to 2·10⁻²). Second pulse with free amplitude p and either sign. The first pulse reaches depth 3.4 to 8.8 and disperses. The second pulse has its own threshold on each side of p = 0, with the normal tuning cost (1.4).
- *Joint box* (`box.py`): the box in (first amplitude, second amplitude) is refined seven times by a factor 6 in both directions, around the deepest cell. The median depth grows by 0.5 to 0.9 per level from level 3 on (threshold in one combination of parameters: 0.374·log 6 = 0.67). In one run 48 of 144 cells of the last box were undecided at 1601 rays with one cluster. **All 48 were repeated at 3201 and 6401 rays with a second cluster: all are trapped on both grids** (`boxcheck.jsonl`). D = 8.2 to 10.1; the two grids differ by up to 1.3 in D, so the class is settled and the depth is not in every cell.
- *CONJECTURE:* data with n near-threshold stages in this family need n independent tunings. This agrees with codimension counting. It does not exclude a cascade that re-tunes itself, as R2_STAR 4.2 explains.

4.2 **Plateau.** φ = p·½log(1+v²/ρ²) plus a pulse, constant beyond r_c, with ρ from 10⁻³ to 10⁻¹. For p = 1 this is close to the static state with 2m/r = ½. The first threshold is at p\* = 0.94 to 1.09.
- Below p\* the core persists and then disperses. Above p\* a trapped sphere forms. At 1 % below p\*, the core is still present when the outer edge arrives in 16 of 25 shapes: D = log(1/ρ)−0.2 within 0.1. It has weakened in the other nine. D stays at the core value until |p/p\*−1| is about 10⁻⁵ to 10⁻⁹, depending on ρ.
- So a plateau that is put into the data does not extend itself to smaller radius.

4.3 **Feeding** (`control.py`, `control.jsonl`). L = ½log((1−v)²+ε²), times a cutoff. No tuning. Depth D for ε = 10⁻², 10⁻⁴, 10⁻⁶, 10⁻⁸, 10⁻¹⁰, at 1601 rays (801 rays: difference at most 0.03 for dispersing data):

| data | 10⁻² | 10⁻⁴ | 10⁻⁶ | 10⁻⁸ | 10⁻¹⁰ | trapped for |
|---|---|---|---|---|---|---|
| h = 0.05 L | 0.56 | 5.19 | 9.82 | 14.45 | 19.08 | never |
| h = 0.10 L | 1.29 | 6.00 | 10.71 | 15.44 | 20.18 | never |
| h = 0.15 L | 1.75 | 6.62 | 11.58 | 16.73 | 22.63 | never |
| h = 0.20 L | 2.12 | 7.33 | 13.53 | 11.99 | 11.94 | ε ≤ 10⁻⁷ |
| h = 0.25 L | 2.46 | 8.59 | 7.32 | 7.32 | 7.24 | ε ≤ 10⁻⁵ |
| h = 0.1 cos(3.65 L) | 2.42 | 7.17 | 11.85 | 16.34 | 21.16 | never |
| h = 0.2 cos(3.65 L) | 3.23 | 8.17 | 13.11 | 17.95 | 23.63 | never |
| h = 0.3 cos(3.65 L) | 3.88 | 9.79 | 11.91 | 11.71 | 11.71 | ε ≤ 10⁻⁵ |

- This is the signal of depth without tuning: D grows with log(1/ε) at fixed p, for several p. The limit ε = 0 is rough data. The structure is put in by hand at every scale.
- For h = 0.15 L the depth grows faster and faster (3.1 for the last decade instead of 2.3). So this row can become trapped for smaller ε.
- **For smooth data the depth stops at the smallest scale of the data.** Extra depth beyond this scale appears only near a threshold.

## 5. Two-parameter boxes for one and two fields
`box.py`, `box.jsonl`: 12×12 cells, seven refinements by a factor 6 in both directions, two rules for the choice of the center (they often choose the same cell).

| box | median depth, levels 3 to 8 | mean growth per level | undecided cells |
|---|---|---|---|
| two pulses (size, ratio) | 2.14 to 5.26 | 0.62 | 0 |
| three pulses, real | 1.93 to 5.47 | 0.71 | 0 |
| complex, rotating (size, frequency) | 2.33 to 5.75 | 0.68 | 0 |
| complex, two different profiles | 1.90 to 5.43 | 0.71 | 0 |

A codimension-one threshold predicts 0.67. In each last box about half of the cells disperse and half are trapped. A stable visible set would fill the box with undecided cells.

## 6. Limits

- **Depth.** Tuned single runs gain up to 12.9 e-folds of depth, that is 3.7 echoes, above the untuned level. Untuned runs resolve 23.6 e-folds, that is 6.9 echoes. A visible collapse that becomes stable only at smaller scales is not seen.
- **What the negative result excludes** (within double precision): in these families, a stable visible set of more than a small fraction of the sampled measure, down to these depths; and a reduced tuning cost for the second stage of a two-stage cascade.
- **What it does not exclude:** a small basin; data with much more structure (the families have at most about 20 parameters); long cascades with three or more tuned stages, which were not built; stable visible sets among the 850 very strong data, although strong data are expected to be trapped early; events beyond the domain r ≤ 8 on the first cone (larger only when a threshold needed it).
- "Undecided = 0" uses the repetition with 1601 rays. One two-parameter box needed more (4.1).
- The class "trapped" is a trapped sphere on a cone before the first singular time. This is an apparent horizon at finite resolution, not a proof of an event horizon.
- STABLE_NAKED 4.1 gives the attracting limit K = 1/3 for 4598 random data. This run adds nine structured families, the depth functional, the tuning cost, the complex field, and the control.

## 7. Record of runs
| run | output |
|---|---|
| `t0.py` | comparison with `refcode/ref.py`: agreement. The first version of the depth routine stopped the refinement too early and gave wrong exponents (0.11 to 0.32). Corrected, repeated |
| `validate.py`, `chain.py` | 2.2, 2.3. Early versions of the chain stalled after 1.5 to 6 echoes: the ray cluster was not at the singular label, and data were not rescaled. Corrected |
| `search.py` with 601 rays | tests only, not kept. One tail datum had slope 0.7: its singular label was outside the domain. With a larger domain the slope is 0.37. The program now enlarges the domain |
| `search.py` with 801 rays | `<family>_801.jsonl`, Section 3 |
| `retry.py 1601`, `fine.py` | `<family>_1601.jsonl`, `fine.jsonl`, 3.1. The last entry of `fine.py` (complex no. 12) was stopped before it finished; its value repeats at 801 and 1601 rays |
| `control.py`, `box.py`, `boxcheck.py` | 4.1, 4.3, 5 |
