# Second-order frequency shift in vacuum: the test proposed in LOG_ENERGY.md 7.5 (2026-12-30)

One author, no second reader. Scripts and logs in `second_order/`. Notation of LOG_ENERGY.md: ε_ν = ν^{3/2}‖P_νh‖_{L²}, X_p = ℓ^p sum over dyadic ν, ω = −p(T) = frequency along a null ray.
Levels: **PROVED**; **EXACT COMPUTATION** (symbolic algebra); **PROVED, OUTLINE**; **NUMERICAL**; **CONJECTURE**.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | Cylindrical (Einstein–Rosen) vacuum: on radial rays log ω changes by exactly [ψ−γ], on the axis by exactly −[ψ]. The second-order part is the C-energy that crosses the ray, between 0 and Σε_ν². No power. | PROVED |
| 0.2 | This class cannot decide the test alone: it does not contain the configuration that caused exp(cε²ν^{1/2}) | Section 2.4 |
| 0.3 | **Main formula.** Vacuum without symmetry, two waves, any ray of Minkowski space: the coefficient of the resonant second-order shift is a Poisson kernel, (3.2). Different helicities give 0. | EXACT COMPUTATION (rational identity); the second-order solution also checked by the full Ricci tensor |
| 0.4 | Hence the resonant part is ≤ CΣε_ν², also for comparable frequencies. The metric η+h₁ without the second-order vacuum correction has instead a coefficient that grows like ν, and the loss ν^{1/2} | bound for vacuum: PROVED from 0.3; growth of the model: NUMERICAL, agrees with Theorem 2 of LOG_ENERGY |
| 0.5 | Polarized axisymmetric waves, ray on the axis: coefficient −(i/2)D·min(p₁₊,p₂₊)/max(p₁₊,p₂₊) (sign reversed if p₁₊ > p₂₊) | from 0.3 |
| 0.6 | The complete second-order kernel (resonant and not resonant) is uniformly bounded over 8 decades, and for ν ≫ μ there is a gain of about (μ/ν)^{1/4} after subtraction of a boundary term | NUMERICAL |
| 0.7 | **Conclusion: the test supports (T\*) and (5.1). No power loss exists at second order in vacuum, with or without symmetry.** | at the levels above |

**Implication.** The danger found in LOG_ENERGY Theorem 2 is an effect of a background that is not vacuum. The vacuum equations cancel it exactly at second order.
**Verdict: good for the campaign, but limited.** It removes the known candidate for a counterexample. It does not prove (T\*), because third and higher orders are not treated. No case of censorship is proved.

## 1. Prior work

- *Searched:* web (7 queries, two of them naming Hexagon, Physics Commons, Zenodo, GitHub), arXiv API (6 queries, all empty, probably a query-format failure, so no evidence), Zenodo API (2), GitHub API (1; two unrelated small repositories). Read: abstracts and search extracts only. Absence is weak evidence. I make no novelty claim.
- Berger–Chruściel–Moncrief gr-qc/9404005: asymptotically flat G₂ vacuum, strong censorship in the cylindrical class through wave maps (Christodoulou–Tahvildar-Zadeh). Ashtekar–Bičák–Schmidt gr-qc/9608042: asymptotics of Einstein–Rosen waves. The C-energy is due to Thorne.
- Andersson–Gudapati–Szeftel 1501.00616; Gudapati 1311.4495, 2204.01157: critical 2+1 Einstein–wave map system, for vacuum with a **translational** Killing field and an equivariant ansatz. This is not the axisymmetric class.
- Global regularity of polarized cylindrical waves is trivial, since ψ is a free wave. Section 2 is a statement on sizes, not on regularity.
- Misyura 2505.01878 (second-order effects on test particles); Pusateri–Shatah 1109.5662 (space-time resonances: the method of Section 3); Lindblad–Rodnianski weak null condition. I found no statement of (3.2).

## 2. The exact class: Einstein–Rosen waves

**2.1 Which class is linear.** g = e^{2(γ−ψ)}(−dt²+dr²) + e^{2ψ}dz² + r²e^{−2ψ}dφ². Vacuum is equivalent to
 (2.1) ψ_tt = ψ_rr + ψ_r/r, γ_r = r(ψ_t²+ψ_r²), γ_t = 2rψ_tψ_r, γ(t,0) = 0.
So ψ is an exact free wave and γ is a quadrature. This holds for two commuting orthogonal Killing fields. With only the axial Killing field, log|∂_φ| is harmonic for an unknown 2+1 metric ĝ with Ric(ĝ) ~ dψ⊗dψ. That system is **not** linear.

**2.2 Norm.** For ψ = ∫a(ρ)J₀(ρr)e^{−iρt}ρdρ, the C-energy is E = γ(t,∞) = Σ_νE_ν with orthogonal dyadic parts. Put ε_ν² := E_ν. This is the scale-invariant (Ḣ¹×L²) norm in two dimensions, and |P_νψ| ≤ Cε_ν. It is a weaker norm than the 3-dimensional norm ε_ν on balls of radius ≥ 1/ν. So the bounds below are stronger statements.

**2.3 Proposition 1 [PROVED].** Observers T ∥ ∂_t.
- (i) Radial null rays are exactly t ± r = const, and log ω changes by [ψ−γ].
- (ii) On the axis, along z: log ω changes by −[ψ]. There is no second-order term.
- (iii) In (i) the second-order part is −[γ], with |[γ]| ≤ E = Σε_ν². On an ingoing ray dγ/dt = −r(ψ_t−ψ_r)² ≤ 0: a **blueshift**. On an outgoing ray dγ/dt = r(ψ_t+ψ_r)² ≥ 0: a redshift.
*Proof.* (i) t−r and t+r solve the eikonal equation, so p = −d(t∓r), and T = e^{−(γ−ψ)}∂_t. (ii) r = 0 is totally geodesic with metric −e^{−2ψ}dt²+e^{2ψ}dz², since γ = 0, and p_z is conserved: ω = e^{−ψ}|p_z|. (iii) (2.1). ∎

So |Δlog ω| ≤ CΣε_ν + Σε_ν². For N scales of size ε this is Cε·log + ε²·log. The bound Σε_ν² is sharp: an ingoing ray that crosses the whole wave gains exactly E.

**General rays** (p_z, p_φ conserved): p_t² = p_r²+V, V = p_z²e^{2γ−4ψ}+p_φ²e^{2γ}/r². With v = p_r/|p_t|,
 (2.2) d log|p_t|/dt = (1−v²)·½∂_t log V.
The coefficient 1−v² = V/p_t² vanishes only if the ray is parallel to the cone on which ψ moves, and it has a sign. This is step 2 of Theorem 4 of LOG_ENERGY.md, here for the exact metric at all frequencies. With q_± = |p_t|±p_r, u = t−r, w = t+r: d log q₊ = ∂_u log V du, d log q₋ = ∂_w log V dw. (Exact.) For p_z = 0 the function ψ enters V only through γ. For general rays the bound |Δlog ω| ≤ C sup|ψ| + CE is only [NUMERICAL], Section 4.1.

**2.4 Why this class is not decisive.** The growth in LOG_ENERGY 4.1 needs waves of frequency ν inside an angle ν^{−1/2} of the ray, and a ray that leaves the cone on which these waves move. Here all waves have exact cones t±r = const for the full metric, so the second condition fails identically. In addition the symmetry spreads the waves over all azimuths. The cancellation is complete but automatic.

## 3. General vacuum at second order, without symmetry

**3.1 Set-up.** g = η+h₁+h₂. h₁ = sum of plane waves A e^{ip·x}, A transverse, trace-free, A(T,·) = 0. For a pair (p₁,A₁),(p₂,A₂):
 h₂ = −2Ric⁽²⁾[A₁,A₂]/(k·k), k = p₁+p₂, harmonic gauge; Ric⁽²⁾ = the quadratic part of the Ricci tensor.
Ray x = Ls, L = (1,0,0,1). The second-order rate of log ω is
 (3.1) −{½∂_th₂(L,L) + ½x₁·∂∂_th₁(L,L) + ∂_th₁(L,ẋ₁)}, x₁ = the first-order displacement of the ray.
The second term is the one that grows in LOG_ENERGY Theorem 2.
*Check:* the Ricci tensor of the full nonlinear metric, 60 digits: its part linear in h₁⁽²⁾, divided by (amplitude)², is 2.3·10⁻², 2.3·10⁻³, 2.3·10⁻⁴ at amplitudes 10⁻², 10⁻³, 10⁻⁴. So h₂ is correct (`kernel.py`).

**3.2 Resonance.** Put p₊ = ρ(1+cosθ), D = ρ(1−cosθ), θ = the angle to the ray, ρ = frequency. Along the ray a wave has the phase e^{−iDs}. Products of a wave with a conjugate wave accumulate only at D₁ = D₂. Boosts along the ray and dilations leave only κ = p₂₊/p₁₊ and the azimuth difference φ.

**Theorem 2 [EXACT COMPUTATION, `sym.py`].** At D₁ = D₂ = D the coefficient of A₁Ā₂ in (3.1) is 0 if the helicities differ. For equal helicities ±, frames e_θ, e_φ,
 (3.2) **C = −iD e^{∓2iφ}(1−κ^{−1})/|1−κ^{−1/2}e^{iφ}|² = −iD e^{∓2iφ}·sgn(log κ)·Σ_m e^{−|m||log κ|/2}e^{imφ}.**
In terms of the transverse momenta q₁, q₂: C = −iD(|q₂|²−|q₁|²)/|q₂−q₁|² up to the phase. (The program does the case κ > 1 and κ < 1 as one rational function; the difference from (3.2) simplifies to 0. The reduction to D = p₁₊ = 1 uses the boost covariance of the rate. This covariance holds because the ray and T stay in the t–z plane at the order considered; it was also checked numerically.)

**Corollary [PROVED].** The resonant quadratic form satisfies |B_res| ≤ CΣ_νε_ν².
*Proof.* d³ξ = ½ρ dp₊dDdφ. Put b = ρ²a, so Σε_ν² ~ ∫|b|²dp₊dDdφ, and b = β p₊^{−1/2}, x = log(p₊/D). For fixed D the kernel in x is C·sinθ₁sinθ₂/D times a constant, with sinθ = 1/cosh(x/2). In φ, convolution with the Poisson kernel has norm 1 (normalized measure), and the phases e^{∓2iφ_j} are unitary. In x the Hilbert–Schmidt norm is ≤ ∫cosh^{−2}(x/2)dx = 4. ∎
A coefficient |C| ≲ Dκ^{1/2} would be the limit case. Vacuum has O(1) at fixed φ; the metric η+h₁ has ~κ/4.

**3.3 Polarized axisymmetric class, ray on the axis.** The azimuthal mean of (3.2) with polarizations e_θe_θ−e_φe_φ takes the term |m| = 2:
 (3.3) C̄ = −(i/2)Dκ^{−1} for κ > 1.

| κ | 1.5 | 4 | 16 | 64 | 1024 | 65536 |
|---|---|---|---|---|---|---|
| vacuum, iC̄/D | 0.3333 | 0.1250 | 0.03125 | 0.0078 | 0.00049 | 7.6·10⁻⁶ |
| η+h₁ only, −iC̄/D | 0.195 | 1.080 | 4.360 | 16.46 | 256.5 | 16384 |

**This is the cancellation asked for in the task**: the term ~κ/4 from the displaced ray is cancelled by h₂, that is by the motion of the high wave on the cones of η+h₁. The remainder is of order 1/κ. For comparable frequencies, κ ~ 1, the coefficient is bounded by D/2.

**3.4 The kernel off resonance [NUMERICAL].** All D₁, D₂, signs, polarizations and azimuths. Gauge h(T,·) = 0 to second order, so the observers are geodesic. Weights sinθ₁sinθ₂ = the critical norm on dyadic boxes.
- The raw kernel of log ω grows like ν/μ when ν ≫ μ. This is only a phase: wave 2 is evaluated at the displaced ray and with the first-order corrected eikonal phase. It changes the phase of Φh_ν, not its size. Such terms are explicit and were subtracted.
- After this, 4·10⁵ random samples (two seeds), ranges of 2, 4, 8 decades: the maximum of weight × kernel × (distance factors to D₁±D₂ = 0, ρ₁±ρ₂ = 0, p₁ ∥ p₂) is 0.62, 0.61, 0.57. It does not grow with the range (`boxes.py`).
- At coincidence p₁ → p₂ the kernel grows like dist^{−2} (constant over 10⁻¹ to 10⁻⁴; median 1.5). This is integrable in 3 dimensions (`coincide.py`).
- These weights alone give (Σε_ν)². For ν ≫ μ, subtract also the boundary term B[h_ν(t),γ(t)] = the first-order formula Φ evaluated on the **actual** high wave and the actual ray at time t. The remainder decays (`residual.py`, `mpcheck.py`, 50 digits):

| ν/μ | 10² | 10⁴ | 10⁶ | 10⁸ | 10¹⁰ | 10¹² |
|---|---|---|---|---|---|---|
| maximum over 1500 samples | 0.70 | 0.25 | 0.072 | 0.022 | 0.0073 | 0.0019 |

 The rate is about (μ/ν)^{1/4}. This is the gain that LOG_ENERGY 5.3 asked for. (The double-precision run is unreliable at ν/μ = 10⁸ and has undefined values at ν = μ, where ρ₁ = ρ₂ exactly; use the 50-digit table.)
- Therefore the second-order form supported by the data is
 (3.4) log ω|_{t₀}^{t} = [B(h(t),γ(t))]_{t₀}^{t} + R, |B| ≤ CΣε_ν, |R| ≤ CΣ_{μ≤ν}(μ/ν)^{c}ε_με_ν ≤ C′Σε_ν², c ≈ 1/4.
 The step from dyadic-box bounds to the operator bound for R is not written.

## 4. Numerical examples

**4.1 Multi-scale exact vacuum** (`einstein_rosen.py`). ψ = ε Re Σ_{j<N}e^{iα_j}a_j((a_j+it)²+r²)^{−1/2}, a_j = 2^{−j}, ε = 0.05. Exact null rays, −4 ≤ t ≤ 4, 60 rays per N: impact parameters down to 2^{−N−1}, axial velocities up to 1−10^{−6}, phases zero or random. S₂ = the part of Δlog ω even in ψ. Tolerances 10⁻¹⁰, and 10⁻⁷ on a sample.

| N | E/ε² (equal phases) | max S₂/E | max odd part/sup\|ψ\| | difference of the two tolerances |
|---|---|---|---|---|
| 1 | 0.25 | 1.88 | 1.07 | 5·10⁻⁹ |
| 2 | 0.94 | 1.39 | 0.92 | 2·10⁻⁹ |
| 4 | 3.17 | 0.92 | 0.89 | 4·10⁻⁹ |
| 8 | 8.71 | 0.53 | 0.88 | 6·10⁻⁸ |
| 12 | 14.47 | 0.40 | 0.67 | 1·10⁻⁷ |

E grows linearly in N, and S₂ ≤ 1.9E. No power. (γ along the ray agrees with the spatial quadrature to 2·10⁻¹¹.)

**4.2 Axis, polarized axisymmetric, frequencies 1 and ν** (`axis_example.py`). Both waves have critical size 1 and D ∈ [½,3/2], the resonant configuration of Theorem 2 of LOG_ENERGY. Second-order change of log|p_t| on 0 ≤ t ≤ T, best relative phase; Gauss grids with 3 and 5 nodes per variable. The product of the first-order terms is omitted (it is bounded).

| ν | vacuum, T = 1 (3 / 5 nodes) | η+h₁, T = 1 | vacuum, T = 8 | η+h₁, T = 8 |
|---|---|---|---|---|
| 4 | 3.72 / 3.83 | 2.14 | 3.34 | 2.88 |
| 16 | 1.569 / 1.569 | 1.62 | 1.48 | 4.58 |
| 64 | 0.794 / 0.794 | 4.96 | 0.760 | 10.2 |
| 256 | 0.399 / 0.399 | 10.9 | 0.384 | 21.0 |
| 1024 | 0.200 / 0.200 | 22.3 | 0.192 | 42.3 |
| 4096 | 0.1000 / 0.1000 | 44.9 | 0.0962 | 84.8 |

Vacuum decays like ν^{−1/2}. The metric η+h₁ grows like ν^{1/2}, the rate of Theorem 2.

**4.3 Norm of the resonant form on the axis** (`opnorm.py`), p₊ in [e^{−X},e^X]. Vacuum: 0.366 for X = 6, 12, 18 (400 and 800 points). For the worst azimuthal mode m = 0: 2.546. The metric η+h₁: 3.1, 15.6, 72 for X = 3, 6, 9 (48 points; 3.2, 16.6, 79 with 24).

## 5. What follows

**5.1 The conjectured estimate.** The test **supports** (T\*), (5.1), and (5.2) of LOG_ENERGY.md.
- Cylindrical vacuum: exact for radial and axial rays; numerical for the others.
- Vacuum without symmetry: at second order. The resonant part is proved. The rest is numerical.
- "Second-order terms of comparable frequencies sum to at most CΣε_ν²" was the open requirement of LOG_ENERGY 5.3. At second order it holds in the sense of the Corollary and of (3.4).
- The second-order term is not zero, and in the cylindrical class it is a blueshift equal to the crossing energy. With X_∞ ≤ ε and N scales it is ε²N. So a loss s^{−Cε²} at second order is real, inside the permitted loss s^{−Cε}.

**5.2 Extension criterion.** Still conditional. The implication "critical norm small at all later times ⇒ regularity" needs (5.1) for exact solutions, for curvature and not only for packets, and the volume bound. This report removes one possible refutation.

**5.3 Statement S1.** No change of its logical status. (5.1) does not imply (6.1) of S1_SCRI.md, since small energy does not give small critical norm (LOG_ENERGY 6.3). What remains useful is the conditional dichotomy there. For S2 the sign in Proposition 1(iii) gives an exact class in which the second-order part Σε_ν² **is** the blueshift. In general, (3.2) is odd under exchange of the two waves, so it has no sign there.

**5.4 First unproved line, no symmetry.** Formula (3.4) for exact solutions:
 (5.1′) [CONJECTURE] *for smooth vacuum metrics with X_∞ ≤ ε on the region, log ω|_{t₀}^{t} = [B(h(t),γ(t))]_{t₀}^{t} + R with |R| ≤ CΣ_{μ≤ν≤N}(μ/ν)^cε_με_ν.*
In the order of a proof the first missing steps are:
1. the operator bound for the non-resonant kernel of 3.4 (a finite calculation; not a conceptual obstacle);
2. **the third order**: after subtraction of B on the actual solution, the trilinear kernel must be bounded uniformly in the three frequencies, with a gain for each separated pair. New here: secular focusing of the ray congruence, and k·k = 0 for three waves that are not all parallel. This is the first line where I have no computation;
3. a bound C^n for order n, or a direct argument with exact cones for g_{<ν}. Existence of these cones at critical regularity is open.

## 6. Points for a second reader
- (3.2) concerns a straight ray of Minkowski space. An initial change of direction of the ray by O(ε) changes only which straight ray is used, and the bounds are uniform in it.
- h₂ is the driven solution. A free second-order wave may be added. Its effect is a boundary term of size ≤ C times its own critical norm. This norm is not estimated here.
- 0.6 is sampling, not a proof. The maximum over samples is a lower bound for the supremum.
- The frequency shift is the energy change of Weyl packets of very high frequency (LOG_ENERGY 2.3). Weyl fields at finite frequency are not treated at second order.
- The ε of Section 2 (C-energy) is not the 3-dimensional ε on unit balls.

**Plain meaning.** Two weak gravitational waves act together on a light ray. In a metric that is only approximately vacuum, the common action can become large for short waves. In true vacuum, Einstein's equations cancel this large part exactly at this order. What is left is at most the sum of the wave strengths squared. The same must still be shown when three or more waves act together.
