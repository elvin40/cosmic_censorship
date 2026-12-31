# No null dust in rescaled limits before a first singular point (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Script and logs: `nodust/`. No other file was changed.
Labels: PROVED (all steps here, from the listed inputs), CITED, CONDITIONAL, FORMAL, NUMERICAL, FAILS, OPEN.
Notation as in NOLIMIT.md: O = first singular point, V = label of its past cone C, λ = ∂_vr, ν = −∂_ur, μ = 2m/r, a = μ/(1−μ), θ = r∂_rφ, ζ = −r∂_uφ/ν, σ = log(r/r_C). F(v), G(u) = the ingoing and outgoing dust measures in NOLIMIT.md (3.6).

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Theorem 1.** On and inside the past cone of a first singular point, no rescaled limit contains null dust. F = 0 and G = 0, in every window, for every sequence of late times. The convergence of rφ_v and rφ_u is strong in L²_loc on r > 0. The limit solves the Einstein–scalar field equations exactly. | PROVED (Section 3). Inputs: NOLIMIT.md 3.1 to 3.4, the 1991 criterion |
| 1.2 | **Theorem 2.** The same holds for every sequence of regular solutions on triangles with a regular center, scaled to outer radius 1. No singular point, late time, or smallness is needed. | PROVED (3.6), same inputs |
| 1.3 | Smoothness is **not** the reason. The proof uses only a regular center, no trapped sphere, and 1−μ ≥ g_*. It applies to absolutely continuous data also. | PROVED, if the inputs are used in that class |
| 1.4 | **Reason.** A dust stream has a constant density along its rays. At the center its energy density is multiplied by λ^{−2}. The stream makes λ → 0 there. Then the mass in a ball exceeds r/2, which is impossible. | PROVED (3.4) |
| 1.5 | No condition on the blueshift is used: neither (H3), nor "K_c nondecreasing", nor a bound on K_c − γ. | PROVED |
| 1.6 | There is a universal modulus of continuity in L² for θ and ζ at late times (4.2). So arbitrarily fast oscillation of the cone data is excluded. | PROVED |
| 1.7 | Data of wave number n and fixed energy density F always collapse, or lose regularity, if n is large. Leading law for the largest regular density: 1/(2F*) = log n + lower order. | First part PROVED (4.4). Law FORMAL. NUMERICAL test: F* falls from 0.21 to 0.042 for n = 12.5 to 3200 |
| 1.8 | Not excluded: ingoing dust **outside** the past cone (v > V), and concentration of derivatives of the field at the center at scales r_n → 0. | OPEN / FORMAL example (5.3) |

1.9 **Plain meaning.** Very fine waves carry energy that a limit does not see. This lost energy acts like light-like dust. We show that no energy is lost in this way. Fine waves that go into the center are strengthened by gravity at each smaller scale. If they carry a fixed amount of energy, they make a trapped sphere or a singularity before they turn around. Before the first singular point this has not happened, so such waves are absent.

1.10 **What this does not do.** It does not close weak censorship. It removes one type of loss of compactness.

## 2. Task 1: what was known, and what remained

| source | direction | windows and hypotheses | place |
|---|---|---|---|
| An–Chen–He [2612.33501](https://arxiv.org/abs/2612.33501), Lemma 4.6 and Proposition 4.7, counted in the TeX file (`disp:flux-convergence`, `disp:limit`); Section 4 read line by line, proofs included | both, strong L²_loc | Triangles of size T_n → ∞ in units of the mass scale, 0 ≤ m ≤ M*, 1−μ ≥ g. **Selected** windows: the time u_n is chosen by averaging, so that the incoming data on u = −3T_n and the flux on the outer ray tend to 0 in L² on length √T_n. Strong convergence then follows from the integral formulas: the only terms that could oscillate are these two data terms | compact sets in r > 0 |
| MINIMAL.md 4.1.2 | ingoing | (H3) with uniform constants | r > 0, σ ≤ 0 |
| REFLECT.md Proposition 3 | ingoing | K_c nondecreasing, and K_c ≤ γ + Q once in each window | rays that reach the center |
| DRIFT.md Theorem 1 | none in the collar | times with bounded D_c | near C |
| Huneau–Luk [2404.07659](https://arxiv.org/abs/2404.07659), Problem 8.13 | – | lists the high-frequency limits of the Einstein–scalar field system as open. For double null foliations away from a center they expect the vacuum method to work "with exactly the same proof" | r > 0, no center |
| **Moschidis [1704.08685](https://arxiv.org/abs/1704.08685), Proposition 1 and its Appendix** (statements read now) | ingoing, then both | Einstein–null dust with smooth data, purely ingoing: beyond the first point where the dust reaches the axis, the solution is C⁰ inextendible as a solution of the system | **center** |

- 2.1 **The result of Moschidis is the nearest one to our Theorem 1, and it was not in PRIOR_WORK_5.md.** It says that dust cannot pass a regular center. He assumes for the extension a continuous metric with Ω² > 0 at the axis. A weak limit does not come with this property, since λ can tend to 0 at the center. Our proof does not assume it, admits both streams together with a scalar field, and treats measure densities. The mechanism is the same.
- 2.2 *Static dust.* Gergely [gr-qc/9809024](https://arxiv.org/abs/gr-qc/9809024), [gr-qc/9811054](https://arxiv.org/abs/gr-qc/9811054) [search summaries]: two static streams have a singular axis with negative mass near it. This agrees with 1.4: with m ≥ 0 up to the center there is no such state.
- 2.3 *What remained before this file:* all windows without small flux; ingoing dust without a blueshift condition; all outgoing dust.
- 2.4 *Draft of 2026-10-30:* I did not have a copy. PRIOR_WORK_5.md quotes a balance identity and an observation estimate. I do not know if it contains a statement like Theorem 2.
- 2.5 *Search.* Four web searches and four arXiv queries now, after those in PRIOR_WORK_5.md. I found no weak-limit theorem for this system that includes the center. I claim no novelty. The proof is short, so experts can know it.

## 3. Task 2: the theorem

### 3.1 Setting

Let (u,v) be the limit of NOLIMIT.md 3.4 (Theorem 2′). Fix an outgoing cone u = u_*. Choose the labels as follows.
- Ingoing rays: v = r on the cone u_*. So λ(u_*,v) = 1, 0 < v ≤ R.
- Outgoing cones: u = −r on C. So ν(u,R) = 1, u_* ≤ u < 0. C is the ray v = R.

Let D be the set of points with u ≥ u_*, v ≤ R, r > 0. For each v let [u_*,T(v)) be the u-section of D, T(v) ≤ 0. For each u let (c(u),R] be the v-section. The following facts hold.
- (F1) r is continuous on D. r → 0 as u ↑ T(v), and r → 0 as v ↓ c(u). *Proof.* On each cone the limit is defined for all σ in (−∞,0]. A ray leaves each compact set σ ≥ −L at T(v), or T(v) = 0 and r ≤ r_C → 0.
 So T(v) = 0 is included: a ray that never reaches the center before O in the limit.
- (F2) λ, ν are positive and continuous. ∂_u log λ = −aν/r = a∂_u log r, and ∂_v log ν = aλ/r = a∂_v log r, a ≥ μ ≥ 0. So λ is nonincreasing in u, ν is nondecreasing in v, and **λ ≤ 1, ν ≤ 1**.
- (F3) 0 ≤ m ≤ r/2, and 1−μ ≥ g = g_*.
- (F4) ∂_vm ≥ ½gλ^{−1}F, and −∂_um ≥ ½gν^{−1}G, where F = F(dv) and G = G(du) are measures that do not depend on the other variable.
 (NOLIMIT.md (3.6). I checked the derivation again: (rφ_v)_u = −λφ_u; ∂_u(rφ_v)² = −2rλφ_uφ_v; φ_uφ_v = ½(φ²)_uv − φφ_uv is continuous under this convergence. The products are bounded in L¹ on compact sets.)

The facts are symmetric under (u,v) → (−v,−u), which exchanges λ with ν, F with G, and T with c. **So a proof for F is also a proof for G.**

### 3.2 Lemma 1: bounded density [PROVED]

For v₁ < v₂: F((v₁,v₂]) ≤ g^{−1}·lim_{u↑T(v₁)}r(u,v₂) ≤ g^{−1}(v₂−v₁).
*Proof.* For u < T(v₁), (F4), (F3), and λ ≤ 1 give ½gF((v₁,v₂]) ≤ m(u,v₂) ≤ ½r(u,v₂), and r(u,v₂) ≤ r(u,v₁) + v₂ − v₁. Let u ↑ T(v₁). ∎
- So F = f dv with 0 ≤ f ≤ 1/g. No atom and no singular part exists. **Energy cannot concentrate on one ray.**
- If T(v₁) = T(v₂), then r(u,v₂) → 0, so F((v₁,v₂]) = 0. This covers all rays that reach the center at the same limit time, and all rays that arrive only at O.

### 3.3 Lemma 2: dust forces infinite blueshift [PROVED]

Suppose f is not 0 almost everywhere. By Lebesgue's theorem there are c₀, h₀ > 0 and a set E of positive measure with f ≥ c₀ on E and ∫_{v−h}^vf ≥ c₀h for v in E, 0 < h ≤ h₀. Let v₀ in E be a point of density of E. Then there are r₁ > 0, h₂ > 0, and u₁ < T(v₀) such that for v in E∩[v₀−h₂,v₀] and u₁ ≤ u < T(v)
 (3.1) λ(u,v) ≤ (r(u,v)/r₁)^k, k = gc₀.
*Proof.*
- By 3.2, T(v₀−h₀) < T(v₀), since the integral of f between them is positive. Choose u₁ strictly between them. r(u₁,v₀) > 0 and D is relatively open, so for small h₂ ≤ h₀ all v in [v₀−h₂,v₀] satisfy r(u₁,v) ≥ r₁ := r(u₁,v₀−h₂) > 0, and so T(v) > u₁.
- For u ≥ u₁, c(u) ≥ v₀−h₀ ≥ v−h₀. So with h = v−c(u) ≤ h₀: m(u,v) ≥ ½g∫_{v−h}^vfλ^{−1} ≥ ½gc₀h, and r(u,v) = ∫_{c(u)}^vλ ≤ h. So μ(u,v) ≥ gc₀ = k.
- By (F2), ∂_u log λ ≤ k∂_u log r on [u₁,T(v)). (Both sides are negative, and a ≥ k.) Integrate from u₁, with λ(u₁,v) ≤ 1 and r(u₁,v) ≥ r₁. ∎

### 3.4 Proof that F = 0 [PROVED]

Let v₁ in [v₀−h₂,v₀), h = v₀−v₁ so small that abs(E∩[v₁,v₀]) ≥ h/2. Take u₁ ≤ u < T(v₁). By (F4), (F3), (3.1), and r(u,v) ≤ r(u,v₀) for v ≤ v₀,
 r(u,v₀) ≥ 2m(u,v₀) ≥ g∫_{E∩[v₁,v₀]}fλ^{−1}dv ≥ gc₀(h/2)·(r₁/r(u,v₀))^k.
Let u ↑ T(v₁). Then r(u,v₀) → ρ ≤ h by 3.2. So ρ > 0, and h ≥ ρ ≥ ½gc₀h(r₁/h)^k. So (r₁/h)^k ≤ 2/(gc₀). This is false for small h. So f = 0 almost everywhere. By symmetry G = 0. u_* is arbitrary, and each point of the limit has u ≥ u_* for some u_*. ∎

- The two uses of the same mass are essential: positive density gives λ → 0 (3.3), and λ → 0 multiplies the mass (3.4).
- **Why the regular part (rφ_v)² is not excluded by this proof:** it is not constant along rays. Near a regular center θ → 0. Only the constant density F enters 3.3 and 3.4.

### 3.5 Strong convergence [PROVED]

rφ_v converges weakly in L²_loc, and the measures (rφ_v)² converge to (limit)² + F = (limit)². So the convergence is strong in L²_loc(du dv). Since (rφ_v)_u = −λφ_u is bounded in L²_loc, it is strong in L²_loc(dv) on **each** cone, locally uniformly in u. In the same way rφ_u converges strongly in L²_loc(du) on **each** ray, including C.
- *Up to the center:* ∫₀^δθ²dr ≤ 2m(δ)/g ≤ δ/g. So on each cone θ converges strongly in L²([0,r_C],dr). This is not scale invariant. See 5.3.

### 3.6 Theorem 2: general sequences [PROVED, same inputs]

Let regular solutions on closed triangles (regular center up to the tip) be given, with r = 1 at the outer end of the first cone. Subtract constants from φ. Then a subsequence converges as in 1.1 on r > 0.
*Proof.* NOLIMIT.md 3.1 holds on each such triangle (it is Proposition 3.3 of 2612.33501 with Q = 0, whose hypothesis is exactly this). NOLIMIT.md 3.2 and the 1991 criterion use only that both rays reach a regular center in the triangle, and that no sphere is trapped. So the bounds 3.3 there and the limit 3.4 there hold. In 3.1 to 3.5 here nothing else was used. ∎
- So in the neutral case the strong convergence in Section 4 of An–Chen–He holds in **every** window. The selection of a time is still needed for their rigidity step, because it makes the limit data zero.

### 3.7 The candidate tools of the task

| tool | verdict |
|---|---|
| (a) reflection at the center | True as a balance: m ≤ r/2 → 0, so the net flux through r = ε on a bounded time interval is at most ε. So a dust stream that leaves must be paid for by ingoing flux. **FAILS** as a proof that the source is ingoing *dust*. First failing line: "regular ingoing flux leaves as regular outgoing flux" needs a regular center of the limit, which is not known. Not needed now, because G is excluded directly |
| (b) compensated compactness | Gives that F, G are constant along rays, as in NOLIMIT.md 3.4. It cannot give F = 0: away from the center dust exists. It is used in (F4) |
| (c) collar bounds | Give F = 0 only on rays that enter the collar at times with bounded D_c. First failing line for G: outgoing cones do not come from the collar. Not needed |
| (d) bounded mass ratio | Decisive, together with m ≥ 0 at the center |

## 4. Consequences

4.1 **Weak closure.** The set 𝓛 of limits (MINIMAL.md 4.1) consists of exact solutions of the original system.

4.2 **Universal L² modulus [PROVED].** For every sequence of first singular points O_j and late times t_j (time since the first cone → ∞): the functions ζ_C(t_j+·) are precompact in L²_loc(ℝ), and θ(t_j,·) in L²_loc((−∞,0]). So for each ε there is h, universal, with ∫_t^{t+1}abs(ζ_C(s+h′)−ζ_C(s))²ds ≤ ε for abs(h′) ≤ h and t − t₀ ≥ T(ε). *Proof.* 3.5 on C, and contradiction. ∎

4.3 **DRIFT.md case 6.1.4** (a_C varies slowly, ζ_C oscillates rapidly).
- Oscillation of ζ_C at a rate that tends to infinity is excluded, for a_C bounded away from 0 [PROVED by 4.2].
- Each limit with a_C = K constant satisfies ζ_C² = K almost everywhere, by (2.3) of LIMITS.md and strong convergence [PROVED].
- What remains: sign changes of ζ_C = ±√K that occur at a bounded rate, in the sense of 4.2. OPEN. I did not find a proof that a limit with K > 0 has one sign. First failing line: a jump of ζ_C comes from the center along an outgoing cone, and the regularity of the limit at its center is not known.

4.4 **Collapse of fine waves [PROVED].** Let data on a fixed cone 0 ≤ r ≤ 1 have rφ_v converging weakly but not strongly in L². Then for large n the solution is not regular on the whole triangle below the cone. *Proof.* Otherwise Theorem 2 applies up to the first cone, and it gives strong convergence there. ∎
- *Rate [FORMAL].* For θ ≈ A sin(nr), F = A²/2. For slowly varying λ, a ≈ F/λ². With s = log(1/r): dλ²/ds = −2F, so
 (4.1) **λ² = 1 − 2F log(1/r)**.
 The wave has no dust description below r ~ 1/n. So regular solutions need 1/(2F) = 1/A² ≥ log n + (lower order terms, of size log(1/F)).
- *Numerical test* (`beam.py`, `large.py`; Bondi form, second-order steps, 24 points per wave; "collapse" = 1−μ < 0.02 or loss of regularity). Threshold values:

| n | 12.5 | 25 | 50 | 100 | 200 | 400 | 800 | 1600 | 3200 |
|---|---|---|---|---|---|---|---|---|---|
| F* | 0.209 | 0.126 | 0.092 | 0.074 | 0.063 | 0.055 | 0.050 | 0.046 | 0.042 |
| slope of 1/A*² in log n | – | 2.31 | 2.13 | 1.90 | 1.69 | 1.56 | 1.45 | 1.34 | 1.21 |

 With 48 points per wave, 1/A*² differs by 0.18 at n = 12.5, by at most 0.09 at n = 25 to 50, and by about 0.03 or less for n = 100 to 400. F* decreases without a visible positive limit. The slope decreases toward the predicted value 1, and it has not reached it. The bisection stops at 1e−3 in A, so the last slopes have an error of about 0.1.
- So a universal regular energy density for fine waves does not exist, but the loss is only logarithmic.

## 5. Task 3: counterexample side

5.1 **Concentration on one ray through the center:** impossible at r > 0, by Lemma 1, for ingoing rays and for outgoing cones.
5.2 **Steady fine wave:** impossible at fixed density, by 4.4. The best sequence has density about 1/(2 log n), and it tends to 0. FORMAL for the rate.
5.3 **What can still concentrate [FORMAL].** Add to a fixed regular solution a small fixed profile of width ε_n → 0 that arrives at the center at time u₀. Its energy is O(ε_n), so it is not seen in L²(dr), and Theorem 2 holds. But the scale-invariant size at r ~ ε_n is of order one, so ∫abs(∂_rh)dr does not converge. So strong L² convergence is the natural end of this method. Convergence in bounded variation at the center is false for general sequences. For rescalings at a first singular point it is OPEN (NOLIMIT.md 3.4 "Center", 5.6).
5.4 **Rough examples.** Christodoulou's k-family and the interiors of DRIFT.md 2.2 satisfy Theorem 1 also. They have a constant or slowly varying μ and no fine oscillation. So they give no dust, and **smoothness has nothing to exclude here**. The absolutely continuous draft (quoted in PRIOR_WORK_5.md 1.2) must obey the same theorem, if its solutions are regular before the singular point.
5.5 **Where dust is possible:** with an inner mirror r ≥ r₀ (Moschidis); near spheres of positive radius with no center in the domain (Luk–Rodnianski, vacuum); after trapped spheres form; or on rays v > V.
5.6 **Outside the past cone.** G = 0 on every outgoing cone before O, also for v > V, as long as the limit exists there, because G does not depend on v. F for v > V is not excluded in general. First failing line: (F1), since these rays do not reach a regular center. At times with bounded D_c, DRIFT.md Theorem 2 gives F = 0 near C.

## 6. Task 4: changes in other files (proposed, not made)

| place | change |
|---|---|
| NOLIMIT.md 1.8, 3.4 (Theorem 2′) | Delete "possibly with null dust". Put F = G = 0 in (3.6), and "strongly in L²_loc". The remark "dust is possible only where (H3) fails …" is replaced by "dust is not possible" |
| NOLIMIT.md, "Center" | Stays. Concentration of variation at r = 0 is not excluded |
| MINIMAL.md 4.1 | "Elements of 𝓛 can contain null dust" is false. Theorem 1 there now gives a minimizer that solves the original system |
| MINIMAL.md 4.1.1 to 4.1.3 | The obstruction disappears. The uniform blueshift gap (H3) and the uniform constants are **not** needed. Outgoing dust is excluded |
| MINIMAL.md 4.1.4 | **FAILS.** The density F = c·abs(v)^{2e} obeys the bounds of NOLIMIT.md 3.3, but not (F3) and (F4) together at the center. It is not a limit |
| MINIMAL.md 4.2, 5, 7 | No change. The minimizer can still be trivial, it is not known to come from data, and rigidity is open |
| REFLECT.md Proposition 3 | True, but its hypotheses are not needed. Its first step (μ ≥ c on the ray) is the first half of 3.3 here |
| DRIFT.md 6.1.4 | Reduced as in 4.3 |
| PRIOR_WORK_5.md 2.3 | Add the content of Moschidis 1704.08685, Proposition 1 |

## 7. First failing lines, collected

- 7.1 Reflection law alone: regularity of the limit at the center (3.7 (a)).
- 7.2 Compensated compactness alone: no information at r = 0 (3.7 (b)).
- 7.3 Collar alone: rays that do not enter the collar at good times, and all of G (3.7 (c)).
- 7.4 Bounded mass ratio at r > 0 alone: it gives only that f is bounded (Lemma 1).
- 7.5 Exterior v > V: (F1) (5.6).
- 7.6 Strong convergence in a scale-invariant norm at the center: 5.3.
- 7.7 Regular center of the limit: it is not known that the central blueshift of the *limit* is finite for almost every ray. The proof excludes a *constant* density with μ ≥ k. The regular part is not constant along rays, so 3.4 stops at the first inequality.

## 8. Probabilities (my judgment)

| statement | probability |
|---|---|
| 3.2 to 3.4 correct, given (F1) to (F4) | 95 % |
| Theorem 1 survives a second reader, with its inputs | 88 % |
| Theorem 2 survives | 86 % |
| Leading law 1/(2F*) ~ log n correct | 80 % |
| Theorem 1 or 2 is already known to experts, or in the October draft | 40 % |
| Change in the chance of weak censorship from this result | none that I can measure |

## 9. Not checked

- 9.1 No second reader. Read first: (F1) and (F4) for the limit, then 3.3, second item, and 3.4.
- 9.2 The 1991 criterion was not checked. It is used only for equicontinuity of m and φ along cones (NOLIMIT.md 3.3). The proof in 3.2 to 3.4 does not use it. I expect that the criterion can be avoided, since Lemma 1 excludes atoms, but I did not write this.
- 9.3 Of 1704.08685 I read the statements and definitions, not the proof of the inextendibility theorem. The dust papers of Gergely were read as search summaries.
- 9.4 The numbers for 2612.33501 are counted by hand and can differ from the compiled PDF. Labels of the TeX file are given.
- 9.5 The numerical code is new, has one scheme, and has only the check with two resolutions. "Collapse" is a threshold on 1−μ. The runs do not prove anything.

## 10. Files (`nodust/`, below 20 KB; run inside with `../.venv/bin/python`)

beam.py, beam.log (n up to 800, two resolutions); large.py, large.log (n = 1600, 3200, and runs at fixed F).
