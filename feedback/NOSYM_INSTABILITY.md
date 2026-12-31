# Instability of singular past cones without symmetry and without a nearby model solution (2026-12-30)

System: Ric = 2 dφ⊗dφ, □φ = 0. One author, no second reader. Script and log: `nosym/checks.py`, `nosym/checks.log`.
Labels: **PROVED** (argument written here, from the cited theorems named in the statement); **CONDITIONAL** (on a named statement); **NUMERICAL**; **CONJECTURE**; **CITED** (statement read at the source, proof not checked).

## 0. Results

| no. | statement | label |
|---|---|---|
| 0.1 | *Threshold formula.* The outgoing energy per unit solid angle that traps a section of any incoming cone N is E = (2/β₀)·e^{−t−B}·A. Here e^{−2t} is the area element, B ≥ 0 is the accumulated shear and scalar flux of N (the blueshift exponent), and A is the local form of 1−2m/r. No symmetry, no smallness | PROVED (Section 3) |
| 0.2 | *Theorem 1.* If E → 0 on a sequence of sections of N, then smooth exterior perturbations with arbitrarily small energy norm, supported in 0 < v < δ, produce closed trapped surfaces arbitrarily near O. The interior and N do not change. N may have any behavior at O | PROVED given Lemma E (thin-strip existence). In vacuum Lemma E is published. For the scalar field its proof is in 4.1, with the top-order elliptic step in outline only |
| 0.3 | The hypothesis of 0.2 holds if A grows slower than e^{t+B}. It always holds in spherical symmetry with m ≥ 0. Its angular mean holds if the Hawking mass ratio 2m/r is bounded below | PROVED (3.4, 3.5) |
| 0.4 | *Theorem 2 (size of the exceptional set).* For each fixed N as in 0.2, the exteriors without trapped surfaces accumulating at O are contained in a set that is meager and shy in L²_vH^k. For bounded exteriors it has infinite codimension in the sense of Christodoulou | PROVED, same input |
| 0.5 | *Theorem 3 (stronger norms).* In L^p_v, p > 2, and in L^∞_v (scale-critical, the class next to BV), the same follows if a strip estimate with loss rate ℓ holds. L^∞ needs blueshift faster than loss. Finite p needs no blueshift | CONDITIONAL on (Q_ℓ), Section 6 |
| 0.6 | **Limit of the result.** In the energy norm the mechanism also acts at regular points, for example in Minkowski space. So Theorems 1 and 2 are correct instability theorems, but in this norm they do not separate naked singularities from regular points. They are **not** weak cosmic censorship | Section 7 |
| 0.7 | First unproved statement for the scale-critical class: (Q_ℓ) with ℓ smaller than the blueshift rate, on cones that are not nearly round | Section 6, 8 |

---

## 1. Prior work

### 1.1 What is already proved, and by whom

| source | what it proves | relation to this file |
|---|---|---|
| Christodoulou 1999, Ann. of Math. 149 | spherical symmetry, BV data: each exceptional datum has a two-parameter family that meets the exceptional set only at that datum | model for Theorem 2 (iii) |
| **Luk–Rodnianski, arXiv:1301.1072**, theorem "Formation of trapped surfaces" and the remark after it [read in TeX] | **Vacuum, no symmetry, arbitrary smooth incoming cone:** if outgoing shear energy exceeds a cone integral, a trapped surface forms. The remark says that the hypothesis holds near the vertex of a cone that is close to a regular vertex | **The deterministic part of Theorem 1 in vacuum is essentially theirs.** They do not treat singular vertices, a scalar field, small norms, or genericity |
| Luk–Rodnianski, arXiv:2009.08968, theorem "Theorem 3 in LR2" and Section on trapped surfaces [read in TeX] | existence in a strip of arbitrary length in u and width ε, for shear in L²_v; the limit of short pulses is a null dust shell | existence input in vacuum |
| Synge; Gibbons; Penrose | collapse of a null shell | the limit δ → 0 of the present construction |
| Christodoulou 2008; Klainerman–Rodnianski; Klainerman–Luk–Rodnianski 1302.5951; An–Luk 1409.6270 | trapped surfaces from short or scale-critical pulses, N equal or close to a Minkowski cone | mechanism |
| Zhao–Hilditch–Valiente Kroon 2304.01695 [abstract] | the same for the scalar field, N Minkowskian | mechanism |
| Li–Liu 1710.02422 | every spherical singular cone with 2m/r not → 0; first category, continuous shear | stronger norm, but N spherical |
| An 2401.02003 (Ann. of Math. 201 (2025)) | Christodoulou's self-similar cone, anisotropic horizon, codimension 2N for each N | stronger norm, one family |
| Li–Li 2609.15107; Li–Li–Zhu 2609.23357 | interior perturbations of self-similar examples (scalar field, fluid) | one family |
| **An–Wu 2609.04723** | nearly round self-similar cones, not spherical; Hölder perturbations | stronger norm, near a class of models |
| Zhou, Zenodo 24355964 (AI-written, not refereed) | small shear in L^∞ and a dense G_δ set, for a class of vacuum cones | stronger norm, one family |
| Luk–Moschidis 2204.09855 [read: theorem] | no trapped surfaces if data are small in B^{3/2}_{2,1}×B^{1/2}_{2,1}; small H^s data, s < 3/2, can contain trapped surfaces | explains 0.6 |
| Carruth 2608.11706 [abstract] | short pulses from small-data theory by rescaling | alternative existence input |
| CONE_GENERAL.md, SHEAR.md (project) | nearly round cones, Hölder noise, exponent κ/(1−κ), conditional on (E) | special case of Theorem 3 |

### 1.2 An error in a printed formula
The proposition in 1301.1072 that solves for trχ on the incoming cone uses ∂_u trχ + ½trχ̲trχ = −2K+2div ζ+2|ζ|². The Gauss equation K = −ρ̌−¼trχtrχ̲ turns their first equation into the same equation with coefficient **1**, not ½. Check on the Minkowski cone r = 1−u: the residual is 0 with coefficient 1, and 2/r² with ½ (`checks.py`, part 1). The factors exp(½∫trχ̲) in their inequalities must be exp(∫trχ̲). With this change their criterion is (3.4) below, and in Minkowski space it is Christodoulou's M > 2(1−u*). I read the arXiv source, not the journal version. Their theorem survives with the corrected inequality.

### 1.3 Search
arXiv listing queries (four, to 2026-12-30), five web searches, TeX of 1301.1072, 2009.08968, 1302.5951, 2204.09855, OpenAlex citation list of 1301.1072 (40 newest), three Zenodo queries, two GitHub queries, and the lists in PRIOR_WORK_4.md. The INSPIRE queries of this session returned wrong records, so the forward lists of Christodoulou 1999, An–Luk, and An 2401.02003 are those of PRIOR_WORK_4.md. Semantic Scholar returned nothing.
**Not found:** a theorem for arbitrary singular cones without symmetry; a genericity statement for them; formula (3.3). This is not proof of novelty. The method is that of Luk–Rodnianski and the shell picture is old.

---

## 2. Setting and hypotheses

### 2.1 Geometry
S₀ is a spacelike sphere. C₀ is the outgoing null hypersurface from S₀, N the incoming one. Coordinates: u on N, v on C₀, v = 0 on N, L = ∂_v, L̲ = ∂_u+b, g(L,L̲) = −2Ω², b = 0 on N, Ω = 1 on S₀ and C₀. k = Ω^{−2}L̲ is the affine tangent of N, so g(L,k) = −2. J(·,ϑ) is the area element along a generator, J = 1 on S₀. dσ = area measure of S₀. θ_k, θ_L = expansions, so ∂_vJ = Jθ_L. P := (Ωχ̂, √2 Lφ), |P|² = |Ωχ̂|²+2(Lφ)².

**(H1)** N is a smooth null hypersurface without crossing generators, on the side of O. θ_k < 0 on S₀, and J → 0 along every generator. *Nothing else is assumed at O.*
- By (3.1) θ_k < 0 on all of N. So the level sets S_ε = {J = ε} are smooth sections for all ε below the infimum of J on any fixed compact part.
- "O is the first singular point and its past cone is regular up to O" means: the solution is smooth in the past of O including N, and (H1). O is an ideal point.

**(H2)** There are sections S_n of N that leave every compact part, with sup_{S_n}(Jθ_L)⁺ → 0.

**(H2′)** The same with ∫(Jθ_L)⁺dσ → 0 in place of the supremum.

### 2.2 Exterior data
Free data on C₀: conformal metric, lapse Ω, and f = Lφ. Exterior perturbations change f (scalar field) or the conformal metric (vacuum) for v > 0 only. By causality the interior and N do not change.

---

## 3. Focusing without symmetry: exact formulas

### 3.1 Blueshift exponent [PROVED]
Along a generator with affine parameter λ, R := √J satisfies, from Raychaudhuri's equation dθ_k/dλ = −½θ_k²−|χ̲̂|²−2(kφ)²,
 (3.1) R″ = −½R(|χ̲̂|²+2(kφ)²) ≤ 0.
Let t := −log R, β₀(ϑ) := |R′| on S₀ (= ½|θ_k|), and
 a := 2(|χ̲̂|²+2(kφ)²)/θ_k² ≥ 0, B(t,ϑ) := ∫₀^t a dt′.
Then
 (3.2) |R′| = β₀e^{B}, |θ_k| = 2β₀e^{t+B}.
*Proof.* θ_k = 2R′/R. d log|R′|/dλ = R″/R′, and dt/dλ = |R′|/R. So d log|R′|/dt = −R″R/R′² = a. ∎
- a is dimensionless and does not depend on the scaling of k. B is nondecreasing: **the blueshift relative to the local area radius cannot be negative.** In spherical symmetry a = (r kφ/kr)², which is ψ² in Li–Liu's notation; on the self-similar cone a = k² (`checks.py`, 1b). Its mean rate is the project's κ = ⟨μ/(1−μ)⟩ if 2m/r stays away from 1.

### 3.2 Threshold [PROVED]
Put A := −¼Jθ_Lθ_k. It does not depend on the scaling of L and k. In spherical symmetry A = (1−2m/r)/r₀², where r₀ is the radius of S₀. Then
 (3.3) **h := Jθ_L = (2/β₀)·e^{−t−B}·A.**
*Proof.* Jθ_L = 4A/|θ_k| and (3.2). ∎
Along N, h also solves dh/dλ = −2J(K−div ζ−|ζ|²−|∇φ|²) (affine sections). So
 (3.4) h = θ_L(S₀) − 2∫J(K−div ζ−|ζ|²−|∇φ|²)dλ.

### 3.3 Meaning
A null shell of energy density E(ϑ) dσ along N lowers ∂_vJ by exactly E(ϑ) at all later sections, because J|P|² is constant along generators to leading order (4.4). So h(S) is the energy that traps S. Geometry enters by the three factors: size e^{−t}, blueshift e^{−B}, and distance from being trapped A.

### 3.4 When (H2) holds [PROVED]
- (i) (H2) holds if sup_{S_n} A⁺e^{−t−B} → 0. So it is sufficient that A is bounded above, or grows slower than e^{t}. **No blueshift is needed.**
- (ii) *Spherical symmetry, m ≥ 0, r → 0 at O:* A ≤ 1/r₀². So (H2) always holds, also if 2m/r → 0 on N.
- (iii) *Bounded scale-invariant geometry,* |Jθ_Lθ_k| ≤ C: (H2) holds with h ≤ Ce^{−t}.
- (iv) The equality (3.4) shows what (H2) means: along a sequence, θ_L(S₀) equals the total curvature integral on each generator.

### 3.5 Proposition 1 (mean form, no geometric bound) [PROVED]
Let m_H be the Hawking mass and r_A the area radius of S_ε = {J = ε}, r_A = r₀√ε, 4πr₀² = |S₀|. If θ_L ≥ 0 on S_ε, then
 (3.5) **∫h dσ ≤ (8π/(β_*r₀))·(r_A−2m_H)·e^{−B_*}**,
 where β_* = min β₀ and B_* = min_{S_ε}B.
So (H2′) holds if θ_L ≥ 0 and r_A − 2m_H → 0 on a sequence, in particular if 2m_H/r_A ≥ −C.
*Proof.* On S_ε, dA = ε dσ and e^{−t} = √ε. The definition 2m_H/r_A = 1+(1/16π)∫θ_Lθ_k dA gives ∫A dσ = −¼∫θ_Lθ_k dA = 4π(1−2m_H/r_A). By (3.3), ∫h dσ ≤ (2/β_*)√ε e^{−B_*}·4π(1−2m_H/r_A), and √ε = r_A/r₀. This is (3.5). ∎
- Physical meaning: the necessary energy is the mass that is missing to make 2m = r, reduced by the blueshift.
- *Not proved:* a lower bound for 2m_H/r_A on the sections of a general singular cone. For a solution with a regular interior the Hawking mass of a distorted sphere can be negative.

---

## 4. Existence in a thin strip, and transport of the energy

### 4.1 Lemma E [CITED in vacuum; scalar field: proof below, top-order elliptic step in outline]
Fix a smooth compact part N* = {0 ≤ u ≤ u*} of N, n ≥ 4, and Λ. Let Ω be smooth on C₀, and let the free data on C₀ satisfy ‖(Ωχ̂, Lφ)‖_{L²_v([0,δ];H^{n+3})} ≤ Λ (smooth, but no bound on v-derivatives). There are δ₀ > 0 and C, which depend on N*, n, Λ, and the lapse only, such that for δ ≤ δ₀ the smooth solution exists on [0,u*]×[0,δ]×S², and
- (4.1) Ωχ̂, Lφ are bounded in L²_vL^∞_uH^n; trχ is bounded in L^∞H^n;
- (4.2) the metric, b, η, Ωχ̲, ∇φ, L̲φ, K differ from their values on N by at most Cδ^{1/2} in L^∞_uL^∞_vH^{n−1}.

*Vacuum:* this is Theorem 3 of Luk–Rodnianski, quoted in 2009.08968 (u-interval of any length, δ depending on it).

*Proof for the scalar field.* I use the null structure, renormalized Bianchi, wave, and elliptic-transport equations of Li–Liu (1710.02422, Section 2), as in LILIU_HIGHER.md, Sections 3 to 5. Here no weight in |u| is needed, because u* is fixed. All constants may depend on N*.
1. *Two types.* Type 1: P₁ ∈ {Ωχ̂, Lφ, ω = ∂_v log Ω, β̃ = Ωβ−Lφ∇φ} and angular derivatives. They are measured in L²_v on outgoing cones, and the low orders in L²_vL^∞_u. Type 0: {γ, Ω, b, η, η̲, ∇φ, K, σ̌, Ωχ̲, L̲φ, β̲̃, ω̲}. The low orders are in L^∞; the top orders are in L²_u for each v. The third type is Q = trχ′ and ∇trχ′, with DQ = −|P₁|²+…, so Q is bounded by data + Λ_*², where Λ_* bounds P₁.
2. *Count.* Each quantity has a boost weight: type 1 and Q have +1; γ, Ω, η, η̲, ∇φ, K, σ̌ have 0; Ωχ̲, L̲φ, β̲̃, ω̲ have −1. All equations are homogeneous. So the error terms in the energy identities of the pairs (∇^iLφ,∇^i∇φ), (∇^iβ̃,∇^i(K,σ̌)) have total weight +1, and those of (∇^i∇φ,∇^iL̲φ), (∇^i(K,σ̌),∇^iβ̲̃) have −1. The list of the 82 error terms (`terms.py`, checked by `checks.py`, part 2) gives: at most two factors of type 1 in the first two pairs, and then the third factor has weight −1, so it is not Q; at most one factor of type 1 in the last two pairs.
3. *Bounds of the space-time integrals.*
 - no type 1 factor: ≤ Cδ (integrate in v; top orders in L²_u for each v);
 - one: ≤ Cδ^{1/2} by Cauchy–Schwarz in v;
 - two, both on top order or one low: ≤ C₀∫₀^u‖P₁‖²_{L²_v}du′ + εsup_v‖type 0 flux‖² + C_ε∫₀^u‖P₁‖²_{L²_v}du′, where C₀, C_ε depend on the type 0 quantities of weight −1 only.
4. *Bootstrap.* Assume that type 0 norms are at most 2K₁, where K₁ is their bound on N* ∪ C₀. The last two pairs and D-transport of all type 0 quantities have sources with at most one type 1 factor, so they change by at most C(K₁,Λ_*)δ^{1/2}. (On C₀ the initial values are within Cδ^{1/2} of those on S₀: LILIU_HIGHER.md 4.2, with L²_v bounds of P₁.) The first two pairs give, by Gronwall in u, Λ_* ≤ C(K₁,u*)(Λ+1)+C(K₁,Λ_*)δ^{1/2}. Low orders of P₁: D̲P₁ = (weight −1)·P₁+type 0+Q·(weight −1), integrated in u for each v. ω: D̲ω has no term with ω and its sources have at most one type 1 factor. Elliptic systems for η, η̲, ω̲, χ̂, χ̲̂ at order n+1 are used on spheres with K bounded in H^{n−1}; the sources of μ, μ̲, ω̸̲ have at most one type 1 factor.
 For δ ≤ δ₀(K₁,Λ,u*) the assumption is improved.
5. *Continuation:* local existence from two null hypersurfaces (Cabet–Chruściel–Wafo 1406.3009; Luk 1107.0898) and persistence of regularity, as in LILIU_HIGHER.md 7.1, 7.2. ∎
- *What a second reader must check:* the closure of the order-(n+1) elliptic estimates in step 4 with sources only in L¹_v or L²_v. The term list is the one of LILIU_HIGHER.md; I did not derive it again.

### 4.2 Transport law [PROVED from Lemma E]
 (4.3) |(∫₀^δJ|P|²dv)^{1/2}(u,ϑ) − (∫₀^δ|P|²dv)^{1/2}(0,ϑ)| ≤ Cδ^{1/2},
 (4.4) **∂_vJ(u,δ,ϑ) = h(u,ϑ) − ∫₀^δ|P|²(0,v,ϑ)dv + O(δ^{1/2}).**
*Proof.* For the trace-free tensor Ωχ̂ and for Lφ, L̲(J|P|²) = 2J⟨P,F⟩, where F contains no term with L̲-expansion or χ̲̂ times P (CONE_GENERAL.md, Lemma 1; it needs no smallness). F consists of type 0 terms and trχ·(type 0), so |F| ≤ C. Hence |∂_u(J^{1/2}|P|)| ≤ C along the integral curves of L̲. These curves move by O(δ) in ϑ, since ∂_vb = O(1). The norms in (4.1) bound ∂_ϑP in L²_v. This gives (4.3).
 For (4.4): ∂_v(Ω^{−2}Ωtrχ) = −Ω^{−2}(½(Ωtrχ)²+|P|²). Between 0 and δ, log Ω² changes by ∫|ω| ≤ Cδ^{1/2}, and J by O(δ). ∎
- NUMERICAL test in spherical symmetry (`checks.py`, part 3; strong scalar flux on N; three pulse energies; four values of δ): the error in (4.4) is 0.019, 0.0050, 0.0013, 0.0003 for δ = 0.04, 0.01, 0.0025, 0.0006. It tends to 0, at the rate δ in this case. The sign change is at the predicted energy.

---

## 5. Theorems in the energy class

### 5.1 Theorem 1 [PROVED given Lemma E]
Let N satisfy (H1), (H2). Let any smooth exterior datum be given on C₀. For each η > 0 there are δ < η and a smooth perturbation ψ of φ on C₀, supported in 0 < v < δ, with
 sup|ψ| < η, sup_ϑ∫₀^δ|Lψ|²dv < η,
such that the development contains a closed trapped surface S′ in 0 < v ≤ δ, as near to O as desired (in the sense u → O along N).
With (H2′) in place of (H2) the same holds with ∫∫|Lψ|²dvdσ < η instead of the second bound.
*Proof.*
1. Choose n with sup h⁺(S_n) < η/4 and a u-function on N with S_n as a level set {u = u*}. (Any two disjoint sections are level sets of a smooth function with ∂_u along the generators.)
2. Let E(ϑ) be smooth with E > h⁺ on S_n and sup E < η/2 (or ∫E dσ < η/2). Let q ∈ C_c^∞(0,1), ∫q = 0, ∫q² = 1. Put Lψ = δ^{−1/2}(E/2)^{1/2}q(v/δ). Then ψ has support in 0 < v < δ, |ψ| ≤ Cδ^{1/2}, and ∫2|Lψ|²dv = E.
3. The bound Λ in Lemma E does not depend on δ, since q acts in L²_v and E is a fixed smooth positive function. So for small δ the solution exists up to u*.
4. The original datum adds O(δ^{1/2}) to ∫|P|². By (4.4), ∂_vJ(u*,δ,ϑ) ≤ h−E+Cδ^{1/2} < 0 for all ϑ if δ is small. By (4.2), θ_{L̲} < 0 there. So {u = u*, v = δ} is trapped. ∎

**Vacuum version.** Let N be a vacuum cone with (H1), (H2). The same holds with a shear perturbation: k = δ^{−1/2}Σ_je(ϑ)Ψ_jq_j(v/δ), where Ψ_j are finitely many trace-free tensors that span each fiber and q_j are orthonormal with mean zero. Then ∫|P|² = ¼e²Σ|Ψ_j|²+o(1), and e is free. Zeros of tensors on S² do no harm. The existence input is then published. **This applies to each vacuum exterior whose cone satisfies (H1), (H2).** For the Rodnianski–Shlapentokh-Rothman cones, (H2) follows from 3.4 (iii) if the rescaled product Jθ_Lθ_k is bounded. I did not check this in their gauge.

### 5.2 Theorem 2 (exceptional set) [PROVED given Lemma E]
Let N satisfy (H1), (H2), and fix the conformal metric and lapse on C₀. Let Y = L²([0,1]_v;H^{n+3}(S₀)) be the space of data f = Lφ. For rough f, "f gives trapped surfaces near O" means: there are trapped surfaces with fixed (u*,δ), uniformly for all smooth data near f in Y. Let 𝓔 be the set of f that do not give trapped surfaces accumulating at O. There are functions f₁,…,f₅ in Y, constant on the sphere, such that:
- (i) for every z ∈ Y, z+Σc_if_i ∉ 𝓔 for Lebesgue-almost every c ∈ ℝ⁵;
- (ii) 𝓔 is contained in a countable union of closed sets that are nowhere dense and shy in Y;
- (iii) for every bounded z, and every K, there is a K-dimensional space F ⊂ Y, which does not depend on z, with z+f ∉ 𝓔 for **all** f ∈ F∖{0}.

*Proof.* Pass to a subsequence and choose numbers h̄_n ↓ 0 with sup h⁺(S_n) ≤ h̄_n/2 and Σh̄_n^{1/4} < ∞. Put g_n = h̄_n^{1/4}. Let q₁,…,q₅ ∈ C_c^∞(½,1) be orthonormal. Choose δ_n inductively, δ_{n+1} < δ_n/2, so small that for data of norm at most n in Y Lemma E holds up to S_n in 0 ≤ v ≤ δ_n and the error in (4.4) is at most h̄_n/2, and δ_n^{1/2} ≤ h̄_n. Put f_i = Σ_ng_nδ_n^{−1/2}q_i(v/δ_n). The blocks have disjoint supports and Σg_n < ∞, so f_i ∈ Y.
 *Bad sets.* If f has norm ≤ n and 2∫₀^{δ_n}f²dv > h̄_n for all ϑ, then S_n-type spheres are trapped. So 𝓔 ⊂ ∪_mE_m, E_m = {f: inf_ϑ2∫₀^{δ_n}f²dv ≤ h̄_n for all n ≥ m}. E_m is closed.
 *(i)* Let f = z+Σc_if_i. Project on e_{n,i} = δ_n^{−1/2}q_i(v/δ_n). Blocks m > n are zero there. So ∫₀^{δ_n}f² ≥ g_n²|c+w_n(ϑ)|², w_n,i = ⟨z,e_{n,i}⟩/g_n. If f violates the inequality at level n, then c is within ε_n := h̄_n^{1/2}/g_n = h̄_n^{1/4} of the surface −w_n(S²) in ℝ⁵. The map w_n has Lipschitz constant at most C‖z‖/g_n = C_z/ε_n. So the surface is covered by at most C_zε_n^{−4} balls of radius ε_n. The volume of the bad set of c at level n is at most C_zε_n^{−4}(2ε_n)⁵ → 0. The c with z+Σc_if_i ∈ E_m are bad at all levels n ≥ m. So they have measure 0.
 *(ii)* E_m is closed and shy by (i). A shy set has empty interior.
 *(iii)* Use K functions q_i. For bounded z, |w_n| ≤ Cδ_n^{1/2}‖z‖_∞/g_n → 0. If c ≠ 0, then |c+w_n| > ε_n for all large n. ∎
- (iii) is stronger than Christodoulou's form of "codimension", which asks for a two-dimensional family for each exceptional datum. Here one family serves all bounded data. An has 2N directions for each N in a stronger norm on one cone.
- Five is needed because the infimum over the sphere costs ε^{−4} (`checks.py`, part 4).
- The f_i are smooth for v > 0 and unbounded as v → 0. **They are not in BV or L^∞ in general.**
- *Open set:* in a fine topology (C^∞), "there is a trapped surface at (u*,δ)" is an open condition by Cauchy stability. So for each fixed N the data with at least one trapped surface in {u ≥ u₁} are C^∞-open, and dense for the Y-distance.

### 5.3 Proposition 2 (O is hidden) [PROVED for the local statement; the global statement is CONDITIONAL]
Let S′ = {u = u*, v = δ} be the trapped surface. A point x is visible from O if its past contains the past of O. Then every visible x lies in J⁺(S′), or in the region between N, {u = u*, 0 ≤ v ≤ δ}, and the incoming null hypersurface from S′.
*Proof.* The union W of the null segment {u = u*, 0 ≤ v ≤ δ} and ∂J⁺(S′) outside this region is achronal in the globally hyperbolic exterior and separates the part that contains C₀ from the rest. Future causal curves cross W only from the first part to the second. Points of N near O are in the second part. So x is in the second part, which is J⁺(S′) or the region named. ∎
- *Global conclusion:* O is not visible from null infinity **if** J⁺(S′) does not meet the past of null infinity and the region named does not reach null infinity. The first is the standard theorem on trapped surfaces, which assumes asymptotic predictability. Without symmetry, completeness of null infinity is not known. So "trapped surface near O" is the exact conclusion of this file.

---

## 6. Stronger norms: where the blueshift is necessary

### 6.1 Theorem 3 [CONDITIONAL on (Q_ℓ)]
Assume A ≤ C on N, and B(t,ϑ) ≥ κt−C for some κ ≥ 0.

**(Q_ℓ)** *There is c > 0 such that for data f = f₀+pulse, with pulse amplitude s and width δ on C₀, constant on S₀, and all t₁ with*
 (6.1) δ·s·e^{(1+ℓ)t₁} ≤ c, δs² ≤ Ce^{−t₁−κt₁},
 *the solution exists for t ≤ t₁, v ≤ δ, and (4.4) holds with an error at most half of δs².*

Then trapped surfaces near O exist for pulses with arbitrarily small norm in L^p_v, for
 (6.2) **all p ≤ ∞ if ℓ < κ; all p < 2+(1+κ)/(ℓ−κ) if ℓ ≥ κ** (ℓ = κ: all p < ∞).
*Proof.* (3.3) gives h ≤ Ce^{−(1+κ)t}. Take δs² = 4 sup h. Then (6.1) is s ≥ C′e^{(ℓ−κ)t₁}. Take equality. If ℓ < κ, s → 0. The L^p norm is sδ^{1/p} ≤ Cs^{1−2/p}e^{−(1+κ)t₁/p}. The exponent (ℓ−κ)(1−2/p)−(1+κ)/p is negative exactly under (6.2). ∎

### 6.2 What is known about (Q_ℓ)
- *Why ℓ:* in units of the scale e^{−t}, the strip has width δe^tΩ². One bounded coefficient on N costs a constant factor per unit of t. So one expects: **if all scale-invariant quantities on N are bounded by M in C^{n}, then (Q_ℓ) holds with some ℓ(M,n) < ∞.** The nonlinear part is not an obstacle: by 4.1 step 2 the amplitude enters only as δ·s·e^t, as in Li–Liu's condition. CONJECTURE; I have not written the estimate with constants uniform over infinitely many scales. If true, every bounded geometry gives instability in L^p for some p > 2, also without blueshift (κ = 0: p < 2+1/ℓ).
- *Spherical N, or nearly round self-similar N:* ℓ is arbitrarily small (Li–Liu; An–Wu; CONE_GENERAL.md Theorem A, there conditional on (E)). Then p = ∞, and Hölder exponents below κ/(1−κ).
- *Near echoing solution 1:* κ = 0.386. INTERIOR_PROOF_V3.md Theorem 5 gives cones that converge to a spherical one. So ℓ is arbitrarily small there, given (E).
- *General N:* ℓ contains the rate at which generators separate in the rescaled geometry. CONE_GENERAL.md 6.2 and 6.3 give formal examples in which this rate exceeds κ. So (Q_ℓ) with ℓ < κ is a real restriction.

### 6.3 Proposition 3 (blueshift is necessary in L^∞) [PROVED]
Suppose B ≤ B₀ and A ≥ A₀ > 0 on N. Let an exterior with |P| ≤ s on C₀ satisfy (4.4) with error at most half of ∫|P|² at a trapped sphere (t,v). Then v·e^{t} ≥ (4A₀/3 max β₀)e^{−B₀}s^{−2}.
*Proof.* Trapping needs (3/2)∫₀^v|P|² ≥ h ≥ (2/max β₀)e^{−t−B₀}A₀. ∎
So as s → 0 no sphere is trapped at distance v comparable to the scale e^{−t}. Small bounded pulses can trap near O only if B is unbounded. **Blueshift is what distinguishes a singular point from a regular point, and it is visible only in norms at least as strong as L^∞_v.**

---

## 7. Which regularity class

| class of exterior data (Lφ or shear in v) | density of trapping, N arbitrary | meaning |
|---|---|---|
| L²_v (energy) | PROVED (Theorems 1, 2) | also true at regular points (Minkowski, r₀ = 1: A = 1, B = 0, h = 2e^{−t}) |
| L^p_v, 2 < p < ∞ | CONDITIONAL on (Q_ℓ), p depends on ℓ | below scaling; blueshift helps but is not needed |
| L^∞_v, C⁰, BV-type | CONDITIONAL on (Q_ℓ) with ℓ < κ | scale-critical; uses blueshift; this is the class of Christodoulou 1999 |
| C^{0,β}, β < κ/(1−κ) | nearly round N, given (E) (CONE_GENERAL.md) | above scaling |
| C^{k}, C^∞ | **open**; exterior pulses alone do not suffice above the exponent κ/(1−κ) | see 7.2 |

- 7.1 *Why the L² result is weaker than it looks.* A black hole of radius ρ costs energy of order ρ. So small black holes are dense near each point of each spacetime in the energy norm. Luk–Moschidis make this precise: below H^{3/2} small data may contain trapped surfaces, and in B^{3/2}_{2,1} they cannot. A genericity theorem that supports cosmic censorship must be at or above scaling.
- 7.2 *Why smooth is harder.* A smooth exterior perturbation supported in v > 0 is O(v^m) for each m. So a pulse of width δ has amplitude s ≤ C_mδ^m. The condition δs² ≥ 2h and the strip condition δse^{t} ≪ 1 together require m < κ/(1−κ). For smooth data one must perturb the interior. Then O moves or disappears, and N is no longer fixed. This is the problem of the exit lemma in SYNTHESIS.md 7.5, already open in spherical symmetry.
- 7.3 *From fixed N to all data.* Theorem 2 is a statement for each fixed interior. The full set of naked data is a union over all interiors, and the location of N depends on the interior. A single perturbation f₁ acts at one label v only. In L²_v one can use noise with independent increments in v: the first singular label is a stopping time, and the noise after it is independent of the interior. This needs existence and (H1) for interiors with rough data. CONJECTURE, not claimed.

---

## 8. If the past cone is not regular

1. *Irregular behavior at O* (unbounded rescaled curvature, no limit, no self-similarity): **no extra hypothesis.** Theorems 1 and 2 use only compact smooth parts of N and (H2).
2. *(H2) fails.* Then sup h⁺ ≥ c on all late sections: A ≥ ce^{t+B} at some angle. So |Jθ_Lθ_k| is unbounded in scale-invariant terms. Under (H2′) small total energy is still sufficient. If (H2′) fails also, then r_A−2m_H does not tend to 0 (Proposition 1, for θ_L ≥ 0): the Hawking mass is at most −c. *Extra hypothesis that is sufficient:* a lower bound 2m_H/r_A ≥ −C on some sequence of sections.
3. *J does not tend to 0 on some generators.* These generators reach the singular boundary at positive area. The singularity is then not a point on them. (3.3) needs A → 0 there. The theorem does not apply.
4. *Generators cross or have conjugate points before O.* The boundary of the past of O is then only Lipschitz. Take a smooth incoming cone from a section inside the smooth part and stop before the first conjugate point. At conjugate points J → 0, and (3.3) gives h → 0 if A is bounded. But S_n must be a full sphere, and a sphere may not exist after the crossing. *Extra hypothesis:* N is smooth up to a sequence of sections that satisfies (H2).
5. *N rough away from O:* N must have about n+3 angular derivatives. In v no regularity of the exterior beyond L² is needed.

---

## 9. The main gap

**First unproved statement.** (Q_ℓ) with ℓ < κ, or more precisely with e^{ℓt−B} → 0, for cones with bounded scale-invariant geometry that are not nearly round.

**9.1 What must be true for a scale-critical theorem without symmetry.**
- (a) *Infinite blueshift.* B → ∞ at each first singular point, on each generator. If B stays bounded, then ∫a dt < ∞: the rescaled shear and scalar flux on N are square integrable in t, so N is asymptotic to a Minkowski cone in the mean. One expects that O is then a regular point. In spherical symmetry this is a theorem (An–Chen–He 2612.33501, and the October 2026 draft of Cicortas and others; see PRIOR_WORK_4.md D.1). Without symmetry I found no such theorem.
- (b) *Blueshift faster than distortion:* e^{ℓt−B} → 0, where ℓ is the loss rate in (Q_ℓ). This is not automatic: in the plane-symmetric model of CONE_GENERAL.md 6.2 distortion can exceed blueshift for patterns that vary in the contracting direction.
- (c) *Control of A from above* (3.4 (i)). Bounded geometry is sufficient.

**9.2 If (a), (b), (c) hold, what follows for weak cosmic censorship.**
- For each interior with a first singular point O of the type (H1), exteriors without trapped surfaces near O are meager and shy in the scale-critical exterior class, by the proof of Theorem 2 with L^∞ blocks.
- It would *not* follow: (i) a statement on full data in a class where the interior is also perturbed (7.3); (ii) complete null infinity (trapped surfaces give it in spherical symmetry only); (iii) any statement for smooth data (7.2); (iv) anything on singular points whose cone does not satisfy (H1).

**9.3 What Theorems 1 and 2 give now.** No singular past cone of type (H1), (H2) is stable against exterior perturbations of small energy, whatever its geometry at O. A proof of stability of a naked singularity must therefore use a norm stronger than the energy norm.

---

## 10. Hostile pass

- 10.1 Theorem 1 is not a theorem about naked singularities only (0.6). Do not present it as progress on generic censorship without 7.1.
- 10.2 In vacuum the mechanism and the existence theorem are Luk–Rodnianski's. New here, as far as the search shows: (3.3) with Proposition 1; the statement for arbitrary singular cones; the scalar field in Lemma E; Theorem 2; the comparison of norms in 6 and 7.
- 10.3 Lemma E is the longest step. It is written at the level "list of terms and types", with each of the 82 energy error terms counted by a script. The transport and elliptic terms were counted by hand from LILIU_HIGHER.md.
- 10.4 Theorem 1 with (H2′): E(ϑ) may be large at some angles, so C₀ itself may contain trapped directions near v = δ. Only the total energy is small.
- 10.5 The perturbed datum after the pulse: ∂_vJ on C₀ is lowered by E(ϑ), which is small under (H2). So the change of the metric on C₀ is small in C^{0,1}, but the change of φ is small only in C⁰ and in the energy norm.

| statement | my judgment: survives a careful second reader |
|---|---|
| (3.1) to (3.3), Proposition 1 | very likely |
| (4.4) given Lemma E; Theorem 1 given Lemma E; Theorem 2 given Lemma E | likely |
| Lemma E, scalar field, as written | likely true; the text needs more detail in the elliptic part |
| Theorem 3 as an implication | very likely |
| (Q_ℓ) with some finite ℓ for bounded geometry | more likely true than not |
| (Q_ℓ) with ℓ < κ in general | probably false without a condition on distortion |

**Plain meaning.** Take any collapse, of any shape, that ends in a singular point with a reasonable light cone behind it. An outside pulse with as little energy as one likes can surround the point with a trapped surface. In this measure of size, however, the same is true at ordinary points, so this alone does not prove cosmic censorship. In the natural stricter measure, the pulse is small only if the blueshift along the cone is stronger than the distortion of the cone, and nobody has proved this in general.
