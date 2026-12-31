# M3(a): the trilinear energy estimate near flat space (2026-12-31)

One author (AI), no second reader. Scripts and logs in `m3a/`: `algebra.py`, `families.py`, `logarithm.py`.
Levels: **PROVED** (argument here, not refereed); **OUTLINE**; **NUMERICAL**; **CITED** [R] = statement read at the source, [M] = from memory; **OPEN**.
[LL] = L2_L3.md, [Log] = LOG_ENERGY.md, [TD] = TOP_DOWN.md, [TD2] = TOP_DOWN_2.md, [Rev] = REVIEW_TWO_LINKS.md.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** In wave coordinates, \|∫φ Q(DT,T,T)\| ≤ C_φ K (1+ℓ)² κ^{1/451}, with κ = ‖∂g‖_{L^∞L²}. So N = 2, c = 1/451. No term ‖g−η‖^c is needed, only \|g−η\| ≤ δ₀ | PROVED |
| 0.2 | K must be the energy of the **metric**, sup_t∫(\|∂²g\|²+\|Rm\|²). If only the energy at the initial time is known, the constant gets a factor e^{Cℓ} (Lemma 5) | PROVED |
| 0.3 | One step of the outline [LL] 4.2 is false as written (step 2, gauge part of ∂g). The repair is 0.2 | PROVED |
| 0.4 | **Theorem 2.** The high-frequency part of the error is ≤ C_φK(1+ℓ)²M^{−1/300}, for every vacuum metric in the class. The metric need not be near flat space in H¹ | PROVED |
| 0.5 | **Corollary 3.** If ℓ_j is bounded, then for a general limit the sum (tensor of the limit + defect) is divergence-free on the limit metric. This is a part of M3 (b) | PROVED from Theorem 2 |
| 0.6 | The logarithm enters only through ℓ. For free waves of frequency ≤ N the best constant in ℓ² ≤ C·energy grows like log N | NUMERICAL (lower bound) |
| 0.7 | M3(a) itself is **not closed**. It is reduced to a gauge statement: wave charts with (1+ℓ_j)^Aκ_j → 0, A universal | Section 9 |

**Implication:** the first theorem that [TD2] 7.2 names for M3(a) is now written out. Bounded first derivatives in L²_tL^∞ are sufficient, and a loss of any power of log N is acceptable if κ_j decays like a power of 1/log N. **Verdict: good, but M3(a) stays an assumed lemma, in a weaker form.**

---

## 1. Prior work (brief)

Web (4 queries), arXiv listing (4), GitHub (1, nothing relevant). Zenodo: no information (code 429, then no usable reply; not retried). **No claim of novelty.** I found no source with the estimate of Theorem 1.

| source | relation | read |
|---|---|---|
| Klainerman–Rodnianski–Szeftel [1204.1767](https://arxiv.org/abs/1204.1767), Section 11.2 | bound ∫Q_{ijγδ}k^{ij}e₀^γe₀^δ ≲ (Mε)³, (11.12). Same integral. No factor that tends to 0 with k at fixed energy | [R] |
| Huneau–Luk [2403.03470](https://arxiv.org/abs/2403.03470), Proposition 2.6 | trilinear estimate with gain in λ; the proof covers the support by cubes of side λ^{1/2} and freezes the metric. **Section 4 uses the same device.** Their norms need one scale λ and a smooth fixed background | [R] statement, step 1 |
| Huneau–Luk [1907.10743](https://arxiv.org/abs/1907.10743) | trilinear compensated compactness, first derivatives | abstract |
| Klainerman–Rodnianski [math/0110090](https://arxiv.org/abs/math/0110090) | wave gauge and Ricci tensor after frequency truncation | abstract |
| Tao, [EJDE 2006 no. 151](https://www.maths.tcd.ie/EMIS/journals/EJDE/Volumes/2006/151/tao.pdf) | endpoint Strichartz fails; with frequency localization a logarithm (Schrödinger, dimension two) | search extract |

**Theorems used.**
- *Vector-valued maximal inequality* (Fefferman–Stein), as Theorem 1.2 of Grafakos–Liu–Yang ([preprint](https://grafakos.missouri.edu/preprints/GrafakosLiuYang1-web.pdf)) [R]: for p ∈ (1,∞), q ∈ (1,∞], ‖(Σ_j[M f_j]^q)^{1/q}‖_{L^p} ≤ C‖(Σ_j|f_j|^q)^{1/q}‖_{L^p}.
- *Operator-valued singular integrals*, Theorem 1.1 there [R]: a bounded operator L^r(B₁) → L^r(B₂) whose kernel satisfies Hörmander's conditions is bounded L^p(B₁) → L^p(B₂), 1 < p < ∞.
- Bernstein, Poincaré, and Littlewood–Paley inequalities [standard].

---

## 2. Setting and theorem

**Domain.** 𝒟 = [0,1]×B₂. K, ℓ, κ, and suprema in x refer to 𝒟. φ is C², with compact support in (0,1)×B₁. C_φ depends on ‖φ‖_{C²} and on the distance d_φ of supp φ to ∂𝒟.

**Hypotheses.** g is smooth on 𝒟, Ric(g) = 0, and
- (W) wave coordinates: ∂_e𝗀^{ef} = 0, 𝗀^{ef} := √|g| g^{ef};
- (C) |g−η| ≤ δ₀, δ₀ universal and small;
- (L) ∫₀¹‖∂g(t)‖²_{L^∞}dt ≤ ℓ². Put L := 1+ℓ;
- K := sup_t∫(|∂∂g|²+|Rm|²)dx (all space-time second derivatives, coordinate components), κ := sup_t‖∂g(t)‖_{L²} ≤ 1.

T = future unit normal of {t = const}. D^a(Q_{abcd}T^bT^cT^d) = 3Q_{abcd}D^aT^bT^cT^d =: 3I. This contains k and ∇log n.

> **Theorem 1 [PROVED].** |∫φ I dV| ≤ C_φ K (1+ℓ)² κ^{1/451}.

> **Theorem 2 [PROVED].** Let h̃ = χ̃(g−ḡ), χ̃ a fixed cutoff with χ̃ = 1 near supp φ, ḡ a constant matrix (the mean of g). Let P_{≤M}, P_ν be Littlewood–Paley projections in **space-time** frequency. The tensor DT is linear in ∂g with coefficients that depend on g. Write DT = 𝒱(g)[∂g]. Then for M ≥ C_φ
>  |∫φ Q(𝒱(g)[∂h̃−∂P_{≤M}h̃],T,T)dV| ≤ C_φ K L² M^{−b}, b = 1/300.
> *The same holds if T^bT^cT^d is replaced by X^bY^cZ^d, with X, Y, Z coordinate fields.* κ ≤ 1 is used, κ small is not.

*Theorem 2 implies Theorem 1.* The low part is bounded by Bernstein: ‖∂P_{≤M}h̃‖_{L^∞} ≤ CM^{3/2}‖∂h̃‖_{L^∞_tL²} ≤ CM^{3/2}κ (Poincaré for g−ḡ). So the total is ≤ CK(M^{3/2}κ+L²M^{−b}). Take M = κ^{−1/(3/2+b)}, b/(3/2+b) = 1/451. If this M is < C_φ, then κ ≥ c_φ, and the trivial bound |∫φI| ≤ CKℓ is sufficient. ∎

The exponent is not optimized. **The bound is linear in K.** So it can be summed over balls.

---

## 3. Equations

**Lemma 1 [PROVED].** *Let R be any lower component R_{abcd}. J denotes sums of terms c(g)·∂g·Rm.*
- (3.1) ∂_eR_{abcd}+∂_aR_{becd}+∂_bR_{eacd} = J.
- (3.2) ∂_e(𝗀^{ef}∂_fR_{abcd}) = ∂_eJ^e.
- (3.3) g^{ac}R_{abcd} = 0.
- (3.4) ∂_e(𝗀^{ef}∂_fg_{ab}) = c(g)(∂g,∂g).
- (3.5) ∂_f(½g_p^{ef}g_p^{ab}−g_p^{ea}g_p^{fb})g_{ab} = O(|g−g_p||∂g|), *for each constant matrix* g_p = g(p).

*Proof.* (3.1): second Bianchi identity; the symbols Γ on the indices a, b, e cancel in the cyclic sum. (3.3) is Ric = 0. (3.4): Ric = 0 in wave coordinates. (3.5): expand ∂_f𝗀^{ef} = 0 and replace g by g_p in the coefficients.
(3.2): by (3.1) the left side is −∂_e(𝗀^{ef}∂_aR_{bfcd})−∂_e(𝗀^{ef}∂_bR_{facd})+∂_eJ^e. By (W),
 ∂_e(𝗀^{ef}∂_aR_{bf··}) = 𝗀^{ef}∂_a∂_eR_{bf··} = ∂_a(𝗀^{ef}∂_eR_{bf··})−∂_e(∂_a𝗀^{ef}R_{bf··}).
The last term is ∂J, since ∂_e∂_a𝗀^{ef} = 0. And 𝗀^{ef}∂_eR_{bfcd} = J by the contracted Bianchi identity in vacuum. ∎
**(W) is essential here:** without it there is a term ∂²g·Rm, which is only in L¹.

**Lemma 2 (oscillation) [PROVED].** *If z, z′ lie in a space-time ball of radius ρ ≤ 1 in 𝒟, then |g(z)−g(z′)| ≤ Cρ^{1/2}ℓ.*
*Proof.* Let I be a time interval of length ~ρ. For t, t′ ∈ I: |g(t,x)−g(t′,x)| ≤ ∫_I‖∂g‖_∞ ≤ ρ^{1/2}ℓ. For fixed t and |x−x′| ≤ ρ average over t′ ∈ I: |g(t,x)−g(t,x′)| ≤ 2ρ^{1/2}ℓ+ρ·|I|^{−1}∫_I‖∂g‖_∞ ≤ Cρ^{1/2}ℓ. ∎

---

## 4. Proof of Theorem 2

It is sufficient to bound the contribution of one dyadic ν ≥ M by C_φKL²ν^{−b}.

### 4.1 Parameters and localization
 r = ν^{−1/2}, b = 1/300, λ = ν^{−6b}, θ₀ = C₀λ^{1/2} ~ ν^{−3b} (C₀ = 3).
Cover supp φ by balls B of radius r in space-time, centers p = p_B, bounded overlap, smooth Σ_Bχ_B² = 1 on supp φ, |∂^mχ_B| ≤ Cr^{−m}. χ̃_B = 1 on the r-neighborhood of supp χ_B, support of radius ≤ 4r. Put
 w_B = χ_BRm, w′_B = φχ_BRm, h_B = χ̃_BP_νh̃, G̃_B = χ̃_B(𝗀(p)−𝗀).
**Freezing.** In B replace every undifferentiated g in the integrand by g(p). By Lemma 2 the error is ≤ Cr^{1/2}ℓ·∫‖∂P_νh̃‖_∞K dt ≤ Cν^{−1/4}ℓLK. So it remains to bound
 (4.1) 𝒯_ν = Σ_B∫F_B(∂h_B; w_B,w′_B)dz,
F_B a trilinear form with constant coefficients. Choose a linear frame with g(p) = η and T(p) = e₀. The vectors e_i are tangent to t = const. So the components p(e_i) of a covector p depend only on its spatial part. Write p² = η^{ab}p_ap_b, p_T = p(e₀), and □_B = 𝗀^{ef}(p)∂_e∂_f (symbol: −p² times a constant).

### 4.2 Norms and multipliers
All functions are taken with values in ℓ²_B (for w_B, w′_B and similar) or ℓ^∞_B (for h_B). Notation: L^p_tL²_x and L^q_tL^∞_x with these values. All supports are in 0 ≤ t ≤ 1. Then

| quantity | bound |
|---|---|
| w, w′ in L^p_tL², p ≤ ∞ | CK^{1/2} |
| ∂h in L²_tL^∞; h in L²_tL^∞ | CL; Cν^{−1}L |
| ∂h in L⁴_tL^∞ (Bernstein in t) | Cν^{1/4}L |
| G̃ in L^∞ | δ_ν := Cν^{−1/4}ℓ |
| m(t) := sup_B‖∂G̃_B(t)‖_∞ in L²_t | C(ℓ+r^{−1/2}ℓ) ≤ Cν^{1/4}ℓ |

(M1) *Trilinear forms.* Let Λ(h,u,v) have a symbol s(p₁,p₂) with |p₁| ~ ν, |p₂| ~ N, p₁+p₂+p₃ = 0, and |∂₁^α∂₂^βs| ≤ A(νε)^{−|α|}(Nε)^{−|β|}. Its kernel is ≤ CAν⁴N⁴(1+νε|y₁|+Nε|y₂|)^{−m}. So its L¹ norm is ≤ CAε^{−8}, and a weight Nε|y₂| does not change this. A kernel bound that is uniform in B gives |Λ(h,u,v)| ≤ CAε^{−8}‖h‖_{L^q_tL^∞}‖u‖_{L^{p}_tL²}‖v‖_{L^{p′}_tL²}, 1/q+1/p+1/p′ = 1.
For a multiplier in one variable, ε^{−8} is replaced by ε^{−4}.
(M2) *Sum over N.* Let P_N be space-time projections. For 2 ≤ p < ∞, ‖(Σ_N‖P_Nu(t)‖²_{L²_x})^{1/2}‖_{L^p_t} ≤ C_p‖u‖_{L^p_tL²_x}: for p = 2 by Plancherel, then by the operator-valued theorem of Section 1 on R_t, since the kernel k(s) of ΣP_N satisfies ‖k(s)‖ ≤ C/|s|, ‖k′(s)‖ ≤ C/s². The time shifts of size 1/(εN) in (M1) depend on N. They are bounded by the maximal function in t, and the Fefferman–Stein inequality applies. So (M1) can be summed over N with finite time exponents p, p′ ∈ [2,∞) for the square functions.
I use (q,p,p′) = (2,4,4), and (4,4,2), (4,8,8/5) when one factor contains ∂g ∈ L²_t.
(M3) *Caps.* For cutoffs ψ_j(p_x) to caps of directions, Σ_j‖ψ_j(D_x)u(t)‖² ≤ C‖u(t)‖² for each t.
(M4) *Tails.* h_B, w_B, G̃_B are localized in space at scale r ≥ ν^{−1/2}, and the kernels of P_ν, P_N have width ≤ ν^{−(1−b)}. Contributions from outside are O(ν^{−100}) relative to the main ones. I do not list them again.

### 4.3 Equations for the localized functions
(4.2) □_Bw_B = ∂_e∂_f(G̃^{ef}w_B)+∂_eF^e+F₀, F = O((|∂g|+r^{−1})|Rm|), F₀ = O((r^{−2}+r^{−1}|∂g|)|Rm|). The same for w′_B.
*Proof.* □_Bw = ∂_e(G̃^{ef}∂_fw)+∂_e(𝗀^{ef}∂_fw). On supp w one has ∂_fG̃^{ef} = −∂_f𝗀^{ef} = 0 by (W). So the first term is ∂_e∂_f(G̃^{ef}w). For the second use (3.2) and ∂_e(χ_BJ^e), ∂_e(𝗀^{ef}∂_fχ_BR), and terms without derivative of R.
(4.3) ‖□_Bh_B‖_{L²_tL^∞} ≤ Cν·ν^{−1/4}L².
*Proof.* □_BP_νh̃ = P_ν∂_e((𝗀(p)−𝗀)^{ef}∂_fh̃)+P_ν∂_e(𝗀^{ef}∂_fh̃). For the first: |𝗀(p)−𝗀(z)| ≤ C(r+|z−p|)^{1/2}ℓ, and P_ν has width ν^{−1}. The size is ≤ Cνr^{1/2}ℓ·L. The second is P_ν of (∂g)²+O_φ(|∂g|+1) by (3.4). It is in L¹_tL^∞ with norm ≤ C_φL². Bernstein in time gives ν^{1/2}L². The cutoff χ̃_B gives r^{−1}‖∂P_νh̃‖+r^{−2}‖P_νh̃‖ ≤ Cν^{1/2}L. ∎

### 4.4 Case A: one curvature factor has frequency ≤ ν^{1−b}
Let u = P_{≤ν^{1−b}}w_B; the case of w′_B is the same. Since Rm = ∂Γ+ΓΓ,
 ‖u‖_{L²_tL^∞} ≤ C(ν^{1−b}+r^{−1})ℓ+Cν^{(1−b)/2}ℓ² (move the derivative to the kernel and to χ_B; Bernstein in time for ΓΓ ∈ L¹_tL^∞).
*The factor ∂P_νh̃ in L².* By Poincaré g−ḡ = a+A·z+h°, |a|+|A| ≤ C, and h°, ∂h°, ∂∂h° are ≤ CK^{1/2} in L^∞_tL²_x. The part χ̃(a+A·z) contributes ≤ C_φν^{−10} to ∂P_νh̃ in L^∞. The rest is ≤ C_φν^{−1}K^{1/2} in L^∞_tL²_x.
So Case A contributes ≤ C_φ[ν^{−1}(ν^{1−b}+ν^{1/2})L²+ν^{−9}L]K ≤ **C_φν^{−b}L²K**. (Sum over B: w′_B has support in B, bounded overlap.)
*This is the only place where ∂∂g ∈ L² is used.*

From now on |p₂|, |p₃| ≥ ν^{1−b}. Put N ~ |p₂|, N′ ~ |p₃|. If N ≥ 8ν then N′ ~ N. If N ≤ 8ν there are O((log ν)²) pairs. In both cases N′ ≤ Cν^bN.

### 4.5 Case B: a factor off the light cone
χ_λ(p) := χ(p²/(λ|p|²)) is smooth on the scale λ|p|.
- *h off the cone.* (1−χ_λ(p₁))/p₁² has size (λν²)^{−1}. With (M1), ε = λ: ‖∂h_off‖_{L²L^∞} ≤ Cλ^{−5}ν^{−1}‖□_Bh_B‖ ≤ Cλ^{−5}ν^{−1/4}L². Contribution ≤ Cλ^{−5}ν^{−1/4}L²K.
- *w off the cone.* By (4.2) w_{N,off} is a sum of multipliers of size Cλ^{−5} applied to P_N(G̃w), N^{−1}P_NF, N^{−2}P_NF₀. With ∂h restricted to the cone (loss λ^{−4}): contribution ≤ Cλ^{−9}[δ_νL+ν^{b−1}(ν^{1/4}Lℓ+ν^{1/2}L)+ν^{2b−2}(νL+ν^{1/2+1/4}Lℓ)]K ≤ Cλ^{−9}ν^{−1/4}L²K. For the terms with |∂g||Rm| ∈ L²_tL² use ∂h ∈ L⁴_tL^∞.
Total: ≤ Cν^{54b−1/4}L²K ≤ Cν^{−b}L²K. The same argument applies to w′ if needed.

So p₁ and p₂ satisfy |p²| ≤ λ|p|². There |p_T| ≥ c|p|. Put ω = p/p_T. Then ω_T = 1, |ω²| ≤ Cλ, and ω(−p) = ω(p). For q = ω₁−ω₂, q_T = 0,
 (4.4) ω₁·ω₂ = ½(ω₁²+ω₂²−|q|²).
Split with a smooth cutoff ψ(|q|/θ₀).

### 4.6 Case C: small angle, |q| ≤ θ₀. The null structure
Use caps of size θ₁ = λ^{1/2} = θ₀/C₀ for ω₁ (index i) and ω₂ (index j). For given j only O(1) indices i occur. Let ω̄_j be an exactly null covector at the center, (ω̄_j)_T = 1. The set {ω in the cap, |p²| ≤ λ|p|²} is, for |p| ~ N, a box N × (Nθ₁)² × Nθ₁². So all cutoffs, also ψ, have kernels with L¹ norm ≤ C, **without loss in λ**. (Kernel in t: scale 1/(λN), uniform in j, so the maximal function argument of (M2) and (M3) applies.)
The third momentum: p₃ = −(p₁+p₂) and |p₃−ω̄_jp_{3T}| ≤ Cθ₀(ν+N), |p₃| ≥ cν^{−b}(ν+N). So p₃ is within θ′ := Cθ₀ν^b of the direction ω̄_j. Insert a cutoff to this larger cap. By (M3) its overlap costs a factor ≤ C(θ′/θ₁) ≤ Cν^b.
*Polarization of curvature.* In the cap ∂_a = ω̄_a∂_T+O(θ′N′). So (3.1) contracted with T gives, for u = w^j_N or u = w′ in the larger cap,
 u_{abcd} = ω̄_aω̄_cE_{bd}−ω̄_bω̄_cE_{ad}−ω̄_aω̄_dE_{bc}+ω̄_bω̄_dE_{ac}+err, E_{bd} = u_{TbTd},
 err = O(θ′)|u|+N^{−1}(|∂g|+r^{−1})|Rm| (as convolutions). By (3.3) η^{ac}u_{abcd} = O(|G̃||w|). Contract with T^b, then with T^bT^d: tr E = err, ω̄^aE_{ab} = err.
*The Bel–Robinson tensor.* For two such u, u′ with the same null ω̄: Q_{abcd} = 2ω̄_aω̄_bω̄_cω̄_d⟨E,E′⟩+err (check: 7·10⁻¹⁶).
*The strain.* 𝒱[∂h]_{ab} = ∂_aτ_b(h)−½T^c(∂_ah_{bc}+∂_bh_{ac}−∂_ch_{ab}), τ linear, constant coefficients. In the cap i, ∂_a = ω̄_{i,a}∂_T+O(θ₁ν). So with ω̄ = ω̄_j:
 (4.5) ω̄^aω̄^b𝒱_{ab} = (ω̄·ω̄_i)·O(∂_Th)+½∂_Th(ω̄,ω̄)+O(θ₁)|∂h|.
Here |ω̄·ω̄_i| ≤ Cθ₀². Also h(ω̄,ω̄) = h(ω̄_i,ω̄_i)+O(θ₀)|h|. By (3.5), localized as in (4.3), p₁^ap₁^bh_{ab} = ½p₁²tr h+err. Hence ∂_Th(ω̄_i,ω̄_i) = O(θ₁)|∂h|+O(ν^{−1/4}L²) in L²_tL^∞.
*Coordinate fields X, Y, Z:* Q is symmetric, so only ½(ℒ_Xg)_{ab} = ½X^c∂_cg_{ab} occurs, and (4.5) holds without its first term.
**So the integrand is an error.** Contribution, with (M2), (M3), and the overlap factor:
 ≤ Cν^b[θ₀ν^b+ν^{−1/4}L+ν^{b−1}(ν^{1/4}ℓ+ν^{1/2})]·L·K ≤ C(ν^{−b}+ν^{b−1/4})L²K ≤ **Cν^{−b}L²K**.

### 4.7 Case D: angle |q| ≥ θ₀. The normal form
By (4.4) and |q|² ≥ θ₀² = 9λ (the constants in "|ω²| ≤ λ" are arranged by χ), |ω₁·ω₂| ≥ (3/8)|q|². So |p₁·p₂| ≥ cνNλ. Write F_B(∂h;·,·) = 2(p₁·p₂)·σ with
 σ = (symbol of F_B∘∂)·cutoffs/(2p₁·p₂), |σ| ≤ C(Nλ)^{−1}, smooth on the scales (νλ, Nλ). Indeed ∂_{p₁}(p₁·p₂) = O(N) and ∂_{p₂}(p₁·p₂) = O(ν).
(The cutoff |p₃| ≥ ν^{1−b} is smooth on scale ν^{1−b} ≥ νλ.) Let Λ be the form with symbol σ. By 2p₁·p₂ = p₃²−p₁²−p₂², up to a constant factor,
 (4.6) 𝒯_D = Σ_{N,N′}[Λ(h,w_N,□_Bw′_{N′})−Λ(h,□_Bw_N,w′_{N′})−Λ(□_Bh,w_N,w′_{N′})], w_N = P_Nw.
**No boundary term occurs**, since φ and χ_B have compact support in space-time.

*(i) Term □_Bh.* ≤ Cλ^{−9}N^{−1}ν^{3/4}L²K, N ≥ ν^{1−b}: ≤ Cλ^{−9}ν^{b−1/4}L²K. (Sum over N by (M2).)

*(ii) Terms F, F₀ of (4.2).* The derivative costs ≤ Cν^bN and cancels N^{−1}. Bound:
 Cλ^{−9}ν^{b}[‖h‖_{L⁴L^∞}ℓ+r^{−1}‖h‖_{L²L^∞}+N^{−1}(r^{−2}‖h‖_{L²L^∞}+r^{−1}‖h‖_{L⁴L^∞}ℓ)]K ≤ Cλ^{−9}ν^{2b−1/2}L²K.

*(iii) Commutator.* □_Bw_N = ∂_e(G̃^{ef}∂_fw_N)+∂_ec^e_N+P_N(∂F+F₀), c^e_N = [P_N,G̃^{ef}]∂_fw.
 **Lemma 3 [PROVED].** (Σ_N‖c_N(t)‖²_{L²})^{1/2} ≤ C·𝓜m(t)·(square function of w, with maximal functions)(t), up to tails.
 *Proof.* ‖P_{~M}G̃(t)‖_∞ ≤ CM^{−1}𝓜m(t). Parts of G̃ of frequency ≪ N: only w_{~N} enters, and the kernel of [P_N,G̃]∂ gives 𝓜m‖w_{~N}‖. Parts of frequency ~N with w_M, M ≤ CN: ≤ N^{−1}𝓜m·M‖w_M‖, summable by Schur's test. The product G̃_{≥N}∂w_N: ≤ 𝓜m‖w_N‖. Parts with M ≫ N for both: by (W), P_N(G̃^{ef}_{~M}∂_fw_M) = ∂_fP_N(G̃^{ef}_{~M}w_M) up to tails, ≤ (N/M)𝓜m‖w_M‖, summable. ∎
 (Without (W) the last part gives P_NΣ_M(∂G̃)_{~M}w_M, which is not summable in this way.)
 Contribution ≤ Cλ^{−9}ν^{b}‖h‖_{L⁴L^∞}‖m‖_{L²_t}K ≤ Cλ^{−9}ν^{b}ν^{−3/4}ν^{1/4}L²K.

*(iv) Main term.* On w_N, G̃^{ef}∂_fw_N = ∂_f(G̃^{ef}w_N) up to tails. Let 𝒦(z₁,z₂,z₃) be the kernel of Λ. Integration by parts gives
 ∫∫∫h(z₁)w_N(z₂)w′_{N′}(z₃)[∂_{3e}∂_{3f}𝒦·G̃^{ef}(z₃)−∂_{2e}∂_{2f}𝒦·G̃^{ef}(z₂)]
 = ∫∫∫h w_Nw′_{N′}[(∂_{3e}∂_{3f}−∂_{2e}∂_{2f})𝒦·G̃^{ef}(z₃)+∂_{2e}∂_{2f}𝒦·(G̃^{ef}(z₃)−G̃^{ef}(z₂))].
 - *First part.* ∂₃ = −∂₁−∂₂, so ∂₃∂₃−∂₂∂₂ = ∂₁∂₁+2∂₁∂₂. This costs ν(ν+N) and not N². Bound Cλ^{−9}(ν(ν+N)/N)δ_ν‖h‖_{L²L^∞}K ≤ Cλ^{−9}ν^{b−1/4}L²K.
 - *Second part.* |G̃(z₃)−G̃(z₂)| ≤ C|z₃−z₂|𝓜m(t₃) (space: directly; time: integral of m). The weight |z₂−z₃| costs C(Nλ)^{−1}. Bound Cλ^{−8}·N²(Nλ)^{−1}(Nλ)^{−1}‖h‖_{L⁴L^∞}‖m‖_{L²_t}K ≤ Cλ^{−10}ν^{−1/2}L²K.
 So the arbitrarily high frequency N cancels.

Sum of (i) to (iv) with λ^{−10} = ν^{60b} and a factor C(log ν)² ≤ Cν^{b/2}: ≤ Cν^{62.5b−1/4}L²K ≤ **Cν^{−b}L²K**, since 63.5b = 0.2117 < ¼.

Cases A to D and 4.1 give C_φν^{−b}L²K for each dyadic ν. The sum over ν ≥ M is ≤ C_φM^{−b}L²K. ∎

### 4.8 Where the equations are used

| fact | place |
|---|---|
| second Bianchi identity | polarization 4.6; (3.2) |
| Ric = 0 for curvature (3.2), (3.3) | normal form 4.7; E is trace-free and transverse |
| Ric = 0 for the metric (3.4) | (4.3): waves of g move on the cones of g. This is what the false model of [Log] Theorem 2 violates |
| wave gauge (W) | (3.2), (3.5), (4.2), Lemma 3 |

---

## 5. Consequences for M3

**Lemma 5 (metric energy from data) [PROVED].** *Let g satisfy (W), (C), (L) on [0,1]×R³ with decay, and let K₀ = ∫|∂∂g|² at t = 0. If κ²K₀e^{Cℓ} ≤ c, then sup_t∫|∂∂g|² ≤ Ce^{Cℓ}K₀.*
*Proof.* Let X = ‖∂∂g(t)‖²_{L²}. Differentiate (3.4): 𝗀^{ef}∂_e∂_f∂g = O(|∂g||∂∂g|+|∂g|³). By Gagliardo–Nirenberg ‖|∂g|²‖_{L²} = ‖∂g‖²_{L⁴} ≤ Cκ^{1/2}X^{3/4}. The energy inequality gives dX/dt ≤ C‖∂g‖_∞(X+κ^{1/2}X^{5/4}). As long as κ²X ≤ 1, the second term is ≤ X, and Gronwall with ∫‖∂g‖_∞ ≤ ℓ gives the claim. The hypothesis closes the continuity argument. ∎
*Remark.* On balls there are additional terms Cκ² from Gagliardo–Nirenberg and from the elliptic bound of ∂∂g(0) by curvature. They tend to 0, but they are not linear in the curvature energy. |Rm| ≤ C(|∂∂g|+|∂g|²) is controlled in the same way.

**Corollary 1 (balance on regions) [PROVED].** *Let D_ρ ⊂ [0,1]×B₁, ρ ∈ [1,2], be regions with lateral boundaries {f = ρ}, 0 < c ≤ |∂f| ≤ C, between two graphs t = t₁(x), t = t₂(x), with sup t_i−inf t_i ≤ ε. There is a universal A₀ such that for all ρ except a set of measure ε^{1/4}*
 |E(top)−E(bottom)+outgoing flux| ≤ [Cε^{−A₀}L²κ^{1/451}+Cε^{1/2}L]K, *E = flux of Q(·,T,T,T).*
*Proof.* The divergence theorem on D_ρ, with sharp boundary, says that the left side is 3|∫_{D_ρ}I|. Replace the characteristic function of D_ρ by φ, equal to 1 on D_ρ outside layers of width ε at the boundary. Top and bottom layers lie in time intervals of length ≤ Cε. Their error is ≤ C∫_{|I|≤Cε}‖DT‖_∞K ≤ Cε^{1/2}ℓK. Lateral layer: ∫dρ∫∫_{layer}|DT|e ≤ CεℓK, then Chebyshev gives ≤ Cε^{3/4}ℓK outside a set of measure ε^{1/4}. Apply Theorem 1 to φ; C_φ is a power of 1/ε. ∎
If other unit normals N′ are used on the end surfaces (for example of a maximal foliation) with |N′−T| ≤ δ′, the energies change by ≤ Cδ′K. That N′−T → 0 uniformly is a hypothesis here. I did not derive it for maximal slices in general.

**Corollary 2 (M3(a) under a gauge hypothesis) [PROVED].** *Let vacuum slabs converge weakly in H²×H¹ to flat space. If they are covered by finitely many wave charts with (C), K_j ≤ K, (1+ℓ_j)^Aκ_j → 0 (A universal, from the choice of ε = ε_j in Corollary 1), and end surfaces that are graphs with sup t_i−inf t_i → 0 and δ′_j → 0, then the conclusion of M3(a) holds, for almost every lateral boundary along a subsequence.*
If the g_j are bounded in L^∞_tH² (with time derivatives) and converge to η in C⁰, then κ_j → 0 by compactness. *So for bounded ℓ_j no rate is needed.*

*Topology.* The metrics converge weakly* in L^∞_tH²_x and strongly in C⁰ and L^∞_tH¹_x in the charts. Curvature converges only weakly in L². No bound of curvature in L^p, p > 2, is assumed.

**Corollary 3 (general limits, part of M3 (b)) [PROVED from Theorem 2].** *Let g_j satisfy (W), (C), K_j ≤ K, ℓ_j ≤ ℓ, and g_j → g_∞ in C⁰, ∂g_j → ∂g_∞ in L^∞_tL²_loc; g_∞ need not be flat. Let Q_j ⇀ 𝐐 = Q[g_∞]+q as measures. Then for all coordinate fields X, Y, Z, with Θ := the bilinear terms D_{(a}X_{b)} etc. of g_∞,*
 −∫∂_aφ 𝐐^a(X,Y,Z)dV_{g_∞} = lim_{M→∞}∫φ 𝐐·Θ_{≤M}dV_{g_∞}.
*So Q[g_∞]+q is divergence-free in this sense. No energy is created by interaction of high frequencies.*
*Proof.* Write the divergence identity for g_j. Split ∂h̃_j at M. The high part is ≤ CKL²M^{−b} uniformly in j. The low part converges uniformly on supp φ, and Q_j converges as measures. Let j → ∞, then M → ∞. ∎

---

## 6. The logarithm

**6.1 Where ℓ enters.** Two places with different character:
1. *Factor h of frequency ν.* For one dyadic frequency, L²_tL^∞ of a free wave loses (log ν)^{1/2} (kernel bound for TT\*). The gain ν^{−b} absorbs it. Lemma 2 can also be replaced by the Hölder bound of H² ⊂ C^{1/2}. So this place is harmless.
2. *Factors ∂g·Rm in the equation for curvature:* 4.5, 4.7 (ii), (iii), (iv). Here ∂g of all frequencies μ up to N acts on w_N. The gain is a power of ν, not of μ or N. **The sum over ν < μ < N gives the logarithm of the highest frequency.** At fourth order it is the term (h_ν)(∂g_μ)(w_N)(w_N), ν ≪ μ ≪ N [OUTLINE that this is the only one].

**6.2 Size [NUMERICAL, `logarithm.log`].** For scalar free waves u with ‖u‖_{H¹} ≤ 1 and frequencies in [1,N], the largest ∫₀¹|u(t,te)|²dt along one light ray:

| N | 8 | 32 | 128 | 512 |
|---|---|---|---|---|
| best constant | 53.2 | 102.6 | 154.1 | 206.7 |

The increase per octave is 24.3 to 26.4, so it is proportional to log N. The extremal wave refocuses on the ray at all times and on all scales. So ℓ² ≤ C·K is false, with a loss of at least log N. This is the failure mode of ledger 5.8.

**6.3 What the theorem does with it.**
- If ℓ_j is bounded, the failure mode is excluded by hypothesis. This includes the packet of wavelength λ′ and width λ′^{1/2} of [LL] 4.1 (k ~ 1, energy 1, κ → 0).
- If ℓ_j² ≤ C(K)(log N_j)^A, the estimate carries the factor (1+ℓ_j)² ≤ C(log N_j)^A. For smooth φ it gives M3(a) if κ_j ≤ (log N_j)^{−451A′}, A′ > A. For sharp boundaries a larger power is needed (Corollary 1).
- If energy stays at frequencies N_j with log N_j ≥ κ_j^{−c′}, the estimate gives nothing. **This case is not excluded for weakly convergent slabs.**

---

## 7. Checks on exact families [NUMERICAL]

`families.py` computes 3∫φI in wave coordinates in two ways: directly, and as −∫∂_aφQ^a(T,T,T). φ = product of (1−s²)⁴. Ric/Rm ≤ 4·10⁻¹⁶.

**7.1 Plane wave slab.** −2du dv+f²dx²+h²dy², f″ = Pf, h″ = −Ph, P = A cos νu. The coordinate v is not harmonic. v′ = v+½α(u)(x²+y²), α(f^{−2}+h^{−2}) = (fh)′/(fh), is. K contains ∂²g in this chart.
- Left side: |·| ≤ 3·10⁻¹⁹ in all six cases (A from 0.2 to 3.2, ν from 2 to 32). It is exactly 0: Q is a multiple of (du)⁴ and D_aT_b∂_v^a∂_v^b = 0. This is Case C with angle 0. The estimate holds trivially.
- *Case D:* the frequency of a transverse null ray, measured by T. With curvature fixed (A = 0.8, no initial drift):

| ν | 8 | 32 | 128 | 512 |
|---|---|---|---|---|
| net change of log ω | 2.4·10⁻² | 1.5·10⁻³ | 9.9·10⁻⁵ | 6.2·10⁻⁶ |
| integral of the absolute value | 9.9·10⁻² | 2.4·10⁻² | 6.1·10⁻³ | 1.5·10⁻³ |
| ratio | 0.239 | 0.063 | 0.016 | 0.004 |

 The gain from the normal form is ν^{−1} here. With first derivatives fixed (A/ν = 0.1), K → ∞, the ratio tends to about 0.09. This is the second-order drift ~(A/ν)², a **low-frequency** part of g. It is consistent: K is not bounded and κ does not tend to 0.

**7.2 Kasner slab** of unit size at time t₀: −e^{2εt}dt²+Σe^{2p_iεt}dx_i², ε = 1/t₀, t harmonic. Exponents (−1,2,2)/3 | (−2,3,6)/7:

| ε | left side | κ | ℓ | K | left side/(Kκ) |
|---|---|---|---|---|---|
| 0.1 | 1.7·10⁻⁶ \| 1.2·10⁻⁶ | 0.94 \| 0.95 | 0.31 \| 0.31 | 2.8·10⁻² \| 3.1·10⁻² | 6.4·10⁻⁵ \| 4.0·10⁻⁵ |
| 0.03 | 4.5·10⁻⁹ \| 3.2·10⁻⁹ | 0.25 \| 0.25 | 0.087 \| 0.087 | 1.8·10⁻⁴ \| 1.9·10⁻⁴ | 1.0·10⁻⁴ \| 6.5·10⁻⁵ |
| 0.01 | 1.9·10⁻¹¹ \| 1.4·10⁻¹¹ | 0.081 \| 0.081 | 0.029 \| 0.029 | 2.1·10⁻⁶ \| 2.2·10⁻⁶ | 1.1·10⁻⁴ \| 7.4·10⁻⁵ |

The two computations agree to the digits shown. The left side is ~ε⁵ and Kκ ~ ε⁵: only the low-frequency part is present, and the ratio stays bounded. For ε = 0.3, |g−η| = 0.8 and hypothesis (C) fails. Near the singularity Theorem 1 says nothing.

**7.3 Algebra** (`algebra.log`). Q = 2ω⁴⟨E,E′⟩ to 7·10⁻¹⁶. Numerator of Case C: ≤ 3.0·angle² with the wave gauge condition on h, and about 1.2 to 1.8 at every angle without it. Numerator/(p₁·ω₂) ≤ 6 at all angles. Lower bound in 4.7: minimum 0.385 ≥ 3/8.

**Limit of these checks.** Neither family contains concentration together with nonparallel high-frequency self-interaction. They test the algebra, signs, and scaling, and not the hard case. The logarithm is tested in the linear model 6.2 only.

---

## 8. Corrections to [LL] 4.2 (not edited by me)

| step there | verdict |
|---|---|
| 2: "V_ν = O(ν⁻¹)R_ν" | **false for the gauge part of ∂g.** For L_Yη the curvature is zero and V is not. Repair: ∂∂g ∈ L² with energy K (Case A), or Lemma 5 with e^{Cℓ} |
| 2: N ≤ θν, then N ~ ν "not written" | replaced by the threshold ν^{1−b}; all N ≥ ν^{1−b} are treated in one way |
| 4: symbol calculus with rough g | replaced by frozen coefficients on balls of radius ν^{−1/2} |
| 4: boundary term CM₀^{−1/2}K^{3/2} | does not occur; the bound is linear in K |
| 5: "commutators cost ‖∂g‖_∞/angle" | correct in effect, but the summation over N needs the gauge condition (Lemma 3) |
| 6: gauge part of V | no separate step: h(p,p) = ½p²tr h covers it |
| (4.1): ‖g−η‖^c, ℓ^N | the first is not needed; N = 2, c = 1/451 |

## 9. What remains of M3

**(a) OPEN, in this weaker form.**
> *(a′) Vacuum slabs of unit size, noncollapsed, curvature energy ≤ K, weakly convergent to flat space, have finitely many wave charts with |g_j−η| ≤ δ₀, ∫|∂∂g_j|² ≤ K′, and (1+ℓ_j)^Aκ_j → 0; the given end slices are uniformly close to chart slices, in position and in normal.*

(a′) implies M3(a) by Corollary 2. The L² curvature theorem does not give (a′): its gauge is not a wave gauge, and I found no bound of ∂g in L²_tL^∞ there. A second route: remove item 2 of 6.1 by one more normal form for ν ≪ μ ≪ N.
*Use in [TD2] step 8.* The proof there sums over balls of a whole slice. Theorem 1 is linear in K, but the passage from curvature energy to K on each ball has additional terms Cκ² (Lemma 5). In the local form (one past set, finitely many balls) this is harmless.

**(b) OPEN.** *The pair (g_∞, microlocal defect measure of curvature at the start) determines the pair at the end, continuously.* Corollary 3 gives the law for the defect tensor q (fourth moments of the measure in ξ), for bounded ℓ_j. Missing: (b1) the law for test functions of (x,ξ), expected from the same proof with a pseudodifferential cutoff, not written; (b2) uniqueness of the transport when ∂g_∞ is only in L²_tL^∞ and H¹, defined almost everywhere on rays; (b3) the case of unbounded ℓ_j.
**(c) OPEN, untouched.** *If p_j are singular end points of slabs or germs y_j → y, p_j → p, then p is a singular end point of y.*
**(d) OPEN, untouched** ([Rev] Section 3). *(i) The end points of different data lie in one compact metric space. (ii) (y,q) ↦ rescaled germ at depth s₀ is continuous on the graph of Γ, in one gauge.* Theorem 1 is chart-wise and gives no common gauge.

## 10. Points for a second reader
1. (M2): the N-dependent time shifts and the exponents (4,8,8/5). Only finite exponents are used for square functions in N.
2. Lemma 3, the part M ≫ N, and the tails of ∂χ̃_B.
3. Case C: kernels without loss in λ on the boxes, and the overlap factor for the third cap.
4. 4.7 (iv): N² cancels only because □_B is scalar on components. A first-order system for (E,H) would not give this.
5. Case A: the Poincaré decomposition, and L^∞_tL²_x bounds of h° and ∂h° from ∂∂h° ∈ L^∞_tL²_x.
6. Corollary 1: the exponent A₀ (and so A) is not computed.

## 11. Verdict
**Holds after a stated repair:** K is the energy of the metric, sup_t∫(|∂∂g|²+|Rm|²), or its initial value with a constant e^{Cℓ} (Lemma 5). The outline fails as written at step 2 (gauge part). With the repair the estimate holds with N = 2 and c = 1/451.
**Does not close M3(a); the assumed lemma M3(a) is weakened to the gauge statement (a′) of Section 9; M3 (b), (c), (d) stay assumed.**

**Plain meaning.** Very short gravitational waves in almost flat space neither gain nor lose total energy, if the first derivatives of the metric stay bounded in a mean sense. This is now proved in writing, with one correction to the earlier sketch. It is still unknown if that bound always holds. It can fail by a logarithm when waves refocus at all scales.
