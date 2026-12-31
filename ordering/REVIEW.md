# Referee report on ORDERING.md, Section 4 (2026-12-28)

Labels: CORRECT, ERROR, GAP. [P] = proved here by hand. [S] = checked with my own symbolic script. [N] = numerical. [Q] = quoted from a source that I opened. [U] = not verified.

## 0. Verdicts

| Object | Verdict | Severity |
|---|---|---|
| Equations (2.1), (4.2), (4.3), (4.4) | CORRECT | none |
| (1) Invariance of K2 and K3, monotone quantities | CORRECT | none |
| (2) Theorem A as written | GAP in the proof (Steps 5 to 7). The statement is true after the repair in Section 3.4. | material, repaired here |
| (2) Use of Dafermos, Theorem 1 | Correct theorem, hypotheses not checked in the text | minor |
| (2) Openness of strict K2 in C²([0,R]) | CORRECT | none |
| (3) Theorem B and Corollary 4.5.1 | CORRECT | wording only |
| Class contains a dispersal/collapse threshold that the theorem controls | No. See Section 5. | limits the interest |
| Novelty | Not established. The four older Christodoulou papers were not obtained. | open |

The gap: ORDERING.md does not exclude that several ingoing rays reach r = 0 at the same central time as O. Christodoulou has examples of this for general data. Then the first singular point O is not the end point of the ray v_c, and the rays just outside the past cone of O do not become trapped. Section 3.4 proves that K2 excludes this case. The repair has one reader (me) and needs a second reader.

## 1. Coordinates and equations

1.1 Bondi coordinates, metric −g ḡ du² − 2g du dr + r² dΩ², Ric = 2 dφ dφ. With r-derivatives only: R_rr = 2 g'/(r g) and R_θθ = (g − (rḡ)')/g. So g'/g = r(φ')² and (rḡ)' = g. With g = ḡ = 1 at r = 0 this fixes u as the proper time of the center. [S, sym.py]

1.2 The identity r²g □φ = −r[2∂u h − ḡ h' − (g − ḡ)φ'] holds identically. So □φ = 0 is (2.1). [S] CORRECT.

1.3 By hand. Let q = (g − ḡ)/(2r) = rY/6, rY' = 3(y − Y), rp' = ω − 2p, ḡ' = 2q. Then Dh = q r p.
- Dω = qω + (q r p)' = 2qω + (rq' − q)p, and rq' − q = r²Y'/6 = r(y − Y)/2 = rE. This is (4.2).
- Dχ = qχ + (2qω + E r p)'. 2q' = y − 2Y/3. (E r p)' = r p y'/2 + (y − Y)ω/2 − 2(y − Y)p. This is (4.3).
- (4.4) follows from one more derivative.
All three hold with abstract functions y, Y, p, ω, without truncation [S]. The check in algebra.py uses truncated random polynomials; it is weaker but consistent.

## 2. Statement (1): invariance and monotonicity

2.1 Signs. CORRECT [P].
- χ ≥ 0 gives p = ∫0^1 tω(rt)dt ≤ ω/2 and p' = ∫0^1 t²χ(rt)dt ≥ 0. So y = g p² is nondecreasing and 0 ≤ Y ≤ y.
- Dω ≥ 0 is then immediate. J ≥ 2p(y − 2Y/3) − 2p(y − Y) + nonnegative terms ≥ 0.
- In K3, y'' ≥ 0, because g'' = g(r²p⁴ + p² + 2rpp') ≥ 0 and p'' ≥ 0. Then 0 ≤ y − Y ≤ ry'/4. The coefficient of ω in J' is at least (2 − 11/8)y' = 0.625 y'. The sum with the p terms is at least p(3y'/2 − Δ) ≥ 0.

2.2 First-violation argument. CORRECT. The slab [0, r_R(u)] is compact, r = 0 is a characteristic, and ω, χ do not decrease along rays. The approximation by ε(r + r² + r³) with continuous dependence covers the closed class. The argument for K2 uses only h ∈ C². K3 needs h ∈ C³.

2.3 Center. CORRECT. A characteristic datum has no parity condition at r = 0. For the flat equation φ(u,r) = ∫0^1 h0(u/2 + rs)ds is smooth in (t,x) for smooth h0, and h'(0) = 2φ'(0) is free. So h'(0) > 0 and h''(0) > 0 are compatible with a smooth center.

2.4 Large r. A nonconstant convex nondecreasing h grows at least linearly, and m is infinite. So K2 on [0,∞) contains only constants among data with finite mass. ORDERING.md 7.2 states this. R is finite, and the data beyond R are arbitrary. All claims hold only in the domain of dependence of [0,R]. CORRECT.

2.5 Lemma 2. CORRECT. "Nondecreasing in time" means fixed r and u = central proper time. Along an ingoing ray μ can decrease. The numerical runs show this.

## 3. Theorem A

### 3.1 Steps 1 to 3: CORRECT

I checked each inequality: r'ḡ(r') ≥ (r' − r)g(r); g'(r)(r' − r) ≤ g(r'); 2q ≤ g'/3; E r p ≤ g'ω/4. The point T is finite because ḡ ≥ 1. Step 3 needs one more shrinking of the radius, as in Step 2, for the Gronwall estimate of χ. This is routine.

Result: if the ray v stops at time T with radius ρ > 0, then the solution is C² up to and including u = T for all r < ρ, and the center is regular at T.

### 3.2 Step 4: CORRECT after a small addition (minor GAP)

The text assumes that the rays inside v have smaller limit radius than ρ. They could all have r = ρ at u = T. In K2, ∂vr(u,·) is nonincreasing in v (3.4.1). Let v* be the first ray with r = ρ at T. The extension principle applies at (T,v*). Regularity there would give r > ρ for v > v*. So (T,v*) lies on A, and (T,v) for v* ≤ v lies on a null piece of A. The conclusion of Step 4 holds.

Extension principle, as used by Dafermos (gr-qc/0403032, assumption Σ_T') [Q]: "Let p ∈ R̄ \ Γ̄, and q ∈ R̄ ∩ I⁻(p) such that J⁻(p) ∩ J⁺(q) \ {p} ⊂ R ∪ A: Then p ∈ R ∪ A." It is local. It uses a double-null rectangle whose two past sides are regular. So data on a cone instead of a spacelike slice cause no problem. Dafermos, gr-qc/0403033, Theorem 3.1, proves it for scalar fields with a potential bounded below. Zero potential is included.

### 3.3 Steps 5 to 7: GAP (material)

3.3.1 Step 7 says: "The end point of the ray v_c is singular. If it were regular, nearby rays v > v_c would arrive." This is right. But item 2 claims that this point is the first singular point O, and item 3 uses the rays just outside the past cone of O. Both need that no two rays reach r = 0 at the same u.

3.3.2 This can fail for general data. Annals 1999, p. 192 [Q]: "We also constructed examples where B0 \ O is nonempty with r extending continuously to B0 where it vanishes. Then B0 corresponds to a singular future null cone which has collapsed to a line". In that case the past cone of O is a ray v1 < v_c, and the rays between v1 and v_c reach r = 0 without a horizon. If this occurred with v1 < R and v_c > R, the hypothesis of Theorem A would hold, and no trapped sphere would follow inside the controlled region.

3.3.3 So the implication "past cone of O meets the data below R, hence v_c < R" is not proved in ORDERING.md. The sentence after 4.4 item 2 ("In that case the ray v_c ends at the first singular point O") is also not proved.

### 3.4 Repair [P]

Normalize λ = ∂vr = 1/2 on the data. κ = 1/(1 − μ), θ = rp, ζ = r∂uφ/∂ur. t = −ln r along a fixed ray.

3.4.1 Facts in K2.
- ∂uλ = −qλ at fixed v, and q = rY/6 is nondecreasing in r. So λ is nonincreasing in v at fixed u, and v ↦ r(u,v) is concave.
- Dω ≥ 2qω gives D(ωλ²) ≥ 0. So ωλ² ≥ ω0(v)/4 along the ray v.
- ζ = −(1/ḡ)∫0^r ḡ p ds. So −θ ≤ ζ ≤ 0.

3.4.2 Lemma R1. In K2, |ζ| ≤ (π/√2)(√(ln κ) + (2e)^(−1/2)).
Proof. For s < r, monotonicity of p gives ln(g(r)/g(s)) ≥ θ(s)²((r/s)² − 1)/2. Let K = ln(ḡ(r)/ḡ(s)) ≥ 0. Then ln(g(r)/g(s)) ≤ ln κ(r) + K. So (ḡ(s)/ḡ(r))θ(s) ≤ √2 e^(−K)(√(ln κ) + √K)((r/s)² − 1)^(−1/2). Use e^(−K)√K ≤ (2e)^(−1/2) and ∫0^r ((r/s)² − 1)^(−1/2) ds/s = π/2. ∎

3.4.3 Corollary R2 (collapse criterion). Along a ray, dκ/dt = κ(κ − 1 − ζ²) (Annals (1.18a)). By R1 the bracket is positive and increasing in κ for κ > κ* = 25.51. So κ becomes infinite at a finite t. Hence: in K2, if one sphere has μ > μ* = 0.9608, its ingoing ray meets the apparent horizon at a positive radius. Every ray that arrives at the center has μ ≤ μ* at all times. The constant is not sharp. On 4000 random K2 profiles the ratio |ζ|/bound was at most 0.41, and ζ² ≥ κ − 1 occurred only for κ ≤ 2.35 [N, zeta.py].

3.4.4 Lemma R3. In K2, two different rays do not reach r = 0 at the same u, except when they do so after a horizon.
Proof. Assume that the rays v1 < v2 are untrapped and both have r → 0 as u → T. Then the same holds for all rays between them. By R2, κ ≤ κ* on all of them.
1. ω0 > 0 on (v1,v2]. Otherwise h0 is constant up to some ray above v1, the inner region is flat, and rays arrive at different times.
2. By concavity, r_a/r_b ≥ (a − v1)/(b − v1) for v1 < a < b ≤ v2. So all radii are comparable, uniformly in u.
3. Cauchy–Schwarz: h_b − h_a = ∫ωλ dv ≥ c∫λ^(−1)dv ≥ c(b − a)²/(r_b − r_a). Also θ_b = h_b − h̄_b ≥ (r_a/r_b)(h_b − h_a).
4. Annals (1.18b) gives ∂(ln κ)/∂(ln r) = 1 − κ + θ². So ∫θ² d(ln r) between two rays is at most ln κ* + (κ* − 1)ln(r_b/r_a) ≤ C.
5. Suppose r_b − r_a ≤ C r_bⁿ for every such pair. This is trivial for n = 1. Then θ ≥ c r^(−n) on [a',b] for a < a' < b. By item 4, r_b − r_a' ≤ C r_b^(2n+1). So the estimate holds for every n.
6. But λ_b = (1/2)exp(−∫(κ_b − 1)dt) ≥ c r_b^(κ*−1), and r_b − r_a ≥ (b − a)λ_b. This contradicts item 5 for n > κ* − 1. ∎

3.4.5 Consequence. The arrival time is strictly increasing on (0,v_c]. For v < v_c the ray v_c has positive radius when the ray v arrives, so that end point is regular (Steps 1 to 3). So the end point of v_c is the first central singularity, and all rays in (v_c,R] meet A. Theorem A follows. This proof does not use the extension criterion of 1993, nor the trapped-surface theorem of 1991, nor Annals Theorem 2.1.

### 3.5 Step 6 and the case r = R: CORRECT

3.5.1 At a point of A, r∂u∂vr = −Ω²/4 < 0. So a ray that meets A has trapped neighbors on both sides. The ray v_c therefore arrives.

3.5.2 If h0'(R) > 0, h0''(R) > 0, and h0 is C² near R, then K2 holds on [0,R + ε], and the case v_c = R is a case v_c < R + ε. CORRECT. Without strict signs the case r = R is not covered: the ray R arrives at O and nothing is known outside it.

### 3.6 The theorem of Dafermos

Theorem 1 [Q]: "If A is non-empty, then I⁺ is future complete." It holds under A', B', Γ', Δ', E', Σ_T':
- A': Q⁺ is bounded in R² with boundary Γ ∪ S, S a connected spacelike curve, r and Ω are C¹, and m is uniformly bounded along S.
- B': the four structure equations hold almost everywhere.
- Γ': T_uu, T_vv, T_uv ≥ 0.
- Δ': ∂ur < 0 along S.
- E': I⁺ is non-empty.
- Σ_T': the extension principle in 3.2.

Check. B', Γ', and Σ_T' hold for the massless field. Δ' holds. A' is stated for a spacelike S, and Theorem A has data on a cone. So the text must either solve backward a short distance or note that the proof uses the cone in the same way. A' also needs finite mass, and E' needs decay. "Asymptotically flat" must be defined to include both. Data with h0 compactly supported beyond R, or with Schwarzschild exterior, satisfy them. Severity: minor. Completeness needs only that A is non-empty.

### 3.7 Openness: CORRECT, and a stronger fact holds [P]

3.7.1 min h' > 0 and min h'' > 0 on a compact interval are open conditions in C²([0,R]).

3.7.2 The subset {strict K2 on [0,R], v_c < R} is itself open in C²([0,R]). Take a ray v in (v_c,R). Just after it meets A at time T(v) it contains a trapped sphere in a regular region. By Steps 1 to 3 the center is still regular at T(v). Cauchy stability gives a trapped sphere for all nearby data. So every singular datum that Theorem A controls is an interior point of the set of collapsing data.

### 3.8 Attempts to refute [N, num.py]

Five data: h = 2.5r; 3r²; r + 20r⁸; 0.05r + 3r¹²; and one datum in K2 but not in K3 (h'' = 32 sech²(8(r − 1/2))). N = 64 and 96.

| Datum | v_c (64 / 96) | trapped radius / v at v/v_c − 1 = 0.01, 0.03, 0.1 (N = 96) |
|---|---|---|
| 2.5r | 1.19677 / 1.19680 | 0.015, 0.046, 0.19 |
| 3r² | 0.88419 / 0.88421 | 0.018, 0.059, 0.25 |
| r + 20r⁸ | 0.72519 / 0.72520 | 0.026, 0.098, 0.47 |
| 0.05r + 3r¹² | 0.95807 / 0.95807 | 0.032, 0.13, 0.68 |
| K2 only | 0.72096 / 0.72096 | 0.020, 0.066, 0.27 |

The cutoff here is r/v = 4e−3, and it makes v_c too large by 0.5 to 0.7 percent. The runs of 5.5 with cutoff 1e−5 give 1.18857, 0.87919, and 0.71728 for rows 1, 2, and 5. The bias is nearly the same at both N, so the agreement in N does not show it. The value 2.984 in ORDERING.md 5.4 (cutoff 2e−3) has the same type of bias: scaling 1.18857 × 2.5 gives 2.9714. No conclusion depends on it.

No counterexample. In every run μ is largest at the outer edge. ωλ² does not decrease along the edge ray (worst change −3e−3 at N = 64, 0 at N = 96). The largest relative sign violation of h' and h'' close to μ = 0.95 is 3e−2 at N = 64 and 1e−2 at N = 96. It is a resolution error. For h = 2.5r the relative value of h'' is dominated by roundoff, because h'' = 0 initially.

## 4. Theorem B: CORRECT

4.1 D2 ω1 = D1 ω1 − (1/2)δḡ χ1, so the term (1/2)δḡ χ1 has the stated sign. The same holds for the ψ1 term. [P]

4.2 δy and (δy)' are nonnegative: (δy)' is the difference of g r p⁴ + 2g p p', and every factor is ordered and nonnegative. δq and δE are linear in δy, so both are nonnegative. J[y2; w, δp] ≥ 0 needs w ≥ 2δp, which follows from z ≥ 0. J[δy; ω1, p1] ≥ 0 follows from 2.1.

4.3 The proof needs h1 ∈ C³ with h1''' ≥ 0, and h2 ∈ C². The text should say this. Approximation by h2 + ε(r + r²) makes the order strict.

4.4 Corollary 4.5.1 is CORRECT. If B were regular past T_A with a surviving ray of positive radius, then ω_A ≤ ω_B and χ_A ≤ χ_B would be bounded near the center up to T_A, and A would be regular there. The ray v_c(B) can be used when the ray R of B becomes trapped before T_A, so that case is also covered. The condition "the ray R of B has not arrived before T_A" cannot be dropped from this proof.

4.5 The order compares equal r and equal central proper time. It gives an order of singular times only. It does not give monotonicity of v_c, nor of the global outcome. ORDERING.md says this correctly.

4.6 The bound 4.5.4 is right: χ_u(u,0) = ψ/2 + a³/12, and integration gives T ≤ √48 · 1.311/a0 = 9.08/h0'(0). It assumes that the domain of dependence lasts that long.

## 5. Is the class interesting?

5.1 It contains large data that collapse (3.8). It contains small data: any small K2 function on [0,R] with a small decaying exterior disperses, by Christodoulou's small-data theorem.

5.2 It contains no controlled threshold between dispersal and collapse. By 3.7.2 the data with v_c < R lie in the interior of the collapsing set. So a threshold datum with strict K2 on [0,R] has v_c > R or no central singularity reached from [0,R]. Its critical behavior is decided by the part of the data outside the class.

5.3 Example [N, thr.py]: h = A(r + r²/2)exp(−r⁶), finite mass, K2 for r < R_K = 0.4507. Collapse starts at A* = 1.82513 (N = 64 and 96 agree). The ray R_K becomes trapped only for A > 5.2459 (N = 64), 5.2462 (N = 96). So for 1.825 < A < 5.246 Theorem A says nothing, and this range contains the threshold.

5.4 The boundary A = 5.246 is not a threshold of the outcome. It is the amplitude at which the past cone of the first singularity enters the controlled region.

5.5 The first singularity O in the class [N, tip2.py]. I bisected the ray v_c to about 2e−14 v (N = 64) and 2e−12 v (N = 96), with cutoff r/v = 1e−5, and recorded values along it, down to r/v = 1e−4. N = 64 and N = 96 agree to about three digits. Values at r/v = 1e−2, for three different data:

| Datum | μ | θ | ζ | r h' |
|---|---|---|---|---|
| 2.5r | 0.255 | 1.753 | −0.641 | 15.8 |
| 3r² | 0.255 | 1.753 | −0.630 | 15.8 |
| K2 only | 0.256 | 1.753 | −0.625 | 15.8 |

These values do not depend on the datum to about 2 percent. A k-self-similar solution has μ = k²/(1 + k²), θ = 1/k, |ζ| = k on the past cone of O. For k² = 1/3 this gives 0.250, 1.732, 0.577. So the data suggest that the inside of the past cone of O is asymptotic to the self-similar solution with k² = 1/3, with slow convergence. Below r/v = 3e−3 the values move away again (μ = 0.33 at 1e−4). I attribute this to the finite cutoff of the bisection. I did not compare full profiles, and I have no proof. Status: conjecture.

5.6 The answer to "what is it": a first singular point at the center with μ not small, not naked, from which the apparent horizon issues at once. Numerically the trapped radius goes to zero as v decreases to v_c. It is not a critical solution of Choptuik type.

5.7 Assessment. The theorem is a clean unconditional statement for a C²-open set of data, with no exceptional subset. Its mechanism is that the outer spheres have larger μ. It gives no information about the threshold, which is the hard part of the naked singularity problem. Interest: moderate as a lemma, low for the general conjecture.

## 6. Corrected statements

6.1 Theorem A. Let h0 be C² near [0,R], with h0' ≥ 0 and h0'' ≥ 0 on [0,R] (or the same for −h0). Let O be the first singular point of the center, and let its past cone meet the data cone at radius v_c < R. Then rays with v < v_c end at regular points of the center, distinct rays v ≤ v_c end at distinct times, and every ray v ∈ (v_c,R] meets the apparent horizon at positive radius and strictly before O in central time. If also h0'(R) > 0 and h0''(R) > 0, then v_c = R is allowed, with "v ∈ (R,R + ε]". If the data satisfy A' to E' of Dafermos (finite mass, I⁺ non-empty), then I⁺ is complete.

6.2 Theorem B. Let h1 ∈ C³ with h1', h1'', h1''' ≥ 0, and h2 ∈ C² with (h2 − h1)', (h2 − h1)'' ≥ 0 on [0,R]. Then the order holds at equal u and equal r in the common domain of dependence. If the ray R of solution 2 has not reached the center by the time T1 of the first central singularity of solution 1, then T2 ≤ T1.

6.3 Addition. In K2, one sphere with μ > 0.961 implies a trapped sphere on its ingoing ray (R2).

6.4 Remove from ORDERING.md 0.3 and 4.4 the claim that Step 7 identifies v_c with the past cone of the first singular point, unless Lemma R3 is added.

## 7. Prior art

7.1 Not obtained. Christodoulou, CMP 105 (1986) and CMP 109 (1987): Project Euclid returned a bot check to every request (https://projecteuclid.org/euclid.cmp/1104117080 and the 1986 PDF, cmp/1104115427). I did not try to pass it. A copy at typeset.io returned an access refusal. CPAM 44 (1991) and 46 (1993): behind the Wiley paywall. A person must open these four papers before any novelty claim. The most relevant is 1993: Annals p. 184 [Q] says that [1] contains, besides the small-variation condition, "another condition implying the formation of singularities, complementing the results in [2]". I do not know this condition. It can be related to K2 or R2.

7.2 Opened. Annals 1999 (disk; pp. 183–200 of 217 read, not the rest) and CQG 1999 (disk; from p. A28 to the end).
- CQG p. A34 [Q]: the divergence of the blue-shift integral "leads to the existence of a sequence of points along 0, converging to O" for which the 1991 criterion applies. This is a statement for data without the resonance condition, not for monotone data.
- Annals Theorem 2.1 [Q]: under unbounded γ and failure of the resonance condition, "v^0 = v^* = 0, so that B0 = O and both A and B \ B0 issue from O". Theorem A has this conclusion for K2 data with no resonance hypothesis.

7.3 Searched by keyword in the full text (convex, comparison, monoton, naked singularity). I read the hits, not the papers.
- Luk–Oh, https://arxiv.org/abs/1402.2984: Lemmas 4.1, 4.3, 4.6 are signs of ∂ur, ∂vr, ∂um, ∂vm, and monotonicity of λ/(1 − μ) in u. No class of monotone data.
- Luk–Oh–Yang, https://arxiv.org/abs/1605.03893: Theorem 1.1 is global existence under |∫Φ| growth and smallness of Φ, Φ'. No comparison of solutions.
- Li–Liu, https://arxiv.org/abs/1710.02422: Lemma 1.1 is monotonicity of Ω0²h on the past cone. No class of monotone data.
- Kommemi, https://arxiv.org/abs/1107.0949: monotonicity from Raychaudhuri and the Hawking mass only.
- An–Zhang, https://arxiv.org/abs/2003.13330; An–Lim, https://arxiv.org/abs/2005.04090; Costa, https://arxiv.org/abs/2005.03434: no hit for a convex class.
- An–Tan, https://arxiv.org/abs/2402.16250 [Q]: the charged system lacks "miraculous monotonic properties of the" real scalar system. These are the known sign properties.
- An–Chen–Singh, https://arxiv.org/abs/2610.20468 (2026-10-14): extension if sup μ < 3/8 and the blue shift is bounded. Relevant to R2 as a quantitative μ criterion. Its introduction says that μ "has no monotonicity property". In K2 it has one.

7.4 Four further searches found no invariant convexity class, no comparison principle, and no statement "no naked singularity for monotone data" for this model. This is not a proof of novelty.

## 8. Not checked

1. Christodoulou 1986, 1987, 1991, 1993, and 1994 in full text.
2. A second reading of Lemmas R1 and R3.
3. The limit k² = 1/3 in 5.5, beyond the values on the cone.
4. ORDERING.md Sections 1, 3, 4.6, 5, and 7, except where cited here.
5. Data in K2 with a jump in h'' or h', and data of bounded variation.

## 9. Scripts

In ordering/review/: sym.py (equations and identities), zeta.py (R1 and R2), num.py (3.8), thr.py (5.3), tip.py and tip2.py (5.5). The tip.py run used a cutoff of 4e−3 and shows the same values with a larger cutoff error; use tip2.py.
