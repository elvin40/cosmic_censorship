# Exterior instability for a past cone that is not spherically symmetric (2026-12-30)

> **Prior-work note (2026-12-30, PRIOR_WORK_4.md A, E).** Section 1.2 is wrong to say that no other instability theorem with a non-spherical cone exists: Zhou (Zenodo 24355964, November 2026, unrefereed, mainly AI-written) claims one for the vacuum cones. Zhou's appendix also claims wrong coefficients in An–Wu (equation 2.19 and the proof of Proposition 2.3), on which this report relies. Not checked. Verify before use.

One author, no second reader. Script and log: `cone_general/checks.py`, `cone_general/checks.log`. No other file was changed.
Labels: PROVED (argument written here), PROVED GIVEN (X) (X is a stated input that I did not prove), CITED (read at the source, proof not checked), FORMAL, NUMERICAL, CONJECTURE.
TeX sources read: An–Wu arXiv:2609.04723 (Sections 1, 2, 3 in part, 4, and 5.1–5.2), Li–Liu 1710.02422 (Sections 1, 3, 4 in part, statements of 5 and 6), Li–Li 2609.15107 and An 2401.02003 (theorems), Rodnianski–Shlapentokh-Rothman 1912.08478 (the data on the cone).

## 0. Results

- 0.1 **Prior work covers a large part of the task.** An–Wu (September 2026) treat non-spherical cones. They prove existence outside a nearly round self-similar cone and trapped surfaces at every small v, for perturbations of size v^λ, λ < κ/2. They have no statement on generic or random data. Their exponent κ/2 is below κ/(1−κ).
- 0.2 **Theorem 1 [PROVED GIVEN the An–Wu estimates].** Nearly round self-similar N, mean blueshift rate κ ∈ (0,1). For each β < κ/2, exteriors without trapped surfaces accumulating at O are meager and shy in C^{0,β} (in v, smooth in angle).
- 0.3 **Theorem 2 [PROVED GIVEN (E)].** Nearly round N that need not be self-similar. The same holds for each β < min(1, κ/(1−κ)). (E) is the An–Wu existence theorem with n angular derivatives in the conclusion. An–Wu prove a version with about 5, for self-similar N.
- 0.4 **Proposition 1 [PROVED].** κ cannot depend on the angle if the torsion and the diameter of the rescaled sections are bounded. So "κ(angle)" is one number. The quantity that can depend on the angle is the rate d(ϑ) of the area element.
- 0.5 **The first failing line for strong incoming shear.** Bounded incoming shear is not enough for the proof. The needed condition is on the *distortion* of the sections. If distances between generators change at an exponential rate m, every constant e^{mt} enters. With loss rate ℓ, the proof needs ℓ to be small against κ (0.05κ already lowers the exponent of solution 1 from 0.63 to 0.33).
- 0.6 **Vacuum cones are outside both theorems.** For the known vacuum examples, incoming shear is of size ε and κ ~ ε². An–Wu need ε much smaller than κ.
- 0.7 **No counterexample was found.** Two formal warnings are in Section 6: a plane-symmetric cone where patterns that vary along the contracting direction do not trap at the linear level, and vacuum cones with concentrated shear where the criterion on round sections fails.
- 0.8 Not proved: any statement on a perturbed echoing interior, cones with large geometry, vacuum, or weak cosmic censorship.

---

## 1. Prior work

| source | cone N | what is proved | what is missing for this task |
|---|---|---|---|
| Christodoulou 2008; Klainerman–Luk–Rodnianski 1302.5951; An–Luk 1409.6270 | Minkowskian (KLR: close to it) | trapped surfaces from strong or localized shear | no singular vertex, no blueshift |
| Li–Liu 1710.02422 | every spherical singular cone | first category, continuous shear | N spherical |
| An 2401.02003 | Christodoulou's self-similar cone | shear in a small disk is sufficient; 2N unstable directions; elliptic construction | N spherical |
| Li–Li 2609.15107 | the same family | interior perturbations with trapping, all exponents below k²/(1−k²); exterior version in a remark | N spherical in the exterior version. In the interior version the actual cone is perturbed, but a naked cone is not assumed |
| **An–Wu 2609.04723** | **non-spherical, nearly round, self-similar** | existence for v ≤ ε₁\|u\|^{1+κ/N}; trapped surface and MOTS on each v-cone if the perturbation is ≈ v^λ in a disk, λ < κ(2N−3)/(2(2N+3κ)) → κ/2 | lower bound needed at every v; no genericity; exponent κ/2 |
| An–Wu 2607.07134 | the same cones, κ < 1/3 | naked exteriors exist | stability side only |
| Li–Zhu 2609.23357 (abstract) | spherical, perfect fluid | trapping by C^{1,α} metric perturbations | N spherical |
| Rodnianski–Shlapentokh-Rothman 1912.08478 | non-spherical, vacuum | naked exteriors | no instability theorem |

- 1.1 An writes that his approach has "the potential to be generalized to other Einstein field equations" and points to the vacuum cones, because the lapse tends to zero there. This is a remark, not a theorem.
- 1.2 *Search.* INSPIRE citation lists of 1710.02422 (28 papers), 2401.02003 (16), 1912.08478 (16), 1409.6270 (51). arXiv: 15 queries. Web: 2. Zenodo: 2. GitHub: 1. I found no other instability theorem with a non-spherical N, and no random or category statement for one. This is not a complete search. I claim no novelty. Theorem 2 is mainly a combination of An–Wu's estimates with the iteration of SHEAR.md.
- 1.3 **A probable misprint in An–Wu.** Their definition of an "(ε,N)-small scale-invariant bound" asks that u(∂_u+b) log Ω and u(∂_u+b)φ be at most ε. But Ω² ≈ |u|^κ gives u∂_u log Ω = κ/2, and ε is much smaller than κ. So the definition, as printed, excludes their own cones. It should ask smallness only for terms with at least one angular derivative, or for differences from κ/2 and from (2κ)^{1/2}. The body (Section 4, first theorem) uses "small self-similar initial data" and is not affected. I use the body.

---

## 2. Setting

### 2.1 Notation
v is constant on incoming cones, u on outgoing cones, N = {v = 0}, O at u = 0, t = −log|u|, r = |u| = e^{−t}. g = metric of the sections S_{u,v}. L = ∂_v, L̲ = ∂_u + b. Ω = lapse, ω(t,ϑ) = Ω² on N. χ, χ̲ = null second fundamental forms, χ̂, χ̲̂ = shears. η, η̲ = torsions, with ∇log Ω = ½(η+η̲). Ric = 2dφdφ. (An–Wu use Ric = dφdφ.) c, C = constants that depend on the class.

### 2.2 The class 𝒩(κ, ε, n)
N is in the class if, on 0 ≤ t < ∞, for all mixed derivatives (r∇)^i(rL̲)^j with i+j ≤ n:
- (2.1) *nearly round, with angular variation:* r^{−2}g − (round metric), rΩtrχ̲ + 2, rΩχ̲̂, η, η̲, r∇log Ω, r∇φ are at most ε;
- (2.2) *bounded:* rL̲log Ω, rL̲φ, rΩ^{−1}trχ, rΩ^{−1}χ̂, rΩ^{−2}Lφ (all scale-invariant) are at most C;
- (2.3) *blueshift:* log ω(t) − log ω(t′) ≤ −κ(t−t′) + C for t ≥ t′, with 0 < κ < 1.

- 2.2.1 Incoming shear, torsion, and scalar gradients are allowed to be nonzero and to stay nonzero up to O. Self-similarity is not assumed.
- 2.2.2 Only a lower rate of the blueshift is assumed.
- 2.2.3 (2.2) contains r(|Ωχ̂|+|Lφ|) ≤ Cω on N. So no outgoing shear survives without a source. See 5.3 for the other case.

### 2.3 Proposition 1: the rate κ does not depend on the angle [PROVED]
(i) Let D(t) be the diameter of S_t in the metric r^{−2}g. For any two generators ϑ₁, ϑ₂ of N
 (2.4) |log ω(t,ϑ₁) − log ω(t,ϑ₂)| ≤ D(t)·sup_{S_t} r|η+η̲|.
So if D·sup r|∇log Ω| = o(t), all generators have the same mean rate κ.
(ii) Let Λ(t,ϑ) be the remaining affine length to O, for affine parameters that agree with u-derivative Ω² = 1 on S₀. If (2.1) and (2.2) hold and ω = e^{−κt+o(t)}, then Λ = e^{−(1+κ)t+o(t)}. So 1+κ is the limit of log Λ/log(area radius of S_t). It does not change if the foliation is replaced by one with a comparable area radius.
*Proof.* (i) Integrate ∇log ω = 2∇log Ω along a shortest curve in S_t. (ii) On N, ds = Ω²du is affine. So Λ = ∫_t^∞ ωe^{−t′}dt′. ∎

- 2.3.1 So a set of angles with κ = 0 next to angles with κ > 0 needs unbounded torsion or sections of growing diameter. A generalization with κ(ϑ) constant along the flow of b is mentioned, but not constructed, in 1912.08478.
- 2.3.2 **What can depend on the angle.** Let J be the area element along a generator, relative to S₀, and J = e^{−2t+∫d}, d = rΩtrχ̲ + 2 (so d = r·div b in the self-similar case). Raychaudhuri's equation in the parameter ρ = J^{1/2} gives, for the lapse Ω_ρ that belongs to ρ,
 (2.5) −∂log Ω_ρ²/∂(−log ρ) = ½ρ²|χ̲̂|² + ρ²(∂_ρφ)² ≥ 0 (components taken in the ρ-parameter), with mean rate κ_ρ(ϑ) = (κ + d̄/2)/(1 − d̄/2), d̄ = time mean of d.
 This rate can depend on the angle, and it can be zero at a point (6.3). In the class above |d| ≤ ε, so κ_ρ = κ + O(ε).
 *Proof.* With affine s: 2ρ″/ρ = −|χ̲̂|² − 2(φ′)². Also Ω_ρ² = Ω²du/dρ up to sign. ∎

### 2.4 Lemma 1: incoming shear does not change the size of outgoing shear [PROVED]
Let θ be a symmetric trace-free tensor on the sections with D̲θ = ½Ωtrχ̲θ + F + (trace part). Then
 (2.6) L̲(J|θ|²) = 2J⟨θ,F⟩.
*Proof.* L̲|θ|² = −2Ωtrχ̲|θ|² − 4Ωχ̲̂^{AC}θ_{AB}θ_C{}^B + 2⟨θ,D̲θ⟩. In dimension 2, θ_{AB}θ_C{}^B = ½|θ|²g_{AC}, and χ̲̂ is trace-free. So the middle term is zero. Then use L̲J = Ωtrχ̲J. ∎
The same holds for Lφ, with J(Lφ)². So the pointwise amplification law survives for strong incoming shear. The difficulty is in the angular derivatives in F.

---

## 3. Which steps of Li–Liu use a spherical N

| step in Li–Liu | use of sphericity | replacement | status |
|---|---|---|---|
| 3.1 Norm 𝒪 (before the existence theorem) | contains δ^{−1}r²‖Ωtrχ̲+2/r, Ωχ̲̂‖ and δ^{−1}r²‖η, η̲‖. **It is infinite as δ → 0 if χ̲̂ or η is not zero on N. This is the first failing line.** | use differences from the values on N | An–Wu, Section 4 |
| 3.2 Gronwall lemma along incoming cones | needs ∫\|Ωχ̲̂\|du ≤ const. This is false if rχ̲̂ does not decay | weights \|u\|^{Cε}; loss e^{Cεt} | An–Wu, Section 3 (first proposition), needs \|rΩtrχ̲+2\| + \|rΩχ̲̂\| small |
| 3.3 Equation for Lφ−φ_N/r, use of ∂_t log ω = −ψ² | N-values are functions of u only | subtract iterates that solve ordinary differential equations along N | An–Wu, Section 3 |
| 3.4 Curvature terms K − r^{−2} | N round | K − K on N | An–Wu, Section 4 |
| 3.5 Elliptic estimates on sections | sections nearly round | the same | needs (2.1) |
| 3.6 h = 1−2m/r and ω monotone | spherical mass | (2.2), (2.3) | hypothesis |
| 3.7 Transport of the shear, lower bound at each angle | η, χ̲̂ ≈ 0 | Lemma 1 for the difference from N, Section 4.2 here | PROVED GIVEN (E) |
| 3.8 Trapping | Ω^{−1}trχ on N = 2h/r | rΩ^{−1}trχ ≤ C on N | Section 4.3 here |
| 3.9 Generic data | noise law | Lemma 2 of SHEAR.md; it uses only that finitely many tensors span each fiber | PROVED |

---

## 4. Theorems

### 4.1 The input
**(E) Existence near N.** For each κ, n, ρ > 0 there are ε₀, n′, C with this property. Let N be in 𝒩(κ,ε₀,n′). Let [t₀,t₁] be given. On the outgoing cone t₀, for 0 ≤ v ≤ δ, let
 𝔞 ≥ max(ω(t₀), r‖Ωχ̂‖, r‖Lφ‖, r‖ω̂‖ in H^{n′}), ω̂ = ∂_v log Ω.
If σ := δe^{t₁}𝔞·e^{ρ(t₁−t₀)} ≤ 1/C, the solution exists for t₀ ≤ t ≤ t₁, 0 ≤ v ≤ δ. With σ(t) the same quantity at t, in H^n:
- (E1) r(Ωχ̂, Lφ, ω̂) ≤ C e^{ρ(t−t₀)}𝔞;
- (E2) the differences from the values on N of log Ω, r^{−2}g, η, η̲, r∇φ, rΩχ̲, rL̲φ are at most Cσ(t).

**What An–Wu prove.** Their theorem in Section 4: (E) with t₀ = 0, self-similar N, about 5 derivatives, n′ = N², σ-weight κ/N, and 𝔞 = A fixed. The dependence on 𝔞 follows from it by scaling:
- 4.1.1 *Scaling [PROVED].* Replace v by 𝔞v/r₀ and lengths by r₀ = e^{−t₀}. Then Ω² becomes Ω²/𝔞 ≤ ω(t)/ω(t₀), and the exterior data have size ≤ 1. Their hypothesis on Ω is only the upper bound Ω² ≤ C|u|^κ. So the condition is δe^{t₁}𝔞e^{ρ(t₁−t₀)} ≤ 1/C.
- 4.1.2 *Restart.* The class 𝒩 does not change under shifts of t. The restart on the cone t₀ > 0 needs n′ derivatives of the solution there. **This is the part of (E) that is not in An–Wu.** Their bounds for the remainder have at most 5 derivatives (their iterates have many).
- 4.1.3 *Self-similarity.* In the parts that I read, An–Wu use bounds of the type (2.1) to (2.3) and not exact self-similarity. I did not check each line.

### 4.2 Theorem A (deterministic) [PROVED GIVEN (E)]
Let 0 < κ < 1, e = κ/(1−κ), 0 < s < min(1,e). There are ε₀, ρ > 0, n₀ with this property. Let N be in 𝒩(κ,ε₀,n₀). Write θ̃ = Ωχ̂(v) − Ωχ̂(0). On the outgoing cone t = 0, for a sequence δ → 0, let
- (4.1) sup_{v≤δ}(‖θ̃‖ + ‖Lφ(v) − Lφ(0)‖)_{H^{n₀}} ≤ δ^s, ‖ω̂‖_{H^{n₀}} ≤ A;
- (4.2) inf_ϑ δ^{−1}∫₀^δ|θ̃|²dv ≥ δ^{2s+2ρ}.

Then closed trapped surfaces accumulate at O.

*Proof.* Put δ = e^{−D}, S = δ^s, A(x) = max(−s,−κx). "Loss" = a factor at most e^{ρD}. Constants C^M, e^{Cε₀D}, and e^{T/M} are losses if M is large and fixed, and then ε₀ small.
1. *Exponents.* Choose τ with (1+2s)/(1+κ) < τ < 1+s. This is possible, since s < e gives (1+κ)(1+s) > 1+2s. For 0 ≤ x ≤ τ, with margins that are multiples of ρ:
 (a) −1+x+A(x) < 0. The left side increases in x; at τ it is −1+τ−s < 0 (τ > s/κ, because s < e gives (1+2s)/(1+κ) > s/κ).
 (b) −1+x+2A(x) < −s. At x = 0 this is s < 1. At x = s/κ it is s < e. For x > s/κ it is x < 1+s.
2. *Legs.* T = τD, t_j = jT/M. On the cone t_j let Z_j bound r(|Ωχ̂|, |Lφ|), Y_j bound r|ω̂|, in H^{n_j}, and 𝔞_j = max(sup ω(t_j), Z_j, Y_j). Claim: Z_j ≤ loss·(S + ω̄_j), and Y_j has the same bound plus loss·Ae^{−t_j}, with ω̄_j = Ce^{−κt_j}. So 𝔞_j ≤ loss·δ^{−A(t_j/D)}. By (a), (E) applies on the next leg.
3. *Lapse.* L̲ω̂ = Ω²(K, |η|², …) + Ωχ̂·Ωχ̲̂ + Lφ·L̲φ + ΩtrχΩtrχ̲. There is no term with ω̂ as a factor. By (E2) the sources are at most r^{−2}·loss·(Z_j + ω̄_j + σ𝔞_j). So r|ω̂| gains e^{−T/M} per leg, up to sources. Since κ < 1, Y_{j+1} obeys the claim.
4. *Shear.* Subtract the equation of Ωχ̂ on N. θ̃ satisfies the hypothesis of Lemma 1, up to a trace of size loss·σω̄, with
 (4.3) |F| ≤ r^{−2}·loss·σ(t)·(ω̄ + 𝔞).
 The terms are: L_{b̃}θ_N and (Ωtrχ̲)˜θ_N, both ≤ σω̄; the lapse difference times ω̄; Ω²∇η̃ ≤ ω̄σ; (Ωtrχ)˜Ωχ̲̂ ≤ σ𝔞 (by Raychaudhuri); Ωtrχ_N(Ωχ̲̂)˜ ≤ ω̄σ. A tilde denotes the difference from N. For the scalar field the same holds, with L̲φ in place of χ̲̂.
 By (b), ∫r|F|dt ≤ e^{−5ρD}S. So Lemma 1 gives r|θ̃|(t) = (r J^{−1/2})·|θ̃|(0) + O(e^{−5ρD}S) along each generator of the cone v, and |log(r²/J)| ≤ Cεt is a loss. The H^{n}-version follows in the same way with a loss. This proves the claim for Z_{j+1}.
5. *Generators.* Two generators, of the cones v and 0, that meet at (t,ϑ) are at t = 0 at distance at most loss·sup σω̄ ≤ e^{−6ρD}. (4.1) bounds ∇θ̃ by S. So (4.2) gives, on the cone T, inf_ϑ δ^{−1}∫₀^δ r²|θ̃|²dv ≥ δ^{2s+4ρ}.
6. *Trapping.* ∂_v(Ω^{−1}trχ) ≤ −Ω^{−2}|Ωχ̂|², and Ω²/ω ∈ [½,2]. On N, rΩ^{−1}trχ ≤ C. Also |Ωχ̂|² ≥ ½|θ̃|² − C r^{−2}ω̄². So at v = δ, t = T
 (4.4) rΩ^{−1}trχ ≤ C + Cδe^Tω̄ − c e^{T}ω̄^{−1}δ·δ^{2s+4ρ}.
 The second term is small. The last one is −e^{(τ(1+κ)−1−2s−Cρ)D} → −∞. (E2) and (2.1) give trχ̲ < 0. So the sphere (δ,T) is trapped. T → ∞ as δ → 0. ∎

- 4.2.1 In step 6, ω ≤ ω̄ is used. So a stronger blueshift only helps.
- 4.2.2 `checks.py` part 1 scans the conditions. The largest s agrees with min(1,e) to 0.004 for seven values of κ.
- 4.2.3 *Loss rate.* If all losses are e^{ℓt} and ℓ is not small, the exponent falls. For κ = 0.386: 0.626, 0.556, 0.334, 0 for ℓ/κ = 0, 0.01, 0.05, 0.2. NUMERICAL.

### 4.3 Theorem 2 (generic data) [PROVED GIVEN (E)]
Let 0 < κ < 1 and 0 < β < min(1, κ/(1−κ)). There are ε₀ and n₀, which depend on κ and β, such that the following holds for **every** N in 𝒩(κ,ε₀,n₀). Fix the lapse and the scalar field on the outgoing cone, smooth in the angle, with ‖Lφ(v) − Lφ(0)‖ ≤ Av^β. Let X_β be the space of shears k in C^{0,β}([0,1];H^{n₀}) with k(0) fixed by N (free data as in SHEAR.md 1.4, with the metric of S₀ in place of the round one).
- (i) The shears in X_β whose exterior has no closed trapped surfaces accumulating at O are contained in a countable union of closed sets with empty interior.
- (ii) There is a Gaussian noise law W that depends only on κ, β, and the metric of S₀, such that for every k ∈ X_β the exterior with shear k + W almost surely has such trapped surfaces. So the set in (i) is shy.

*Proof.* (ii) W is the noise of SHEAR.md Lemma 2, with exponent p slightly above β. The Ψ_j are replaced by their trace-free parts for the metric of S₀. They still span each fiber, since S₀ is nearly round. θ̃ = ½(k(v)−k(0)+W) + O(v). Lemma 2 is uniform in the shift. So (4.2) holds for infinitely many δ = 2^{−m}, almost surely, for s < β < p with p − s small. (4.1) holds since p > β. Apply Theorem A. (i) Let E_m be the set of k with inf_ϑ(δ^{−1}∫₀^δ|k−k(0)|²)^{1/2} ≤ 4δ^{s+ρ} for all δ = 2^{−j}, j ≥ m. E_m is closed. By (ii), k + cW leaves every E_m almost surely, for each c > 0, and cW is small in X_β with positive probability. So E_m has empty interior. Theorem A gives trapping outside the union. ∎

- 4.3.1 *Meaning for rough data:* as in SHEAR.md 1.3 (uniform statement for smooth approximations).
- 4.3.2 *Exponent for β ≥ 1.* Condition (b) at x = 0 is the only reason for β < 1. An–Wu's iteration should remove it: their iterates depend on the data through ordinary differential equations, so the difference of two exteriors has sources proportional to the difference, and the remainder is of order σ^N. This would give all β < κ/(1−κ). FORMAL, not written out.

### 4.4 Theorem 1 (no unproved extension) [PROVED GIVEN An–Wu Sections 3 and 4 as printed]
Let N be a nearly round self-similar cone in the sense of An–Wu, 0 < κ < 1, β < κ/2, and N-smallness ε ≤ ε₀(κ,β). Then (i) and (ii) of Theorem 2 hold.
*Proof.* Use one leg, t₀ = 0, 𝔞 = A. Existence holds for δe^{(1+ρ)t} ≤ c. In step 4 use pointwise bounds. (Ωtrχ)˜ is at most σ(ω̄ + Z̃²), with Z̃ = r sup(|θ̃|,|Lφ−Lφ_N|), so |F| ≤ r^{−2}loss·δe^t(ω̄ + Z̃²). With T = τD, τ < 1 close to 1, the conditions are −1+τ(1−κ) < −s (s < κ), −1+τ−2s < −s (true), and τ(1+κ) > 1+2s (s < κ/2). Steps 5 and 6 are unchanged. ∎
This is An–Wu's exponent. New here: the lower bound is needed only in the mean over v, at a sequence of δ, and this is what noise satisfies. For the spherical self-similar cone (ε = 0) it holds for all κ < 1.

### 4.5 With localized noise
If the noise acts only in a disk, use An–Wu's Section 5.2 (deformed sphere). Their argument needs the focusing term to exceed e^{2Cεt}. Theorem A has such room. FORMAL.

---

## 5. Weakest hypotheses

- 5.1 **What the proof really needs of N.** (1) bounded rescaled curvature, torsion, and lapse rate; (2) a lower rate κ > 0; (3) distances between generators, area element, and n₀ angular derivatives change by at most e^{ℓt}, ℓ much smaller than κ; (4) (2.2) for Ω^{−1}χ̂ and Ω^{−1}Lφ. Closeness to the round sphere is needed only to have (3) and the elliptic estimates.
- 5.2 **Large bounded geometry: first failing line.** Proposition after "First-step estimates" in An–Wu, the line "|(−u)Ωtrχ̲+2| + |(−u)Ωχ̲̂| = o(δ)". Without it, r∇^jΩχ̂ grows like e^{jmt}, m = distortion rate. The energy estimate for the remainder is less sensitive: the weight (|u|/v)^{2N} gives a good term with factor N, which absorbs bounded coefficients if N is large. So I expect Theorem 2 for every bounded geometry with *subexponential* distortion. CONJECTURE. This includes incoming shear that never decays, if it only twists (differential rotation: distortion grows like t).
- 5.3 **If outgoing shear survives on N.** Suppose that (2.2) fails and J^{1/2}(|Ωχ̂|,|Lφ|) on N tends to a limit q(ϑ).
 - inf q > 0: trapped surfaces accumulate for all bounded exteriors that are continuous at N, given (E). *Proof:* one leg, S = 1, (1+κ)τ > 1, τ < 1. ∎
 - q = 0 on a part of the sphere only: the sources in (4.3) have size σ·1. The same proof gives noise exponents p < κ/(3+κ) only (0.114 for κ = 0.386). FORMAL: the subtraction of the surviving part was not written in detail.
- 5.4 **Formal exponent with distortion.** Let angular derivatives grow like e^{mt} and J = r²e^{dt}. Diffraction is small while δe^{(1−κ+2m)t} ≤ 1. Focusing wins when (1+κ−d)t > (1+2s)D. So trapping before diffraction needs
 (5.1) s < (κ − m − d/2)/(1 − κ + 2m).
 With m = d = 0 this is κ/(1−κ). FORMAL. So distortion, not shear size, competes with κ.

## 6. Attempts at a counterexample

- 6.1 **κ(ϑ) that vanishes on a set.** Excluded by Proposition 1 in the class, and in each geometry with bounded torsion and diameter.
- 6.2 **Strong incoming shear, plane symmetry.** Metric −4|u|^κdudv + u²(e^{2mt}dx² + e^{−2mt}dy²) on a torus. Its cone satisfies the constraint with κ = m² + ψ². So κ ≥ m². For a linear wave Ψ/r with angular frequency k, put w = ∂_vΨ, and let the data be w = v^s. If k_y ≠ 0 (contracting direction), at late times, with τ_* = const·k_y²e^{(1−κ+2m)t},
 (6.1) w = Γ(s+1)v^s(τ_*v)^{−s/2}J_s(2(τ_*v)^{1/2}). PROVED (power series; exact in the variable τ_* = ∫k²…dt).
 - So the wave disperses after τ_*v = 1. Its focusing at δe^{(1−κ)t} = 1 grows as δ → 0 if and only if s < (κ − m/2)/(1 − κ + m). `checks.py` part 3 confirms the rates.
 - If κ ≤ m/2 (possible, since only κ ≥ m² is required), **no such pattern traps at the linear level, for any Hölder exponent s ≥ 0.** The amplitude law (Lemma 1) then fails after a finite number of scales.
 - It is **not** a counterexample for full noise. The mean over y (k_y = 0) is not dispersed. Noise has such a component almost surely, and it traps for s < κ/(1−κ) at the linear level. The sections are tori, not spheres.
 - *Conclusion:* a theorem of the form "every nonzero angular pattern is amplified" is false at the linear level in this geometry. A theorem for noise is not refuted.
- 6.3 **Vacuum self-similar cones.** With Ω² ~ |u|^κ here (κ is twice the constant in 1912.08478), the constraint is div b = P − 2κ to leading order, P = ¼|∇⊗̂b|² ≥ 0, mean of P = 2κ. Take axisymmetric data; P = 0 at the poles.
 - At a pole: d = −2κ, distortion rate κ, and κ_ρ = 0 by (2.5). The generator at the pole has no blueshift relative to its own area radius. But the area shrinks faster, and this makes up for it. (5.1), derived again with these rates, gives s < κ/(1+κ) > 0.
 - The rest of the section at late times is filled by generators that start near an *expanding* circle b^θ = 0. There the shear loses amplitude, with d = P − 2κ. The exponent on round sections is (κ − d/2)/(1−κ). It is positive only if **P on this circle is less than twice its mean.**
 - Numbers for exponent/κ at small κ: P ∝ sin²: 0.50; sin⁴: 0.125; sin⁸: −0.46. For the plateau profile of 1912.08478, P is almost constant away from the poles, and the value is about 0.99. NUMERICAL, leading order in ε.
 - So for concentrated twist (sin⁸) the criterion on round sections fails for every noise exponent. A sphere deformed toward a pole gives exponent 0 at leading order: focusing e^{(1+3κ)t} minus the cost e^{2κt} of a disk of size e^{−κt}, before diffraction at e^{(1+κ)t}. So neither mechanism gives a positive exponent. **This is the best candidate that I have for a cone where noise does not trap.** It is FORMAL: next-order terms, twisting, and other surfaces were not examined. Existence of naked exteriors for this profile is also not known (1912.08478 needs its plateau profile).
- 6.4 **Smooth noise.** Noise flat at v = 0 does not reach the condition (4.2). This is the known limit (WCC.md 3.7.1).

## 7. Perturbed interior of echoing solution 1

κ = 0.386 (mean of a), e = 0.629. Theorem 2 would give trapping for almost all shear noise of exponent below 0.629, outside each cone that satisfies the hypotheses. Needed:
- 7.1 **Hypothesis on the interior.** In a suitable gauge, the past cone N of the first singular point satisfies, for some c > 0, with X = each rescaled quantity in (2.1), (2.2) and X₁ = its value for solution 1,
 Σ_{i+j≤n₀}|(r∇)^i(rL̲)^j(X − X₁)| ≤ ε₀e^{−ct} (or only ≤ ε₀ for all t).
 Then N is in 𝒩(κ,Cε₀,n₀): the echoing functions are spherical and bounded, and log ω + κt is bounded, since it is periodic for solution 1.
- 7.2 This hypothesis is a nonlinear statement: data on the threshold near solution 1 converge to it, with n₀ derivatives along the cone. ROUTE_NEAR.md reports decay of all resolved non-spherical modes. That is linear and NUMERICAL. No nonlinear theorem exists.
- 7.3 (E) is then needed for a cone with rL̲φ and rL̲log Ω periodic in t in place of constant. I found no obstacle in An–Wu, but this case is not in their statement.
- 7.4 κ = 0.386 is above 1/3. The construction of naked exteriors (2607.07134) needs κ < 1/3; the instability argument does not.
- 7.5 To pass from "each fixed interior" to random full data, use WCC.md 3.8.1. The noise must act at the first singular label V. If noise also acts before V, then 7.1 must hold for almost every interior. This is link L2 of WCC.md, and it is open.

## 8. Unproved steps, with first failing lines

| no. | step | first line that is not proved |
|---|---|---|
| 8.1 | (E), n derivatives and restart | An–Wu, bootstrap assumption of Section 4.1: remainder bounds for ∇^j, j ≤ 5 only |
| 8.2 | (E), cones that are not self-similar | An–Wu, theorem of Section 4.1 assumes self-similar data; the general statement in their introduction uses the definition with the misprint (1.3) |
| 8.3 | (E), uniform constant when Ω² is only bounded above | 4.1.1 uses their statement literally; not checked in the proof |
| 8.4 | exponents ≥ 1 | condition (b) at x = 0 (4.3.2) |
| 8.5 | large geometry | 5.2 |
| 8.6 | vacuum | ε ≪ κ in An–Wu; there κ ~ ε² |
| 8.7 | interior near solution 1 | 7.1 |
| 8.8 | trapped surfaces near O imply complete null infinity | open without symmetry (WCC.md L6) |

LILIU_HIGHER.md (in progress) treats spherical N. It does not supply 8.1. It is the model for it.

## 9. Confidence (my judgment)

| statement | probability that it survives a second reader |
|---|---|
| Proposition 1, Lemma 1, formula (6.1) | 95 % |
| Theorem 1, given An–Wu | 85 % |
| Theorem A and Theorem 2, given (E) | 78 % |
| (E) is true for the class of 2.2 | 85 % |
| An–Wu (preprint, not refereed) is correct in Sections 3 and 4 | 80 % |
| conjecture 5.2 | 65 % |
| the vacuum candidate 6.3 is a real obstruction | 20 % |

Check first: (1) step 4 of Theorem A, the list of terms in (4.3), mainly the shift term; (2) 4.1.1, the scaling; (3) step 3, the lapse; (4) the area rates in 6.3.

**Plain meaning.** If the light cone behind a naked singularity is almost round, small rough gravitational waves from outside almost surely make trapped surfaces next to the singularity, even if the cone itself is not symmetric. This rests on a recent unrefereed theorem and, for the best exponent, on an extension of it that nobody has written. It does not say that singularities have such cones, and for strongly twisted vacuum cones the argument can fail.
