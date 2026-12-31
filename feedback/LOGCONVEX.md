# Log-convexity of w/σ in the amplitude: refuted in D = 4 (2026-12-30)

Model and notation as in MONOTONE.md: labels (y,v), w = 1 − ∂_v r = Σc_nσⁿ, σ = s², f = w/σ, Q = c₁c₃ − ½c₂². p = φ_v on the first cone. D is the dimension, η = D−3, e = (D−2)/2. (E) is the ordering, f′(σ) ≥ 0.
Evidence levels: PROVED, EXACT (rational arithmetic), NUMERICAL (double precision), CONJECTURE, REFUTED. One author, no second reader. Files: `logconvex/`.

## 1. Results

| no. | statement | level |
|---|---|---|
| 1.1 | Q ≥ 0 at all labels in D = 4. | **REFUTED**: PROVED by 2.1 and 3.1 with the EXACT datum 3.4. Independent direct computation: 2c₁c₃/c₂² = 0.99973 (NUMERICAL, 4.1) |
| 1.2 | ff″ ≥ f′² at finite σ in D = 4. | **REFUTED**: for small σ by continuity from 1.1. NUMERICAL up to s = 0.5 for the datum of 4.2; smallest ff″/f′² found 0.99959 (4.3) |
| 1.3 | A critical dimension of Q ≥ 0 between 4 and 7. | **REFUTED** as a transition: (log T)″(0) < 0 occurs for every real D > 3 (PROVED, 3.3). Q < 0 follows by 2.1, which is written out only for D = 4 (7.3). The value "near 6" of MONOTONE.md 5.2 came from polynomials of low degree |
| 1.4 | The representation (B), w/σ = ∫e^{σl}dμ(l) with μ ≥ 0. | **REFUTED** at interior labels, since it implies Q ≥ 0 |
| 1.5 | The ordering (E). | **Not refuted.** At small σ the violating data satisfy it (PROVED, from W₄ > 0). NUMERICAL at finite amplitude: 4.2, 4.3 |
| 1.6 | Weaker sufficient condition: f″ ≥ 0 at a label for 0 ≤ σ ≤ σ₁ implies (E) there. | implication PROVED (5.1); f″ ≥ 0 is a CONJECTURE |

**Meaning.** The sufficient condition of MONOTONE.md 6.1 is false in D = 4. The violation is small, and it needs data on a range of scales of more than about 190. Low-degree polynomials and three-pulse data do not have it. No proof of Q ≥ 0 can exist. The ordering is not affected.

## 2. The limit that decides the question

2.1 **Theorem 1 [PROVED].** Let D = 4. Let the core datum be smooth with p = 0 for v ≥ 1. Add bH(v/V) to h, where H is smooth, H = 0 on [0,½], and H is not constant on [0,z]. Let c(u;σ) be the lapse ratio of the core solution on the cone u, relative to the center, normalized as in 2.2, for v → ∞. Let y ≤ 1 be fixed and

 (2.1) T(y;σ) = ∫₀^y c(u;σ) du.

Then, order by order in σ, for V → ∞ at the label (y, zV):

 (2.2) V·f → b²·Φ_b(σ)·T(y;σ), Φ_b(σ) = z^{−2}∫₀^zθ_H²e^{σb²L_H}dζ, θ_H = H − mean H, L_H = ∫θ_H²dζ/ζ.

- *Proof.* The core solution is not changed by the outer part (domain of dependence). For 1 ≤ v ≤ V/2 the solution has θ = O(1/v), hence K_u = O(v^{−2}), and ∫θ²dr/r converges with a tail O(V^{−2}). For v ~ V, K = O(1/V), so θ = bθ_H(v/V) + O(1/V). There g = g_∞(u;σ)e^{σb²L_H}(1+O(1/V)). In K_u = C(u)r^{−2}∫θ²g dr the part of the core is O(V^{−2}). The outer part is V^{−1}·C(u)g_∞(u)·σb²Φ_b(σ) + O(V^{−2}), and c = Cg_∞. At each order in σ only finitely many terms occur. Integrate over u ∈ [0,y]. ∎
- *Consequence.* (log f)″(0) → (log T)″(0) + b⁴Var(L_H). So **if (log T)″(0) < 0 for one core datum, then Q < 0** for b small and V large.
- T is the time of a distant observer between the ingoing labels 0 and y. So Q ≥ 0 would require that this time is log-convex in σ at σ = 0. The ordering requires that **T is nondecreasing in σ**.
- For other D > 3 the same proof applies. The core part is O(V^{−1−η}), and the outer part is of order V^{−1}.

2.2 **Equations.** On the cone u: c = exp(E − K(u,u)), E = ∫_u^v r p²/λ dv, ν = −r_u = ηr^{−η}∫cr^{η−1}λ dv, φ_u = e·r^{−e}∫r^{e−1}νp dv, K_u = η(c−ν)/r, p_u = e(νp − λφ_u)/r (engine `monotone/dimser.py`).

## 3. Data on small labels: a closed form

3.1 **Theorem 2 [PROVED].** Write log c = σl(u) + σ²q(u) + …. Then (log T)″(0) = y·q′(0) + O(y²) for y → 0, with

 (3.1) **q′(0) = ∫₀^∞[ηE₀p² − (η+1)pφ₂]dv,** E₀ = ∫₀^v u p²du, ν₁ = ηv^{−η}∫₀^vE₀u^{η−1}du, φ₂ = e·v^{−e}∫₀^vu^{e−1}ν₁p du.

- *Proof.* (log T)″(0) = 2·mean q + Var(l), where the mean and the variance are over [0,y]. At u = 0 all p-data give l = E₀(∞) and q = 0. So Var(l) = O(y²), and 2·mean q = yq′(0) + O(y²). For q′(0), use λ = 1 and r = v at u = 0:
 ∂_uE = ∫[−νp² + 2ep(νp−φ_u) + ηp²(c−ν)]dv = ∫[ηcp² − (η+1)pφ_u]dv, since 2e = η+1.
 This is exact in the amplitude. The derivative of K(u,u) is zero at u = 0. Take the order σ² with c = 1 + σE₀ and ν = 1 + σν₁. ∎
- *Check [EXACT]* (`chk_qprime.py`): (3.1) equals the engine for D = 4, 9/2, 7.
- (3.1) shows where the dimension enters: only through the weights η and e. The negative term is the scattering term. It is present for all D > 3.

3.2 **Powers.** For p = v^{δ−1} on [0,1], with δ > ¼, the quotient of the two terms of (3.1) does not depend on v:

 (3.2) q′(0) = J·η∫E₀p²dv, **J = 1 − (η+1)/(η+2δ) · e/(e−1+3δ).**

- D = 4: J = 1 − 2/(3δ(1+2δ)). **J < 0 exactly for δ < (√57−3)/12 = 0.3791.** So every δ in (0.25, 0.3791) gives q′(0) < 0.
- The limit δ → ¼ gives J = 1 − ((η+1)/(η+½))². In D = 4 this is −7/9.

3.3 **Theorem 3 [PROVED for D = 4; for other D up to the details of 2.1, see 7.3].** For every real D > 3 there are smooth data and labels with Q < 0.
- *Proof.* 1 − ((η+1)/(η+½))² < 0 for all η > 0. So J < 0 for δ slightly above ¼. The integrals in (3.1) converge absolutely for these data. Cut p at small v and smooth it at v = 1. q′(0) changes by a small amount (dominated convergence). Now apply 3.1 with small y, then 2.1. ∎
- By density and continuity of c₁, c₂, c₃ in C¹, polynomial data with Q < 0 also exist in D = 4.
- **So no dimension separates a true from a false case.** The control "D = 7" of MONOTONE.md 5.2 is a true counterexample, but it is not a sign that D = 4 is different.

3.4 **Exact datum [EXACT]** (`expoly.py`, `exS.py`, `allD.py`). φ_v = 100 + 488(1−v)³ + 317(1−v)¹² + 6264(1−v)⁶⁰ on [0,1], and φ_v = 0 for v > 1:
- D = 4: q′(0) < 0, by exact evaluation of (3.1). The sign is also negative for D = 9/2, 5, 6, 7, 8, 12, 20, 100.
- D = 4, full second-order solution: (log T)″(0)/(log T)′(0)² = −1.48·10⁻⁷ at y = 10⁻⁶ and −1.246·10⁻⁵ at y = 10⁻⁴, both signs exact. At y = 10⁻³ the sign is positive. The quotient (log T)″(0)/(yq′(0)) is 0.998 at y = 10⁻⁶, as 3.1 requires.
- *Limit of the exact confirmation.* Q < 0 for one explicit datum with a finite V was not evaluated in rational arithmetic, because the degree would be too high. The exact numbers above plus 2.1 prove that such V exist.

3.5 **Range of scales that is needed [NUMERICAL]** (`tstar.py`, two grids). Smallest ratio of the largest to the smallest scale in p with q′(0) < 0, for p = 0 below the smallest scale:

| D | 3.25 | 3.5 | 4 | 5 | 6 | 7 | 8 | 12 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ratio | 335 | 265 | **189** | 127 | 100 | 85 | 75 | 57 | 44 |

- The dependence on D is smooth, without a transition. A polynomial of degree n resolves a range of order n² only. This explains why degree 3 finds a violation at D = 7 and not at D = 4.
- With terms (1−v)ⁿ and few free coefficients, D = 7 needs degree 24 and D = 4 needs degree between 40 and 60 for q′(0) < 0 (`expoly.py`).

## 4. Direct numerical evidence in D = 4

4.1 **Q < 0 in the full third-order solution** (`direct.py`, `opt.py`, `limitchk.py`; series code `refcode/ref.py`, which does not use Sections 2 and 3).

| data | rays | 2c₁c₃/c₂² (needed ≥ 1) |
|---|---|---|
| (ε+v)^{−0.8}, ε = e^{−12}, outer shell at e^{12}, b = 0.1 | 401, 801, 1601 | 0.9999720, 0.9999719, 0.9999719 |
| optimized core on a range e^{16}, b = 0.05, V = e^{19} | 481, 961, 1921 | 0.9998016, 0.9998016, 0.9998011 |
| the same core, b = 0.01, V = e^{26} | 961, 1921 | 0.9997307, 0.9997307 |
| the same core, b = 0.001, V = e^{30} | 961, 1921 | 0.9997351, 0.9997351 |

- The core scale is 1 in the last three rows, and y is about 0.17. The values approach a limit for V → ∞, b → 0, as 2.1 predicts.
- For ranges e⁶, e⁹, and e¹² the optimized values stay above 1 for this class. The smallest values were 1.0027 (e⁹) and 1.0005 (e¹²).
- Second optimization with 9 free parameters, b = 0.01, V = e⁸ times the core range (`opt2.jsonl`, 961 rays): 0.99973 (range e¹⁶), 0.99968 (e²⁴), 0.99969 (e³²). So in this class the violation is only about 3·10⁻⁴, and it does not grow with the range.

4.2 **Finite amplitude, same datum** (`fin.py`, 481 and 961 rays). Smallest value over all labels:

| s | 0.1 | 0.3 | 0.5 | 0.6 | 0.8 | 1.0 | 1.2 |
|---|---|---|---|---|---|---|---|
| largest w | 0.001 | 0.011 | 0.033 | 0.051 | 0.109 | 0.234 | 0.837 |
| ff″/f′² (needed ≥ 1) | 0.99980 | 0.99983 | 0.99994 | 1.0000 | 1.0003 | 1.0016 | 1.009 |
| M = [κ/(e^K−1) − 2]/(2w) (needed ≥ 0) | 2.17 | 2.17 | 2.17 | 2.17 | 2.17 | 2.17 | 2.17 |

- **So the ordering holds on the violating datum at all tested amplitudes, with a margin that is not small.** log w is also convex in log s at all labels. Here the violation of log-convexity disappears at larger amplitude.

4.3 **Search at finite amplitude** (`finopt.py`, core with 7 free parameters and free s, outer shell b = 0.02).
135 searches, core ranges e⁶, e¹⁴, e²⁰, values on 481 and 961 rays. Labels with (log f)′σ < 0.003 were excluded, because there the quotients are dominated by roundoff. A first run without this exclusion gave meaningless values and is not used (`finopt_unmasked_roundoff.jsonl`).

| quantity | smallest value | comment |
|---|---|---|
| ff″/f′² | 0.99959 on both grids (range e¹⁴, s = 0.53) | log-convexity fails at finite σ; the violation stays small |
| M, ordering | 0.60 | **no violation of (E)** |
| second derivative of log w in log s | positive in all runs | no violation of the convexity of log w in log s |
| f″ | positive in all runs, since ff″/f′² ≥ 0.9995 | no violation of f″ ≥ 0 |

## 5. What remains for the ordering

5.1 **Proposition [PROVED, given SQRTS.md Theorem 1].** If f″ ≥ 0 on [0,σ₁] at a label with h not constant on [0,v], then (E) holds there for 0 < σ ≤ σ₁. *Proof.* f′(0) = c₂ > 0, so f′ ≥ c₂ > 0. ∎
- This is weaker than log-convexity. At σ = 0 it is c₃ ≥ 0. Positivity of all c_n implies it.
- In D = 4 the data here give c₃ ≥ 0.4998·c₂²/c₁ > 0. So these data are not near a violation of f″ ≥ 0. CONJECTURE: f″ ≥ 0 at all labels in D = 4.
- *Dimension control:* in D = 9 the datum of MONOTONE.md 5.2 has c₃ < 0 at y = 1/10 (EXACT there). So a proof of c₃ ≥ 0 must use the dimension. The experience of this report applies: the onset in D must be searched with data on many scales, before a proof is attempted.

5.2 **A simpler necessary condition.** By (2.2), (E) at all labels implies: T(y;σ) is nondecreasing in σ for all core data. This involves the core only. It is a good place to search for a violation of (E), and a proof of (E) must contain it. OPEN.

5.3 **Consequences for other reports.** POSREP.md candidate (B) and the proposal in MONOTONE.md 6.1 and 8.2 are false at interior labels. The violation needs y much smaller than v. It says nothing at arrival (y = v). There 2c₁c₃ ≥ c₂² and (13.4) of POSREP.md stay OPEN, with the numerical minimum near 1.9.

## 6. Prior work

Three web searches (dimension dependence of critical collapse, amplitude dependence of the Bondi time, expansion of the lapse ratio) found no statement of this kind. The known dimension studies concern the critical exponent as a smooth function of D: [Bland et al., gr-qc/0507088](https://arxiv.org/abs/gr-qc/0507088) and [hep-th/0502034](https://arxiv.org/abs/hep-th/0502034). Since no critical dimension exists here, there is no number to search for. The searches are short. No novelty is claimed.

## 7. Not checked

- 7.1 No second reader. Read first: 2.1 and 3.1. 
- 7.2 The searches for minima are local. The values in 4.1 and 4.3 are not lower bounds.
- 7.3 Theorem 1 is written for D = 4. For other D only the orders of the terms were checked.
- 7.4 No continuation of the minimizer in D was made with the exact engine. Theorem 3 makes it unnecessary.

## 8. Files (`logconvex/`)

`qprime.py` (minimum of (3.1)), `chk_qprime.py` (exact check), `expoly.py`, `expoly_min.py`, `exS.py`, `allD.py` (3.4), `tstar.py` (3.5), `direct.py`, `opt.py`, `opt2.py`, `limitchk.py` (4.1), `fin.py` (4.2), `finopt.py` (4.3). Checkpoints: `opt.jsonl`, `opt2.jsonl`, `finopt.jsonl`, `qp_*.npy`. Exact scripts run with `zsh ../monotone/cexrun.sh`, the others with `. ../refcode/env.sh; $PY`.
