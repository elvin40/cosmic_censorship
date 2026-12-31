# Does every smooth naked self-similar or echoing solution have a growing perturbation? (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center. One author, one session, no second reader. Scripts and logs: `naked_mode/`.
Labels: PROVED (argument here, from the named inputs), EXACT (algebra by script), NUMERICAL (double precision, no error bounds), CITED, FORMAL, CONJECTURE, OPEN, REFUTED. PROVED does not mean refereed.

**Notation** (COUNTING.md). K = k², q = 1−K, κ = K/q, n = floor(κ). O = singular point, C = its past cone. λ = growth rate per unit of −log(u_*−u). λ = 1 is the shift of the singular time, λ = 0 the shift of φ. "Interior" = the self-similar interior with a regular center; it exists and is unique up to scale for each 0 < K < 1. Near C it contains the rough term c(K)·p^κ, where p ~ λ₀(K)t is a smooth coordinate with p = 0 on C and w = kθ. The interior is smooth at C exactly when c(K) = 0; these values are K₀ = 1/3 < K₁ = 0.5761 < K₂ = 0.6969 < …. "Mode" = perturbation that is not a coordinate change and is as regular at C as the background, in suitable coordinates (REVIEW_K.md 4.7). N(K) = number of modes with Re λ > 0, with multiplicity. For smooth members "mode" then means smooth mode.

(*) = "every smooth naked self-similar or echoing solution (more generally each compact invariant set of them) has a growing direction that is not the time shift".

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **(*) stays OPEN for echoing solutions.** No proof and no counterexample. | OPEN |
| 1.2 | In the self-similar family (*) has no test case. No smooth member is naked: k² < 1/3 is naked but rough, and each smooth member is trapped outside C. | CITED (SS_EXTERIOR.md T1; Christodoulou 1994) |
| 1.3 | **Theorem 1 (parity).** If κ is not an integer: (−1)^N = (−1)ⁿ·sign c(K) if c(K) ≠ 0, and (−1)^N = (−1)ⁿ·sign c′(K) if c(K) = 0, c′(K) ≠ 0. | PROVED (3.2 to 3.5) |
| 1.4 | **Theorem 2.** Every self-similar solution that is naked with a self-similar exterior has an odd number of growing modes, so at least one, in the regularity class of the background. So the analog of (*) in that class is true. | PROVED (3.6); a second proof of the existence result in REVIEW_K.md |
| 1.5 | **Theorem 3 (what happens at 1/3).** At each smooth member K_n a real rate crosses zero, with speed dλ/dK = 1/(1−K_n), so 3/2 at K = 1/3. It is **positive on the trapped side** K > 1/3. The growing mode of the naked side does not cross zero there. Its rate tends to 1−K = 2/3, and exactly at K = 1/3 it is not a mode. | PROVED if c′(K_n) ≠ 0 and γ(1±K_n) ≠ 0 (3.7, 3.8); both NUMERICAL, n = 0 to 3 |
| 1.6 | So "a growing rate appears exactly where the exterior stops being trapped" is false as a mechanism. The same crossing occurs at K₁, K₂, …, where the exterior is trapped on both sides. | REFUTED, by 1.5 |
| 1.7 | First relation between exterior and interior modes: for a smooth member with c′(K_n) > 0, the sign of θ at the first trapped sphere is (−1)^N. | PROVED (4.1); c′ > 0 is NUMERICAL (n = 0 to 4) |
| 1.8 | The echoing solution with drift (P = 3.940) obeys the same rule: N = 2, and θ > 0 at all phases where the exterior march ends. | NUMERICAL, one case |
| 1.9 | Counting by the exponent alone does not extend to echoing solutions: N has the parity of floor(e) for solutions 2 and 3, and not for solution 1, solution 4, and the drift solution. | REFUTED, numerically (5.3) |

1.10 **Plain meaning.** For solutions that shrink at a steady rate, we now know exactly when a growing disturbance exists. All naked ones have one. All perfectly smooth ones are hidden behind trapped spheres. So a smooth naked solution must pulsate, and for pulsating solutions the question is still open. The number of growing disturbances can be read from one number at the light cone, its parity, and in the steady case the same parity decides the direction of the field where the first trapped sphere forms.

## 2. Prior work

2.1 *Channels used today:* INSPIRE forward lists of gr-qc/0207096 (38 items), gr-qc/9704040 (37), gr-qc/9811001 (24); Christodoulou 1994 (306 items, titles only; no title states a mode count of the self-similar interior or "smooth and naked implies unstable"); the list of 2605.16235 was read in PRIOR_WORK_5.md; arXiv keyword queries (3); web (3); Zenodo (1); GitHub (3). The forward list of Christodoulou 1999 was read in PRIOR_WORK_4.md and 5.md, not again. The Gundlach–Martín-García review was not read again; its 2025 successor (2507.07636) appears in the lists and was not opened. No full-text arXiv search was possible.

2.2 *Findings.*

| source | content | relation |
|---|---|---|
| Frolov gr-qc/9704040 | Roberts solution: continuous spectrum of growing spherical modes, 1/2 < Re λ < 1 | no regular center (the solution is joined to flat space), so not a test of (*) |
| Frolov gr-qc/9811001, 9908046 | no growing nonspherical mode; the growing one leads toward an echoing state | same limit |
| Brady et al. gr-qc/0207096 | K = 1/3: only gauge modes; K = 0.577: one growing mode | the cases n = 0, 1 of Section 3, numerical |
| Harada–Maeda gr-qc/0311014 | kink instability of self-similar scalar solutions, also of the flat homogeneous one | perturbations with a jump in a derivative at C, not smooth |
| Singh–Zheng 2605.16095, Zheng 2605.16235 | small k: stability is claimed at the regularity of the background; the text says that the coupling "may produce additional nontrivial exponentially growing modes"; "a rigorous mathematical construction of such a smooth naked singularity spacetime" is called open | conflicts with Theorem 2, as described in SZ_CONFLICT.md |
| Gonçalves (Zenodo 25547669), Hernanz (GitHub marcoshernanz/critical-collapse) | computer-assisted proofs, unrefereed: solution 1 has exactly one growing mode | would settle (*) for that one solution (INPUTS_YU.md) |

2.3 A statement "smooth and naked implies unstable" was **not found**. The identities (3.1), (3.2), and Theorem 1 were not found. The repository nmoinvaz/choptuik-large-d was not searched for them. No novelty is claimed.

## 3. The self-similar family

3.1 **Setting [COUNTING.md 2.7].** Modes correspond to center-regular solutions g(0) = 1 of (G²g′)′ = [(G²)′ + ν²G²]g, ν = λ−1, in ξ = −(log t)/(2q), t = 0 on C. The time shift has been divided out. At C
 g = γ(λ;K)·t^{−ν/2q}(1+…) + β·t^{ν/2q}(1+…),
with double series in t^i(t^κ)^j. The first part is t^{(1−λ)/q} in φ. A mode is a zero of γ. Two inputs: γ > 0 for large real λ (COUNTING.md 3.2), and γ is real for real λ.

3.2 **Poles of γ [PROVED; the j-part EXACT, `sym_p0.py`].** *In 0 < Re λ, γ has at most simple poles, and only at λ = 1, λ = 1−qi (i = 1, …, n+1), and λ = 1−K. The last one has residue*
 res = β·2K·c·λ₀^κ/(1+K), β = γ(1+K). *It is absent if c = 0.*
*Proof.*
- The second series has a zero denominator only if λ = 1 − qi − Kj. If i, j ≥ 1 then qi+Kj ≥ q+K = 1, so λ ≤ 0. The case (0,0) is λ = 1.
- *i = 0.* Terms without a power of t come from the equation with p = 0, w = 1+cs, s = t^κ (c absorbs λ₀^κ). There the second solution is, exactly,
 g = t^μ(1+bs)·(1−K)/(w−K), μ = ν/2q, b = c(K−2qμ)/((1+K)(−K−2qμ)).
 So the only pole for i = 0 is at 2qμ = −K, that is λ = 1−K. ∎
- *Check* (`poles.log`): at 1−2K, 1−3K, 1−4K the residue is 0 to 1e−4 of the others, for five K.

3.3 **Two exact values at λ = 0 [PROVED].**
 (3.1) γ(0;K) = −2(1+K)λ₀^{κ+1}·c(K)/(1−K) for every K with κ not an integer;
 (3.2) γ′(0;K) = 2(1+K)λ₀^{κ+1}·c′(K) at a smooth member.
*Proof.* The derivative of the background in k is δφ = δk·T′ + (function of t). So it is the derivative in λ, at λ = 0, of the center-regular solution e^{λT′}e^{−ξ}g, times δk.
- On C, δφ at fixed (r,m) equals −(1+K)/(1−K) times the rough part of δφ at fixed r. (Use dm/dlog r = (r/2)(1−μ)θ², θ = 1/k, ζ = −k.)
- δθ = δw/k. The rough part of δw is δ(c p^κ) = [c′ + cκ′(K) log p]p^κ δK, κ′ = 1/q². Integrate with dlog r = −p dt/t.
- If c = 0, compare the coefficients of t^{κ+1}. This gives (3.2), because q(κ+1) = 1.
- If c ≠ 0, compare the coefficients of t^{κ+1}log t. In g only the factor t^{(1−λ)/q} gives a logarithm, with coefficient −γ(0)/q. This gives (3.1). ∎

3.4 **Checks.**

| identity | test | agreement |
|---|---|---|
| (3.1) | 10 rough values, 0.15 ≤ K ≤ 0.74 | ratio 1 to 1e−5 or better |
| (3.2) | n = 0 to 4, two matching points | ratio 1 to 1e−6 (n = 1), 6e−5 (n = 4; there the error of c is largest) |

 At K = 1/3 everything is explicit: **γ(λ) = 8√π·2^{−3λ/2}·Γ(3λ/2 − 3/2)/(λ Γ(3λ/4)²)**, λ₀ = 1/2, c′(1/3) = 9π/√2. [Found by matching; it agrees at 13 values to 4e−5 or better, −1.1 ≤ λ ≤ 3. The zeros −4n/3, double, are PROVED in GROWTH_A.md 6.2.] Below λ = −1.5 double precision is not sufficient.

3.5 **Proof of Theorem 1.** Follow the sign of γ on the real axis from +∞ to 0⁺. It is positive at +∞. There are n+2 possible poles λ = 1−qi, i = 0, …, n+1, in (0,1], and one more at 1−K if c ≠ 0.
- If the pole at λ = 1−qi is absent, all solutions there are free of logarithms and equally regular, so that λ is itself a mode. Count it with the order of γ plus one. For 1−K the residue is nonzero if β ≠ 0. If β = 0, g has the exponent of the mode, and the same rule applies.
- So the sign at 0⁺ is (−1)^{N+n+2} for c = 0 and (−1)^{N+n+3} for c ≠ 0. Nonreal zeros come in pairs. Compare with (3.2) and (3.1). ∎

3.6 **Proof of Theorem 2.** An untrapped exterior with a regular outgoing cone needs K < 1/3 (Christodoulou 1994; SS_EXTERIOR.md 2.3). For 0 < K < 1/3: n = 0 and c(K) < 0 in the present sign (REVIEW_K.md 2). So N is odd. The time shift is not counted in N. ∎
- NUMERICAL: N = 1, with rate slightly above 2K: 0.2316, 0.4363, 0.6067, 0.6607 at K = 0.11, 0.21, 0.30, 0.33.
- *Not claimed:* that a perturbation that is C^∞ at C excites this mode, or a nonlinear statement.
- *Limit.* Exteriors that are rough and not self-similar, for K ≥ 1/3, are not covered (SS_EXTERIOR.md 4.4, open there).

3.7 **The rate that crosses zero [PROVED].** By (3.1) and (3.2), γ(λ;K) = 2(1+K_n)λ₀^{κ+1}c′(K_n)[λ − (K−K_n)/(1−K_n)] + quadratic terms, if c′(K_n) ≠ 0. This gives the speed 1/(1−K_n). ∎ Measured: 1.5000, 2.3592, 3.2990. Predicted: 1.5000, 2.3592, 3.2990.

3.8 **The mode that disappears at a smooth member [PROVED if γ(1±K_n) ≠ 0].** (λ−1+K)γ is analytic in (λ,K) near (1−K_n, K_n). So near K_n there is one zero of γ, at
 λ − (1−K) = s_n(K−K_n) + …, s_n = −[2K/(1+K)]λ₀^κ c′(K)·γ(1+K)/γ(1−K) at K = K_n.
At K = K_n this zero and the pole cancel, and no mode is left. 1−K is the rate of a shift of the ingoing coordinate v, which is a coordinate change.

| n | s_n, formula | s_n, direct |
|---|---|---|
| 0 | 9π²/32 = 2.77583 | 2.77583 |
| 1 | 2.96943 | 2.96943 |
| 2 | 3.69479 | 3.69479 |
| 3 | 4.55716 | 4.55715 |

3.9 **Resulting picture** (`branches.log`, K_n ∓ 0.001):

| K | sign c | rates > 0 | N |
|---|---|---|---|
| 0.33233 | − | 0.6649 | 1 |
| **1/3** | 0 | none | **0** |
| 0.33433 | + | 0.0015, 0.6684 | 2 |
| 0.57513 | − | 0.4219, 1.0624 | 2 |
| **K₁** | 0 | 1.0640 | **1** |
| 0.57713 | + | 0.0024, 0.4258, 1.0655 | 3 |
| 0.69588 | − | 0.3004, 0.6673, 1.2406 | 3 |
| **K₂** | 0 | 0.6694, 1.2421 | **2** |
| 0.69788 | + | 0.0033, 0.3058, 0.6715, 1.2435 | 4 |

 One rate enters through zero at each K_n, and one mode is lost exactly at K_n. This explains the count N(K_n) = n of COUNTING.md 4.2. The parity is PROVED (given c′ > 0). The count itself is NUMERICAL.

3.10 **Answer to the question about 1/3.** Three events coincide at K = 1/3, and only the first concerns the exterior.
- The set of untrapped self-similar exteriors becomes empty.
- c(K) changes sign, so N changes parity.
- The interior is smooth, and its growing mode becomes the coordinate shift.
 The second and third event occur together at every K_n by Theorem 3. The first occurs only at 1/3.

## 4. Relation between the exterior and the modes

4.1 **Self-similar case [PROVED].** The smooth self-similar exterior becomes trapped with sign θ = (−1)ⁿ (SS_EXTERIOR.md 3.5, κ not an integer; θ > 0 on C). With Theorem 1: **(−1)^{N(K_n)} = sign θ(trapped sphere)·sign c′(K_n).**
- For each n, c → −∞ as κ → n⁺ (n ≥ 1) and c → +∞ as κ → (n+1)⁻ (COUNTING.md 4.1.2). So if all zeros are simple, an interval contains one more zero with c′ > 0 than with c′ < 0. NUMERICAL: one zero per interval.
- *Corollary.* If the zeros in (n,n+1) are simple and n is odd, there is a smooth member with at least one growing mode. PROVED.
- *Origin.* Both signs come from the same count: the integers between 0 and κ. It is not a causal effect of the exterior on the interior.

4.2 **Test outside the self-similar class** (`exterior_sign.py`, two start lines each) [NUMERICAL].

| solution | N | θ on C | θ where the march ends | sign rule |
|---|---|---|---|---|
| K = 1/3 | 0 | 1.732 | +4.18 | holds |
| K₁ | 1 | 1.317 | −3.54 | holds |
| echoing with drift, P = 3.940 | 2 | 0.41 to 1.08 | +1.51 to +3.28 over all phases | holds |

 The march ends where its lines stop being timelike (largest μ = 0.50, 0.50, 0.62), before the trapped sphere. That trapped spheres form later is known (SS_EXTERIOR.md; RISING.md 4.7). The sign can in principle change after the end in the third case.

4.3 **CONJECTURE A.** For a smooth echoing solution with φ → φ + κP, κ > 0, and trapped exterior, θ has the sign (−1)^N near the trapped spheres. Three cases support it. Solutions with φ → −φ after half a period cannot have such a sign. All naked ones known are of this type, and all have odd N.

4.4 **Mechanisms tested.**

| candidate | result |
|---|---|
| scaling or gauge mode of the exterior | the v-shift (rate 1−K; mean rate 1−⟨a⟩ in general) is the partner that removes a mode at a smooth member (3.8). It gives no growth |
| Sturm argument, Wronskian across C | gives Theorem 1. It works because the self-similar spectrum is a scalar second-order problem. It sees the interior and c(K), not the exterior |
| monotone quantity with a signed linearization | no candidate found. K = 1/3 is an attractor and satisfies all exact identities, so each such quantity must fail there |
| 1/3 as border "mean blueshift against rate 1" | not the reason. The border comes from c(1/3) = 0. In this family the naked-side rate starts as 2K and the shift of v has rate 1−K. They would meet at 1/3, and the exact rate also equals 2/3 there |
| each smooth interior with ⟨a⟩ > 1/3 has a growing mode | true for every known case. CONJECTURE B. It implies (*) if smooth naked solutions have ⟨a⟩ > 1/3, which is also only observed |

## 5. Echoing solutions

5.1 **Solution 1.** The multiplier 100.1534655641 (rate 2.674) is a growing mode that is not the time shift, so (*) holds for it, at the level of the evidence for this mode (computer-assisted proofs are claimed, 2.2).

5.2 **What (*) needs in general.** Let P be the period and let z run over the multipliers on smooth perturbations, without the time shift.
- If all other multipliers except the neutral symmetries satisfy abs(z) < 1, an open set of smooth data converges to the solution (EXIT_ECHO.md 2.4). If the solution is naked, these data are naked near O. So a counterexample to (*) without extra neutral modes is an open set of smooth data with a locally naked singular point. So, up to neutral modes, (*) for echoing solutions is **necessary** for smooth genericity [PROVED from EE; the passage from O to null infinity is conditional there]. It is not known to be sufficient.

5.3 **Does Section 3 extend by Floquet theory?** Partly.
- *Extends [FORMAL].* For a one-parameter family of echoing interiors with a rough term, the pair "mode and v-shift" near the rate 1−⟨a⟩ exists for the same reason: the rough term of the background is resonant with ∂_v of the background. Consistent data: on the path to solution 1 a second rate 0.47 exists at 98 % of the amplitude, and 1−⟨a⟩ = 0.614 at the end (ECHOING2.md 2.4).
- *Extends [FORMAL].* In the drift class the derivative of the family in κ and P gives generalized neutral modes. The sign of the determinant of the smoothness condition, as a function of (φ_c, P, κ), then gives the parity of N.
- *Does not extend.* The rough term is now a function, not a number. The equation is a system with coupled harmonics and no self-adjoint form (ECHOING2.md 5.3). The number and the residues of the poles do not fix the sign:

| solution | ⟨a⟩ | e = ⟨a⟩/(1−⟨a⟩) | floor(e) | N | exterior |
|---|---|---|---|---|---|
| 1 | 0.386 | 0.63 | 0 | 1 | naked |
| 2 | 0.661 | 1.95 | 1 | 3 | naked |
| 3 | 0.768 | 3.30 | 3 | 5 | naked |
| 4 | 0.8245 | 4.70 | 4 | 7 | not computed |
| drift | 0.550 | 1.22 | 1 | 2 | trapped |
| K = 1/3 | 0.333 | 0.50 | 0 | 0 | trapped |

 N has the parity of floor(e) in cases 2, 3, and K = 1/3, and the opposite one in cases 1, 4, and drift. This does not follow nakedness.
- *Parity is sufficient but not necessary.* "N odd" implies (*). In the table every naked solution has odd N. In the self-similar class this is Theorem 2.

5.4 **CONJECTURE C.** A naked echoing solution, smooth at C, has odd N. It implies (*) for single echoing solutions. A smooth naked solution with drift would be a new kind of test: none is known.

## 6. Strongest theorem and first unproved line

6.1 **Theorem 4 [PROVED from Theorem 2, SS_EXTERIOR.md T1, SMOOTH_NAKED.md 3.2, EE Section 2].**
- *(i) Self-similar, smooth at C: never naked. (*) holds because there is no case.*
- *(ii) Self-similar with an untrapped self-similar exterior: N is odd, so a growing mode exists that is not the time shift.*
- *(iii) Echoing, smooth, ⟨a⟩ < 1/2, with θ₀ ≥ 1 on C and θ₀′ ≤ κ₀θ₀(θ₀²−1): not naked.*
- *(iv) So a counterexample to (*) that is a single echoing solution must oscillate and must violate (iii) or have ⟨a⟩ ≥ 1/2. If it also has no neutral mode besides the symmetries, it attracts an open set of smooth data.*

6.2 **First unproved line.** "Let 𝔅 be a smooth echoing solution with N = 0. Then its smooth exterior is trapped." In the self-similar class the proof uses two facts that are not available here: the spectrum is the zero set of one scalar function γ, and one real number c decides smoothness. The smallest useful step is Conjecture C for solutions with φ → −φ after half a period, that is, the sign of the determinant of the smoothness condition.

6.3 **Compact invariant sets that are not one orbit.** Nothing new is proved here. (*) for such a set also needs a dominated splitting (GROWTH_B.md Theorem 1).

 **Implication:** the steady case is complete at the level of parity, and 1/3 is explained. Smooth weak censorship is not closer to a full proof in the echoing case, but the open statement is now a sign statement, and it can be tested on each new solution. **Verdict: neutral to good.**

## 7. Not checked
1. Theorem 1, the convention for absent poles, and analyticity of γ in K (standard for a node with κ not an integer) need a second reader.
2. c < 0 for all K < 1/3 is taken from REVIEW_K.md. γ > 0 for large λ and the reconstruction of the metric from X are taken from COUNTING.md.
3. Modes with rates from 0 to 1 were searched as real zeros. Nonreal ones do not change the parity.
4. The closed form at K = 1/3 was matched, not derived.
5. Conjecture A has one case outside the self-similar class.
6. Zheng and Singh–Zheng were read in part only (first 100,000 characters by a text tool).

## 8. Files (`naked_mode/`, run with `../pairing/.venv/bin/python`)
`evans.py` (γ, c, λ₀; interior by Runge–Kutta, cone by double series), `identity.py` (3.2), `at_zero.py` (3.1 and 3.7), `exact13.py` (closed form), `slope.py` (3.8), `poles.py`, `sym_p0.py` (sympy, through `uv run --with sympy`), `modes_near_third.py`, `branches.py` (3.9), `exterior_sign.py` (4.2; run from `rising/` after `source env.sh`). Logs have the same names. `identity.py` stopped at n = 4, second matching point, with a singular matrix; the n = 4 row has one matching point only.
