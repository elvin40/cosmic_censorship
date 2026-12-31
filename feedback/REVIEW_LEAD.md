# Review of LEAD.md and EXAMPLES.md (2026-12-29)

One referee. All numerics are double precision and not certified. Scripts and data: `review_lead/`. No existing file was edited. Notation as in LEAD.md 1.1. H = half period, "known solution" = the threshold solution with period 3.445452, "second state" = the claimed solution.
Labels: CORRECT / CORRECT AFTER REPAIR / WRONG / UNCHECKED.

## 1. Overall verdict

1.1 **Second echoing solution: SUPPORTED AS A LEAD, with strong evidence. I found no artifact that explains it.** I tried six alternative explanations (Section 4). None fits the data.

1.2 Decisive evidence, my own measurements:

| no. | test | result |
|---|---|---|
| 1.2.1 | One free number u*, five extrema of φ_c on one time axis through three stages | spacings 3.835, 3.838, 3.841, 3.838; standard deviation 0.002 |
| 1.2.2 | C chosen from r_C alone, u* from extrema alone, then profile repetition h(T+H) = −h(T) + const with no further fit of the profile except the constant | rms 0.061, 0.019, 0.005, 0.0006 at T = 4.2, 6.2, 8.2, 9.4; size of h 0.6 to 0.97. It converges, and at best is about 10 times better than LEAD.md reports. After T = 13.5 it grows again, as the growing modes take over. |
| 1.2.3 | The evolved field in the field equation, with other derivatives and integrals than the evolution code | residual 1e−3 at x = 0.1 and 1e−4 for x ≥ 0.2, against 1.4 for h_t (0.03 at x = 0, where the ray data are noisy) |
| 1.2.4 | A **second end of the jump curve**, far from the first one, which LEAD.md does not mention (3.4) | the same state appears: rms 0.010 to 0.025 from T = 3.5 to 7.5, against 0.16 to 0.39 for the known solution |
| 1.2.5 | Growing modes from the nonlinear evolution, without a linearized operator | exactly three multipliers stand apart: 6.3e4, 863, 70.7 |
| 1.2.6 | Comparison with the boundary value solution that the other agent saved during this review (`second/sol/second_K48.npz`, read only) | rms 0.0005 to 0.002 for 9 ≤ T ≤ 15.5, over more than 1.6 half periods, one phase and one constant fitted per time |

1.3 Item 1.2.6 is the strongest point, but that solver is not finished and not reviewed here. Its log shows P = 7.6963085225, ⟨a⟩ = 0.6610135, max μ = 0.54953, the same to 9 digits for 32, 48, and 64 modes. Items 1.2.1 to 1.2.5 do not use it, except that the profile in 1.2.4 is taken from it.

1.4 **Correction of the period.** The evolution gives H = 3.838, P = 7.676. The boundary value solution has P = 7.6963. My first error estimate for H, ±0.002, was wrong: the center field repeats that well, but the evolution has a systematic phase error. The phase of the evolved field against the exact profile drifts by 0.010 per half period, mostly at T = 10 to 11 in the stage with N = 1500. The cause is probably the loss of rays: the code does not add rays, so few rays remain inside C. I did not prove this cause. The interval 7.68 ± 0.04 of LEAD.md contains both values. Use ±0.02 as the error of the evolution value.

1.5 **Measurements that decide it.**
- 1.5.1 A review of the new boundary value solver, with an explicit bound on the rough term at C (4.3).
- 1.5.2 Evolution with rays added after each half period. H must move from 3.838 to 3.848.
- 1.5.3 The periodic exterior problem from the boundary value data. This decides nakedness.

## 2. LEAD.md Section 2: the topological argument

| statement | verdict |
|---|---|
| 2.2 theorem: H1, H2, H3 cannot hold together | CORRECT |
| 2.3 the field shift adds no obstruction | CORRECT |
| 2.4.2 "minimal conclusion" | CORRECT AFTER REPAIR |
| 2.4.3 winding on 28 loops | CORRECT (rerun), incomplete interpretation (3.4) |
| 2.5 = 1.3, end of the curve | CORRECT AFTER REPAIR, stays FORMAL |
| 2.6 isolated points need three growing modes | CORRECT |

2.1 **Theorem.** Ω is a bounded symmetric open neighborhood of 0 in ℝ³. Every odd continuous map from ∂Ω to ℝ² has a zero. This is the Borsuk–Ulam theorem in the genus form. So there is no odd continuous map to the circle. The steps "∂Ω contains no point of D and no point of T" are correct. ∂Ω is the right set: the full complement of D ∪ T is not needed. Scaling moves the phase, so it is not a second coordinate. Oddness holds, because φ → −φ is half a period.

2.2 **Gap in 2.4.2: a third alternative exists.** D and T are defined with a cut at the ingoing ray v₁. The first singular point of an ordinary collapse can lie exactly on v₁. Then the datum is in ∂Ω, and it is neither the known solution nor another self-repeating state.
- 2.2.1 Example (`misc.py`): h = A·exp(−((r−1)/w)²) cut at r = 1, w = 0.15 and 0.40. At 1 − A/A* = 1e−7, max μ stays below 0.37 and 0.43 until 40 of 2400 rays are left. φ_c shows no echo. A datum near the known solution would show echoes with max μ = 0.53.
- 2.2.2 Repair: add the hypothesis that the critical ray stays strictly inside v₁ on all of ∂Ω. In the family of LEAD.md the critical rays in the runs are below 6.8 and the grid ends at 8. So the example does not affect the numerics there.
- 2.2.3 (H1) can also fail. LEAD.md says this.

2.3 **End of the curve.** The text uses max μ = 0.335 in the exterior, that is for u < u*. This is the wrong region. The second event has u₂* > u₁*, so it lies in the future of the first event.
- 2.3.1 Repair: the evolution on the dispersal side of the known solution must have no second focusing event. This is a statement on one growing direction and one circle of phases. Numerical support (`topo.py`): for two families and 1 − A/A* = 1e−13 to 1e−4, max μ after the event is below 5e−4.
- 2.3.2 Still unproved: uniform control over all scales between the first event and size 1.
- 2.3.3 With both, the contradiction is valid: the gap of u* cannot tend to 0 at a datum that approaches the known solution.

2.4 **Count.** A state with n growing modes in total has a set of data of codimension n, after time shift, scale, and field shift are removed. It meets a 3-parameter space in dimension 3 − n. So isolated points mean n = 3. Correct.

## 3. LEAD.md Sections 3 and 4: the numerics

| claim | verdict | my value |
|---|---|---|
| 1.4 end at two resolutions | CORRECT; read from the data files and gap fits, tuning at the first end not repeated | 1.83218 (N = 1500), 1.83276 (N = 3000) in j |
| 3.1 step rule, false thresholds | CORRECT from the code; the older rule drops rays discontinuously | |
| 3.3 sequence of extrema | CORRECT | −3.87, 4.374, −3.995, 4.21, −3.998, about 4.07 |
| 4.1 repetition | CORRECT, and better than stated | 0.0006 at the best time |
| 4.3 ⟨a⟩ | CORRECT | 0.660 to 0.6615 (evolution) |
| 4.3 max μ | CORRECT | 0.5493 |
| 4.3 swing | CORRECT | 8.21 |
| 4.3 rates | CORRECT AFTER REPAIR | 2.878, 1.761, 1.11 |
| 4.4.3 false pairs | CORRECT, with a reason (3.3.3) | |
| 4.4.5 gap law | CORRECT, weak evidence | 0.88 to 1.23 |
| 4.5 exterior | CORRECT as a numerical statement on the runs; nakedness of the periodic solution UNCHECKED | same profile in three windows |
| 4.6 solver failure | CORRECT AFTER REPAIR (3.5) | |
| `second_echoing.npz` "accuracy about 1 percent" | CORRECT AFTER REPAIR (3.6) | |

3.1 **Spacing and u\*.** The first spacing, 2.96, belongs to the approach. The last one depends strongly on u*. With u* = end time of the collapsing run it is 2.7 (N = 3000) or 3.5 (N = 1500). With u* fitted it is 3.838.

| u* minus time of the last extremum | H for T in 9.0 to 10.5 | H for T in 10.5 to 13.6 | rms of φ_c there |
|---|---|---|---|
| 1.0e−7 | 3.838 | 3.853 | 4.1e−3 |
| 1.83e−7 | 3.838 | 3.840 | 5.5e−4 |
| 3.0e−7 | 3.838 | 3.822 | 5.7e−3 |
| 6.0e−7 | 3.837 | 3.776 | 2.0e−2 |

(N = 3000, `half.py`.) So one value of u* is selected sharply. The window 9.0 to 10.5 does not depend on u*. The run collapses or disperses at a slightly different time, because it leaves the state near T = 21.

3.2 **Consistency of C.** This test failed first. If C is the ray that reaches the center at u*, the mismatch grows to 0.5, because an error in the label of C grows like e^{(1−⟨a⟩)t}. If the label is chosen so that r_C repeats, the label is 0.9715 for both N, and the profile repeats as in 1.2.2. LEAD.md minimizes the profile mismatch itself over the label. That is a weaker test, but it gives the same state. My choice of the label assumes H = 3.838, so t-based periods are not an independent measurement.

3.3 **Rates.** `arn.py` evolves small changes of the profile with the nonlinear code for half a period. It has no linearized operator.
- 3.3.1 N = 1500 and 3000, 24 and 32 polynomials: multipliers 6.27e4 to 6.33e4, 861 to 863, and 70.4 to 70.7. LEAD.md has (7.0 to 7.3)e4, 710 to 750, and 77 to 84 for the first half period. The difference comes from low resolution in x (3.5).
- 3.3.2 Control: the same code gives 100.7 and 100.1 on the known solution, and no second large multiplier. `dss.floquet` on the boundary value profile gives 6.44e4, 878, 72.4 with 90 and 120 nodes. The third mode is therefore confirmed by a method other than the linearized map.
- 3.3.3 **Extra complex pair.** The linearized map gives pairs with modulus 25 (rate 0.84) at 90 and 120 nodes; their argument changes. The evolution map shows no multiplier above about 12 after the third. A perturbation (1−x)^{−1/2} has rate ⟨a⟩ + (1−⟨a⟩)/2 = 0.83, so I read these pairs as effects of functions that are rough at C [FORMAL].
- 3.3.4 Pairs with modulus below 12.7 = e^{⟨a⟩H} are not resolved by either map. Against them: the mismatch falls from 0.06 to 0.0006 while only three parameters are tuned. A fourth growing mode must grow in that time. This is strong evidence, not a proof.

3.4 **Second end of the jump curve [new].** LEAD.md follows the curve only for j ≥ 1.76. I followed it down (`w/other_end*.jsonl`).

| j | 1.70 | 1.54 | 1.23 | 1.07 | 1.023 | 0.989 | 0.974 | 0.968 | 0.9664 | 0.9656 |
|---|---|---|---|---|---|---|---|---|---|---|
| gap of u* | 0.68 | 0.96 | 0.88 | 0.42 | 0.22 | 0.111 | 0.049 | 0.017 | 0.0051 | 0.0003 |

- 3.4.1 The end is near (i,j) = (1.104, 0.966), A = 2.256. The first end is at (1.944, 1.832), A = 2.718. All 28 loops of 2.4.3 enclose both ends.
- 3.4.2 By 2.5 this end also needs a state other than the known solution. There φ_c goes −2.85, 4.07, −4.16, a swing of 8.23. The profile agrees with the second state (1.2.4), and its phase advances by 4.03 while T advances by 4.0.
- 3.4.3 So LEAD.md 7.2 is partly answered: two separate data of the same three-parameter family reach the same state. An unrelated family is still not tested.
- 3.4.4 Plain meaning: an attractor of higher codimension must appear at every such end. It does.

3.5 **Why the old solvers failed.** LEAD.md gives one reason, the rough part at C. There is a second one. The second state has a narrow ridge in h near x = 0.05 to 0.15, with slope up to 51; the known solution has 17.5. It is resolved by the evolution and equal for N = 1500 and 3000. It needs about 100 nodes in x and 80 in t. LEAD.md used too few.

3.6 `second_echoing.npz` uses 40 polynomials on 0 ≤ x ≤ 1.25. Its profile is good to about 1 %, but it oscillates near x = 0, and its residual in the equation is 0.22 rms against 1.48 for h_t. Use `review_lead/field_3000.npz` as a better start.

## 4. Alternative explanations

| no. | explanation | result |
|---|---|---|
| 4.1 | known solution with a wrong u* | REFUTED. Best fit of φ_c with free u*, phase, and shift: rms 0.88 and 0.79; data 1.79 and 1.66. With a free stretch of the time too: 0.37 and 0.34, and the stretch −0.6 is unphysical. |
| 4.2 | two near-threshold episodes | REFUTED at the ends: five equal spacings 3.84, not 1.72. Correct on the curve away from the ends. |
| 4.3 | rough interior at C | NOT FULLY EXCLUDED, see below |
| 4.4 | self-similar interior n = 2 or 3 | REFUTED, Section 5 |
| 4.5 | ray dropping, regridding | REFUTED. Second-order convergence of ev4.py on this state (field error falls by 3.7 to 4.0 per doubling, 1500 to 12000 rays), independent residual 1.2.3, no regridding in ev4.py. |
| 4.6 | restart slices create the state | REFUTED by the second end, which uses no restart |

4.3.1 **Rough interiors.** A perturbation (1−x)^m has rate ⟨a⟩ − m(1−⟨a⟩). For ⟨a⟩ = 0.661 these are 0.32 (m = 1), −0.017 (m = 2), and −0.36 (m = 3). Evolution of smooth data removes m ≥ 3. **It does not remove m = 2 in the available time.**
4.3.2 For smooth data the m = 2 term has a constant coefficient. It breaks the rule φ → −φ after half a period. So it appears in the repetition mismatch. The mismatch 0.0006 bounds its size near 0.002 [FORMAL]. A rough term that respects the sign rule needs a coefficient that oscillates in log(1−x). Smooth data do not supply it at small 1−x.
4.3.3 So the evolution does select smooth interiors, but only through this argument. In the boundary value profile a fit near C bounds the coefficient of (1−x)^1.95 by 0.007; the smooth second derivative there is about 3.5. This is not a strong bound.

## 5. Comparison with n = 2 (item 3.4 of the task)

5.1 rms of h − (± profile) − const over 0 ≤ x ≤ 1, for 10.4 < T < 15.2 (`cand.py`). The rms of h itself is 0.63 to 1.0, median 0.78.

| candidate | ⟨a⟩ = k² | smallest | median | largest |
|---|---|---|---|---|
| n = 0 | 0.3333 | 0.485 | 0.732 | 0.861 |
| n = 1 | 0.5761 | 0.457 | 0.694 | 0.950 |
| n = 2 | 0.6969 | 0.441 | 0.678 | 0.988 |
| n = 3 | 0.7656 | 0.429 | 0.669 | 1.011 |
| any k² from 0.05 to 0.95 | 0.95 at the best | 0.362 | 0.592 | |

5.2 **The state is never near n = 2.** The coincidence ⟨a⟩ = 0.661 against 0.697 is a 5 % difference of means. a on C runs from 0.334 to 0.913.
5.3 The drift of φ_c for n = 2 is 0.835 per unit of T. |dφ_c/dT| is within 10 % of that value during 0.4 % of the time.
5.4 A small oscillation about n = 2 cannot give this state. n = 2 drifts in one direction, and the state satisfies φ → −φ. A path that alternates between n = 2 and its mirror image would show plateaus of the drift at ±0.835. There are none. COUNTING.md also reports no complex rate with positive real part for n = 2.
5.5 A limit cycle that encloses n = 2 at large distance is only another name for a second echoing solution.

## 6. Consistency with EXAMPLES.md

6.1 **The state is outside the searched region: CORRECT.** Starts had periods up to 10, and 115 of 493 started above 6. But no end point has 6.5 < P < 9 with ⟨a⟩ > 0.6, except one with residual 1e−2 at P = 8.97. The search used 5 and then 10 harmonics. The second state still has relative size 2e−3 at harmonic 19. Its exponent at C is 1.95, so the reduced residual cannot separate it from the smooth term (1−x)².
6.2 **The EXAMPLES solver from saved data** (`newton.py`, `newton2.py`, solver unchanged):

| start | nodes (t, x) | result |
|---|---|---|
| second_echoing.npz | 32×40; 48×40; 48×56; 64×56 | P = 7.411; 11.190; 8.307; no convergence |
| my evolved field | 80×90 | P = 7.6738, ⟨a⟩ = 0.6601 |
| my evolved field | 90×130 | P = 7.6233, ⟨a⟩ = 0.6581 |
| my evolved field | 110×120 | P = 7.6995, ⟨a⟩ = 0.66117, multipliers 5.85e4, 787, 67.0 |
| my evolved field | 40×100, 80×110, 100×90, and two other starts | no convergence |

Convergence at one resolution is not evidence, because the end points move. At the largest grid the result is close to 7.6963.

## 7. EXAMPLES.md

| item | statement | verdict |
|---|---|---|
| 7.1 | 2.1 equation, no boundary condition at either end | CORRECT; the evolved field satisfies it |
| 7.2 | 2.3 smooth exactly when c ≡ 0 | CORRECT AFTER REPAIR |
| 7.3 | 2.4 count, isolated solutions | CORRECT as FORMAL |
| 7.4 | period 3.44545233, multiplier 100.1534, second 2.87918 | CORRECT (rerun) |
| 7.5 | mass-flux residual 8e−8 | 8.4e−8 in the saved record; the solution residual was rerun, this number was not |
| 7.6 | ⟨a⟩ on the future cone 1.47100e−6, naked, max μ 0.3348 | CORRECT (rerun) |
| 7.7 | search counts 270/19/90/76/85 and 223/15/99/41/68 | CORRECT, but 7 and 12 runs ended in a program error and are counted among the others |
| 7.8 | corrected time average is behind the counts | CORRECT: 80 of 80 sampled residuals reproduce with the corrected code; none equals the old file |
| 7.9 | 5.1.4 harmonic test | CORRECT: all 19 residuals rise, by 2.6 times or more |
| 7.10 | D = 5: P = 3.22170, one growing mode, 2.4206 | CORRECT on a finer grid too, 3.2217019; the difference from arXiv:2602.10185 stays open |
| 7.11 | two fields: period 3.280275, three growing modes | CORRECT; same for 40, 56, and 72 nodes |
| 7.12 | "smooth and naked does not imply one growing mode" | CORRECT in the two-field model |
| 7.13 | 4.3: no echoing family starts from n = 0, 1 | CORRECT AFTER REPAIR |
| 7.14 | 1.1 "no second smooth echoing interior was found" | CORRECT as a report of that search; it must no longer be read as evidence of uniqueness |

7.2.1 **Repair of 7.2.** For ⟨a⟩ < 1/2 the exponent e = ⟨a⟩/(1−⟨a⟩) is below 1, so "C¹ at C" already forces c ≡ 0. For 1 < e < 2 a C¹ solution can have c ≠ 0; one needs C². For e > 2 one needs more derivatives. When e is an integer the linear or quadratic term can carry a logarithm. A polynomial solver separates the two classes only slowly: the error of (1−x)^1.95 with n polynomials falls like n^{−3.9}.
7.12.1 The extra pair 0.2587 ± 3.502i solves the full linearized equations for both fields in spherical symmetry. The code perturbs the real and imaginary parts independently. So these modes are physical in the two-field model. They are not artifacts of the rotating form. They are perturbations that leave the rotating form.
7.12.2 Nakedness rerun: max μ outside 0.28422, a on the future cone 8.493e−7, for four settings.
7.13.1 At D = 4 the rates that agree on 40, 52, and 72 nodes are 0.6667 and 0 for n = 0, and 1.064, 0.424, 0, and −0.520 for n = 1. All are real. The conclusion concerns small oscillations only. It says nothing about echoing solutions far from the self-similar ones, and the second state is one. The runs in D were not repeated.

## 8. Unchecked

- 8.1 The new boundary value solver in `second/`, as code. I compared its saved profile with the evolution, and checked it by finite differences (residual 1e−6 for x ≥ 0.6, and at most 6e−3 near the ridge, where my grid is the limit).
- 8.2 The tuning of the first end from the original data at two resolutions. I reran the tuned runs of all three stages, not the jump searches.
- 8.3 The exterior of the exactly periodic solution, and so nakedness.
- 8.4 A family of data not of the form of `thrmap.py`.
- 8.5 Smooth growing modes with rate below about 0.6 (3.3.4).
- 8.6 Families in D other than D = 4 and 5 beyond the residual check, and all literature statements in both documents.
- 8.7 The cause of the 0.010 phase drift (1.4).
- 8.8 `examples/__pycache__` contains cache files dated today. My script `excheck.py` may have written some of them.

## 9. Files (`review_lead/`, run with `../.venv/bin/python`)

- 9.1 chain.py, extr.py, half.py: one time axis, extrema, fit of u*. field.py, rep.py: field with one reference ray, repetition.
- 9.2 arn.py: growing modes from the evolution. conv.py: convergence of ev4.py.
- 9.3 cand.py: self-similar profiles and waveform fit. cmp.py, bvpchk.py, misc.py: boundary value profile, roughness at C, cut at v₁. topo.py: dispersal side.
- 9.4 newton.py, newton2.py, resid.py: EXAMPLES solver and residuals. excheck.py: search statistics.
- 9.5 end2.py, w/other_end*.jsonl: second end of the jump curve. w/, ex/, ex2/ hold copies of the reviewed scripts.
