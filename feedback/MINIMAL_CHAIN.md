# The minimal-counterexample method for vacuum censorship, written as one chain (2026-12-30)

One author (AI), no second reader. Script and log: `minimal_chain/check.py`, `minimal_chain/check.log`.
Levels: **PROVED** (argument here, from the named theorems; not refereed); **OUTLINE** (steps stated, routine parts not written); **CONDITIONAL** (on a named statement); **CITED**; **CONJECTURE**; **OPEN**; **FALSE AS STATED**.
[Eps] = EPS_REGULARITY.md, [Red] = FULL_WCC_REDUCTION.md, [Ctr] = CENTER.md, [VV] = VACUUM_VERTEX.md, [Crit] = CRITICAL_REG.md, [Log] = LOG_ENERGY.md, [Loc] = LOCAL_DENSITY.md, [Den] = SCC_DENSITY.md, [Min] = MINIMAL.md.
[And] = M. T. Anderson, gr-qc/0006042 (Sections 2 and 5 read). [ST] = STRAIN_TRAP.md, which appeared during this work (Sections 0 to 4.1 read, not checked).

## 0. Results

### 0.1 Step table

| step | exact content | status | first failing line |
|---|---|---|---|
| 0 | a critical size functional with a threshold E_c | **fails in the Kenig–Merle form.** No coercive scale-invariant conserved quantity is known. A bubble of scale λ costs mass about λ, so there is no minimal cost of a bubble | "each concentration costs a fixed amount" |
| 1 | small data are good | PROVED at subcritical level at one scale, and for pointwise first derivatives at all scales ([Eps]). OPEN at critical level | (T\*) of [Crit], or the invariant form (Z) in Section 7 |
| 2, branch I | bounded normalized curvature: a nonflat rescaled limit exists | **PROVED here (Theorem 1)**, with no volume hypothesis. Ancient limit: CONDITIONAL on a lapse bound | — |
| 2, branch II | unbounded normalized curvature: a nonflat eternal limit exists | **OPEN. First failing step of the bubbling scheme.** The problem is stated in [And], Section 5. Reduced here to one number (Theorem 2) | the curvature can go to infinite frequency and the limit can be flat |
| 3 | limits are self-similar, stationary, or Kasner | **FALSE AS STATED** (Bianchi IX for branch I; stability of Minkowski space for branch II). A balance law in the mean remains true (Proposition 3) | no monotone quantity with this rigidity |
| 4 | nonflat limits are trapped | branch II: **FALSE AS STATED** (Christodoulou–Klainerman solutions). Branch I: OPEN; true for the class in Lemma 5; a gap near flat space is PROVED (Theorem 4) | an ancient nonflat solution without trapped sphere is not excluded |
| 5 | conclusion for all data, without genericity | branch I: CONDITIONAL on Step 4 and on position and lapse hypotheses. Branch II: does not follow, even if Step 2 holds | in branch II the limit does not see the singular point |

### 0.2 Verdict
1. The split "bounded or unbounded normalized curvature" is exhaustive for a given foliation. It is a dichotomy on one number. **The claim that one rescaling handles both branches is refuted.**
2. Branch I is a real route. It has a nonflat limit, a gap near flat space, and one remaining statement on ancient solutions.
3. Branch II is not a route in its present form. The limit can be flat. If it is not flat, it can be a wave that disperses.
4. **A chain that uses no genericity aims at a statement that is probably too strong.** It would show that *no* smooth vacuum datum has a visible singularity. Numerical threshold solutions of gravitational-wave collapse suggest the opposite ([VV], Section 5: evidence only, no theorem). So stability must enter in Step 4.
5. Strong censorship leads to the opposite type of limit: rescaled limits at a spacelike boundary point are *flat*, with a curvature defect (Section 8). The common open problem is loss of curvature to infinite frequency.

**Implication:** the method does not close either conjecture. It gives one proved compactness theorem and shows which single statement is missing in each branch. **Verdict: mixed. Good for branch I, bad for branch II and for the hope of a proof for all data without genericity.**

---

## 1. Prior work

| source | relation | read |
|---|---|---|
| **Anderson, [gr-qc/0006042](https://arxiv.org/abs/gr-qc/0006042)**, Section 5, "Curvature Blow-up Problem" | **has the main idea of branch II.** Asks if \|R\| ≤ C/t²_∂M. If not, he selects points of nearly maximal \|R\|t², rescales, and obtains a complete limit with a maximal foliation. He states that nonflatness of the limit is "not at all obvious", and that Christodoulou–Klainerman spacetimes are the candidates for limits. Proposition 2.2: bound of the second fundamental form by curvature on compact constant mean curvature slices | Sections 2, 5 |
| Anderson, [gr-qc/0209073](https://arxiv.org/abs/gr-qc/0209073) | bounded curvature in a bounded frame gives L^{2,p} coordinates in vacuum | abstract, introduction |
| Anderson, [gr-qc/0001091](https://arxiv.org/abs/gr-qc/0001091), Theorem 0.1 | complete chronological stationary vacuum solutions are flat, with no asymptotic condition | statement |
| Anderson, [gr-qc/0208079](https://arxiv.org/abs/gr-qc/0208079) | survey of limits of Einstein metrics and of the Lorentzian problem | in part |
| Lott, [2008.02674](https://arxiv.org/abs/2008.02674); [1701.05150](https://arxiv.org/abs/1701.05150) | rescaled limits of vacuum solutions with curvature O(t⁻²) ("type I"), with constant mean curvature compact slices. Uses the monotone quantities t⁻³vol (Fischer–Moncrief) and t⁻¹vol (for scalar curvature ≤ 0) | introduction; the second: search extract |
| Ringström, [gr-qc/9911115](https://arxiv.org/abs/gr-qc/9911115), [gr-qc/0006035](https://arxiv.org/abs/gr-qc/0006035) | generic Bianchi IX vacuum solutions oscillate without end | statements |
| Kenig–Merle, [math/0610801](https://arxiv.org/abs/math/0610801); Krieger–Schlag, [0908.2474](https://arxiv.org/abs/0908.2474); Sterbenz–Tataru, [0907.3148](https://arxiv.org/abs/0907.3148); Krieger–Lührmann, [1503.09101](https://arxiv.org/abs/1503.09101) | the method where the conserved energy is critical | from [Min] |
| Duyckaerts–Kenig–Merle, [1208.2158](https://arxiv.org/abs/1208.2158); [1407.8199](https://arxiv.org/abs/1407.8199) | supercritical radial waves: a *bounded critical norm* implies global existence and scattering. The bound is a hypothesis, since no conservation law gives it | search extracts |

*Searched:* arXiv API (9 queries with valid results; an earlier set of 6 was badly encoded and is not counted), web (6, one naming Hexagon and Physics Commons), Zenodo (3), GitHub (2). I found no concentration-compactness or minimal-element argument for the Einstein vacuum equations in 3+1 dimensions. Hexagon and Physics Commons were not searched directly. Absence is weak evidence. **No claim of novelty.** Theorem 1 combines Anderson's method with [Eps] Theorem 3.

---

## 2. Step 0: which functional?

### 2.1 Scaling [PROVED, direct]
g ↦ λ²g multiplies the quantity by λ^p.

| quantity | p | consequence |
|---|---|---|
| ADM or Bondi mass m | +1 | conserved or monotone, coercive, **supercritical** |
| ‖(g−δ,k)‖ in Ḣ^{3/2}×Ḣ^{1/2} | 0 | critical, not conserved, not invariantly defined |
| 𝓔 = ∫_Σ(\|E\|²+\|H\|²) (Bel–Robinson energy) | −1 | almost conserved for weak fields, coercive, **subcritical** |
| ∫\|∇^jRm\|² | −1−2j | subcritical |
| 2m/r; r∫_{B_r}\|Rm\|²; r⁻¹∫_{B_r}(\|k\|²+\|∂g\|²) | 0 | each depends on a choice of scale r |
| **Z = m·𝓔** | 0 | invariant, no choice of scale, **not** bounded in the evolution |

The critical level is exactly halfway: ‖h‖²_{Ḣ^{3/2}} ≤ ‖h‖_{Ḣ¹}‖h‖_{Ḣ²}. So for data near flat, (critical norm)⁴ ≤ C·Z.

### 2.2 The structural difference
For critical wave maps and Yang–Mills the conserved energy is scale-invariant. Each bubble costs at least a fixed energy. So there are finitely many bubbles, a threshold E_c, and a minimal element.
In 3+1 gravity a bubble of scale λ and fixed shape costs mass cλ. The sum over λ = 2^{−j} is finite. **So finite mass permits infinitely many bubbles, and the number inf{m : bad} is 0**, by scaling of any one bad datum. For the same reason, a mass threshold has no content.

### 2.3 What can replace the energy
- *A bound of the critical norm as a hypothesis* (as in the supercritical wave results). The analog "critical norm locally bounded implies regular" is **false** for vacuum. In the past of its vertex, the Kasner solution (−1,2,2)/3 has smooth self-similar geometry, so every normalized norm on P∩Σ_t is bounded, and the vertex is singular ([VV], Theorem 2). So visibility must be in the hypothesis.
- *Definition for visible sets.* For a visible past set P let E(P) = limsup_{s→0} of the critical norm on P∩Σ_s, and E_c = inf E(P). E_c > 0 needs the critical small-data theorem (Step 1, open). Existence of a minimizer needs compactness (Step 2, open). In the spherical scalar model minimality adds nothing, because every first singular point already has the compactness ([Min], 1(b)).
- *Two good outcomes.* A black hole has infinite critical norm at its singularity. So "good" is not "small critical norm". The functional must be evaluated on visible past sets only.

**Decision.** Do not use a global threshold. Use the local scheme: ε-regularity and rescaling at one end P. It needs no threshold and no profile decomposition.

---

## 3. Step 1: small means regular

**Cited from [Eps].** (1a) Theorem 1: at one scale λ, λ^{1/2}(‖R‖+‖∇k‖)_{L²(B_λ)}+λ^{1/4}‖k‖_{L⁴(B_λ)} ≤ ε₀ with volume ratio ≥ ½ implies regular. (1b) Theorem 3: let N(t) = sup_{Σ_t}(|k|+|∇log n|). If limsup (t\*−t)N(t) < ε₁, the solution extends past t\*. No volume hypothesis. (1c) Christodoulou–Klainerman: global stability of Minkowski space in weighted norms.

**What is open.** The same at the level of the critical norm ([Crit] 5.4, [Log] 0.7). A weaker and invariant version is proposed in Section 7.

**Remark on (1a).** The norm is subcritical. So a wave of high frequency ν with normalized curvature 1 violates (1a), although its critical norm is about ν^{−1/2} → 0. This remark is the source of the failure in Step 2, branch II.

---

## 4. Step 2: rescaled limits

**Setting.** (M,g) is a smooth asymptotically flat vacuum solution with a maximal foliation Σ_t, 0 ≤ t < t\*, lapse n → 1 at infinity, that breaks down at t\*. s = t\*−t, Λ(t) = sup_{Σ_t}|Rm|_T, with T the unit normal. Put **A = limsup s²Λ(t) ∈ [0,∞]**. A depends on the foliation, since the norm of curvature depends on the observer T.

**Local covers.** If |Rm| ≤ C and |k| ≤ C on a slice, its intrinsic curvature is ≤ C′. Then the exponential map pulls the metric back to a ball of fixed radius without collapse. All limits below are limits on such balls. So no volume hypothesis is needed.

### 4.1 Bounds by curvature
**Lemma 0 [PROVED; for k it is [And], Proposition 2.2, with a small change].** *There is a universal C₀ with N(t) ≤ C₀Λ(t)^{1/2}.*

*Proof.* Scale Λ = 1.
1. *k.* If the bound fails, there are slices with K = sup|k| → ∞. The supremum is attained, since k → 0 at infinity. Rescale by K at the maximum point. Then |k| ≤ 1 with equality at the center, |Rm| ≤ K⁻² → 0. By div k = 0 and curl k = H, k is bounded in W^{1,p}. So on a cover (g,k) converges in C^{1,β}×C^β. The limit is a piece of maximal slice in flat spacetime, smooth by ellipticity. There Δ|k|² = 2|∇k|²+2|k|⁴. At the interior maximum the left side is ≤ 0 and the right side is ≥ 2. Contradiction.
2. *Lapse.* Δn = |k|²n, n > 0, with bounded coefficients. The Harnack inequality and elliptic estimates give |∇log n| ≤ C. ∎

**Corollary (gap) [PROVED, given [Eps] Theorem 3].** *At a breakdown A ≥ c₀ := (ε₁/C₀)² > 0.* So A ∈ [c₀,∞]. **Branch I: A < ∞. Branch II: A = ∞.** This is exhaustive for the given foliation.

### 4.2 Branch I: the limit is not flat
> **Theorem 1 [PROVED, given [Eps] Theorem 3].** *Let A < ∞. Then there are t_j → t\* and x_j ∈ Σ_{t_j} such that the data (s_j⁻²g, s_j⁻¹k), on balls of fixed radius in local covers at x_j, converge in C^{1,β}×C^β to vacuum data (g_∞,k_∞) whose development is not flat.*

*Proof.* Curvature and, by Lemma 0, k and ∇log n are bounded after rescaling by s_j. So limits of the stated type exist along a subsequence of every sequence (x_j,t_j). The metrics converge weakly in W^{2,p}, so the limit satisfies the vacuum constraints. Suppose that all limits are flat.
1. *s·sup|k| → 0.* If not, choose t_j with s_j sup|k| → κ > 0 and x_j a maximum point. The limit is a maximal slice in flat spacetime, and |k_∞| has an interior maximum κ at the center. This contradicts Δ|k|² ≥ 2|k|⁴, as in Lemma 0.
2. *s·sup|∇log n| → 0.* If not, take x_j a maximum point and normalize n/n(x_j). By 1, the limit has k_∞ = 0, so it is a flat ball, and n_∞ > 0 is harmonic. Let w = |∇log n_∞|². With Δlog n_∞ = −w, the Bochner formula gives Δw+2⟨∇log n_∞,∇w⟩ = 2|∇²log n_∞|² ≥ (2/3)w². At the interior maximum w > 0 the left side is ≤ 0. Contradiction. (If the supremum is not attained, use points where it is attained up to 1/j.)
3. So sN(t) → 0. [Eps] Theorem 3 extends the solution past t\*. Contradiction. ∎

**Why this works.** Curvature converges only weakly. The test for nonflatness uses k and ∇log n, one derivative lower, and these converge strongly. The lower bound for them comes from the L² curvature theorem.

**Addition 1 (spacetime limit) [OUTLINE].** The rescaled data are bounded in H²×H¹ on unit balls. The local L² curvature theorem (Klainerman–Rodnianski–Szeftel; Czimek) gives a development of thickness c(A) > 0 to both sides.
**Addition 2 (ancient limit) [CONDITIONAL on (L)].** *(L): n ≥ c > 0 along the past of x_j, on scales from s_j to 1, and no collapse at scale s.* Then the limit exists on (−∞,0)×Σ_∞, with complete maximal slices and |Rm| ≤ A′/t². Without (L), the lapse can collapse at x_j. Then little proper time is left in the foliation, and x_j can be a regular region.
**Addition 3 (position) [OUTLINE; CONDITIONAL on no collapse].** For one past set P, use [Eps] 3.4 and a weighted maximum of |k|·dist(·,∂U_j). The nonflat limit then occurs within distance Rs_j of P, with R universal. It is not shown that it occurs inside P.

### 4.3 Branch II: what goes wrong
Let A = ∞. The standard selection gives points q_j with |Rm|_T(q_j) = Q_j, |Rm|_T ≤ 4Q_j on regions of size R_jQ_j^{−1/2}, R_j → ∞ ([And], Section 5, up to details). After rescaling by Q_j there is a limit: complete, eternal, foliated by maximal slices, |Rm| ≤ 4.

**Fact 1 [PROVED]: the limit can be flat although |Rm|(q_j) = 1.** Example of exact vacuum metrics: g_ν = −2dudv+cos(νu)(x²−y²)du²+dx²+dy², ν → ∞. In the frame of T = (∂_u+∂_v)/√2 at x = y = 0 the curvature has size |cos νu|, and nearby it is bounded. The metrics converge weakly to flat space, since a Rosen-type change of coordinates makes g_ν−η of size O(ν⁻²). In parabolic flows smoothing estimates exclude this. The Einstein equations have no smoothing.
*This is a counterexample to the compactness step, not an example of a singularity.*

> **Theorem 2 (exact form of the loss) [PROVED].** *Let t_j → t\* and rescale by Λ(t_j). (i) If limsup N(t_j)/Λ(t_j)^{1/2} > 0, then a nonflat limit exists, centered at points of Σ_{t_j}. (ii) If N(t_j)/Λ(t_j)^{1/2} → 0, then every limit on the slices Σ_{t_j} is time-symmetric (k_∞ = 0) with constant lapse. If this holds for all t → t\*, every spacetime limit at comparable curvature scale is flat.*

*Proof.* (i) is the proof of Theorem 1, steps 1 and 2, with s_j⁻² replaced by Λ(t_j). If all limits were flat, the maxima of |k| and of |∇log n| would both tend to 0. (ii) k and ∇log n converge in C^β to 0. A vacuum metric with k = 0 and constant n on a time interval is static with constant lapse, so Ric_Σ = 0 and it is flat. ∎

**So branch II has two parts.** With ρ(t) = N(t)/Λ(t)^{1/2} ∈ (0,C₀]:
- (IIa) limsup ρ > 0: a nonflat limit exists on a sequence of slices;
- (IIb) ρ → 0 and s²Λ → ∞: all limits are flat, and the whole curvature is in the defect. Near these points the solution is a field of linear waves of frequency far above Λ^{1/2}.

**First failing line of the bubbling scheme: the exclusion of (IIb).**

### 4.4 Attempt on (IIb)
1. *Energy.* 𝓔′ ≤ 3N𝓔 with N = o(Λ^{1/2}). So the curvature energy is almost constant on the time scale Λ^{−1/2}. Growth of sup|Rm| comes from focusing of linear waves. This is consistent, so there is no contradiction.
2. *Smaller scale.* Replace |Rm| by Σ_{i≤m}|∇^iRm|^{2/(i+2)}. The top derivative then has the same loss. For analytic data one can use the radius of analyticity. The loss then moves to derivatives of order → ∞. **No finite or infinite order of subcritical norms removes it.**
3. *Reason.* A wave with subcritical norm 1 and frequency ν → ∞ has critical norm → 0. It should be harmless, but only a critical perturbation theorem can prove this. So the exclusion of (IIb) needs a statement at the level of (T\*).
4. *Can it occur?* [Eps] Theorem 3 requires sN ≥ ε₁ at some times. This is compatible with (IIb). I have no example and no exclusion.

---

## 5. Step 3: extra structure of the limits

### 5.1 "Limits are self-similar, stationary, or Kasner" is false as stated
**Branch I [PROVED, given Ringström's theorems].** Take a Bianchi IX vacuum solution that is not of Taub type, toward its singularity. The variables normalized by tr k stay bounded, and tr k ≤ 3/s by the Raychaudhuri inequality. So the normalized curvature is bounded (branch I, for the constant mean curvature foliation). The limit set contains a nonflat Kasner point (gr-qc/9911115, Section 6). Near such a point one structure variable grows. So the solution leaves each small neighborhood of it, and the limit set also contains a point that is not Kasner. The rescaled limit there is a Bianchi II (Taub) solution. It moves from one Kasner state to a different one. So it has no continuous or discrete homothety that preserves its slices, and it is not stationary. ∎
*Scope:* compact slices. It refutes the general principle, not a version that assumes visibility.

**Branch II [PROVED, from Christodoulou–Klainerman].** Take a nonflat solution from their theorem and rescale it so that max|Rm| = 1. It is eternal and complete, has bounded curvature and a maximal foliation, and is not stationary (Anderson's theorem). So "eternal with bounded curvature implies stationary" is false. This was noted in [And].

### 5.2 What is monotone, and what is not

| quantity | monotone? | equality case |
|---|---|---|
| Hawking mass on cuts of cones | only on special families of cuts | not self-similarity |
| area density 𝒟 on the past cone: 𝒟/(−λ) with affine λ | yes, always ([VV] 1) | zero shear on the cone |
| t⁻³vol(Σ_t) (Fischer–Moncrief), t⁻¹vol(Σ_t) if R ≤ 0 (Lott) | yes, compact constant mean curvature slices | cone over a hyperbolic space; Kasner-type solutions |
| normalized Bel–Robinson energy \|t\|𝓔 | **no sign**: change = gain − loss − 1 | see 5.3 |
| any invariant of P∪N alone | cannot be strict: Kasner ([Ctr], Proposition 4) | includes Kasner |

In critical wave maps the scaling multiplier gives a flux with a sign. Here the same multiplier gives (5.1), and its gain term has no sign.

### 5.3 The general law behind the balance identity of [Ctr]
Let 𝓔 be the curvature energy of Σ_t (or of a region bounded by a past null boundary), 𝓖 the gain from strain, 𝓛 ≥ 0 the loss. For every smooth vacuum solution
 (5.1) d log(s𝓔)/d log(1/s) = s(𝓖−𝓛)/𝓔 − 1.
Self-similarity is one case where the right side has mean 0.

> **Proposition 3 [PROVED, from [Eps], global form of Theorem 1].** *At a breakdown of a maximal foliation with volume ratio ≥ ½ at scales ≤ 4s: liminf_{s→0} (1/log(1/s))∫₀^{t\*−s}(𝓖/𝓔)dt ≥ **1**. If also 𝓔 ≤ C/s, the limit exists and is 1.*

*Proof.* [Eps] gives s𝓔(t) ≥ cε₀² for all t near t\*. On complete slices 𝓛 = 0, so log 𝓔(t) = log 𝓔(0)+∫𝓖/𝓔. ∎
- So each vacuum breakdown obeys the balance "gain at least 1 per unit of log scale", in the mean. No self-similarity is assumed. The constant is the one of [Ctr], Corollary 1.
- It is an averaged identity and not a monotonicity. It does not force any structure of the limits.

---

## 6. Step 4 and Step 5: rigidity and conclusion

### 6.1 Branch II: the rigidity statement is false, and the scale is wrong
A nonflat eternal limit can be a Christodoulou–Klainerman solution. It has no trapped surface: it is null geodesically complete with a noncompact Cauchy surface, so Penrose's theorem excludes one. So a nonflat limit in branch II gives no contradiction with visibility.
The reason is simple. In branch II the distance from q_j to the singularity, in units of the bubble scale, tends to infinity. **The limit sees a wave that focuses and disperses, and it does not see the singular point.** A critical coercive energy would limit the number of such bubbles. By 2.2 the mass does not. So Step 5 fails in branch II even if Step 2 is repaired. A repair must follow the concentration up to the singularity and not only select points of large curvature.

### 6.2 Branch I: a gap near flat space
> **Theorem 4 [PROVED].** *(i) A smooth solution W of the linearized equations for the Weyl tensor on Minkowski space, t < 0, with |W| ≤ A/t², is zero. (ii) Let (M,g) be a smooth vacuum solution on t ∈ (−∞,0) with complete maximal slices, bounded lapse, |Rm|_T ≤ A/t², and limsup_{t→−∞} |t|·sup_{Σ_t}n(√(2/3)|k|+|∇log n|) < **1/3**. Then it is flat.*

*Proof.* (i) By conservation and the sign of the flux, the energy in a ball of radius ρ at t = −1 is at most the energy in the ball of radius ρ+|t| at time t. This is ≤ CA²(ρ+|t|)³/t⁴ → 0 for t → −∞. The same holds at every other time.
(ii) Let θ < 1/3 be larger than the limsup. The past of a ball B in Σ_{−1} meets Σ_t in a set of radius r(t), with r′ ≤ C+√(3/2)θr/|t|. Since √(3/2)θ < 1, r ≤ C|t|. The Gauss equation gives Ric_Σ ≥ −C/t², so the volume is ≤ C|t|³. By [Eps] (3.1) the energy in B is ≤ CA²t⁻⁴|t|³|t|^{3θ} → 0. So the data on Σ_{−1} are flat. The same holds on each slice. ∎

**Meaning.** The ancient limits of branch I are at a definite distance from flat space. A small gravitational wave that comes from infinite past cannot stay within the bound A/t². This replaces the missing energy quantum, in branch I only.

### 6.3 Branch I: which limits are trapped?
> **Lemma 5 [PROVED].** *Let a slice of a vacuum spacetime have scalar curvature R ≤ 0 and contraction tr k > 0 at a point. Then for every unit ν: tr k−k(ν,ν) ≥ −R/(4 tr k) ≥ 0. So a sphere S in the slice is trapped if its mean curvature satisfies |H_S| < min_S(−R)/(4 tr k).*

*Proof.* Let k₁,k₂,k₃ be the eigenvalues and σ = Σ_{i<j}k_ik_j. The Hamiltonian constraint gives σ = −R/2 ≥ 0. (k₁+k₂)(k₁+k₃) = k₁²+σ ≥ 0, and the same for the other pairs. The three pair sums have sum 2 tr k > 0, so all are ≥ 0. Each is at most 2 tr k. So each is ≥ σ/(2 tr k). The expansions of S are −(tr k−k(ν,ν))±H_S. ∎ (Random test and one Bianchi II transition: `check.py`.)

- *Use.* Lemma 5 concerns the gap named in [Ctr], Section 7: strain at least 1 does not give trapping of a sphere. In slices with negative scalar curvature, contraction acts in all pairs of directions. It does not cover maximal slices, where R = |k|² ≥ 0.
- *Check at flat space.* Hyperboloids collapsing to a point have tr k = 3/|t|, R = −6/t², tr k−k(ν,ν) = 2/|t|. Their spheres have H_S > 2/|t|. No sphere is trapped, as it must be.
- **Corollary [OUTLINE].** If a rescaled limit is nonflat Kasner or Bianchi II and the convergence holds on large balls, then trapped spheres enclose the center. For Kasner this is [VV], Proposition 3. For Bianchi II use the large rotational constant mean curvature spheres of the Heisenberg group, whose mean curvature tends to 0 (from memory, source not opened). So the oscillating limits of 5.1 are hidden.

**The missing statement of branch I.**
> **(R) [OPEN].** *Every nonflat ancient vacuum solution on (−∞,0) with complete maximal slices, |Rm| ≤ A/t², and an incomplete end at t = 0 contains an outer trapped enclosure of that end.*

*Consistency with [ST].* That report finds that strain at least 1 does not imply trapping, and that nonzero homothetic data on the past cone exist for which no section of the cone is outer trapped (its 0.9). It is open whether such data have a regular center and a smooth cone (its 0.10). So (R) cannot be proved from the balance law, and a positive answer to 0.10 with a visible vertex would be the natural counterexample to (R).

(R) contains the open question of [Ctr], Section 7 (visible self-similar vertices). A smooth nonflat self-similar visible vertex with these slices would refute it. (R) cannot follow from general principles: the analog with sigma-model matter is false (BOTH_CONES.md 0.1).

### 6.4 Step 5
**Proposition 6 [CONDITIONAL].** *Let P be a visible minimal past set of smooth asymptotically flat vacuum data, with a maximal foliation up to its end. Assume A < ∞, (L), no collapse, and that the limits of Theorem 1 can be taken at P with convergence on balls that contain the enclosure in (R). Then (R) gives a contradiction.*
*Proof.* Trapping is an open condition in C¹ of the metric and C⁰ of k. So the enclosure exists in M for large j and meets P. [Red], Proposition 3.2, forbids this for visible P. ∎

- *Covered:* A < ∞. *Not covered:* A = ∞; breakdown of the foliation without a singularity; collapse of lapse or volume; limits near P but outside P.
- *This would prove the absence of such singularities for every datum.* By 0.2(4) this may be false.

### 6.5 The version with genericity
By [Red], Theorem A, a failure of weak censorship gives an **open** set of bad data. So the rigidity statement is needed only for stable limits:
> **(R_s) [CONJECTURE].** *A nonflat ancient solution as in (R) that has no outer trapped enclosure admits a perturbation, regular in the interior, that grows relative to the scale and changes the outcome.*

This is weaker than (R) and is the form to aim at. Two gaps remain: transfer of a growing perturbation of the limit to a small perturbation of the data ([Loc], condition (3.6) and statement (E)), and nonunique limits at different scales.

---

## 7. An invariant small-data statement

**(Z) [CONJECTURE].** *There is a universal ε > 0: if a maximal asymptotically flat vacuum slice with volume ratio ≥ ½ at scales ≤ 1/𝓔 has **m·∫_Σ|Rm|² ≤ ε**, then its maximal foliation does not break down.*

**Why this form.**
1. It has no choice of scale, coordinates, or decomposition. Z = 0 only for flat space.
2. *Test.* For one side of the time-symmetric Schwarzschild slice, m𝓔 = **16π/5** for every mass (checked numerically). So black holes of small mass are not small in Z. This is the property that 2m/r at one scale does not have.
3. *It controls the strongest critical norm.* By interpolation between Ḣ¹ and Ḣ², Σ_ν ε_ν ≤ C Z^{1/4}, the X₁ norm of [Log]. For X₁ the logarithm of [Log], Theorem 1, is absent. [Log], Theorems 2 and 3, still show that the vacuum equations must be used at second order.
4. *It closes its own hypothesis.* The norms X₂ and X₁ at later times are not controlled by the data ([Log] 0.8). But m is conserved, and 𝓔 is the quantity in the estimate. So the bootstrap closes:

**Proposition 7 [CONDITIONAL].** *Assume (T_Z): if m𝓔 ≤ 2ε on [0,t] then 𝓔(t) ≤ (3/2)𝓔(0), with ε universal. Assume that the volume ratio stays ≥ ½ at scales c/𝓔(0). Then (Z) holds.*
*Proof.* Let [0,t₁) be the maximal interval with m𝓔 ≤ 2ε. On it m𝓔 ≤ (3/2)ε. By the global form of [Eps], Theorem 1, the solution extends by a time ≥ c/𝓔(0) from each slice. So the foliation continues, and by continuity t₁ is not finite. ∎

**Attempt at (T_Z), and first failing line.** 𝓔′ = −3∫nk^{ab}Q_{ab00}+(lapse term). At first order in the field the time integral is a boundary term bounded by C Z^{1/4}𝓔, uniformly in time ([Log], Theorem 1 with X₁ in place of X_∞). At second order this is known only for the frequency shift of rays (THIRD_ORDER.md, Theorem A) and for two frequencies ([Log], Theorem 4). **First failing line: the exact quadratic remainder ∫∫k·k·Rm·Rm on a background with only X₁ control, with the vacuum equation used for the high-frequency part.** This is (T\*) of [Crit] with a stronger hypothesis. It is easier in three points: ℓ¹ summation, the hypothesis is one number, and that number is propagated.

**What (Z) would give.** It would complete Step 1 at the critical level for asymptotically flat data. A local version is necessary for (IIb). By itself (Z) proves no case of censorship.

---

## 8. Strong censorship: the corresponding chain

Let M̃ be an extension of class "continuous metric, connection in L²_loc", p a boundary point, r_j → 0.

| step | content | status |
|---|---|---|
| S0 | functional: r∫_{B_r}\|Rm\|², or the tidal integral ℐ along geodesics | [Den] |
| S1 | small implies interior point: at a spacelike contact a lower bound of normalized curvature holds at almost every point | FULL_SCC_REDUCTION.md, Theorem 4; [Den] Section 3 |
| S2 | rescaled limit at p | exists and is **flat**: r_j⁻²g̃ → constant metric in C⁰ by continuity |
| S3, S4 | a nonflat limit contradicts the extension | Proposition 8 |
| S5 | what remains: flat limits with a curvature defect, in the extension frame | OPEN |

**Proposition 8 [OUTLINE].** *Let a nonflat limit as in Theorem 1 occur at points x_j → p ∈ ∂M in an extension with continuous metric, at scales s_j, with normals T_j of boost ν_j relative to a fixed frame of the extension. If ν_j²ω(Cν_js_j) → 0, where ω is the modulus of continuity of g̃ at p, this is impossible.*
*Proof.* In the boosted frame the rescaled metric differs from a constant metric by ≤ Cν_j²ω(Cν_js_j) → 0 in C⁰. So the time separation functions converge to that of Minkowski space. The other limit is C^{1,β}, with the same time separation. So it is isometric to a flat metric. ∎ With bounded boosts there is no extra condition.

**Do the same limit objects appear?**
- Branch I limits (nonflat) *prevent* an extension at that point, for bounded boosts. They are good for strong censorship and are the obstacle for weak censorship.
- An extension produces flat limits with a defect. This is the same mechanism as (IIb) and Fact 1. **So excluding or describing loss of curvature to infinite frequency is the common problem of both chains.**
- At null boundaries (Kerr type) boosts are unbounded and Proposition 8 gives nothing. There the mechanism is blueshift, and genericity is essential: Kerr itself has a smooth extension. So a chain without genericity is **false** for strong censorship.

---

## 9. Final assessment

1. **Is the chain a route to both conjectures?** Not as one argument for every datum. For strong censorship the version without genericity is false (Kerr). For weak censorship it is probably too strong. With genericity it is a program with two open statements: (R_s) in branch I, and a critical theory in branch II.
2. **The objection to casework.** The dichotomy on A is complete and is not a list of types. The objection returns in (R): it is a classification of ancient solutions. A uniform argument there needs a monotone quantity that uses visibility. None is known.
3. **Most valuable next theorem.** **(Z)**, through its first open part: the second-order energy estimate (T_Z) for X₁ backgrounds. It is one estimate, invariant, valid without a list of cases, and testable. It addresses the first failing step (branch II) that blocks both conjectures. For branch I the next target is (R_s) for self-similar limits.

## 10. Points for a second reader
1. Theorem 1 depends on [Eps] Theorem 3, whose volume step (Proposition 4 there) is marked for checking.
2. Lemma 0 and Theorem 1: convergence on covers; the maximum principle for limits of class C^{1,β} (the limits are smooth, since their ambient curvature is 0).
3. Theorem 2 (ii): "comparable curvature scale" means Λ(t) ≤ CΛ(t_j) on the rescaled time interval, with the lapse normalized at the center.
4. 5.1: gr-qc/9911115 was read in part. The step from the nonflat Kasner limit point to a non-Kasner limit point is my argument.
5. Theorem 4 (ii): energy inequality on the past of a ball, with Lipschitz null boundary. The limits of Theorem 1 have only bounded curvature. For them approximation by smooth solutions is necessary.
6. Proposition 3: the lower bound for 𝓔 uses ∫|∇k|² ≤ C𝓔, as in [Eps].
7. Section 7, item 3: the interpolation uses that m controls the Ḣ¹ norm of the data. Near flat space this is standard. For small Z alone it is part of the conjecture.
