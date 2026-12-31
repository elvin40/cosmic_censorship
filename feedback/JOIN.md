# From the threshold to collapse and to dispersal: the join near the first echoing solution (2026-12-30)

One author, one session, no second reader. Scripts and logs: `join/` (floating point, no error bounds). Downloaded sources: `join/refs/`.
System: Ric = 2dφ⊗dφ, □φ = 0, Λ = 0 unless stated. "Solution 1" = first echoing solution. K = 1.7227 (half period), γ = 0.3739607, λ₁ = 100.1534655641.

**Evidence levels.** PROVED: the argument is written here, given the cited published theorems that are named. CONDITIONAL ON X: the implication is written here, X is a named statement without a refereed proof. NUMERICAL. CONJECTURE. CLAIMED: a public, unrefereed source states a proof; I did not check it.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **The round join is not new for weak exterior fields.** Kuang (Physics Commons issue 8444, 2026-12-26) states: trapped sphere, black hole, complete null infinity, final mass ~ abs(d)^γ on one side; dispersal on the other; all uniform up to the threshold, if r·abs(∂_r²(rφ)) < 0.18 outside | CLAIMED (computer-assisted, "no human has read it") |
| 0.2 | **Theorem 1 (round, collapse sign, every exterior).** Near every round threshold datum that reaches solution 1, all data on the collapse side form a trapped sphere of radius between c·abs(d)^γ and C·abs(d)^γ, then a black hole, and null infinity is complete. No condition on the exterior field. The constants do not depend on the distance to the threshold | CONDITIONAL ON (K1), (K2−) of Section 2 |
| 0.3 | **Lemma 1.** If sup_r r·abs(∂_r²(rφ)) < 1/√5 on one complete outgoing cone with regular center, the solution is regular for all later time, this supremum does not increase, 2m/r < 1/6, and null infinity is complete | PROVED, no computer |
| 0.4 | **Theorem 2 (round, other sign, every exterior).** Data on the other side pass the threshold region without a singularity. After that they are close to limit solutions H⁺ that start on the light cone of the former singular point. If each H⁺ forms a trapped sphere, or reaches a cone as in Lemma 1, then null infinity is complete for all data near the threshold datum and off the hypersurface d = 0 | CONDITIONAL ON (K1), (K2+), (K3) |
| 0.5 | **Correction of the task.** (a) The "dispersal sign" does not always disperse. With a strong outer pulse a black hole of fixed size forms (NUMERICAL, 9.3). (b) The *final* mass does not always scale with exponent γ; the radius of the *first* trapped sphere does. (c) The exit state is not one fixed profile. For each sign it is a circle of profiles. This circle gives the periodic factor in the mass law | (b) proved by type A data (4.3); (c) from (K1) |
| 0.6 | **No symmetry, Proposition 3.** The control of NEXT_INTERIOR.md Theorem B extends from the ball around the past cone to {ξ ≤ Ξ} for every finite Ξ, so to any fixed multiple of the exit radius | CONDITIONAL ON (M′), (G), (X) |
| 0.7 | **The black-hole theorems do not apply to the rescaled exit data uniformly.** The tail of the exit data does not decay: exponents Re z = 0, and BH_SCALAR_FLAT_V2 needs Re z > 3/2. The tail is small (r·abs(∂_r²(rφ)) ≈ 4·10⁻³, NUMERICAL), but it is there at every scale | exponents: PROVED given (X); size: NUMERICAL |
| 0.8 | **First unproved statement.** Round case: the inputs (K1) to (K3) (claimed, not refereed), then nothing on the collapse side; on the other side the hypothesis on H⁺. Without symmetry: (M′) is only numerical; after it, the first missing theorem is **(T)** in Section 6.3 | – |

**Plain meaning.** In the round case the join is complete on the collapse side, given one unrefereed computer-assisted work. On the other side the threshold region itself makes no singularity, but a second pulse can still decide the outcome later. Without symmetry the join is open. The missing part is now one statement on the zone between the tiny exit scale and the original scale.

---

## 1. Prior work

Channels: web search (8, six of them extended), INSPIRE forward citations (1203.3766: 30 items read by title; 0711.4620: 314, last 30; 2507.07636: 36, last 30; 2612.15843: 0; 2408.06715: 11; 2605.16235: 7), Zenodo (4 queries), GitHub repositories (3) and Physics Commons issues (3), direct reading of proof texts. The arXiv interface refused most queries (rate limit), so arXiv is covered by web search and INSPIRE only. The project's earlier searches (INPUTS_YU.md, NEXT_INTERIOR.md 1.9, WCC_NEAR.md 4.1) were used.

| work | what it gives for the join | what it does not give |
|---|---|---|
| **Kuang**, issue 8444, `proof.md` [Theorems 1 to 10 and Sections 5 to 9 read] | Theorem 5: two sides for C^k data, k ≥ 3. Theorem 6: asymptotically flat data with weak exterior: (a) dispersal, (b) black hole, complete null infinity, (c) naked singularity at d = 0. Theorem 9: r_T ≤ 2M_f ≤ 3.33 r_T and the law for M_f. Corollary 8: Cauchy data | strong exterior fields; non-round data |
| **Chen**, issue 11890 (2026-12-28) [statement read] | a small black hole in a strong dispersing wave: M_f = M₀+4I·M₀²+o(M₀²) | unrefereed, machine-written, "not reviewed in detail". Not used here |
| Matuzas, Zenodo 25566023, 25605047; Tunguz, Zenodo 25686155; Hernanz (GitHub) | local mass law on one ray; one explicit family; hypersurface | see INPUTS_YU.md |
| Neko2333OWO, Zenodo 24226610 | exterior of solution 1 without trapped spheres | – |
| **Dafermos** gr-qc/0403032, Theorem 1 [read] | "If 𝒜 is non-empty, then 𝓘⁺ is future complete" (𝒜: marginally trapped spheres; assumptions A′ to ΣT′) | needs the trapped sphere as input |
| **Kommemi** 1107.0949, Theorem 1.8-type extension principle [read]: finite volume and 0 < r₀ ≤ r ≤ R on J⁺(q)∩J⁻(p)∖{p} imply p is in the development | used in 5.1 | – |
| Hintz 2306.07409, 2408.06712, 2408.06715 [abstracts] | small Kerr black holes on a time-like geodesic of a *smooth vacuum* background, uniform as the mass tends to 0, on compact sets | background with a scalar field, a background that is singular at the starting point, and infinite time |
| Zheng 2605.16235, Li 2609.15107, An–Wu 2609.04723, Cicortas–Rodnianski 2612.15843 [titles, abstracts] | other backgrounds, or 2+1 dimensions | this join |

I found no theorem on the two sides near solution 1 without symmetry. I make no statement on novelty.

---

## 2. Setting and inputs

**Round equations.** u = proper time at the center, r = area radius, h = ∂_r(rφ), a bar = mean over [0,r], g = exp∫₀^rθ²dr′/r′, θ = h−h̄ = r∂_rφ:
- (2.1) ∂_uh−½ḡ∂_rh = (g−ḡ)θ/(2r), a := g/ḡ−1, 1−2m/r = 1/(1+a), **w := r∂_rh**.
- (2.2) On a cone, σ = log r: θ_σ = w−θ, (log ḡ)_σ = a, (log g)_σ = θ².
- (2.3) Along an ingoing ray, ρ = log r: dh/dρ = −aθ, dw/dρ = (1−2a)w−𝒮, 𝒮 = θ((1+a)θ²−3a). (EXIT_ECHO.md (3.1); derived again here from (2.1).)

**Data.** 𝒟 = smooth round data on ℝ³ with regular center, exactly Schwarzschild with constant φ outside a ball, ∂_ur < 0 everywhere, no trapped sphere on the slice. Topology: H^s on compact sets, s large.

**Inputs from Kuang.**
- **(K1)** Theorems 2, 3 and Lemma 8.3 there: near solution 1 there is a C¹ function d on C^k data, k ≥ 3. d = 0 means convergence to solution 1. If d ≠ 0, the solution follows solution 1 and leaves near one of the states Y(A,S), sign A = sign d, abs(A) = A₁ fixed, S in a circle, at the scale σ with c·abs(d)^γ ≤ σ ≤ C·abs(d)^γ.
- **(K2−)** For every S the solution from Y(−A₁,S) has a trapped sphere at the ray that is the past cone of the former singular point (F10, F11 there).
- **(K2+)** For every S the solution from Y(+A₁,S) is regular on the labels [0,b] up to a cone where r·abs(h_r) ≤ 0.3683 there (F10, F13, F14).
- **(K3)** Exterior bounds: if r·abs(h_r) < 0.18 outside label b at the start, then during the whole passage r·abs(h_r) ≤ 0.404, abs(θ) ≤ 0.399, 2m/r ≤ 0.303, and ≤ 0.32 on rays that left the label b more than five half echoes ago (F12, F13, Lemma 9.1).

What is sufficient: (K2−) and (K2+) are statements on *two circles* of solutions. All strict inequalities pass to neighborhoods by compactness.

**Threshold datum.** x₀ ∈ 𝒟 such that on some outgoing cone, after a constant scaling and a shift of φ, the state is in Kuang's neighborhood of solution 1, with d = 0. Let 𝒰₀ be a neighborhood of x₀ in 𝒟 on which this cone and the function d(x) := d(state of x) are defined. O = singular point, u_* = its central time.

---

## 3. Lemma 1: data that are small in the scale-invariant sense

**Lemma 1 [PROVED].** *Let h be C² on the cone u = u₀, 0 ≤ r < r₀ ≤ ∞, and ω := sup_{r<r₀}abs(r∂_rh) < 1/√5. Then:*
- *(i) the solution is regular on the domain of dependence of {u = u₀, r < r₀}, and there abs(w) ≤ ω, abs(θ) ≤ ω, a ≤ ω², 2m/r ≤ ω²/(1+ω²) < 1/6;*
- *(ii) sup_r abs(w(u,r)) does not increase in u;*
- *(iii) with s = u−u₀: abs(w) ≤ ω·min(1,(r/s)^{β}), β = (1−5ω²)/3 > 0;*
- *(iv) if r₀ = ∞ and h_r = O(r^{−2}) at infinity, null infinity is complete.*

*Proof.*
1. *Algebra on one cone.* Let W = sup abs(w). θ = r^{−1}∫₀^rw dr′, so abs(θ) ≤ W. g(r)/g(r′) = exp∫θ² ≤ (r/r′)^{W²}, so ḡ(r) ≥ g(r)/(1+W²), and a ≤ W². The two terms (1+a)θ² and 3a are both in [0,3W²] (W² ≤ 2). So abs(𝒮) ≤ 3W²·sup_{r′≤r}abs(θ) ≤ 3W³.
2. *Maximum principle.* Go forward in time on a ray: τ = −log r increases. By (2.3), d·abs(w)/dτ ≤ −(1−2W²)abs(w)+3W³. At a point with abs(w) = W the right side is −W(1−5W²) < 0. So the supremum cannot increase (for r₀ = ∞ use W+ε in place of W). This gives (ii) and the bounds in (i) as long as the solution exists.
3. *Continuation.* Let M(u) = sup abs(w)r^{−β₁} with small β₁ > 0. By 1, abs(𝒮) ≤ 3ω²M r^{β₁}. So d(abs(w)r^{−β₁})/dτ ≤ M(β₁−1+5ω²) < 0 at the maximum, and M does not increase. So θ, a = O(r^{β₁}), and g is bounded on compact sets. Then abs(𝒮) ≤ CM²r^{2β₁}abs(θ), and abs(h_r) = abs(w)/r satisfies d·abs(h_r)/dτ ≤ C M²r^{2β₁}sup abs(h_r). The integral of r^{2β₁}dτ along a ray is finite, uniformly, since r ≥ (time to the center)/2. Gronwall's lemma bounds h_r. The solution continues as long as h_r and g are bounded. This is (i).
4. *(iii).* Weight (r/s)^{−β} for r < s. Its logarithm increases along the ray at the rate β(1+2r/(ḡs)) ≤ 3β, since ḡ ≥ 1. So the maximum principle needs 3β ≤ 1−5ω².
5. *(iv).* In double null coordinates put Z̃ = r_v/(1−2m/r), f = r∂_uφ/r_u. Then ∂log Z̃/∂log r = f² along ingoing rays. Dafermos' normalized length density is X = Z̃(u,v)r_u(u,v)/(Z̃(u₀,v)r_u(u₀,v)). f is bounded for each bounded range of u, since f = −ḡ^{−1}∫ḡφ_vdv, ḡ is monotone, and ∫abs(θ)dr/r < ∞. For bounded u the change of log r tends to 0 as v → ∞. So Z̃(u,v)/Z̃(u₀,v) → 1. Also −r_u = ḡ/2 ≥ ½. So for each U, liminf_{v→∞}∫_{u₀}^UX du ≥ (U−u₀)/ḡ(u₀,∞). U is arbitrary. ∎

- 3.1 *Relation to known results.* Kuang's Lemma 9.1 has the same mechanism for the region outside a ray, with the bound 1/√6, and his Lemma 9.2 treats the center with another norm (0.3683). Lemma 1 includes the center and needs no computer. Christodoulou's 1993 condition is on ∫abs(h_r)dr. That integral is ≥ (number of scales)·(tail size), so it is not bounded uniformly near the threshold. The condition of Lemma 1 is.
- 3.2 *Higher derivatives.* L := d/dρ and ∂_σ satisfy [L,∂_σ] = (1−a)(∂_σ−L). So L(∂_σw) = (2−3a)∂_σw+(bounded terms of size O(ω)). Since 2−3a > 0, sup abs(∂_σw) ≤ max(initial value, Cω). The same holds for all ∂_σ^jw, with increasing damping.

**Lemma 2 (uniqueness of the limit) [PROVED].** *There are universal ω₁, L₁ > 0. Let h⁺ be given for 0 < r < r₀ with abs(w) ≤ ω₁, abs(∂_σw) ≤ L₁. There is at most one solution on the domain of dependence for u > u_\*, with regular center for u > u_\*, that takes the values h⁺ as u ↓ u_\* at each r > 0 and satisfies the same two bounds.*
*Proof.* Let s = u−u_\*, z = s/r, δ = difference of two solutions at fixed (s,r), N = sup abs(δw)/min(1,z^{1/2}). N is finite: by Lemma 1 (iii), ḡ ≤ C max(1,(r/s)^{ω²}), so a ray moves by Δlog r ≤ Cz^{1−ω²} from u_\*, and each w differs from w⁺ by at most Cz^{1−ω²}. Then abs(δθ) ≤ CN·min(1,z^{1/2}), and with (iii), abs(δlog g) ≤ ∫₀^r(abs(θ₁)+abs(θ₂))abs(δθ)dr′/r′ ≤ CωN. Along the rays of the first solution, L(δw) = (1−2a)δw+E, abs(E) ≤ C(ω²+ωL₁)N, because the difference of the speeds acts on ∂_σw₂. For z ≤ 1 integrate over dτ ≤ Cz^{−ω²}dz; for z ≥ 1 use the damping. So N ≤ C(ω²+ωL₁)N, and N = 0. ∎ (C is not computed. Numerically the tail has ω ≈ 4·10⁻³, Section 9.)

---

## 4. Round case, collapse sign

**Theorem 1 [CONDITIONAL ON (K1), (K2−); published input: Dafermos gr-qc/0403032].** *Let x₀ be a threshold datum. There are a neighborhood 𝒱 of x₀ in 𝒟 and c, C > 0 such that each x ∈ 𝒱 with d(x) < 0 has these properties.*
1. *There is a trapped sphere. The first marginally trapped sphere on the ingoing ray c(h) of (K1) has radius r_T, c·abs(d(x))^γ ≤ r_T ≤ C·abs(d(x))^γ.*
2. *There is a black hole region, and future null infinity is complete.*
3. *The event horizon has final mass M_f ≥ ½r_T ≥ ½c·abs(d(x))^γ. No singularity is in the past of null infinity.*

*No condition is imposed on the field outside the past cone of O. c, C, 𝒱 do not depend on d(x).*

*Proof.*
1. The state of x on the chosen cone depends continuously on x and is close to that of x₀. A fixed number of half echoes brings it into any smaller neighborhood of solution 1 unless it leaves earlier; by (K1) it leaves near Y(−A₁,S) for some S. The set {Y(−A₁,S)} is compact, and a strictly trapped sphere is stable under C¹ perturbation. So (K2−) gives the trapped sphere for all x at once. The size is the exit scale times a factor between two positive constants. This is the only place where the threshold enters. **It uses the data inside one ingoing ray only.**
2. Dafermos' assumptions: A′, B′, Γ′, Δ′ hold for the maximal development of data in 𝒟 (∂_ur < 0 on the slice is preserved; ∂_uφ, ∂_vφ enter with the right signs). E′ holds by Birkhoff's theorem and domain of dependence, as he states. ΣT′ is his extension theorem for scalar fields, gr-qc/0403033, Theorem 3.1, with zero potential. So Theorem 1 there applies: 𝒜 ≠ ∅ implies that 𝓘⁺ is complete.
3. The horizon satisfies r ≤ 2M_f (Lemma 3 there). The ingoing ray through the trapped sphere T meets the slice at a sphere p with r(p) > r_T. If p is in the past of null infinity, the ray crosses the horizon at a radius > r_T. If not, the horizon meets the slice outside p, and r increases on the slice, since it has no trapped sphere. In both cases r_T ≤ 2M_f. The closure of the past of null infinity contains no singular point: by ΣT′ the horizon does not end before i⁺, and its past in the development has a regular center. ∎

- 4.1 *Compared with Kuang's Theorem 6(b):* the condition r·abs(h_r) < 0.18 outside is removed, and x₀ can be far from solution 1 at the start. Price: no upper bound for M_f.
- 4.2 *If the exterior field is weak in his sense,* his Theorem 9 gives M_f ≤ 1.67 r_T and the law for M_f (CLAIMED).
- 4.3 **The final mass has no scaling law in general [PROVED].** *There are threshold data x₀ with a neighborhood in which every datum, for both signs of d and for d = 0, has a complete null infinity and M_f ≥ m₀ > 0.* *Proof.* Keep the state inside the label b. Outside, let the mass be positive on one sphere and add a pulse in a thin shell of relative width l with θ = Q large and Q²l ≈ 2log Q, so l → 0. By 2m/r =: μ, μ_σ = −μ+(1−μ)θ², one gets 1−μ ≈ Q^{−2} at the shell. Along the ingoing ray, y = 1−μ satisfies dy/dlog(1/r) = −1+(1+f²)y, and f stays bounded by the Cauchy–Schwarz inequality for ∫(1−μ)θ²dr. So y becomes negative after log(1/r) has changed by about Q^{−2}, long before O. The trapped sphere has a fixed size and is stable. Apply Dafermos' theorem and r_T ≤ 2M_f. ∎ Here O is inside the black hole. I call such data **type A**: x₀ has a trapped sphere on a cone u < u_\*.

---

## 5. Round case, the other sign

**Type B:** no trapped sphere of x₀ on cones u < u_\*, and r → ∞ along each cone u ≤ u_\*. (Data that are neither type A nor type B would have a horizon before O without a trapped sphere before O. I expect that they do not exist. They are not covered.)

### 5.1 Lemma 3 (closing the region outside O) [CONDITIONAL ON (K1), (K3)]
*Let x₀ be of type B.*
- *(a) The solution x₀ extends smoothly to the cone {u = u_\*, r > 0}. Call the state there h⁺. limsup_{r→0}abs(r∂_rh⁺) ≤ 0.32, and r^j∂_r^jh⁺ is bounded near r = 0.*
- *(b) Let x_j → x₀, d(x_j) > 0. Let u_j be the central time at which x_j reaches the last cone of (K2+). Then u_j → u_\*, and the states on u = u_j converge to h⁺ in C², locally uniformly on r > 0. There are r₀ > 0 and ω < 1/√5 with abs(r∂_rh) ≤ ω on {u = u_j, r ≤ r₀} for all large j.*

*Proof.*
1. *Finite volume.* For u < u_\* let y = 1−2m/r > 0. The volume form is 4(−r_u)Z̃ du dv·(area), and Z̃ does not increase in u (3, step 5). So the volume of [u₁,u_\*)×[v₁,v₂] is at most C·sup r·∫Z̃(u₁,v)dv < ∞. No bound on the field is needed.
2. *r stays positive.* By (K3), outside the label b, g(u,r) ≤ C(r/(u_\*−u))^{ν²} near O, ν = 0.32. So a ray that has left the label b moves by at most ∫ḡdu ≤ Cr^{ν²}(u_\*−u)^{1−ν²}, which is small compared with r soon after. Its radius has a positive limit.
3. Kommemi's extension principle gives (a), except the bounds. The bounds are (K3) and 3.2. (For labels in (b,b+δ₁) the condition abs(w) < 0.18 holds on the initial cone by continuity, since it is 0.174 at label b for solution 1. For x₀ far from solution 1 use the cone on which the state is close to it. So (K3) applies on a fixed set of labels beyond b, and this set has positive radius at u_\*.)
4. *(b).* Fix v₁ > v(O). On a ray v ≥ v₁ with r ≥ c > 0, the quantities h, w, ∂_σw, θ, a satisfy (2.3), 3.2 with bounded right sides. The change of log r between u_\*−η and u_j tends to 0 with η, uniformly in j (step 2). Up to u_\*−η Cauchy stability applies. So the states converge. The last statement: labels ≤ b by (K2+), labels just beyond b by (K3): abs(w) ≤ 0.370 < 0.447. ∎

### 5.2 Theorem 2
Let 𝓛(x₀) be the set of all limits of sequences x_j → x₀, d(x_j) > 0, on compact sets of {u > u_\*}∪{u = u_\*, r > 0}. By 5.1 (b), Lemma 1 (i), (iii), and 3.2 such sequences are precompact on {u_\* < u ≤ u_\*+c, r ≤ r₀/2}, with c > 0 independent of j, and the limits are smooth with regular center for u > u_\*. Each H⁺ ∈ 𝓛(x₀) is a solution with the state h⁺ at u = u_\*. If the tail of h⁺ is below the constants of Lemma 2, then 𝓛(x₀) has one element.

**Definition.** H⁺ is of type T if its maximal development contains a trapped sphere. It is of type D if it reaches a complete cone u = u₁ with sup_r abs(r∂_rh) < 1/√5.

**Theorem 2 [CONDITIONAL ON (K1), (K2+), (K3)].** *Let x₀ be of type B.*
- *(i) There are 𝒱 and c > 0 such that each x ∈ 𝒱 with d(x) > 0 has a regular center for u ≤ u_\*+c, no trapped sphere with r ≤ c there, and a curvature maximum near O comparable to abs(d)^{−2γ}.*
- *(ii) If each H⁺ ∈ 𝓛(x₀) is of type T or type D, then, after shrinking 𝒱, every x ∈ 𝒱 with d(x) > 0 has a complete future null infinity. If H⁺ is of type T, near data have black holes with M_f ≥ m₀ > 0, m₀ independent of d.*

*Proof.* (i) is 5.1 (b) with Lemma 1. The curvature: lower and upper bound from (K1), before and after exit from Lemma 1 (iii). (ii) If not, there are x_j → x₀ with incomplete null infinity. A subsequence converges to H⁺.
- *Type T.* The region between u = u_\*+c/2 and the trapped sphere is compact. By Cauchy stability x_j has a trapped sphere of almost the same radius for large j. Use Dafermos' theorem and 4, step 3.
- *Type D.* For r ≤ R₂ the states of x_j on u = u₁ converge in C². For large r: φ is constant outside a ball at the start, r_u(u,v)/r_u(u,v₁) is between 1 and exp(8M/R₁) for r ≥ R₁, so rays there move by a bounded distance, and (2.3) gives abs(w) ≤ C/r, uniformly in j. So sup abs(w) < 1/√5 on u = u₁ for large j. Use Lemma 1 (iv). Contradiction in both cases. ∎

**Corollary (round weak censorship near the threshold) [CONDITIONAL as in Theorems 1, 2].** *Let x₀ be a threshold datum of type A, or of type B such that each H⁺ is of type T or D. Then x₀ has a neighborhood in which every datum off the C¹ hypersurface {d = 0} has a complete future null infinity.*

- 5.2.1 With the weak exterior of Kuang (r·abs(h_r) < 0.18), H⁺ is of type D: his bounds F13, F14 give sup abs(w) ≤ 0.3683 on one complete cone. Then the corollary is his Theorem 6 (a), (b), with a shorter last step.
- 5.2.2 **First line that is not proved in the round case, beyond (K1) to (K3):** "each H⁺ is of type T or D". H⁺ could itself be a threshold solution at a later time. This is a second condition on x₀, so I expect codimension two in the data (CONJECTURE). It is weak censorship for one solution with a small singular tip, not a statement on solution 1.
- 5.2.3 *Uniformity.* c, m₀, 𝒱, ω do not depend on d. The number of half echoes before exit tends to infinity, and Lemma 1 is the tool that does not see this number.

---

## 6. No symmetry

### 6.1 Inputs
(M′), (G): NEXT_INTERIOR.md 4.1. Only NUMERICAL. (U±): (K2∓) transferred to the slices of NEXT_INTERIOR.md (INPUTS_YU.md 7.3, sketch).
**(X)** The exterior of solution 1 is regular up to, not including, the future light cone of O, without trapped spheres. CLAIMED twice: Neko2333OWO Theorem A; Kuang (K3).
Coordinates: u₋ = (ξ−1)e^{−μτ}, u₊ = −(1+ξ)e^{−μτ}. Past cone ξ = 1. Future cone: ξ → ∞.

### 6.2 Proposition 3 [CONDITIONAL ON (M′), (G), (X)]
*Let Ξ < ∞. Let x be data without symmetry on a slice that contains {ξ ≤ Ξ₀}, close to solution 1 there in the sense of NEXT_INTERIOR.md Theorem B (Ξ₀ depends on Ξ). Then the bounds (4.4) there hold on {ξ ≤ Ξ} at all steps n ≤ N, with a constant C(Ξ) and k derivatives: the difference to solution 1 is ≤ C(Ξ)(εrⁿ+abs(h)Zⁿ), and the exit state is ω_Ξ(ε₀)-close, ω_Ξ(ε₀) → 0, to one of the round exit states, now on {ξ ≤ Ξ}.*

*Proof.*
1. For 1 < ξ < ∞ the function (ξ−1)/(ξ+1) = −u₋/u₊ increases in u₋ and in u₊. So the surfaces ξ = const are space-like, and ξ is a time function there. The periodic metric ĝ₁ is smooth on {ξ₁ ≤ ξ ≤ Ξ}, by (X) and periodicity uniformly in τ.
2. Follow a causal curve from {ξ ≤ Ξ, τ = τ₁} to the past until ξ = ξ₁. u₋ does not increase, so e^{−μτ} = u₋/(ξ−1) grows at most by the factor (Ξ−1)/(ξ₁−1). So τ decreases by at most J = μ^{−1}log((Ξ−1)/(ξ₁−1)). J does not depend on τ₁.
3. So the solution on {ξ₁ ≤ ξ ≤ Ξ, τ ∈ [τ₁,τ₁+1]} is determined by its data on {ξ = ξ₁, τ₁−J ≤ τ ≤ τ₁+1}, or on the initial slice if τ₁ < J. This is a Cauchy problem in a fixed compact region with periodic coefficients. The reduced equations (IP Section 2) are quasilinear hyperbolic. Cauchy stability gives a constant C(Ξ), independent of τ₁. The data on ξ = ξ₁ are bounded by Theorem B on a slightly larger ball. The sizes at steps n−J and n differ by a bounded factor. Closeness to the round exit states: the same argument with the round solution in place of solution 1, for the last J steps. ∎

- 6.2.1 *Consequence.* For each Q the solution is controlled on a ball of radius Q·(exit scale), for a time Q·(exit scale) after exit, uniformly in the distance to the threshold. For d < 0 the trapped surface has a controlled surrounding of any fixed relative size. The ball with fixed margin on the regular side (gap in REVIEW_NEXT_INTERIOR.md 8.3) improves by a constant factor only. C(Ξ) is not bounded as Ξ → ∞. So the gap is now exactly at the future light cone of O.

### 6.3 The first missing theorem
Let ε = abs(d)^γ be the exit scale and 1 the original scale. By (M′) the non-round part of the solution at scale r, ε ≤ r ≤ 1, has relative size ≤ Cε₀r^{c′}, c′ > 0 (NEXT_INTERIOR.md (4.4) in the variable r).

> **(T) [CONJECTURE].** *Let H_d be the round solutions of Theorems 1, 2, d ≠ 0. Consider perturbations without symmetry of the state at exit and of the zone ε ≤ r ≤ 1 that are ≤ ε₀r^{c′} at scale r, for k derivatives (r∇)^j. Then, with constants that do not depend on d:*
> - *(T+) for d > 0 the solution exists for r+abs(t) ≤ c and is there ≤ Cε₀(r+t)^{c″}-close to H_d;*
> - *(T−) for d < 0 the solution exists outside the trapped surface up to the time c, and stays close to a slowly varying Kerr metric of mass ~ε near the center and to H_d elsewhere;*
> - *(T∞) for d < 0 the solution with these data at time c has a complete null infinity.*

**Theorem 3 [CONDITIONAL ON (M′), (G), (U+), (X), (T+); cited: Luk–Oh 2108.13379, Kilgore 2108.13377, Christodoulou 1993; PROOF OUTLINED].** *Let x₀ be a round threshold datum of type B with H⁺ of type D, with φ constant outside a ball. There is a neighborhood 𝒪 of x₀ among asymptotically flat data without symmetry (weights of Luk–Oh), of fixed size, such that each datum in 𝒪 on the dispersal side of the threshold hypersurface has a complete development and a complete null infinity.*
*Outline.* Proposition 3 and (T+) bring the solution to the time c with an error that tends to 0 with 𝒪, uniformly in d. The round solutions H_d at this time converge to H⁺, which is a dispersive solution in the sense of Luk–Oh (WCC_NEAR.md Lemma 2.1, after a later cone where Christodoulou's norm is small; at fixed time c > 0 there are only finitely many scales). Weighted Cauchy stability for a bounded time near space-like infinity is routine and is not written. Luk–Oh give the rest. ∎
*The same argument with (T−), (T∞) gives a black hole and complete null infinity on the collapse side.* Then every datum in 𝒪 off one Lipschitz hypersurface satisfies weak censorship.

### 6.4 Why (T) is not covered by known theorems, and where a proof stops
1. *Regularity.* The tail has curvature ~a/r² at scale r, a > 0 fixed. So ∫_{r≥ε}abs(Riem)² ~ a²/ε. The bounded L² curvature theorem does not apply uniformly. The tail is exactly at the scale-invariant level.
2. *Energy.* Commute with rotations, boosts, and scaling. If abs(∂g) ≤ a/t, the energy obeys E′ ≤ (Ca/t)E, so E grows at most like t^{Ca}. A field that starts at scale s has relative size (s/t)^{1/2} at time t. So the sum over all scales s converges if Ca < ½. This is why (T+) should hold for a small tail.
3. *The first line that I cannot prove:* abs(∂g)+abs(∂φ) ≤ Ca/t **near the light cone of O**, uniformly for abs(t−r) down to ε. The Sobolev inequality with these vector fields gives only a·t^{−1/2}abs(t−r)^{−1/2}. In the round case Lemma 1 gives the sharp bound. For homogeneous data with angular number l ≥ 1 the linear solution has terms r·z·log z, z = (t−r)/r, so ∂φ has a logarithm log(t/abs(t−r)). For the non-round part the factor r^{c′} should remove the logarithm. This has to be proved for the full system in a gauge that respects the cone.
4. *(T−)* contains in addition a black hole of size ε in a field with dφ ~ a/t. In the round case the bound r_T ≤ 2M_f ≤ 3.33r_T of Kuang is the uniform statement of this kind. Hintz's gluing theorems treat small black holes uniformly, but in a smooth vacuum background.
5. *(T∞)* needs stability of a small black hole in the exterior of a large dispersing solution. It is the analog of BH_SCALAR_FLAT_V2 Theorem C.

---

## 7. Which hypotheses of the black-hole theorems hold for exit data

Unit: exit radius r_T = 1. Then the original scale is R = 1/ε → ∞ at the threshold. d < 0.

| hypothesis | BH_SCALAR_FLAT_V2 Theorem A (Λ = 0) | BH_SCALAR_V2 Theorem 1 (Λ > 0) |
|---|---|---|
| constraints, enough derivatives on compact sets | holds, uniformly (Theorem B, Prop. 3) | holds |
| trapped inner boundary | holds, uniformly (U+K2−) | holds |
| metric close to Schwarzschild on r ≤ Q, dφ small | holds only after a late time t(Q); round case: from Kuang's bounds, no rate written. OPEN as a uniform statement without symmetry | same |
| decay of φ, γ−γ_b: exponents Re z > 3/2 | **fails**: on 1 ≤ r ≤ R the exponents are z = iπ(2j+1)/K for φ (φ changes sign when r → e^{K}r) and 2πij/K for the metric, so Re z = 0 [PROVED given (X), on slices inside ξ ≤ Ξ, since φ₁ is not constant] | not needed as such |
| smallness in the weighted norm | **fails for large R**: the norm is ≥ c·a·R^{3/2}. With a ≈ 4·10⁻³ it reaches 1 at R ≈ 40 (illustration) | the field must be small on the whole region between the horizons, of size ~Λ^{−1/2}/r_T. The tail has size a there, and does not get smaller |
| mass at infinity close to the mass of the black hole | **fails**: 2m/r has a positive periodic limit, so m(R) ~ a²R | fails in the same way |
| constants independent of the datum | – | **fails**: ΛM² ~ Λε² → 0, and the theorem has no uniform statement in this limit |

- 7.1 So for each fixed d < 0 the black-hole theorems can be used only at a time much later than R (BH_SCALAR_FLAT_V2 Theorem C, conditional). The size of the neighborhood then depends on d. No choice of the exit slice avoids this: **smooth data force the tail**, since the field just outside the past cone of O continues smoothly from inside and is stretched to all scales between ε and 1.
- 7.2 What is favorable: only dφ enters, dφ ~ a/t near the black hole, and ∫(a/t)²dt < ∞ from the exit time on. So the total accretion is a bounded fraction of the mass. (FORMAL without symmetry; claimed theorem in the round case.)

---

## 8. Two questions for the main gap

**(T): what must be true?** (a) No loss of more than a small power of r/ε in the energy estimates across log(1/ε) scales. (b) The bound of 6.4.3 near the light cone. (c) Decay of the non-round part toward O, that is (M′); the slowest numerical rate is small (multiplier 0.970), so c′ is small. The losses must satisfy Ca < ½ for the sum over scales, and the logarithm of 6.4.3 must be absorbed by r^{c′}. The second condition is the tight one. (d) For (T−): no growing mode of a small Kerr black hole in a slowly varying scalar field.
**If (T) holds, what follows?** With (M′), (G), (U±), (X): a neighborhood of *fixed size* of each round threshold datum with type D continuation, without symmetry, in which weak cosmic censorship holds off one Lipschitz hypersurface. That is the statement "naked singularities of this type are exceptional, and nothing else happens near them".

**(H⁺ of type T or D): what must be true?** The continuation of the threshold solution does not meet a second threshold. **If it holds:** the round corollary for that x₀, with no further input. **If it fails for an open set of x₀** (inside d = 0), then near those x₀ there are more naked data, but only on one side.

**(K1) to (K3): what must be true?** Two circles of round solutions have the stated outcome, with strict inequalities. **If they are wrong,** Theorems 1 and 2 fail, but Lemma 1, Lemma 2, 4.3, 6.2, and Section 7 do not use the outcomes.

**A test that (T) must pass.** (T+) implies that solution 1 with a small non-round exterior has a regular exterior up to and slightly beyond the future cone. This is a statement on linear perturbations with l ≥ 2 on the exterior of solution 1. It can be tested numerically, one l at a time. I did not do it.

---

## 9. Numerical checks (NUMERICAL, double precision)

Code: `refcode/ref.py`, 9 units of labels, clustered rays, 2401 rays (3201 as a check). Core pulse h = p·v·exp(−((v−1)/0.35)²), threshold p_\* = 1.396815692; O at label 2.90. Outer pulse A·exp(−((v−5)/0.35)²).

- 9.1 **First trapped sphere, d < 0** (`t2.log`). r_T/δ^γ for relative distance δ = 10⁻² to 10⁻¹⁰: 0.797, 0.899, 0.663, 0.874, 0.687, 0.837, 0.665, 0.937, 0.789. It stays between two constants over eight decades. **The values are the same to at least 10 digits for A = 0, 0.55, 1.0.** So the exterior has no influence, as in the proof of Theorem 1. (The code reports the first sphere with margin 0.02, so the numbers scatter with the grid.)
- 9.2 **Tail after exit, d > 0** (`t3.log`, A = 0). On the cone where r·abs(h_r) first is below 0.3, the maximum per half decade of r, δ = 10⁻¹¹: 0.25–0.30 at the exit scale, then 3.4·10⁻², 5.4·10⁻³, 3.8·10⁻³, 3.6–4.5·10⁻³, 3.5·10⁻³, 3.1–3.3·10⁻³. So there is a plateau near 4·10⁻³ over about two decades. It does not decay. Kuang's bound is 0.01. The supremum decreases in time (0.29, 0.20, 0.12), as Lemma 1 says. Uncertainty of these maxima: 20 % (`t4.log`; sign changes of θ).
- 9.3 **Outcome for d > 0 with an outer pulse** (`t2.log`, `t5.log`). A = 0.55: dispersal (type D). A = 1.0: a trapped sphere of radius 0.642, 0.676, 0.657, 0.656 for δ = 10⁻², 10⁻⁴, 10⁻⁶, 10⁻⁸, at label 4.3, after O (type T). The radius converges, as Theorem 2 says. A = 1.6: trapped at label 1.78, before O (type A).
- 9.4 A first version of 9.2 used the derivative with respect to the grid index in place of log r and gave 10⁻⁶. It is wrong. The logs `*_wrong_units.log` are kept.

---

## 10. What a referee should check first
1. Kuang's F10 to F14 and F12. Theorems 1 and 2 stand on them. A rerun takes 274 minutes on 32 cores by his record.
2. Lemma 3, step 2 and 3: bounds for labels slightly beyond b when x₀ is far from solution 1.
3. Theorem 2, type D, large r.
4. Lemma 2: weight and the estimate of δlog g for r ≫ s.
5. Proposition 3, step 3: gauge condition and constraint propagation on the surface ξ = ξ₁.
6. That type A or type B covers all threshold data.

**Relative confidence, most to least:** Lemma 1; Theorem 1 given its inputs; Section 7; Theorem 2 (i) given its inputs; 4.3; Proposition 3 given its inputs; Theorem 2 (ii) given its inputs; Lemma 2; Theorem 3 as an implication; (K1) to (K3); (M′); (T).

**Not claimed.** Weak cosmic censorship, in the round case or without symmetry. A law for the final mass with strong exterior fields. Any statement on data that never come near solution 1.
