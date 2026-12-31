# From data inside the hole to asymptotically flat Cauchy data near subextremal rotating Kerr

31 December 2026. One author (AI), no second reader. Script: `slab_cauchy/check.py`, `slab_cauchy/check.log`.

Evidence levels: **PROVED** (argument here, not refereed); **PROVED, OUTLINE** (all steps named, standard steps not written); **THEOREM (id)** (published); **PREPRINT (id)** (unrefereed); **FILE** (proved in a project file, one referee report); **CONDITIONAL**; **OPEN**. [R] = I read the statement in the TeX source.
[F] = SLAB_FULL, [I] = SLAB_INPUTS, [Rev] = REVIEW_SLAB, [Int] = KERR_INTERIOR, [Den] = SCC_DENSITY, [Red] = FULL_SCC_REDUCTION. [H] = Hintz, arXiv:2606.28253. [S] = Szeftel, arXiv:2609.40068. [KS] = Klainerman–Szeftel, arXiv:2104.11857. [DL] = Dafermos–Luk, arXiv:1710.01722. [MOT] = Mao–Oh–Tao, arXiv:2308.13031.

## 0. Decisions

| task | decision |
|---|---|
| 1. Arrival of the far pulse | **Closes.** Section 2 gives a full proof under one decay condition (S′) on the background. The failing error claim and the missing change of gauge are both replaced. For data near Kerr, (S′) comes from PREPRINT [H], Theorem 13.1. Uniform constants of [H] are not needed. |
| 2. Data space | **Closes in 𝒟_w, w = 3+ε₀. Does not close in the space 𝒟 of [Red]** (nor in the space of [Den]). 𝒟_w is itself meagre in 𝒟, so the result in 𝒟_w says nothing about 𝒟. With [S] in place of [H], w > 3/2 is reached, CONDITIONAL on one translation step (Section 3.4). |
| 3. Scope | (a) **Closes:** the covering step of Proposition 8 holds, and every extension in class X is reached by a positive-measure set of geodesics. So these words are no loss. (b) **Does not close:** the part of the Cauchy horizon with u ≥ u_f(d) stays open. For data close to two-ended Kerr, u_f can be made as large as desired by closeness; a neighborhood of the bifurcation sphere remains. |

**Implication:** the statement for asymptotically flat Cauchy data near Kerr now has one unrefereed external input, [H]. Everything else is a published theorem or a proof in these files. **Verdict: good for the near-Kerr item; neutral for the full conjecture**, because the data space is thin, the horizon piece is only the one near timelike infinity, and settling of general black holes is open.

---

## 1. The objection, and the statement that replaces the failing one

### 1.1 The objection of [Rev] 3.8, restated
[I] Lemma 4 writes the linear response as h = λ^{−1}Re e^{iλv}(A+λ^{−1}A₁) + error. The equation leaves a source of relative size λ^{−1} in L². Its k-th derivatives have size λ^{k−1}. A pointwise bound of ∂h by energy and Sobolev inequalities needs k ≥ 2 further derivatives. So the proof gives the error Cλ^{k−1}, which is large, and not C/λ.
[I] Theorem 2, step 3, has a second gap: the pulse is estimated in wave gauge, but [F] needs it in the double null gauge, in the form [F] (6.3), which also contains bounds for the first and second primitives. One sentence is given for this.

### 1.2 What is changed
1. **Expansion in profiles.** The response is Σ_{j≤M}F_j(v)B_j with F_j′ = F_{j−1}, all F_j of compact support, |F_j| ≤ Cλ^{−1−j}. Fast dependence is only in F_j. The remaining source is F_M·(…), so M larger than the number of derivatives gives a true O(λ^{−2}) error.
2. **The amplitudes are prescribed inside the hole** and transported outward to Σ. This is an ordinary differential equation along the generators, so there is no instability. The arriving pattern is then an exact given function q(θ), the same for all n.
3. **The double null gauge is anchored on the cone v = v₁, where nothing changes**, and on one outgoing cone. [F] Theorem A is used in its "Cone" form. The surface Σ₀ is not used for the perturbed solution, and no comparison of gauges on Σ₀ is necessary.
4. **Constraints on Σ** are solved by outgoing solution operators. The loss is a power of v_n. It is absorbed because λ = v_n^σ with a small fixed σ > 0, so that λ^{−M} beats every fixed power of v_n.

### 1.3 Conventions
[DL] normalization: v = ½(t+r_*), u = ½(r_*−t) inside; Ω_K² ≈ e^{−κs}, s = u+v, κ = (r₊−r₋)/(r₋²+a²). v₁ = v_n−1, window 𝒲 = {v₁ ≤ v ≤ v₁+2}. The pulse sits in |v−v_n| ≤ ½. On Σ this is r ≈ 2v_n. In the far region I write U = t−r (retarded time), ⟨U⟩ = 1+|U|, Ω = rotation fields, ∂ = Cartesian derivatives.
ε_n = v_n^{−m} is the size of the pulse **when it arrives**. On Σ its size is about ε_n/v_n. λ = v_n^σ.

---

## 2. Task 1: the arrival theorem

### 2.1 Condition on the background
> **(S′)** *The development of d contains, for large v, {v ≥ v₀, r ≥ r₁}, r₋ < r₁ < r₊, with coordinates (t,x) in which, for all j and k:*
> *(a) for r ≥ R: |Ω^j(g−η)| ≤ C r^{−1}; |Ω^j∂^{k+1}g| ≤ C W, W = r^{−1}⟨U⟩^{−δ}+r^{−1−δ}; |Ω^j∂^k∂_tg| ≤ C W_t with ∫W_t dr ≤ Cv_n^{−δ} along {v ≈ v_n};*
> *(b) for r₁ ≤ r ≤ R: |∂^k(g−g_Kerr)| ≤ C v^{−1−δ}, 0 < |a| < M.*
> *Σ is asymptotic to {t = β·x+O(log r)}, |β| small.*

Inside the hole, (b) extends from r ≥ r₁ to {s ≤ s₁} for each finite s₁, by finite-time Cauchy stability around Kerr. So r₁ may be taken as small as Proposition 5 needs.

Along {v ≈ v_n}: ∫W(log r)^C dr ≤ C(R^{−δ/2}+v_n^{−δ/2}). (2.1)
Only J_♯ derivatives are used, and J_♯ depends on (a,M) only (Section 2.8).

**(S′) from [H].** Statement of [H], Theorem 13.1 [R]: for data with γ−γ_{b₀} ∈ H_b^{∞,(𝓔₀,3+ε₀)}, k−k_{b₀} ∈ H_b^{∞,(𝓔₀+1,4+ε₀)}, small in the same norm with *d* derivatives, "there exist b=(𝔪,𝔞) and 𝗌 […] small, and a partially polyhomogeneous tensor h ∈ H_b^{∞,(𝓔₀,3+ε₀),(⟨𝓔_𝓘⟩,3+ε_𝓘),(𝓔₊,3+ε₊),2+ε_𝒦}", such that g = g_{b₀,b,−𝗌}+h attains the data and Ric(g) = 0. The rates listed after it are: O(t_*^{−2−ε_𝒦}) for bounded r ≥ 𝔪₀; O(r^{−1}(t_*/r)^{−2−ε_𝒦}) for r ≪ t_*; O(t_*^{−1}log t_*) for r/t_* ∈ [c,C]; O(r^{−1}) for r/t_* ≥ C.
The regularity H_b^∞ means: ⟨U⟩∂_U, r∂_r, and Ω may be applied any number of times. This gives (a) with every δ < 1: ∂g = O(r^{−1}⟨U⟩^{−1}log r+r^{−2}). For ∂_t: each ∂_t gains ⟨U⟩^{−1}, or t^{−1} for r ≤ t/4; the reference metric is stationary for r ≤ t/4 and contributes O(r^{−2}) for r ≥ t/4. So ∫W_t dr ≤ Cv_n^{−1}(log v_n)². (b) holds with rate v^{−2−ε_𝒦}. **Used from [H]: existence, (13.2), and these rates, at one datum at a time. Not used: any uniform bound for a neighborhood of d, tame estimates, the parameters b, 𝗌.** PROVED from PREPRINT.

### 2.2 The incoming cones on Kerr
> **Lemma 1 (capture and no focusing; PROVED).** *Let 0 < |a| ≤ M. The past-directed generators of the ingoing cones v = const of [DL], extended outward from r = r₊, are null geodesics with E = 1, L_z = 0, Carter constant K = a² sin²θ_*. On them*
> (ϱ²ṙ)² = Q² = (r²+a²)²−a² sin²θ_* Δ ≥ r²(r²+a²) > 0 for r ≥ r₊, *so none has a turning point: every generator connects large r with the horizon. The map θ_* ↦ θ(r,θ_*) satisfies, for all r ≥ r₊,* sin θ/sin θ_* ≥ 0.63, ∂θ/∂θ_* ≥ 0.4.

*Proof.* The first statement is the separated geodesic equation, with Δ ≤ r²+a². By symmetry let θ_* < π/2 and k = sin θ_*. [DL], definition of θ_* [R]: ∫_θ^{θ_*}dθ′/(sin²θ_*−sin²θ′)^{1/2} = |a∫_{r₊}^r dr′/Q| =: w. (The cone is smooth at r₊, where θ = θ_* is a turning point in θ, so the same formula continues to r > r₊.) Put sin θ = k sin y. Then ∫_y^{π/2}(1−k² sin²y′)^{−1/2}dy′ = w. (2.2)
1. w ≤ a∫dr/(r(r²+a²)^{1/2}) = arcsinh(a/r₊) ≤ arcsinh 1. The integrand in (2.2) is ≥ 1, so π/2−y ≤ w and sin y ≥ cos(arcsinh 1) > 0.63.
2. Differentiate (2.2) in k. With D_y = (1−k² sin²y)^{1/2}: ∂_ky = D_y(G_k−w_k), where G_k ≥ 0 is the k-derivative of the left side at fixed y. So ∂_k(k sin y) ≥ sin y−w_k. For r ≥ r₊ one has Δ ≤ r(r−r₊), so w_k = a³k∫Δ/Q³ dr ≤ ∫₁^∞(x−1)x^{−2}(x²+1)^{−3/2}dx < 0.06. Hence ∂_k sin θ > 0.57.
3. With k′ = cos θ_* and z = π/2−y: 1−k² sin²y ≤ k′²+z², so (2.2) gives arcsinh(z/k′) ≤ w and cos²θ = k′²+k² sin²z ≤ k′² cosh²w ≤ 2k′². So ∂θ/∂θ_* = (cos θ_*/cos θ)∂_k sin θ ≥ 0.57/√2. ∎

(Script: the minimum of both quantities over six values of a/M ≤ 0.99999 is 0.709.) This replaces the numerical check of [Rev] 3.6. As r → ∞ the cones become round up to a fixed smooth map of S²; p = dv is dt+dr up to the factor ½ and O(1/r), with bounded angular part.

### 2.3 The incoming cones on g
Let v and θ be the functions of the [DL] gauge of g near Σ₀. Extend v and θ outward: v and θ are constant along the generators.
> **Lemma 2 (PROVED).** *Let (S′) hold. For large n the cones {v = c}, |c−v_n| ≤ 2, extend smoothly to Σ. (r,v,θ) are coordinates of the slab for r ≥ r₁, with volume density r²𝔧, C^{−1} ≤ 𝔧 ≤ C uniformly in n. Let D̃ = (∂_v,∂_θ) at fixed r. For each function f = Ω^i∂^{k+1}g: |D̃^αf| ≤ C_αW(log r)^{C_α}.*

*Proof.* For r₁ ≤ r ≤ R, g is close to Kerr with all derivatives, and Lemma 1 applies. For r ≥ R use polar coordinates (t,r,ω) and the Hamiltonian H = ½g^{ab}p_ap_b. Let ℓ be the angular covector on S², and 𝓁 = ℓ/p_r. Because p is null, dt/dr is a function of (t,r,ω,𝓁). With r as parameter:
 dt/dr = −1+O(r^{−1}+𝓁²r^{−2}), dω/dr = O(r^{−2}(1+|𝓁|)), d𝓁/dr = O(|Ωg|)+O(W|𝓁|) = O(r^{−1}+W|𝓁|). (2.3)
At r = R, 𝓁 is bounded. So 𝓁 = O(log r), and ω changes by O(R^{−1/2}).
*Variations.* Apply D̃^α to (2.3). In polar coordinates the chain rule gives only Ω-derivatives of the Cartesian components of g, times derivatives of ω, and (t,r)-derivatives, which carry the weight W. By induction on |α|, D̃^α(t,ω,𝓁) = O((log r)^{C_α}), using (2.1). This gives the bound for f.
*Nondegeneracy.* D̃_v of the system is the time translation plus terms with ∂_tg. By the third bound in (a), ∂_vt = 1+O(v_n^{−δ/2}) relative to its Kerr value, ∂_v(ω,𝓁) = O(v_n^{−δ/2}). ∂_θω is within O(R^{−1/2}) of its value at r = R, which is nondegenerate. ∂_θt = O((log r)^C). So the determinant of ∂(t,ω)/∂(v,θ) is bounded from both sides: the product ∂_θt·∂_vω is O(v_n^{−δ/2}(log v_n)^C) → 0. ∎

(Without the condition on ∂_tg this product would be of size log v_n·O(1), and the proof would fail. This is the reason for the third bound in (a).)

In these coordinates g(dv,dv) = 0 and g(dv,dθ) = 0. So ℓ^♯ := ∇v = N∂_r with N bounded from both sides, and
 □v = N(2/r+O_*(W̃)), W̃ := (W+W_t+r^{−2})(log r)^C, ∫W̃dr ≤ C. (2.4)
O_*(φ) means: bounded by Cφ, also after every D̃^α, with powers of log r.

### 2.4 Progressive waves
Let 𝓛h = □_gh+2Riem∗h be the linearized operator in wave gauge, 𝒢h = div(h−½g tr h), and 𝓣B = 2∇_{∇v}B+(□v)B.
**Profiles.** Let χ ∈ C_c^∞(−½,½), P = M+4, F₀ = λ^{−P−1}∂_v^P[χ(v−v_n) sin λ(v−v_n)], and F_j = λ^{−P−1}∂_v^{P−j}[…] for j ≤ P. All F_j have compact support, F_j′ = F_{j−1}, |∂_v^aF_j| ≤ C_aλ^{a−1−j}, and ‖F₀′‖_{L²} ≥ c.

> **Proposition 3 (PROVED).** *Let B₀,…,B_M be symmetric 2-tensors on the slab with 𝓣B₀ = 0, 𝓣B_{j+1} = −𝓛B_j, and on one outgoing cone 𝒞 inside the hole ι_{∇v}B̄₀ = 0, ι_{∇v}B̄_{j+1} = −div B̄_j (B̄ = B−½g tr B). Then for h = Σ_{j≤M}F_jB_j:*
> *(i)* 𝓛h = F_M𝓛B_M, 𝒢h = F_M div B̄_M;
> *(ii) if the B_j have on 𝒞 bounds uniform in n, then |D̃^α(rB_j)| ≤ C uniformly in n for r ≥ R, and |𝓛B_j| ≤ CW̃/r; for r ≤ R all derivatives are bounded;*
> *(iii)* div(|B₀|²∇v) = 0. *So |B₀|²·(area element of the cone sections) is constant along each generator. If ι_{∇v}B₀ = 0 and tr B₀ = 0 on 𝒞, this holds everywhere, and |B₀|² = |B̸₀|², where B̸₀ is the tangential part.*

*Proof.*
1. 𝓛(F_jB_j) = F_j″g(dv,dv)B_j+F_{j−1}𝓣B_j+F_j𝓛B_j, and g(dv,dv) = 0. The sum telescopes. Also 𝒢h = F₀′V₀+Σ_{j=0}^{M−1}F_jV_{j+1}+F_M div B̄_M, V₀ = ι_{∇v}B̄₀, V_{j+1} = ι_{∇v}B̄_{j+1}+div B̄_j. For Ric(g) = 0 one has 𝒢𝓛 = □𝒢. Compare coefficients of the profiles (V_j depends only on B₀,…,B_j, and the identity holds for every profile): 𝓣V₀ = 0, 𝓣V_{j+1} = −□V_j. V_j = 0 on 𝒞, so V_j = 0. The condition on 𝒞 can be solved: B ↦ ι_{∇v}B̄ is onto the covectors, and div B̄_j on 𝒞 is known from the transport equation.
2. *Bounds.* Put b_j = rB_j in Cartesian components. By (2.4), 𝓣B = 2Nr^{−1}(∂_rb+O_*(W̃)b). In the coordinates (r,v,θ), 𝓛B_j has the following terms: 2N∂_r∂_vB+(□v)∂_vB+(connection)∂_vB = 𝓣(∂_vB) = ∂_v(𝓣B)+O_*(W̃/r)b; second angular derivatives with coefficient O_*(r^{−2}); terms with a factor ∂_rb = O_*(W̃); the flat radial part, which vanishes on r^{−1}b up to O_*(r^{−3}); terms ∂²g, (∂g)², Riem, which are O_*(W). So r𝓛B_j = O_*(W̃) if D̃^αb_i = O(1) for i ≤ j. The equation ∂_rb_{j+1} = O_*(W̃) and ∫W̃dr ≤ C give (ii) by induction.
3. ∇_{∇v}|B₀|² = 2⟨B₀,∇_{∇v}B₀⟩ = −(□v)|B₀|². ∇v is parallel along itself, so ι_{∇v}B₀ and tr B₀ satisfy homogeneous transport equations. If ι_{∇v}B₀ = 0, only tangential components enter g(B₀,B₀). ∎

**(iii) is the lower bound.** It is an exact conservation law of the flux through the ingoing congruence. Since the area element is r²𝔧, the size on Σ and the size inside are related by v_n from both sides. Nothing is reflected at leading order, because by Lemma 1 every generator is captured.
Choice: 𝒞 = {u = u_*+3}, u_* := −v₁+C_R, B̸₀ = q(θ) on 𝒞 with q a smooth trace-free tensor field with finitely many zeros, all other free components zero. θ is constant along the generators, so **the zeros of the arriving pattern are the zeros of q for every n**. (The repair for n-dependent patterns in [Rev] 3.3 is not needed.)

*Script, part 2:* the equation ψ_{uv}+aψ_v+Vψ = 0 with V = ¼·6r^{−2}(1−2/r) and a = ½r^{−1}⟨u⟩^{−3/2}. sup|b_j| changes little between v_n = 50 and 200 (b₁: 0.74 and 0.73). For λ = 32 the relative error at r = 3 is 2·10^{−2}, 2.6·10^{−4}, 5·10^{−6} for M = 0, 1, 2. For M ≥ 2 the discretization error dominates.

### 2.5 Exact data on Σ
> **Lemma 4 (outgoing correction of the constraints; PROVED, given [MOT], Lemma on conic operators).** *Let d be vacuum data on Σ with |∂^j(γ−δ)| ≤ C_jr^{−α−j}, |∂^jk| ≤ C_jr^{−1−α−j} for r ≥ R, some α > ½. Let p_n be a pair of tensors supported in 𝒜_n = {v ≥ v_n−¾}∩Σ, with |∂^jp_n| ≤ C_jλ^j, and let e_n be the constraint error of d+τp_n, τ ≤ v_n^{−m}. Assume |∂^je_n| ≤ C_jτ(λ^{j−M}+τλ^{j+2}). For each K there is C_K such that for m, σM ≥ C_K and large n there are smooth c_n, supported in 𝒜_n, such that d+τp_n+c_n is vacuum and*
> |∂^jc_n^γ| ≤ τv_n^{−5}(r/v_n)^{−1−j}, |∂^jc_n^k| ≤ τv_n^{−5}(r/v_n)^{−2−j}, j ≤ K. (2.5)
> *The map τp_n ↦ c_n is Lipschitz with the same small constant. For data and pulses that are smooth, c_n is smooth.*

*Proof.*
1. *Equation.* With (h,π) = (γ−δ−δ tr(γ−δ), k−δ tr k) the constraints are ([MOT], Section 2.1 [R]) ∂_i∂_jh^{ij} = M(h,∂²h)+M(∂h,∂h)+M(π,π), ∂_iπ^{ij} = N(h,∂π)+N(∂h,π).
2. *Operators.* [MOT], Section 2.3 [R]: for a convex cone C_ϖ, ϖ ⊂ S², there are convolution operators S_c, T_c with ∂_i∂_j(S_cf)^{ij} = f, ∂_i(T_cf)^{ij} = f^j, kernels homogeneous of degree −1 and −2 and supported in C_ϖ, and ‖S_cf‖_{H_b^{s,ϱ}} ≤ C‖f‖_{H_b^{s−2,ϱ+2}} for ϱ < −½, ‖T_cf‖_{H_b^{s,ϱ}} ≤ C‖f‖_{H_b^{s−1,ϱ+1}} for ϱ < ½. Take a partition of unity φ_i(x/|x|) subordinate to small caps with centers ω_i, and cones around ω_i with the same small angle. S = ΣS_{c,i}φ_i, T = ΣT_{c,i}φ_i. From a point x in the cap i, moving inside the cone i increases r at a rate close to one and changes the angle little. After scaling by v_n the front {v = v_n−¾}∩Σ is C¹-close to a round sphere (Lemma 2: ∂_θr = O((log v_n)^C) unscaled). So S and T map functions supported in 𝒜_n to such functions.
3. *Fixed point.* Scale lengths by v_n. Then d−flat is O(v_n^{−α}) with all weighted derivatives, and τp_n is O(τ(λv_n)^s) in C^s. Solve c = (S,T)[−e_n+(terms linear in c with coefficients d−flat+τp_n)+(quadratic terms in c)] in H_b^{s,ϱ}×H_b^{s−1,ϱ+1}, ϱ = −½−η. The coefficients are O(v_n^{−α}+τ(λv_n)^{s+2}), so the map is a contraction. The error e_n has norm ≤ v_n^{C_s}τ(λ^{−M}+τ) ≤ τv_n^{−10} by the choice of m and σM. The map is Lipschitz in τp_n for the same reason. All sources in c decay like r^{−3−η′}, so one more use of the kernels gives the pointwise weights in (2.5). Higher s: differentiate the equation; the top-order terms have the small coefficient. ∎

There is no obstruction from charges, because the correction is not required to have compact support: mass, momentum, center, and angular momentum may change by o(1). This is why no gluing theorem is needed at this step.

**The data d_n[t], t ∈ [−1,1].** Let h_app be the sum of Proposition 3. Induce (γ,k) from g+tε_nh_app on Σ, and correct with Lemma 4 (τ = ε_n/v_n, since |B_j| ≤ C/r). By (i) and the linearized Einstein equation the linear part of the constraint error is a sum of F_M, F_M′ times bounded tensors. So the assumption on e_n holds. Properties:
- d_n[t] = d for v ≤ v_n−¾, and d_n[0] = d;
- d_n[t]−d_n[t′] is of size |t−t′|ε_nλ^{j−1}/v_n in j derivatives on the pulse, and the rest is (2.5);
- d_n[t] → d in each seminorm sup r^{s+j}|∂^j·| with s ≤ 1, if m > s+j(1+σ). For all seminorms: m = m_n → ∞ slowly.

### 2.6 Evolution in the slab
> **Proposition 5 (PROVED).** *Let (S′) hold and let K be given. Let σ ≤ 1, σM ≥ C_K, M ≥ K+3, m ≥ m₀(K,σ). Then the development of d_n[t] contains the slab {v₁ ≤ v ≤ v₁+2, s ≤ C_R+5, r ≥ r₁}, it equals that of d for v ≤ v_n−¾, and in wave gauge relative to g the difference δ[t] satisfies on {r ≤ R}*
> ‖δ[t]−δ[t′]−(t−t′)ε_nh_app‖_{C^K} ≤ C|t−t′|ε_nλ^{−2}, *C independent of n.* (2.6)

*Proof.*
1. *Gauge and data.* On Σ let δ_{0μ} = tε_n(h_app)_{0μ}, and let ∂_tδ_{0μ} be given by the wave gauge condition. Since 𝒢h_app = O(λ^{−1−M}) and by (2.5), the Cauchy data of e := δ[t]−tε_nh_app are ≤ C(ε_n/v_n)(λ^{K−M}+v_n^{−5}+ε_nλ^C) in C^{K+3}. All data vanish for v ≤ v_n−¾. Future causal curves do not decrease v, so δ = 0 there.
2. *Energy.* N(t) = {t}∩slab. The outer boundary is {v+t/(8v_n) = const} with total variation ≤ ½. For |δ| ≤ c/v_n (true if m ≥ 2 and n is large) it is spacelike for g+δ and has an outgoing flux with a sign. E_k(t) = Σ_{i≤k}‖∂∂^iδ‖²_{L²(N(t))}. δ = 0 on the inner side and the width is ≤ 3, so ‖δ‖ ≤ C‖∂δ‖. The multiplier ∂_t and the commutators ∂^i produce coefficients ∂^{j≥1}g = O(W) only. So
 dE_k^{1/2}/dt ≤ C_kWE_k^{1/2}+C_kE_{k₀}^{1/2}E_k^{1/2}+‖source‖. (2.7)
 E_k(0)^{1/2} ≤ Cε_nλ^k (amplitude ε_n/v_n, area v_n²), and the time is ≤ Cv_n. So ∫E_{k₀}^{1/2}dt ≤ Cε_nv_nλ^{k₀} → 0, and the bootstrap closes with constants independent of n.
3. *Difference.* e solves the same equation with sources tε_n𝓛h_app and quadratic terms. By Proposition 3, ‖∂^{≤K+2}(ε_nF_M𝓛B_M)‖_{L²(N)} ≤ Cε_nW̃λ^{K+1−M}. The quadratic terms contribute ≤ Cε_n·ε_nv_nλ^{C}. The data contribute ≤ Cε_n(λ^{K−M}+v_n^{−5}+…). So E_{K+2}[e]^{1/2} ≤ Cε_nλ^{−2}. For two parameters t, t′ subtract; all terms are Lipschitz.
4. *r₁ ≤ r ≤ R and s ≤ C_R+5.* With the regular coordinates of Kerr, τ = v_{pr}−r (v_{pr} the principal advanced time) has g^{−1}(dτ,dτ) = −(r²+a² cos²θ+2Mr)/ϱ² < 0. So the slab is foliated by spacelike slices in a compact region that is independent of n after translation. The same estimate applies, and Sobolev embedding gives (2.6). ∎

The wave-gauge derivatives in (2.6) are of order one each, and K ≥ 2 derivatives cost λ^K. This is exactly the point of [Rev] 3.8; it is now paid by λ^{−M}.

### 2.7 Passage to the double null gauge
**Type.** On 𝒬 := {u_* ≤ u ≤ u_*+3, v ∈ 𝒲} say that f has type a if f = Σ_{i≥−a}F_iC_i+O_{C^k}(λ^{−2}), with C_i bounded in C^k uniformly in n and F_{−i} := ∂_v^iF₀. Then: size λ^{a−1}; ∂_v raises the type by one; ∂_u, ∂_θ, and smooth factors do not change it; integration in v from v₁ along the outgoing generators, and along the flow of 𝒦 = ∂_v−∂_u, lowers it by one (integrate by parts with F_i = F_{i+1}′).

Let g_n[t] be written in the double null gauge with g_n[t] = g and the same (u,θ) on {v = v₁}, and with the functions v, Ω, b of g on the outgoing cone u = u_*. The gauge is given by geodesics of length ≤ C in a region of bounded geometry, so it is a smooth function of δ, with loss of finitely many derivatives.

> **Lemma 6 (PROVED).** *The differences of the quantities of [F] 1.3 between g_n[t] and g_n[t′], divided by (t−t′)ε_n, are on 𝒬, up to O(ε_nλ^C): type −1: tr γ̇; type 0: I, b, ϕ, χ̲, η, η̲, tr X, ω̲, 𝐚̲, 𝐛̲; type 1: X̂, H, ϖ, 𝐛, 𝐫; type 2: 𝐚. The leading term of X̂ is ½F₀′B̸₀.*

*Proof.* Linearize: ĥ = h+𝓛_ξg, h = h_app+O(λ^{−2}). h has type 0. By ι_{∇v}B₀ = 0 and ∇v ∥ ∂_u, **the components h(∂_u,·) have type −1.** The conditions on ĥ are:
- ĥ(L,L) = 0: an ordinary differential equation along L for g(ξ,L), zero on v = v₁. So g(ξ,L) has type −1.
- on u = u_*: ĥ(∂_u,L) = 0 and ĥ(L,∂_A) = 0 (Ω and b unchanged): equations along L for g(ξ,∂_u) and g(ξ,∂_A). Type −1.
- off this cone: ĥ(∂_u,∂_u) = 0, ĥ(∂_u,∂_A) = 0: equations in u with sources of type −1. So ξ keeps type −1.
Hence ĥ(∂_u,L) and ĥ(L,∂_A), which contain Lξ, have type 0: these are ϕ and b. γ̇ = h_{AB}+type −1, and tr B̸₀ = tr B₀ = 0, so tr γ̇ has type −1. X = ½𝓛_Lγ; ϖ = Lϕ; H from its formula in [F] 2.2; χ̲ = ½∂_uγ, ω̲ = −∂_uϕ; η from ∂_ub and ∇ϕ; curvature from [DL] (3.5) and 𝐚 = −𝓛X̂+…. The nonlinear remainder is quadratic in δ. ∎

*Remark.* If h(∂_u,L) had type 0, then ϖ would have type 2, and the condition on the first primitive in [F] (6.3) would fail. The transversality of B₀ is therefore necessary here.

**Exact Kerr solution w.** On H_{u_*} take the linear free data of Lemma 6 (conformal shear; Ω̇ = ḃ = 0), zero on v = v₁, and let w = w_n be the solution of the linear system 𝒮 on Kerr with these data. On 𝒬 the difference between w and the normalized difference of Lemma 6 is ≤ Cλ^{C}(v_n^{−1−δ}+ε_n) ≤ λ^{−2} for σ small.

> **Lemma 7 (the condition [F] (6.3) on a cone; PROVED).** *𝒦^{−1}w = ∫₀^∞w(u+τ,v−τ)dτ is defined for u ≥ u_* and solves 𝒮. On H_{u_*}: |w| ≤ Cλ; 𝒦^{−2}w ≤ C/λ in all components; I, b, ϕ, X, H, χ̲, ω̲, η, ϖ, 𝐚̲ of 𝒦^{−1}w are ≤ C/λ. So the conclusion of [F] Proposition 6 holds for w:*
> |X̂_w(u,v,θ)| ≥ c₁|X̂_w(u_*,v,θ)|−C/λ *for all u ≥ u_*, v ∈ 𝒲.*

*Proof.* The integrand is zero for v−τ ≤ v₁, and only u ≤ u_*+2 occurs. 𝒦 commutes with 𝒮. The bounds follow from the types: each 𝒦^{−1} lowers the type by one, and the maximal type is 2 for 𝐚 and 1 for the listed components. The proof of [F] Proposition 6 uses the initial surface only through these bounds, through w = 0 for v ≤ v₁, and through Theorem A for 𝒮, which [F] states also for the Cone position. ∎

### 2.8 Theorem 1
> **Theorem 1 (arrival; PROVED, given [F] and [MOT]).** *Let 0 < |a| < M. There is J_♯(a,M,C_R), locally bounded in (a,M), with the following property. Let d be smooth vacuum data that satisfy (S′) with J_♯ derivatives, and whose development satisfies the hypothesis of [F] Theorem 1 on Σ₀. Let q be a smooth trace-free tensor field on S² with finitely many zeros. There are σ, σ′ > 0 and m₀ such that for ε_n = v_n^{−m}, m ≥ m₀, the data d_n[t] of 2.5 satisfy, for large n, all t,t′ ∈ [−1,1], u_* ≤ u < u_f(d), v ∈ 𝒲:*
> 1. *d_n[t] = d for v ≤ v_n−¾, d_n[0] = d; on Σ the perturbation has size ≤ Cε_n/v_n at r ≈ 2v_n;*
> 2. *the development of d_n[t] contains 𝒲 up to the Cauchy horizon, and all differences in [F] Theorem A are ≤ C|t−t′|ε_nλ;*
> 3. |X̂[t]−X̂[t′]|(u,v,θ) ≥ |t−t′|ε_n(c|q(θ)||F₀′(v)|−Cv_n^{−σ′}).
> *c, C do not depend on n.*

*Proof.* Item 1: Section 2.5. Item 2: Proposition 5, Lemma 6, and [F] Theorem A (Cone, R_* = C_R), also for pairs; the data size is Cε_nλ ≤ ε₀.
Item 3. Let R_n = (2σ/κ)log v_n.
(1) On C_R ≤ s ≤ R_n: δ−(t−t′)ε_nw solves the linear system with sources (coefficients minus Kerr)·δ, as in [F] Theorem B′. By [F] Lemma 3 it is ≤ C e^{λ₂R_n}λ(v_n^{−1−δ}+ε_n)|t−t′|ε_n ≤ v_n^{−1/2}|t−t′|ε_n, if σ(2λ₂/κ+1) ≤ ½.
(2) At s = R_n, Lemma 7 gives |δX̂| ≥ |t−t′|ε_n(c₁|X̂_w(u_*,·)|−C/λ−v_n^{−1/2}), and |δtr X| ≤ C|t−t′|ε_n/λ, since tr X_w = O(1/λ) by the proof of [F] Proposition 6. X̂_w(u_*) = ½F₀′B̸₀+O(1/λ), and |B̸₀| ≥ c|q| by Proposition 3(iii).
(3) For s ≥ R_n use [F] Lemma 5. Its error is C(e^{−κR_n}+v_n^{−1−δ})·λ|t−t′|ε_n ≤ C(v_n^{−σ}+v_n^{−1/2})|t−t′|ε_n. ∎

**Order of the choices (no circle).** (a,M) fixes κ, λ₂, N, and j, so K. K and λ₂ fix σ (Lemma 7 and step (1)). K and σ fix M through σM ≥ C_K. Then J_♯ ≈ K+2M+10. Last, m ≥ m₀, and m is free above m₀. **J_♯ does not depend on m.** So a background with finitely many controlled derivatives is sufficient. This corrects [I] 2.6, row [S].

> **Corollary 2 ((P) for Cauchy data; PROVED, given the same).** *(P) of [Int] 4.1 holds at each d of Theorem 1, for the space of data in which d_n[t] → d (Section 3), with ν_n = e^{κv_n}, b_n = c_nν_nε_n.* Proof: [F] Lemmas 7, 8 and the proof of [F] Theorem C, with (6.2) replaced by item 3. ‖F₀′‖_{L²} ≥ c. The factor λ in item 2 is a small power of v_n and is dominated by ν_n. ∎

**Uniformity of the constants of [H].** Confirmed: not needed. [Int] Theorem 2 uses (P) at one bad datum at a time, and all constants above may depend on d. It is needed for the statement on almost every sequence of pulses ([I] Theorem 3(c)), because there [H] is applied to infinitely many data in succession. That statement stays CONDITIONAL.

---

## 3. Task 2: the data space

### 3.1 The spaces
| space | definition | source |
|---|---|---|
| 𝒟 | seminorms sup r^{1+j}\|∂^j(γ−γ₀)\|, sup r^{2+j}\|∂^j(k−k₀)\| | [Red] 1.1 ("for example") |
| 𝒟^{(ς)} | ∂^j(γ−δ) = o(r^{−ς−j}), ∂^jk = o(r^{−1−ς−j}), fixed ½ < ς < 1 | [Den] 1 |
| 𝒟_w | Kerr_𝔭+h, \|𝔭\| and sup r^{s+j}\|∂^jh_γ\|, sup r^{s+1+j}\|∂^jh_k\| for all s < w | [I] 2.1. For 3/2 < w ≤ 2 take 𝔭 = (mass, momentum) only |

### 3.2 𝒟_w does not transfer to 𝒟
> **Lemma 8 (PROVED).** *For w > 1, 𝒟_w is a meagre subset of 𝒟 and of 𝒟^{(ς)}.*

*Proof.* Fix 1 < s < w. The set of data with |𝔭| ≤ i and |h_γ| ≤ i r^{−s}, |h_k| ≤ ir^{−1−s} for r ≥ i is closed in 𝒟. It has empty interior: by Lemma 4 with a fixed smooth low-frequency perturbation at r ≈ ϱ → ∞, each datum has arbitrarily near data whose tail at radius ϱ is larger than that (size ηr^{−1} at r ≈ ϱ with a nonspherical pattern, η small and fixed). The union over i is 𝒟_w. For 𝒟^{(ς)}: the same. ∎

So "the bad data in 𝒟_w are meagre in 𝒟" is true and empty of content. (The proof uses Lemma 4 with λ, v_n replaced by one length ϱ; the linear constraints have solutions of every nonspherical pattern, and the correction is quadratic, O(η²).)

### 3.3 What the pulse construction needs, and what holds in 𝒟
1. The construction of 2.5 works at every d ∈ 𝒟 with (S′): c_n has a tail o(1)·r^{−1}, which 𝒟 allows. No replacement of the far part by Kerr is needed.
2. So: **Theorem 3 (PROVED, given [F], [MOT]).** *Let 𝒴 ⊂ 𝒟 be the set of data that satisfy the hypotheses of Theorem 1. The data in 𝒴 with an extension as in Section 5 are meagre in 𝒟.* No openness of 𝒴 is used. The statement has content exactly if 𝒴 is not meagre.
3. *Is 𝒴 non-meagre near Kerr in 𝒟?* **OPEN.** Tails of size r^{−1} without structure are outside all stability theorems that I found: [H] requires r^{−1−ε₀} with a finite expansion and a remainder r^{−3−ε₀}, and its remark on weaker decay at I⁰ says that decay in (0,1] is not discussed [R]; [S] and [KS] require r^{−3/2−δ}. The manuscripts of family 264 claim an evolution for O(r^{−1}) tails on finite slabs (LIT.md 2.2; CLAIMED).
4. *A weaker sufficient input.*
> **Proposition 9 (PROVED).** *Let 𝒱 ⊂ 𝒟 (or 𝒟^{(ς)}) be open, 𝒴₀ ⊂ 𝒱 dense, (P) at every point of 𝒴₀, and O a seed ball with O ⊂ S(d♯) for all d♯ ∈ 𝒴₀. Then {d ∈ 𝒱 : J_d < ∞ on a subset of O of positive measure} is meagre.*

*Proof.* The set is the union over rational balls O′ ⊂ O and K ∈ ℕ of its intersections with the closed sets F(O′,K) = {μ(O′∩{J ≤ K}) ≥ ¾μ(O′)}. Suppose F(O′,K) contains an open U ⊂ 𝒱. Take d♯ ∈ 𝒴₀∩U, and apply (P) with a compact S ⊂ O′, μ(S) > ½μ(O′). By the lemma of [Int] 4.2, for some t and large n the datum d♯_n[t] ∈ U has J > K on more than ¼μ(O′). Contradiction. ∎
 Data that are exactly Kerr near infinity are dense in 𝒟^{(ς)}. But the approximating data have no uniformly small norm in the class of [H] or [S]: the r^{3/2+δ}-weighted norm of a tail cut at radius ϱ grows like ϱ^{3/2+δ−ς}. So even for this dense set the hypotheses are not known. **This is the first failing line in 𝒟: settling, for a dense set of data in an open set of 𝒟.**

### 3.4 The largest spaces for which the argument closes
**(a) w = 3+ε₀, input [H].** Each d ∈ 𝒱 satisfies (S′): h ∈ H_b^{∞,3+ε₀′} for ε₀′ < ε₀. Mass and angular momentum changes: [H], remarks after 13.1 [R]. A shift of the center gives terms r^{−2}, r^{−3} (allowed in 𝓔₀). A small boost: solve in {|t| ≤ cr} near spatial infinity ([H], Section on Boyer–Lindquist data, uses the same region [R]) and take a new slice that is asymptotic to the rest frame; its data are small in the same norm.
 d_n[t] must lie in 𝒟_w. So, after Lemma 4, glue in {3v_n ≤ r ≤ 6v_n} to a Kerr slice: [MOT], first theorem, exterior gluing, with "Lipschitz continuity" and "Persistence of regularity" [R]; also Corvino–Schoen and Chruściel–Delay. Sizes as in [I] Theorem 2, step 2, which [Rev] confirmed. This step changes nothing for v ≤ v₁+2.

**(b) 3/2 < w, input [S].** [S], Theorem 1.4 [R]: initial layer norm with k_large+10 derivatives ≤ ε₀; data g = g_{a₀,m₀}+O(ε₀r^{−3/2−δ}); decay for k_small ≈ k_large/2 derivatives, from Γ_g = O(r^{−2}U^{−1/2−δ_dec}), Γ_b = O(r^{−1}U^{−1−δ_dec}), and v^{−1−δ_dec} for bounded r ≥ r₊(1−δ_𝓗). "k_large […] fixed, sufficiently large", then ε₀. By Section 2.8 this order is sufficient: choose k_small ≥ J_♯ for (a,M) near (a₀,m₀), then ε₀.
 Missing: (S′) is written in coordinates, and [S], [KS] give bounds for a frame, for U ≥ 1. One must (i) build from their frame and their ℓ = 1 functions an almost Cartesian tetrad with connection coefficients O(W), and (ii) use Shen's exterior theorem (Ann. PDE 2024) for U ≤ 1. The proofs of 2.3–2.6 use only such a tetrad. I expect no obstruction: Γ_b is integrable along the slab (r ≈ v_n where U is bounded) and Γ_g satisfies ∫r^{−2}U^{−1/2}dr → 0 there. **PROVED, OUTLINE for (i), (ii); so the result for w > 3/2 is CONDITIONAL on this translation and on PREPRINT [S].** For |a| ≪ M, [KS] with companion papers replaces [S].

**(c) What is lost.** All data whose tail relative to Kerr is slower than r^{−3−ε₀} (with [H]) or r^{−3/2−} (with [S]). In the topology of 𝒟 the remaining data are a meagre set. Expansions with exponents between 1 and 3, which [H] allows, are not in 𝒟_w; the gluing step would remove their leading coefficients.

---

## 4. Task 3: the scope

### 4.1 The covering step of [Den] 2.2, derived again
Claim ([Den], estimate (40)): g smooth vacuum in a unit box, ‖g−η‖_∞ ≤ ε₀, A = ∫|Γ|². Let Δ(z,v) = 1−(Jacobian of the exponential map in the volume of g), Δ = 1 beyond a conjugate point. Then ∫Δ dz dv ≤ CA for z in the inner box and v near a fixed timelike vector.

*Derivation.* Let ψ ≥ 0 be a cutoff for pairs (z,p), I = ∬ψ(z,p)dz dp, ρ = |det g|^{1/2}.
1. *Large velocities.* The affine length is 1 and the coordinate displacement is ≤ C, so the coordinate speed is ≤ 2C on a set of parameters of measure ≥ ½. If the speed later exceeds 4C, then ∫|Γ|² ≥ c on a part of the geodesic where the speed is ≤ 4C. By invariance of the measure |det g|dx dv, such geodesics, and those with ∫|Γ|²dl ≥ c, form a set of measure ≤ CA.
2. *Covering.* The box lies in M, and causal diamonds of the inner box are compact in it. So every pair (z,p) ∈ supp ψ is joined by a maximal geodesic. It has no conjugate point before p, and the pairs with p conjugate to z have measure zero (Sard). So z, v ↦ (z,exp_zv), restricted to maximal vectors, covers almost all of supp ψ. The Jacobian is (1−Δ)ρ(z)/ρ(p). The exceptional geodesics of step 1 cover a set of pairs of measure ≤ CA, since the Jacobian of a maximal branch is ≤ C. Hence
 I ≤ ∬ψ(z,exp_zv)(1−Δ)(ρ(z)/ρ(exp_zv))dz dv+CA. (4.1)
3. *The integral without Δ equals I+O(A).* exp_zv = z+v−∫₀¹(1−l)Γvv(x_l,v_l)dl exactly. Expand ψ and ρ(z)/ρ(p) = exp(−∫γ·v_l dl), γ_β = Γ^μ_{μβ}. All second-order errors are ≤ C(∫|Γ|dl)² ≤ C∫|Γ|²dl, and integrate to O(A) by flow invariance. In the first-order terms change variables to (x,v) = (x_l,v_l); the Jacobian differs from one by O(∫|Γ|), again a quadratic error. With F(x,v,l) = ψ(x−lv,x+(1−l)v) one has ∂_pψ = l∂_xF+∂_vF and ∂_lF = −v·∂_xF. Integration by parts gives the first-order term
 ∬∫[l(1−l)∂_μΓ^μ_{αβ}v^αv^β+(1−2l)γ·v]F dl.
 Ric = 0 gives ∂_μΓ^μ_{αβ} = ∂_αγ_β+O(|Γ|²). One more integration by parts gives ∬γ·v∫₀¹∂_l(l(1−l)F)dl = 0.
4. (4.1) and step 3 give ∬ψΔ ≤ CA. ∎ No derivative of Γ is estimated.

*All scales.* At remaining time h = T−s take intervals and boxes of size ρ = θh. The box lies in M, since the graph is Lipschitz and the geodesic has bounded slope. Scaling (4.1): ∫_{layer h}Δ_ρ dx dv ≤ Cρ⁴·ρ^{−2}∫_{layer}|Γ̃|². One averages over starting times in I (length ρ) and divides by ρ: ∫Σ_IΔ̄_I/ρ dz ≤ C∫|Γ̃|², because the layers overlap finitely often. So Σ_IΔ̄_I/ρ < ∞ for almost every seed.
*End.* On the middle part of I: ∫|C_I|²ds ≤ CΔ_I/ρ, and R = −C_I′−C_I²−2C_I/(s−s_I). The primitive of C_I² is bounded. The terms C_I/(T−s) and the jumps between consecutive pieces are of the form D_*/(T−s) with D_* ∈ L², and f ↦ ∫₀^sf/(T−s′)ds′ is bounded on L²(0,T) (Hardy). So ℐ < ∞.
**The covering step and the all-scales step hold.** PROVED here; with [Rev] this is the second reading.

### 4.2 "Reached by a positive-measure set of timelike geodesics"
1. *No loss.* Let M ⊂ M̃ be any extension in class X. The exit chart ([Red] Lemma 2.1) exists, and by [Den] 2.1 a set of seeds of positive measure ends on the graph in it. So **every** class-X extension has the property. These words only record which seeds are meant.
2. *What is a restriction* is that the seeds end on CH(d) = {v = ∞, u < u_f(d)}.
3. The connection between the two in terms of boundary points:
> **Lemma 10 (PROVED).** *In an exit chart {s < f(z)} let Z be the set of z such that the vertical line over z is finally in the region 𝓡 of [F] and has v → ∞, lim u < u_f. If |Z| > 0, then a positive-measure set of seeds lies in S(d) and reaches the graph with bounded coordinate velocity.*

*Proof.* By [Den] 2.1 at a density point of Z, a set of seeds of positive measure ends at points over Z with small spatial slope. Let ξ be such a geodesic, with end point over z ∈ Z, and let c be the vertical line. Near the end point the segments from c(s) to ξ(t), t late, and from ξ(t) to c(s′), s′ late, are timelike with a margin. By the homotopy property of [Red] 2.1 they lie in M. So c(s) ≪ ξ(t) ≪ c(s′) in M. 𝓡 contains the causal diamond of two of its points. Hence ξ(t) ∈ 𝓡 for late t, and u(ξ(t)) ≤ lim u∘c < u_f. ξ leaves every compact subset of M, so v → ∞. ∎

So for generic data every class-X extension meets this part of the Cauchy horizon at most in a set of three-dimensional measure zero in each exit chart. This is the exact content. I did not exclude the null set: near a single exceptional point the connection can have a logarithmic singularity that is still in L², and then u need not be continuous on the graph. The simpler headline "no extension through any point of the horizon" stays unproved. For the reduction this is not needed: by item 1 the remaining seeds of such an extension end elsewhere and belong to the other boundary pieces.

### 4.3 "Only u < u_f(d)"
> **Proposition 11 (PROVED, given [F] Theorem 1).** *Let C_R, U ∈ ℝ, and let the data on Σ₀∩{v ≥ C_R−U} satisfy |∇̂^i(ĝ−ĝ_K)|, |∇̂^i(k̂−k̂_K)| ≤ η⟨v⟩^{−1−δ} with the number of derivatives of [F] Theorem 1. There is η₀(U,C_R,a,M,δ) > 0 such that for η ≤ η₀ the conclusions hold with u_f ≥ U.*

*Proof.* Kerr is invariant under (u,v) ↦ (u−c,v+c). Let u_f′ be the number of [F] Theorem 1 for D₀ = 1, and c = U−u_f′. In the new coordinates the data satisfy (2.1) of [F] with D₀ = 1 on v′ ≥ C_R−u_f′ if η ≤ η₀. ∎

| data | covered part of {v = ∞} | missing |
|---|---|---|
| near two-ended Kerr, closeness η | u < U(η), U(η) → ∞ as η → 0; the same at the other end if both ends satisfy the hypotheses | a neighborhood of the bifurcation sphere, for each fixed datum |
| close to Kerr only on r ≥ m₀ at one end (𝒱 of Section 5) | u < U₀, where U₀ is limited by the domain of dependence of this region | all of u ≥ U₀. It depends on the rest of Σ |
| one-ended data that settle | u < u_f(d), possibly u_f ≪ −1 | everything away from timelike infinity |

*What is needed for the rest near two-ended Kerr:* bounds of the type [F] Theorem 1 up to the bifurcation sphere, that is u,v → ∞ together. [DL], Theorem III, "to appear" [R], states the C⁰ part from both event horizons. Higher angular derivatives and the integrability of χ̲ in u and of X in v at the corner are also necessary. Then the lower bound [F] Lemma 5 continues in u without change, because it uses only ∫|χ̲|du < ∞ and small sources. OPEN here.
*For one-ended data:* no theorem describes the horizon away from timelike infinity in vacuum, or its end. OPEN ([Int] 6.3, G3).
*Past direction:* the time-reversed statement holds at an end where (h,−k) satisfies the same hypotheses. Then the intersection of two residual sets is residual.

---

## 5. Task 4: the assembled theorem

**Data.** Σ is a smooth connected 3-manifold with a distinguished asymptotically flat end; it contains a region E_Σ ≅ {r ≥ m₀}. No condition is imposed on Σ∖E_Σ except smoothness, the vacuum constraints, and completeness: other ends, or none, are allowed. 𝒟_w(Σ): smooth vacuum data with the topology of 3.1 at the distinguished end, w = 3+ε₀, and C^∞_loc (or any finer fixed topology at the other ends in which the changes near the distinguished end are continuous).
𝒱: the open set of data for which the parameters are close to (m₀,a₀), boost and center close to 0, and the data on E_Σ are small perturbations in the norm of [H] (13.1) with weight slightly below w and *d* derivatives.

> **Theorem 4 (PROVED from the inputs in the table; CONDITIONAL on PREPRINT [H]).** *Let 0 < |a₀| < m₀. For each d ∈ 𝒱 the end settles to a Kerr exterior with 0 < |a| < m, and there is u_f(d) > −∞ such that the Cauchy horizon CH(d) = {v = ∞, u < u_f(d)} exists. The set of d ∈ 𝒱 whose maximal development has a future extension (M̃,g̃) with g̃ continuous and Christoffel symbols in L²_loc, in which a positive-measure set of timelike geodesics ending on CH(d) reaches ∂M, is meagre in 𝒟_w(Σ).*
> *Equivalent by Lemma 10 and [Den] 2.1: an extension whose boundary meets CH(d) in a set of positive three-dimensional measure in an exit chart.*

*Proof.* [H] gives (S′) and the rate v^{−2−ε_𝒦} (2.1, 3.4(a)); finite-time Cauchy stability carries it to Σ₀. Corollary 2 gives (P) at every d ∈ 𝒱, with d_n[t] ∈ 𝒟_w after the gluing of 3.4(a). [Int] Theorem 2 with 𝒴 = 𝒱 gives the conclusion. ∎

| input | type |
|---|---|
| Local theory, Cauchy stability; [DL] Theorem 4.24, (3.2)–(3.6), Appendix A; Luk 1107.0898, Theorem 1 | published theorems |
| Exterior gluing to Kerr: Corvino–Schoen; Chruściel–Delay; [MOT] first theorem | published theorems ([MOT]: read as preprint) |
| Conic solution operators, [MOT] Section 2.3 | the statement was read as preprint; the kernels are explicit |
| [H], Theorem 13.1 (with its two companion papers) | **unrefereed preprint** |
| [F] Theorems 1, A, Lemmas 3, 5, 7, 8, Proposition 6, proof of Theorem C | project file, one referee report |
| [Int] Proposition 1, Theorem 2 | project file, one referee report |
| [Den] Section 2 (Proposition 8 of a public repository) | project file, critical estimate and covering step derived twice |
| Lemmas 1, 2, 4, 6, 7, Propositions 3, 5, Theorem 1 of this file | proved here, **no second reader** |
| Not used | [I] Lemmas 2–4, [Slab], Luk–Sbierski 2604.04877, tails, characteristic gluing, family 264, uniformity in [H] |

**Weakest link now:** [H] (339 pages, unrefereed, with companions). After it: Sections 2.3–2.7 here, because nobody else has read them.

*Versions.* (i) Theorem 3: the same in the larger space 𝒟, restricted to the set of data that satisfy (S′) and the settling rate; no use of [H]; content only if that set is not meagre. (ii) w > 3/2 with [S]: CONDITIONAL, 3.4(b). (iii) Large data in 𝒟_w, w > 3/2, that satisfy (S′): meagre in 𝒟_w, without [H].

### 5.1 Comparison with the September 2026 manuscripts (family 264; I used LIT.md 2.2 and ../kerr_w1s, not the manuscripts)
| point | family 264 | here |
|---|---|---|
| data | smooth, two-ended, small in p₁₀; O(r^{−1}) symbol tails | tails faster than r^{−s}, s < 3+ε₀. **Theirs is larger** |
| extension class | C⁰ with W^{1,2}_loc, any boundary point | same regularity; only CH(d). **Theirs is larger** |
| the rest of Σ | close to two-ended Kerr | arbitrary: one end, other ends, large data behind r = m₀ |
| external input | own 151-page evolution, and the linear preprint 2506.21183 | [H], a nonlinear preprint with companions; the interior part needs published theorems only |
| exact arriving pulse | one packet, one amplitude | two-sided bound for all pairs of amplitudes, up to the Cauchy horizon, with the arriving pattern prescribed |

For two-ended data near Kerr this route adds **no larger statement**. It adds: an independent exterior input; a short interior argument that was refereed once; the case where only one end is close to Kerr; and the conditional version for large data. The idea "late packet and category" is theirs too, so the agreement is not independent of that idea.

**One-ended data.** Theorem 4 includes them formally. It has content only if 𝒱 contains one-ended data. I did not verify this. Kehle–Unger 2304.08455 [abstract] construct collapse to very slowly rotating Kerr black holes by C² gluing, |a| ≪ M; Li–Yu 1207.3164 [abstract] give data that are Kerr outside and Minkowski inside, with a trapped surface in the development, but not a late exterior equal to Kerr down to the horizon. Smooth one-ended data in 𝒱, or data whose development contains such a slice, would make this case nonempty.

---

## 6. Task 5: three likely places for an error, checked

**1. The optical coordinates over a length v_n (Lemma 2).** The danger is a loss v_n^{C_k}, or a logarithm, that grows with the number of derivatives.
- The momentum p of the generators is not bounded in the naive sense after a rotation derivative: a rotation derivative of g is O(r^{−1}), which is not integrable. I follow the ratio 𝓁 = ℓ/p_r; it grows like log r. The equations for ω and t contain it only with r^{−2}, so ω stays bounded, with all derivatives.
- Logarithms in (2.4) are harmless only because W has an additional power: ∫W(log r)^C dr is bounded. With |∂g| ≤ C/r alone the lemma fails.
- First version of the argument: the determinant contains ∂_θt·∂_vω, and ∂_θt = O(log v_n). With (a) for general derivatives only, ∂_vω = O(R^{−1−δ}) does not tend to zero, and the product is not controlled. The third bound in (S′)(a), for ∂_tg, repairs it. [H] provides it. **[I] (S′) lacks this condition.**
- Independent check: (2.4) and Proposition 3 on a model with a radiation term, `check.py` part 2: b_j bounded uniformly in v_n.

**2. The first primitive of ϖ and 𝐚̲ in the change of gauge (Lemma 6).** [F] (6.3) asks for 𝒦^{−1}w = O(1/λ) in the listed components. If the gauge vector ξ had type 0, then Ω̇ would have type 1 and ϖ = Lϕ type 2, and the hypothesis would fail by a factor λ.
- It holds because h(∂_u,·) has type −1. This uses ι_{∇v}B₀ = 0 exactly along the generator (Proposition 3(iii)) and ∇v ∥ ∂_u, that is, v is the optical function of g, not of Kerr. With the Kerr phase the mass and boost terms of g shift the phase by O(log v_n)·λ, and the argument fails.
- The primitives along 𝒦 use u ∈ [u_*,u_*+2], not only the cone. So the bounds are proved on 𝒬.
- ρ contains X̂·χ̲̂ and has type 1. It is not in the list of [F] (6.3), so this is allowed.

**3. The order of the parameters (2.8), and the polynomial frequency.** λ = v_n^σ enters the interior constants.
- [F] states Theorem B′ for fixed λ, then n → ∞. Here λ → ∞ with n. The three places where λ appears in the interior are: ε₀ in Theorem A (λε_n → 0), the comparison on C_R ≤ s ≤ R_n (e^{λ₂R_n}λv_n^{−1−δ}), and the error of Lemma 5 (λe^{−κR_n}). The choice R_n = (2σ/κ)log v_n and σ(2λ₂/κ+1) ≤ ½ closes all three.
- This needs λ₂ independent of the number of derivatives ([F] Lemma 3) and independent of λ. λ₂ depends on the C¹ bound of the *background* only. The bootstrap quantity ‖δ‖ ≤ 1 holds with room.
- K does not depend on σ, M, or m; σ does not depend on M or m; M does not depend on m. No circle.
- The gain ν_n = e^{κv_n} beats all powers: b_n²/ν_n ≥ v_n^{−2m−C}e^{κv_n}.

**Controls.** Exact Kerr: (S′) is trivial and the statement is consistent. |a| = M: κ = 0, so R_n does not exist and the argument fails, as it must. a = 0: no Cauchy horizon. A pulse of fixed compact support: not covered. In Lemma 4 the total charge changes by o(1), consistent with positivity of the mass of the pulse (order ε_n², not zero).

**Other points for a second reader.** (i) Lemma 4, step 2: the support property for a front that is only C¹-close to a sphere after scaling. (ii) Proposition 5, step 2: the flux at the moved outer boundary. (iii) 3.4(a): the change of slice for boosted data.

---

## 7. Proposed changes to other files (not made)
1. ESTABLISHED 6.3: replace "NOT established for asymptotically flat Cauchy data: the arrival of a far pulse … fails as written" by "for asymptotically flat Cauchy data near rotating Kerr with tails faster than r^{−s}, s < 3+ε₀: proved in SLAB_CAUCHY (one author, no second reader), conditional on Hintz's preprint; this data space is meagre in the space of FULL_SCC_REDUCTION". By the rule of that file a second source is necessary first.
2. [I] 2.2: add the bound for ∂_tg to (S′). [I] 2.6, row [S]: the number of derivatives does not grow with m, so [S] is sufficient in this respect.
3. [Rev] 4.4: the "missing lemma" is Lemma 10 here, up to a null set of boundary points.

## 8. Sources and limits
Read in TeX source: [H] introduction in part, Section 13 to the sketch of Theorem 13.5, Section 5 statements; [S] Section 1; [KS] main theorem and constants; [MOT] Sections 1–2 in part; [DL] definition of θ_*, announced theorems. Abstracts only: 2304.08455, 1207.3164, 2005.01249. Not read: Shen's exterior paper; the proofs of [H], [S], [KS]; the manuscripts of family 264. I made no new search for prior work on the arrival estimate, so I make no priority claim. The method of Section 2.4 (progressive waves) is classical.
