# The Li–Liu existence theorem with n angular derivatives (2026-12-30)

One author, no second reader. Working files: `liliu_higher/terms.py` (exponent check), `liliu_higher/terms.log`, `liliu_higher/src/` (TeX source of arXiv:1710.02422v2), `liliu_higher/lit/` (later papers).
Labels: PROVED (argument written here), COMPUTED (exponent count by `terms.py`), CITED (statement read at the source, proof not checked).
"Line m" means line m of the TeX source of v2. I did not read the version printed in J. Differential Geom. 120 (2022); it may differ.

## 0. Verdict

- 0.1 **The theorem is proved for every n ≥ 4, with one change of hypothesis and with the inputs listed in Section 9.** The change: all three data quantities Ωχ̂, ω, Lφ must be bounded in H^{n+3} on the initial cone. Li–Liu, and (HR) in SHEAR.md, ask for H^{n+3}, H^{n+1}, H^{n+1}. With that hypothesis the stated bounds are **false** (2.3, explicit example), also at n = 4.
- 0.2 **Li–Liu's written proof has two further steps that do not follow as printed**, also at n = 4 (4.8 and 4.9). Both are repaired here by small changes. The conclusion does not change.
- 0.3 **Region.** The weighted bounds of order n are proved where the smallness conditions hold with a constant C ≥ C₀(n) and with 𝒜 = 𝒜_n. So this region shrinks with n, by a constant factor that does not depend on δ, u₀, u₁, or the data size. The region where the *smooth solution exists* does not shrink with n (Section 7).
- 0.4 **The two marked steps of SHEAR.md are correct.** The lapse step holds in a slightly stronger form (Section 6). The restart holds (Section 8). It costs 4 angular derivatives per leg.
- 0.5 **Effect on Theorem B: the exponents are unchanged**, β < min(1, κ/(1−κ)). One leg gives κ/(1+κ), but it needs n = 8 and data in H^{11}, not n = 7. Theorem A of SHEAR.md needs the lapse and the scalar field on C₀ in H^{10}, not H^8.
- 0.6 No later paper replaces this reconstruction (Section 10). Li–Li 2609.15107 has an arbitrary-order theorem in a narrower setting.

---

## 1. What Li–Liu state

### 1.1 Setting
Notation of the paper: u < 0, ub ∈ [0,δ], C_u outgoing, C̲_ub incoming, L = ∂_ub, L̲ = ∂_u + b. The cone C̲₀ is spherically symmetric with u = −r. On it Ω₀ = Ω, h = r·trχ′/2 ∈ (0,1], ψ = |u|L̲φ, φ_N = |u|Lφ (their φ-variant "varphi"). Ω₀ is non-increasing in u, and D̲ log Ω₀ = −ψ²/(2|u|). So
- (1.1) ∫_{u₀}^{u₁} ψ²|u|^{-1}du = 2|log(Ω₀(u₁)/Ω₀(u₀))|, ∫ Ω₀²ψ²|u|^{-1}du ≤ Ω₀²(u₀).

Norms: ‖ξ‖²_{H^n(ub,u)} = Σ_{i≤n} ∫_S |u|^{-2}|(|u|∇)^iξ|². The L²_{[u₀,u]} norm has the measure |u|^{-1}du. The L²_ub norm has the measure δ^{-1}dub. A factor Ω₀ outside a norm is taken at u; inside an integral it is taken at the integration point.

### 1.2 The theorem (lines 1157–1185), quoted
> "There exists a universal constant C₀ ≥ 1 such that the following statement is true. Let C ≥ C₀, δ > 0, u₀ and u₁ be four numbers such that u₀ < u₁ < 0. Suppose that the smooth initial data given on C_{u₀} ∪ C̲₀ is as described above. The data on C̲₀ is spherically symmetric and Ω₀(u₀) ≤ 1 and the data on C_{u₀} satisfies 𝒜 := max{1, sup_{u₀≤u≤u₁}(ℱ^{-1}|φ_N(u)|), ℱ^{-1}|u₀| sup_{0≤ub≤δ}(‖Ωχ̂‖_{H⁷(ub,u₀)} + ‖ω‖_{H⁵(ub,u₀)} + ‖Lφ‖_{H⁵(ub,u₀)})} < +∞. Then if the following smallness conditions hold: Ω₀²(u₀)δ|u₁|^{-1}ℰ²𝒲 ≤ 1, C²δ|u₁|^{-1}ℱ𝒲𝒜 ≤ 1, and the following auxiliary condition holds: Ω₀²(u₀)Ω₀^{-2}(u₁)δ|u₁|^{-1}ℱ𝒜 ≤ 1. Then the smooth solution of the Einstein-scalar field equations exists in the region 0 ≤ ub ≤ δ, u₀ ≤ u ≤ u₁, and the following estimates hold: 𝒪, ℰ, 𝒪̃, ℰ̃, ℛ ≲ 𝒜."

Here ℱ ≥ 1 is a free number, 𝒲 = max{1, |log(Ω₀(u₁)/Ω₀(u₀))|}, and (this is the script ℰ, not the norm ℰ)
ℰ = max{1, ℱ^{-1}𝒜^{-1}‖|u₀|(|u₀|∇)Lφ‖_{L²_{[0,δ]}H⁴(u₀)}|log(|u₁|/|u₀|)|^{1/2}}.
To avoid confusion I write **E** for this number from now on.

### 1.3 The two omissions, quoted
- Line 1190–1195, after the theorem: "Using the argument in Chapter 2 of [Chr], under the assumptions of Theorem […], we can obtain the initial bound sup(𝒪+ℰ+𝒪̃)(ub,u₀)+ℰ̃(u₀)+ℛ(u₀) ≲ 𝒜 […]. We will omit the proof of this. This is however the bound we actually use in the proof."
- Lines 2937–2941, in the instability section: "Because now the assumptions in Theorem [instability] requires that we have bounds for three order higher derivatives of the initial data than those in Theorem [existence], we can prove using similar argument to that in Section [4], that |u_{0,n}|‖Ωχ̂, ω, Lφ‖_{L^∞_ub H⁷(u_{0,n})} ≲ ℱ_n𝒲_n^{1/2}𝒜_n […]. We omit the details here." The data there are bounded in H^{10}, H^8, H^8.

---

## 2. Corrected statement

### 2.1 Norms of order n
Put a = ℱ𝒜 (so a ≥ 1). Replace in all norms of the paper 4 by n and 5 by n+1. In detail, with K̃ = K−|u|^{-2}, σ̌ = σ−½χ̂∧χ̲̂, β̃ = Ωβ−Lφ∇φ, β̲̃ = Ωβ̲+L̲φ∇φ, T̲ = Ωtrχ̲+2/|u|, T = trχ′−2h/|u|, the statement "all norms are ≲ 𝒜" means the following table. ‖·‖_m is the H^m(ub,u) norm. ∇̂ = |u|∇.

| quantity | order | norm | bound |
|---|---|---|---|
| Ωχ̂ ; ω | n | sup | a/\|u\| ; a𝒲^{1/2}/\|u\| |
| Ω₀²T | n | sup | δa²/\|u\|² |
| T̲, Ωχ̲̂ | n | sup | δa/\|u\|² |
| η, ∇φ ; η̲ | n | sup | δaE/\|u\|² ; δaE𝒲^{1/2}/\|u\|² |
| \|u\|Lφ−φ_N | n | sup | a |
| \|u\|^{3/4}(\|u\|L̲φ−ψ) | n | L²_u | δa\|u\|^{-1/4} |
| Ω₀²∇̂trχ′ | n | sup | δa²E/\|u\|² |
| ∇̂(Ωtrχ̲) | n | sup | δaE𝒲^{1/2}/\|u\|² |
| \|u\|Ωχ̂ ; \|u\|∇̂Lφ | n+1 ; n | L²_ub | aE |
| Ω₀\|u\|^{3/2}(η, ∇φ) | n+1 | L²_ub and L²_u | δ^{1/2}aE |
| Ω₀\|u\|^{3/2}η̲ | n+1 | L²_ub | δ^{1/2}aE𝒲^{1/2} |
| Ω₀^{-1}\|u\|^{3/2}Ωχ̲̂ | n+1 | L²_u | Ω₀^{-1}(u)δaE𝒲^{1/2}\|u\|^{-1/2} |
| Ω₀^{-1}\|u\|²∇̂L̲φ | n | L²_u | Ω₀^{-1}(u)δaE |
| \|u\|²β̃ | n | L²_ub | aE |
| Ω₀\|u\|^{5/2}(K̃,σ̌) | n | L²_u | δ^{1/2}aE |
| Ω₀\|u\|³(K̃,σ̌) | n | L²_ub | δa^{3/2}E |
| Ω₀^{-1}\|u\|^{7/2}β̲̃ | n | L²_u | Ω₀^{-1}(u)δ^{3/2}a^{3/2}E |

E is defined with H⁴ replaced by H^n.

### 2.2 Theorem 1 (order n)
Let n ≥ 4. There are constants C₀(n), c(n) with this property. Let the data be smooth, spherically symmetric on C̲₀ with 0 < h ≤ 1, Ω₀(u₀) ≤ 1, ℱ ≥ 1, and
- (2.1) 𝒜 = 𝒜_n := max{1, ℱ^{-1}sup_{[u₀,u₁]}|φ_N|, ℱ^{-1}|u₀| sup_{ub≤δ}(‖Ωχ̂‖_{H^{n+3}} + ‖ω‖_{H^{n+3}} + ‖Lφ‖_{H^{n+3}})(ub,u₀)} < ∞.

Let C ≥ C₀(n) and
- (2.2) P := Ω₀²(u₀)δ|u₁|^{-1}E²𝒲 ≤ 1,
- (2.3) C²X ≤ 1, X := δ|u₁|^{-1}a𝒲,
- (2.4) Ω₀²(u₀)Ω₀^{-2}(u₁)δ|u₁|^{-1}a ≤ 1.

Then the smooth solution exists for 0 ≤ ub ≤ δ, u₀ ≤ u ≤ u₁, and satisfies the bounds of the table with the factor c(n).

### 2.3 The hypothesis H^{n+3}, H^{n+1}, H^{n+1} is not sufficient for the bounds [PROVED]
Take u₀ = −1, δ and u₁ fixed so that (2.2)–(2.4) hold with room. Put Ωχ̂ = 0 and ω = 0 on C_{u₀}, and Lφ = φ_N(u₀)+λ^{-(n+1)}k(ub)Y_λ, where Y_λ is a normalized spherical harmonic with eigenvalue about λ², and k ≥ 0 is a fixed smooth bump with support in (0,δ). Then ‖Lφ‖_{H^{n+1}}, 𝒜, and E are bounded uniformly in λ. But ∇φ = ∫∇Lφ dub, so
Ω₀δ^{-1/2}‖∇̂∇φ‖_{L²_ub H^n(u₀)} ≥ c·λ^{n+2}·λ^{-(n+1)} = cλ → ∞, with c > 0 that depends on δ, k, Ω₀(u₀).
This quantity is a part of ℰ̃(u₀) (line 1122). So "ℰ̃ ≲ 𝒜" is false already at u = u₀. ∎
- First failing line in the paper: line 1195 (the initial bound). It is used in the energy estimate of line 1836.
- This does not show that the trapped-surface theorems of the paper are false. It shows that they need more derivatives of ω and Lφ in the hypothesis. For smooth data the condition is always satisfied with some constant.
- Li–Li 2609.15107 use the condition with i ≤ N+3 for **both** Ωχ̂ and Lφ, and ω ≡ 0 on C_{u₀}. This agrees with (2.1).

---

## 3. Preliminaries

c denotes constants that depend on n only. Under the bootstrap assumption
- (3.1) every bound of the table holds with the factor cC^{1/4} (and C^{3/8} for the entries with a^{3/2}, C^{1/2} for T and ∇trχ′; this is the effect of the squares and of the power 3/2 in the definition of the norms).

Consequences of (2.3) used all the time: X ≤ C^{-2}, δ|u|^{-1}𝒲 ≤ C^{-2}, and δ|u|^{-1} ≤ C^{-2}, for u ≤ u₁.

**3.1 Sobolev, product, metric.** As in the paper (Christodoulou's Lemmas, CITED): the metrics on S_{ub,u} are within c/C of the round metric, sup|θ| ≤ c‖θ‖₂, and ‖θ₁θ₂‖_m ≤ c‖θ₁‖_m‖θ₂‖_m for m ≥ 2.

**3.2 Commutators.** For a tensor θ: [D,∇^i]θ = Σ_{j=1}^i ∇^j(Ωχ)·∇^{i−j}θ, and the same for D̲ with Ωχ̲. For a function, i is replaced by i−1 and θ by ∇θ. For a Hodge operator 𝒟: [𝒟,∇^i]θ = Σ_{j=1}^i ∇^{j−1}K·∇^{i−j}θ. PROVED in the paper; no restriction on i.

**3.3 Transport.** For m ≤ n, and also m = n+1 if θ is a function (s = 0):
‖θ‖_m(ub) ≤ c(‖θ‖_m(0)+∫₀^{ub}‖Dθ‖_m), and ‖|u|^{s+ν}θ‖_m(u) ≤ c(‖|u|^{s+ν}θ‖_m(u₀)+∫_{u₀}^u|u′|^{s+ν}‖D̲θ+½νΩtrχ̲θ‖_m du′).
*Proof.* The commutator contains at most ∇^m(Ωχ) for tensors, and ∇^{m−1}(Ωχ) for functions. Both are of order ≤ n and are in the sup part of the table. So the error is at most c∫₀^δ‖Ωχ‖_n‖θ‖_m ≤ cC^{1/4}X sup‖θ‖_m, or, in the other direction, c∫‖(T̲,Ωχ̲̂)‖_n‖θ‖_m du ≤ cC^{1/4}X sup‖θ‖_m. It is absorbed if C₀(n) is large. ∎ This is the first place where C₀ depends on n.

**3.4 Lapse.** D(log Ω−log Ω₀) = ω gives ‖log(Ω/Ω₀)‖_n ≤ cC^{1/4}X ≤ C^{-1}. So Ω^s can be moved through H^n norms with the factor Ω₀^s. Also ‖Ω^s−Ω₀^s‖_n ≤ cC^{1/4}Ω₀^sδ|u|^{-1}a𝒲^{1/2}. Since ∇ log Ω = ½(η+η̲), ‖∇̂Ω²‖_n ≤ cΩ₀²|u|‖η,η̲‖_n.

**3.5 Curvature of the spheres, low order.** DK̃+ΩtrχK = div div(Ωχ̂)−½Δ(Ωtrχ). In H^{n−2} the right side needs only the sup part of the table. In H^{n−1} it needs ∇^{n+1}(Ωχ̂) in L²_ub and ∇^{n+1}(Ωtrχ). So
- (3.2) ‖K̃‖_{n−2} ≤ cC^{1/4}δ|u|^{-3}a, ‖K̃‖_{n−1} ≤ cC^{1/4}δ|u|^{-3}aE.
In particular |u|²‖K‖_{n−2} ≤ c, and |u|²‖K‖_{n−1} ≤ c(1+C^{1/4}XE).

**3.6 Elliptic estimates.** If div θ = f (θ symmetric trace-free), or div ξ = f, curl ξ = g, then
‖θ‖_{n+1} ≤ c(|u|‖f‖_n+(1+|u|²‖K‖_{n−1})‖θ‖_n), and for functions ‖∇̂w‖_n ≤ c|u|²‖Δw‖_{n−1}.
*Proof.* Commute ∇^i, i ≤ n, use the L² identity for 𝒟 at each order, and 3.2. The worst commutator term is ∇^{n−1}K·θ. It is bounded by ‖K‖_{n−1}‖θ‖₂. For functions apply the second estimate to ∇w for i ≤ n−1; then only ‖K‖_{n−2} ≤ c|u|^{-2} is needed; the zeroth order follows from ∫|∇w|² ≤ c|u|²∫|Δw|². ∎ By (3.2) the factor 1+|u|²‖K‖_{n−1} is at most cE.

**3.7 The equations.** I use the null structure equations, the renormalized Bianchi equations, the wave equation, and the elliptic systems for (μ,η), (μ̲,η̲), (ω̸̲,ω̲) as printed in Section 2 of the paper (lines 838–982). Two misprints do not matter for estimates by absolute value: the sign of LφL̲φ in line 1659 (it must be −; the equation of line 848 is correct), and trχ in place of trχ̲ in the D̲σ̌ equation. No equation contains α, Dω, or a second L derivative of φ. So **no ub-derivative of the data is used in any bound**.

---

## 4. The estimates: energy part

**4.1 Method.** In each energy identity the operator ∇^i is applied to a pair of equations, the top-order terms form a divergence, and the remaining space-time integral is a sum of products. Every product has at most two factors of top order. Each factor is placed in the norm of the table. All terms are listed in `terms.py`: the factors, the weight |u|^W, and the powers of Ω. The script checks four things:
1. the δ- and |u|-powers agree (scaling);
2. the integral over u converges at the singular end, that is, the remaining power of |u| is negative when fewer than two factors are in L²_u, and not positive when two are;
3. at most two factors are in L²_ub, and at most two in L²_u;
4. the maximum of log(term/target), over all values of the parameters permitted by a ≥ 1, E ≥ 1, 𝒲 ≥ 1, Ω₀(u) ≤ Ω₀(u′) ≤ Ω₀(u₀) ≤ 1 and (2.2)–(2.4), is a negative multiple of log C. This is a linear program.

The count of derivatives is independent of n: n enters only through the constants c(n). [COMPUTED: 109 terms, all with exponent ≤ −1/8, except the one borderline term in 5.2. COMPUTED: 63 lower-order and borderline terms, all with exponent ≤ 0.]

*Derivative count for general n.* When ∇^i with i ≤ n+1 is applied to a product fg, each summand is ∇^jf·∇^{i−j}g. If j ≤ n and i−j ≤ n, use the product estimate in H^n. If j = n+1 (or i−j = n+1), the other factor has no derivative and is bounded by sup ≤ c‖·‖₂. So the bound is always (top norm of f)(H^n norm of g)+(H^n norm of f)(top norm of g). This is the reason why the structure for n = 4 is repeated without change.

**4.2 Initial bounds [PROVED; omitted in the paper].** On C_{u₀} scale |u₀| = 1. By (2.1), Ωχ̂, ω, Lφ are bounded by a in H^{n+3}. Integrate in ub from the round sphere at ub = 0. Use δa ≤ C^{-2} and Ω₀ ≤ 1. The transport estimate 3.3 on this one cone holds up to the order that the coefficients permit; apply the steps in this order.
1. log(Ω/Ω₀) ∈ H^{n+3}, size δa.
2. DT = −Ω^{-2}(½(Ωtrχ)²+|Ωχ̂|²+2(Lφ)²): Ω₀²T ∈ H^{n+3}, size δa². So Ωtrχ is bounded by a, and its derivatives by δa².
3. D∇φ = ∇Lφ: ∇φ ∈ H^{n+2}, size δa.
4. Dη = Ωtrχ η̲−2Lφ∇φ+div(Ωχ̂)−½∇(Ωtrχ), with η̲ = 2∇log Ω−η: η ∈ H^{n+2}, size δa. Then η̲ ∈ H^{n+2}, size δa.
5. The equation of 3.5: K̃ ∈ H^{n+1}, size δa. curl η = σ̌: σ̌ ∈ H^{n+1}, size δa.
6. Codazzi: β̃ = −div(Ωχ̂)+½Ω²∇trχ′+Ωχ̂·η̲+½Ωtrχ η ∈ H^{n+2}, size a.
7. DT̲ = Ω²(2div η̲+2|η̲|²+2|∇φ|²−2K)−ΩtrχΩtrχ̲, and the equation for D(Ωχ̲̂): T̲, Ωχ̲̂ ∈ H^{n+1}, size δa.

Every entry of the table at u = u₀ follows (δ ≤ 1 gives δa ≤ δ^{1/2}a; the L²_u norms are zero at u₀). Step 7 uses ∇^{n+1}Δlog Ω and ∇^{n+1}K. So it uses n+3 derivatives of ω, and n+3 derivatives of Lφ through T. ∎

**4.3 First energy estimate for the scalar field.** For 1 ≤ i ≤ n+1,
D̲(|∇̂^iLφ|²dμ)+D(Ω²|∇̂^i∇φ|²dμ) = divergence+τ₁. The coefficient ½ of Ωtrχ̲Lφ makes the terms with Ωtrχ̲ itself cancel; only T̲ remains. The terms of τ₁ are the 19 "tau1" lines of the script. Each is at most cC^{-1/2}δa²E²(|u₁|/|u|)^{s}, with s ≥ ½. (Reason: the bound is a constant times |u|^{-s} times a non-decreasing function of u, and at u₁ it is at most cC^{-1/2}δa²E².) Hence
- (4.1) ‖|u|∇̂Lφ‖²_{L²_ubH^n(u)}+δ^{-1}‖|u|^{3/2}Ω₀∇̂∇φ‖²_{L²_uH^n} ≤ c‖|u₀|∇̂Lφ‖²_{L²_ubH^n(u₀)}+ca²E²(|u₁|/|u|)^{1/2}.
- The term with K and ∇φ needs the first smallness condition; line 1803 of the paper drops a factor E there. With (2.2) it closes.

**4.4 Second energy estimate.** For 1 ≤ i ≤ n+1,
D̲(|u||∇̂^i∇φ|²dμ)+D(Ω^{-2}|u||∇̂^iL̲φ|²dμ) = divergence+|u|τ₂, multiplied by Ω₀²(u). The 17 "tau2" lines are absorbed. Two terms are borderline:
1. Ωtrχ̲∇̂^iLφ·∇̂^iL̲φ. By (4.1) and the definition of E,
 δ(∫|u′|^{-1}‖|u|∇̂Lφ‖²_{L²_ubH^n}du′)^{1/2} ≤ cδ(|log(|u₁|/|u₀|)|^{1/2}‖|u₀|∇̂Lφ‖(u₀)+aE) ≤ cδaE.
 The decay factor (|u₁|/|u|)^{1/2} in (4.1) is necessary here. Without it a new logarithm appears.
2. The undifferentiated Ωtrχ̲ with |∇̂^i∇φ|², from the weight |u|. It is bounded by (4.1). (It also has a favorable sign.)

So Ω₀‖|u|^{3/2}∇̂∇φ‖_{L²_ubH^n}+δ^{-1/2}Ω₀(u)‖Ω₀^{-1}|u|²∇̂L̲φ‖_{L²_uH^n} ≤ cδ^{1/2}aE. The initial term is 4.2, step 3. This is where Lφ ∈ H^{n+2} is used.

**4.5 Lower-order bounds for φ.** Transport the equations for Lφ−φ_N/|u|, ∇φ, L̲φ−ψ/|u| in H^n. The only borderline inputs are Ω²Δφ (bounded by cP^{1/2}a through (4.1)), and Ωtrχ̲Lφ. The scalar entries of the table follow with constants c(n). The term 2Ω²hψ/|u|² in the last equation is bounded by (1.1).

**4.6 First Bianchi pair.** For 0 ≤ i ≤ n, use D̲(|u|²|∇̂^iβ̃|²dμ)+D(Ω²|u|²(|∇̂^iK̃|²+|∇̂^iσ̌|²)dμ). All 22 "tau3" lines are absorbed; the worst exponent is −1/4 (Ωχ̂·∇̂^{n+1}Ωχ̲̂·β̃; it uses (2.4)). So the entries for β̃ and for K̃, σ̌ in L²_u hold with constants c(n).

**4.7 Second Bianchi pair.** For 1 ≤ i ≤ n, use D̲(|u|⁴(|∇̂^iK̃|²+|∇̂^iσ̌|²)dμ)+D(Ω^{-2}|u|⁴|∇̂^iβ̲̃|²dμ), multiplied by Ω₀²(u). The target is δ³a³E². All 24 "tau4" lines are absorbed (worst exponent −1/8), if (4.2) and (4.3) below are used. The case i = 0 is excluded because T̲|u|^{-2} and Ωtrχ̲μ in the K equation are too large without a derivative. After one derivative they appear as
Ω²K̃·(|u|^{-2}+‖μ‖_{n−1})∇̂(Ωtrχ̲) and Ω²K̃·Ωtrχ̲∇̂μ, both in H^{n−1}.

**4.8 First correction to the paper.** Line 1653 states ‖∇̂(Ωtrχ̲)‖_{n−1} ≲ C^{1/4}δ^{3/2}|u|^{-5/2}aE𝒲^{1/2}. The source term Ω²T·Ωtrχ̲ gives C^{1/2}δ²|u|^{-3}a². The quotient is C^{1/4}(δ|u|^{-1})^{1/2}a/(E𝒲^{1/2}). It is not bounded by (2.3) when a is large, and large a is the case of trapped surfaces. What follows is
- (4.2) ‖∇̂(Ωtrχ̲)‖_{n−1} ≤ cC^{1/4}δ^{3/2}|u|^{-5/2}a^{3/2}E𝒲^{1/2}.
This is sufficient in 4.7 (exponent −3/8).

**4.9 Second correction to the paper.** Line 2585 uses ‖μ‖_{n−1} ≲ C^{-2}Ω₀^{-1}|u|^{-2}a^{1/2}E. Then the term K̃·μ·∇̂(Ωtrχ̲) has the factor E³ in place of E², and the additional factor (δ|u|^{-1})^{1/2}E𝒲^{1/2}. Condition (2.2) controls this only with a factor Ω₀(u₀), which is absent. So the printed estimate fails when Ω₀(u₀) is small and E is large. Repair: below the top order, the μ equation in H^{n−1} uses only the sup part of the table. So
- (4.3) ‖μ‖_{n−1} ≤ cδ|u|^{-3}a+cC^{1/2}δ²|u|^{-4}a²E𝒲^{1/2}, without the factor Ω₀^{-1}.
With (4.3) the exponents are −19/8 and −23/8.
- In SHEAR.md one has Ω₀(u₀) = 1 after scaling, so there the printed estimate would also be sufficient.

**4.10 A detail for commutators.** In τ₃ and τ₄ the commutator term K·β̃·K̃ (or K·β̲̃·K̃) needs ‖K‖_{n−1}. If one uses only |u|²‖K‖_{n−1} ≤ cE (line 1966), the τ₄ term has size C^{3/4}P^{1/2}, which is not absorbed. With the two-part bound (3.2) both parts are absorbed (exponents −1/4 and −1).

**4.11 The zeroth order.** K̃: (3.2). σ̌ = curl η: |σ̌| ≤ c|u|^{-1}‖η‖₁, and 5.1 gives cδ|u|^{-3}aE, which is sufficient since a^{1/2} ≥ 1 and Ω₀ ≤ 1. β̲̃: integrate its D equation in L². The terms ∇K, ∇σ̌ are the case i = 1 of 4.7. The other terms are the 10 lines "betab zeroth order" of the script; all are absorbed. ∎ So all curvature entries of the table hold with constants c(n).

---

## 5. The estimates: connection coefficients

The curvature and scalar entries are now known with constants c(n). [The order of the argument is not circular: Section 4 used (3.1) only, apart from the inputs named there.]

**5.1 η in H^n.** Dη = Ωχ·η̲−2Lφ∇φ−β̃. The first terms are absorbed, and ∫₀^δ‖β̃‖_n ≤ δ|u|^{-2}caE.

**5.2 μ and η in H^{n+1}.** μ = K̃−div η, and Dμ+Ωtrχμ = −Ωtrχ|u|^{-2}+div(2Ωχ̂·η−Ωtrχη̲)+2∇Lφ·∇φ+2LφΔφ. In H^n: ‖μ‖_n ≤ cΩ₀^{-1}δ|u|^{-3}a^{3/2}E. (The term −Ωtrχ|u|^{-2} has size δ|u|^{-3}a. It is the borderline term in 4.1.) In H^{n−1} after one derivative: ‖∇̂μ‖_{n−1} ≤ cC^{1/2}Ω₀^{-1}δ^{3/2}|u|^{-7/2}a²E𝒲^{1/2}. The Hodge system div η = K̃−μ, curl η = σ̌, and 3.6 give the entries of order n+1 in L²_ub and L²_u. The term E‖η‖_n from 3.6 costs P^{1/2} ≤ 1.

**5.3 Ωχ̂ in H^n and H^{n+1}.** In H^n: D̲̂(Ωχ̂)−½Ωtrχ̲Ωχ̂ = Ω²(∇⊗̂η+η⊗̂η−½trχχ̲̂+∇φ⊗̂∇φ). The term Ω²∇η has size P^{1/2}a. In H^{n+1}: the Codazzi equation and 3.6. Here ‖Ω²∇trχ′‖_n is in the bootstrap assumption with exponent −3/2, and β̃ gives aE.

**5.4 trχ′.** In H^n: DT, with the sizes of 4.5 and 5.3. For ∇trχ′ in H^n: D∇trχ′ = Ω^{-2}(η+η̲)(…)−Ωtrχ∇trχ′−2Ω^{-2}∇(Ωχ̂)·Ωχ̂−4Ω^{-2}∇LφLφ. The last two terms have size Ω₀^{-2}δ|u|^{-3}a²E. The D equation does not lose a derivative.

**5.5 η̲, μ̲.** In H^n: D̲η̲ = Ωχ̲·η−2L̲φ∇φ+β̲̃, with weight |u|. The term L̲φ∇φ gives 𝒲^{1/2} by (1.1). The term β̲̃ uses (2.4). In H^{n+1}: the D̲μ̲ equation in L²_ubH^n with weight |u|², then the Hodge system. The initial value is 4.2.

**5.6 T̲ and Ωχ̲̂ in H^n; (4.2).** Transport in the D direction. The top-order norm of η̲ costs P^{1/2}.

**5.7 ω in H^n.** See Section 6.

**5.8 ∇^{n+1}(Ωtrχ̲).** The equation D̲(Ω^{-2}∇Ωtrχ̲)+Ωtrχ̲(Ω^{-2}∇Ωtrχ̲) = 2Ω^{-2}Ωtrχ̲∇ω̲−2Ω^{-2}Ωχ̲̂·∇(Ωχ̲̂)−4Ω^{-2}L̲φ∇L̲φ needs ∇̂ω̲ in H^n. Put ω̸̲ = Δω̲−div β̲̃.
1. *Structure of Dω̸̲.* D(Δω̲) contains Δ(Ω²K)+Δ(¼ΩtrχΩtrχ̲)−½Δ(Ωχ̂,Ωχ̲̂)−Δ(Ω²|∇φ|²)−Δ(LφL̲φ)+…, and D(div β̲̃) contains Ω²ΔK+¼Ω²Δ(trχtrχ̲)−½Ω²Δ(χ̂,χ̲̂)−Ω²Δ|∇φ|²+…. The terms with n+2 derivatives of K, trχ, trχ̲, χ̂, χ̲̂ cancel. I checked these cancellations. In H^{n−1} the remaining terms contain at most ∇^{n+1} of η, η̲, ∇φ, Lφ, L̲φ, ω̲, and ∇^n of K, σ̌, β̃, β̲̃, Ωχ̂.
2. *Estimate.* All terms are absorbed (nine lines "omb"), except three: β̲̃ itself, ∇̂L̲φ·Lφ, and L̲φ·∇̂^{n+1}Lφ. For the last term use (4.1):
 ‖Ω₀^{-1}|u|²∇̂ω̲‖_{L¹_uH^n} ≤ cC^{1/4}X‖Ω₀^{-1}|u|²∇̂ω̲‖_{L^∞_ubL¹_uH^n}+cδΩ₀^{-1}(u)𝒲^{1/2}(|log(|u₁|/|u₀|)|^{1/2}‖|u₀|∇̂Lφ‖(u₀)+aE)+absorbed ≤ cδΩ₀^{-1}(u)aE𝒲^{1/2}.
 The first term on the right is absorbed for C ≥ C₀(n) after the supremum in ub is taken.
3. *Conclusion.* With weight |u|³ the three sources give ‖∇̂(Ωtrχ̲)‖_n ≤ cδ|u|^{-2}aE𝒲^{1/2}. The initial value is 4.2, step 7, together with Ω₀(u) ≤ Ω₀(u₀).

**5.9 ∇^{n+1}(Ωχ̲̂).** Codazzi, 5.8, and β̲̃.

**5.10 End of the bootstrap.** All entries hold with c(n) in place of cC^{1/4}. Choose C₀(n) so that c(n) ≤ ½C₀^{1/4} and all terms marked "absorbed" are absorbed. The weakest gain is C^{-1/8}, so C₀(n) is a power of c(n), about c(n)^8. I do not give the growth of c(n). ∎ (a priori estimates; existence is in Section 7)

---

## 6. The lapse derivative and the linear bounds below the top order

At the top order the source Ω²Δφ costs only the square root P^{1/2}a. SHEAR.md (4.4) needs a bound linear in δ. It is true with one derivative less.

**Proposition 2 [PROVED].** Under Theorem 1, put R(u) = δ|u|^{-1}a²𝒲+Ω₀²(u₀)δ|u|^{-1}Ea. Then in H^{n−1}:
- (6.1) ‖|u|Lφ−φ_N‖(u) ≤ c‖|u₀|Lφ−φ_N‖(u₀)+cR(u),
- (6.2) |u|‖Ωχ̂‖(u) ≤ c|u₀|‖Ωχ̂‖(u₀)+cR(u),
- (6.3) |u|‖ω‖(u) ≤ c(|u|/|u₀|)·|u₀|‖ω‖(u₀)+c𝒲^{1/2}sup_{u₀≤u′≤u}|u′|‖Lφ‖(u′)+cΩ₀²(u₀)+cR(u),
- (6.4) for fixed (ub,ϑ), with Lϑ = 0 and b = 0 on C̲₀, the function q = |u||Ωχ̂| satisfies |q(u)−q(u₀)| ≤ cR(u).

(In each line the norm on the left is the supremum over [u₀,u] of the same bound; R is non-decreasing in u.)

*Proof.*
1. *Sources of Lφ in H^{n−1}.* ∫|u′|‖Ω²Δφ‖_{n−1} ≤ cΩ₀²(u₀)∫‖∇φ‖_n du′ ≤ cΩ₀²(u₀)δ|u|^{-1}aE. This uses the sup bound of ∇φ in H^n; at order n this is impossible. ∫|u′|Ω²|η||∇φ| ≤ cΩ₀²δ²|u|^{-2}a²E² ≤ cδ|u|^{-1}a². ∫‖T̲‖|φ_N| ≤ cδ|u|^{-1}a². ∫|u′|‖Ωtrχ‖‖L̲φ−ψ/|u′|‖ ≤ cδ|u|^{-1}a². ∫Ω²‖T‖|ψ| ≤ cδa²∫|u′|^{-2}|ψ|du′ ≤ cδ|u|^{-1}a²𝒲^{1/2}. ∫‖Ω²−Ω₀²‖|ψ||u′|^{-1} ≤ cδ|u|^{-1}a𝒲.
2. *Sources of Ωχ̂ in H^{n−1}.* ∫|u′|Ω²‖∇η‖_{n−1} ≤ cΩ₀²(u₀)δ|u|^{-1}aE. ∫|u′|‖Ωtrχ‖‖Ωχ̲̂‖ ≤ cδ|u|^{-1}a². The quadratic terms as in 1.
3. *ω.* The equation is D̲ω = Ω²(2(η,η̲)−|η̲|²−|∇φ|²+K)+¼ΩtrχΩtrχ̲−½(Ωχ̂,Ωχ̲̂)−LφL̲φ. **There is no term with ω, and no top-order term.** So 3.3 with s = ν = 0 gives ‖ω‖(u) ≤ c‖ω‖(u₀)+c∫‖sources‖. Multiply by |u|:
 - |u|∫Ω²|u′|^{-2} ≤ Ω₀²(u₀);
 - |u|∫Ω²‖K̃‖_{n−1} ≤ cΩ₀²(u₀)δ|u|^{-1}aE, by (3.2). (SHEAR.md has the square root (ω𝔞)^{1/2} here. It is not needed at order n−1.)
 - |u|∫‖ΩtrχΩtrχ̲‖ ≤ c(Ω₀²(u₀)+δ|u|^{-1}a²);
 - |u|∫‖Ωχ̂‖‖Ωχ̲̂‖ ≤ cδ|u|^{-1}a²;
 - |u|∫‖Lφ‖‖L̲φ‖ ≤ sup|u′|‖Lφ‖·|u|(∫|u′|^{-3}du′)^{1/2}(∫|u′|‖L̲φ‖²du′)^{1/2} ≤ c𝒲^{1/2}sup|u′|‖Lφ‖;
 - the terms with η, η̲, ∇φ: cΩ₀²δ²|u|^{-2}a²E²𝒲 ≤ cδ|u|^{-1}a² by (2.2).
4. *(6.4).* Contract the equation of 5.3 with Ωχ̂: |∂_uq| ≤ |u|(|Ω²∇⊗̂η|+Ω²|η|²+Ω²|∇φ|²+|Ωtrχ||Ωχ̲̂|+|b||∇Ωχ̂|)+|T̲|q. The first terms are in 2 (H² controls the supremum, n−1 ≥ 3). For the shift, Db = −4Ω²ζ and b = 0 at ub = 0 give |b| ≤ cΩ₀²δ²|u|^{-2}aE𝒲^{1/2}. So ∫|u′||b||∇Ωχ̂| ≤ cΩ₀²δ²|u|^{-2}a²E𝒲^{1/2} ≤ cδ|u|^{-1}a². ∎

---

## 7. Existence, and what depends on n

**7.1 Persistence of regularity [PROVED, qualitative].** *Let a smooth solution exist on [0,δ]×[u₀,u∗), u∗ ≤ u₁, with the bounds of the table for n = 4. Then for each m all H^m norms of the table are bounded on this region, and the solution extends smoothly to u = u∗.* No smallness that depends on m is needed.
*Proof.* Constants B may depend on everything, also on m, δ, |u₁|, Ω₀(u₁), and the data, but not on u < u∗. Induct on m. Let level m−1 be bounded. By 3.2 and the derivative count of 4.1, the equations of level m are linear in the quantities of level m, with coefficients that are bounded by level m−1 (for m = 5: by level 4; L̲φ is bounded pointwise by its D equation, since ψ is bounded on [u₀,u₁]). Take a slab u ∈ [u′,u′+ε]. Let Y(ub) be the sum of the suprema over the slab and over [0,ub] of: the energy fluxes of level m on C_u and on C̲_ub, and the squares of the connection norms of level m. For error integrals use: two factors with flux on C_u give εBY(ub); two factors with flux on C̲_ub give B∫₀^{ub}Y; one of each gives Bε^{1/2}Y(ub)+B∫₀^{ub}Y. D-transport and the ω̸̲ equation give B∫₀^{ub}Y. D̲-transport gives Bε^{1/2}Y(ub). The Hodge estimates are algebraic; insert the transport and curvature bounds in the order of Sections 4 and 5. So Y(ub) ≤ B(1+Y₀)+B∫₀^{ub}Y+Bε^{1/2}Y(ub), where Y₀ is the value on C_{u′}. Choose ε = ε(m) and use Gronwall. After finitely many slabs all norms of level m are bounded.
*Derivatives in L and L̲.* All tangential derivatives are bounded. DΩχ̂, Dω, DLφ satisfy the D-commuted versions of the D̲ equations, which are linear in them with bounded coefficients and sources (the D derivatives of the other quantities are given by the D equations). Their initial values on C_{u₀} are smooth. In the same way D̲Ωχ̲̂, D̲ω̲, D̲L̲φ satisfy D equations with smooth initial values on C̲₀. Iterate. So all derivatives are bounded, and the solution extends to u∗. ∎

**7.2 Continuation.** Let u∗ be the supremum of the u ≤ u₁ such that the smooth solution exists on [0,δ]×[u₀,u) with (3.1). Near C_{u₀} a smooth solution exists in a full neighborhood of C_{u₀} ∪ C̲₀: Cabet–Chruściel–Wafo, arXiv:1406.3009, Section "Einstein equations with sources satisfying wave equations", names the Einstein–scalar field system (CITED; Luk, 1107.0898, for vacuum). By 7.1 the solution is smooth up to C_{u∗}. By Sections 4 and 5, (3.1) holds there with a strict improvement. The local theorem from C_{u∗} ∪ C̲₀ extends the solution. So u∗ = u₁. This completes the proof of Theorem 1. ∎

**7.3 Answer on the region.**
- Smooth existence: the conditions (2.2)–(2.4) with n = 4, C = C₀(4), 𝒜 = 𝒜₄ are sufficient for all orders. The existence region does not shrink with n.
- Uniform weighted bounds of order n: proved on the region with C₀(n) and 𝒜_n. This region shrinks. The factor is (C₀(4)/C₀(n))² in δ/|u₁|, times 𝒜₄/𝒜_n.
- I did not decide whether the uniform bounds of order n hold on the region of order 4. The bounds in 7.1 are not uniform as δ → 0 or u₁ → 0.

---

## 8. The restart, and Theorem B₀ of SHEAR.md

**8.1 The restart is permitted [PROVED].** Let the solution exist up to u_j. On C_{u_j} ∪ C̲₀ the data are smooth, and C̲₀ is unchanged. By uniqueness the solution from these data is the same solution. Theorem 1 with u₀ → u_j needs only:
1. suprema over ub of the H^{n+3} norms of Ωχ̂, ω, Lφ on C_{u_j}. They are bounded by Theorem 1 of a higher order on the previous leg. No ub-derivative and no modulus of continuity in ub is used (3.7);
2. Ω₀(u_j) ≤ 1. It is monotone, and it is 1 after the change of ub in 8.2;
3. the initial bounds of 4.2, which are derived again on C_{u_j} from 1. The old norms are not carried over;
4. E on the new leg: E² ≤ 1+log(|u_j|/|u_{j+1}|), since ‖|u_j|∇̂Lφ‖_n ≤ a on C_{u_j}.

The angular coordinates and the shift are not changed, so (6.4) can be added over the legs.

**8.2 Translation.** With the notation of SHEAR.md: ub′ = ω(t_j)ub, δ′ = ω(t_j)δ, ℱ = 1, 𝒜 = 𝔞_j/ω(t_j) ≥ 1, |u_j| = e^{−t_j}. Then
- (2.3) is C²𝒲δe^{t_{j+1}}𝔞_j ≤ 1. (2.4) is (ω(t_j)/ω(t_{j+1}))δe^{t_{j+1}}𝔞_j ≤ 1. (2.2) is ω(t_j)δe^{t_{j+1}}E²𝒲 ≤ 1, and it follows since ω(t_j) ≤ 𝔞_j. So all follow from SHEAR (4.3), if c there is at least C₀(n₀)².
- ω(t_j)·R = δe^{t}𝔞_j²𝒲+ω(t_j)δe^{t}𝔞_jE ≤ 2D·δe^{t}𝔞_j². This is E_j of SHEAR (4.4).

**8.3 SHEAR Step 3 is correct** with n−1 in place of n: (6.1), (6.2), (6.4) are (4.4), (4.5).

**8.4 SHEAR Step 4 is correct.** (6.3) becomes
- (8.1) Y_{j+1} ≤ cθY_j+D^c(Z_j+E_j+ω(t_j)+sup_{t≥t_j}|φ_N|).

This is stronger than SHEAR (4.6): the term with (ω𝔞)^{1/2} is absent, and no term θ𝔞_j is needed. Iterate (8.1) over at most M steps, with ω(t_i) ≤ e^{κ(t_j−t_i)+o(T)}ω(t_j) and θ^{j−i} = e^{−(t_j−t_i)}. Since κ < 1, Y_j ≤ loss·(e^{−t_j}A+S+ω(t_j)). This is the claim of SHEAR Step 5. The constants are D^{cM}c(n₀)^M, and M and n₀ are fixed before δ → 0.

**8.5 Number of derivatives.** Theorem 1 of order n_j gives Proposition 2 in H^{n_j−1}. The next leg needs H^{n_{j+1}+3}. So n_{j+1} = n_j−4. The last cone needs n_M = 4 for the trapping theorem (T), which is based on the case n = 4 and therefore also needs H⁷ of all three quantities. So
- (8.2) n₀ = 4M+4, and N₀ = 4M+7 is sufficient in (4.1) of SHEAR.md. M ≥ 10τ/ρ depends on κ and s only.
- *One leg:* n₀ = 8, N₀ = 11. The case n = 7 bounds H⁷ norms at the end of the leg, but at the top order the error is the square root ω(t_j)^{1/2}(δe^t)^{1/2}𝔞_jE and not E_j. So the bound S·loss for Z₁ in H⁷ does not follow from n = 7.

**8.6 Effect on Theorem B.** The noise and the shifts in SHEAR.md are in H^{N₀} in the angles, with N₀ large, and the lapse and the scalar field are bounded in H^{N₀}. So the corrected hypothesis (2.1) costs nothing. **Theorem B₀, Theorem B, Corollary C, and Corollary D hold with (HR) replaced by Theorem 1. The exponents are the same: β < min(1, κ/(1−κ)) with many legs, and β < κ/(1+κ) with one leg.** They remain conditional on (T), on the inputs of Section 9, and on the parts of SHEAR.md that I did not recheck (Lemmas 1 and 2, the measure argument, Step 6 apart from its hypotheses).

**8.7 Effect on Theorem A.** Its input is Li–Liu's instability theorem for rough data, which uses the case n = 7. By 2.3 the data must be bounded in H^{10} for Ωχ̂, ω, **and** Lφ. So the fixed lapse and scalar field on C₀ must be in C¹_ubH^{10}, not C¹_ubH^8. The space of shears is unchanged. The same change is needed in Li–Liu's own main theorems, as far as their proof uses line 2941.

**8.8 The restriction β < 1.** Nothing here removes it. The term ω·R at the first leg has size δ, not δ times the non-spherical part.

---

## 9. What is not proved here

1. **Identities taken from the paper.** The renormalized Bianchi equations and the system for ω̸̲ are used as printed (lines 923–982). I checked the weights of the linear terms and the top-order cancellations in 5.8. I did not derive each quadratic term again. First line that would fail if a term were missing: the list in 4.6–4.7. What is needed: a check with a computer algebra system, or the derivation in Christodoulou's monograph plus the scalar terms.
2. **Local existence in a full neighborhood of C_u ∪ C̲₀ for the scalar field system.** CITED from 1406.3009. The authors state it as "an obvious equivalent" of their vacuum theorem, without a formal statement. The return to the double null gauge is as in Luk. First line that depends on it: 7.2.
3. **Geometric lemmas of 3.1** (isoperimetric constant, Sobolev, L² Hodge identity). CITED.
4. **7.1** is written in short form. It lists the type of every error term, but it does not write each one. It is used for existence only, not for the uniform bounds.
5. **The exponent check is a check of listed terms.** A term that I failed to list is not checked. The list follows the lists of the paper (τ₁ to τ₄), with commutator terms added.
6. **The dependence of c(n) on n** is not quantified.
7. **The trapping theorem (T)** was read; I did not check its proof line by line.

## 10. Later literature

| source | what it contains | does it replace this file? |
|---|---|---|
| Li–Li, arXiv:2609.15107, existence theorem (label `main3`) | order N "some large integer"; data \|∇^i(Ωχ̂)\|, \|∇^iL̃φ\| ≤ aδ^γ for i ≤ N+3; region δ\|u₁\|^{p−1}a ≤ ε; full proof of the estimates | **No.** It assumes ω ≡ 0 on C_{u₀}, \|rL̲φ\| ≤ 1, \|rΩ^{-2}Lφ\| ≤ K, and a pointwise lower rate −2ω̲ ≥ (k²−ε)/\|u\| on the singular cone, with k² < 1/3. The first condition fails on a later cone, so the restart is not possible. The others exclude general echoing cones and κ ≥ 1/3. The constant depends on u₀. |
| An, arXiv:2401.02003 | self-similar cone, at most 5 angular derivatives | No |
| An–Wu, arXiv:2609.04723 | nearly self-similar cones that can be non-spherical; data in H^{N²}; region v ≤ ε₁(−u)^{1+κ/N} | No: other class of cones, and constants for one initial cone |
| Li–Li–Zhu, arXiv:2609.23357 | Einstein–Euler, N ≥ 10, data i ≤ N+3, ω = 0 | No: other matter |

Search: arXiv listing by author and by keyword, the OpenAlex list of papers that cite the published version (33 titles read), two web searches. The four papers above were opened. I did not find a paper that writes the general case. This search is not complete.

## 11. Confidence

| statement | my probability that it survives a second reader |
|---|---|
| 2.3: the hypothesis H^{n+3}, H^{n+1}, H^{n+1} is insufficient for the stated bounds | 97 % |
| Theorem 1 as stated (true) | 95 % |
| Theorem 1, the proof here is complete apart from Section 9 | 85 % |
| 4.8, 4.9: the printed steps do not follow, and the repairs are correct | 90 % |
| Proposition 2 (lapse, linear bounds) | 93 % |
| Restart, 8.1–8.5 | 93 % |
| Theorem B with exponent min(1, κ/(1−κ)), given (T) and Lemmas 1, 2 of SHEAR.md | 85 % |

**Plain meaning.** The missing estimate exists: more smoothness in the angles at the start gives more smoothness later, near the singular point as well. The result on random gravitational waves keeps its full range of roughness, but the starting data must be slightly smoother in the angles than Li–Liu wrote.
