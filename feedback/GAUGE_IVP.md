# A neighborhood of every spherical collapse datum: Einstein–massless scalar field, Λ = 0, no symmetry (2026-12-30)

This file continues BH_SCALAR_FLAT_V2.md ("V2"). V2, Section 8, states Theorem C under four unproved conditions (G), (F), (D), (N). Here all four are treated. Checks: `gauge_ivp/check.py` (seconds, all pass, `check.log`).

**Marks.** PROVED: the argument is written here, given the cited statements that are named. CITED: a statement of a paper. H1 = arXiv:2606.28253v2, H2 = arXiv:2606.28008v1 (unrefereed; accepted here as given, with the repair of V2, Lemma 1.3). DR = Dafermos–Rodnianski gr-qc/0309115.

## 0. Results

| no. | statement of V2 | result here |
|---|---|---|
| (G) | initial value problem in Hintz's gauge on a surface that reaches 𝓘⁺ | **Not needed.** It is replaced by Lemma 3.2: the gauge 1-form of the early solution, in the coordinates in which that solution is given, enters the equation as a fixed source. PROVED |
| (F) | stability up to 𝓘⁺ for bounded retarded time, around a *large* spherical solution | PROVED (Theorem 4.1), given the exterior theory of H1 and V2, Section 3 |
| (D) | decay of the spherical solution | Only bounds on **one** late slab are needed. PROVED (Lemma 5.1), given DR |
| (N) | uniformity of all constants for cut-offs at time T | **Not needed.** Time is translated, so H1 is used with its own fixed cut-offs. The price: φ is not small in one norm. PROVED (Section 6) that only products of φ enter in that norm, and these are small |

**Theorem C′ [PROVED, given H1, H2 (as in V2, Section 10), and DR].** *Let x₀ be a smooth, one-ended, asymptotically flat, spherically symmetric Einstein–scalar datum on ℝ³ of any size, with scalar field of compact support, whose development contains a trapped surface. Then x₀ has a neighborhood 𝒰 in the data space 𝒳 of V2, 7.2, such that for each x ∈ 𝒰, with no symmetry assumed:*
1. *the maximal development of x contains a black hole with closed trapped surfaces and is future null geodesically incomplete;*
2. *future null infinity is complete;*
3. *after a finite time the exterior converges to a subextremal Kerr metric, and φ → 0, with the rates of V2, Theorem A.*

*If x₀ contains no closed trapped and no closed marginally outer trapped surface, then no x ∈ 𝒰 contains a closed trapped surface (this sentence uses compactness of marginally outer trapped surfaces, cited in 7.7).*

**Limits.** (i) 𝒳 is restricted at infinity (V2, 7.2): boosted Kerr data plus a finite expansion with exponents Re z > 3/2 plus O(r^{−3−ε₀}). (ii) φ of x₀ has compact support. The perturbation need not. (iii) The neighborhood depends on x₀. No lower bound for its size is given; I expect that it goes to zero at the threshold of black hole formation (not proved). (iv) H1 and H2 are unrefereed. (v) This proof was not refereed. V2 also has only automated referee reports.

**Verdict on the rates.** The rates of the round solution are sufficient for the metric, with a margin of almost 3 powers of T. For the scalar field exactly one weight fails after the translation in time: the remainder order 3+ε_𝓘 at 𝓘⁺, by the factor T^{ε_𝓘+ε′}. Section 6 shows that this weight need not be small.

---

## 1. Prior work (searched before the derivation)

| channel | query or object | found |
|---|---|---|
| INSPIRE, citations of 2606.28253 (20 papers) and of 2609.40068 (8) | full lists, `gauge_ivp/prior.log` | none treats collapse data or a scalar field without symmetry. Nearest: 2612.34877 (Kerr–Newman, asymptotic region) and 2609.13394 (Einstein–Vlasov near Schwarzschild); titles read only |
| citations of 2606.28008 | INSPIRE returned no record (two attempts); one web search | only Hintz's own companion papers found. **Weak coverage** |
| Hintz's research page | list of 2026 papers | no matter coupling, collapse, or hyperboloidal data |
| INSPIRE, citations of 2104.08222 (DHRT) and 2104.11857 (Klainerman–Szeftel), titles with scalar, collapse, matter, formation, censorship | 8 and 5 papers | none on this statement |
| web search (several queries), Zenodo, GitHub, arXiv | "stability of spherical collapse without symmetry", "hyperboloidal problem, generalized harmonic gauge" | none. Hyperboloidal work is numerical (2612.09955, 2611.41779) or perturbs Minkowski space |
| TeX of H1 | words hyperboloidal, characteristic, scalar field, large data, collapse | H1 has no such remark |
| Szeftel 2609.40068 | a second preprint on the stability of Kerr for \|a\| < m | vacuum; starts from an initial data layer. Not used here |
| Gautam 2412.17927 | decay of all scaling derivatives for spherical Einstein–Maxwell–scalar solutions, large data | overlaps with (D). Not needed, because Section 5 needs less |
| Tresoldi 2611.03708 | Einstein–massless Dirac in spherical symmetry | different |

I found no proof of Theorem C′ and no proof of (G). The GitHub and arXiv interface queries returned almost nothing, so they are weak evidence. This is not a statement of novelty.

---

## 2. Setup

**2.1 Coordinates.** On H1's manifold M: t\* = t−r, ρ = 1/r. Near 𝓘⁺, x¹ = t\*, x⁰ = t\*+2r_\*. Components of tensors refer to dx⁰, dx¹, r·(sphere). For bounded t\*, "order z at 𝓘⁺" means size ρ^z. M_f is the final mass of x₀ (Section 5), b₀ = (M_f,0), and g_M the Schwarzschild metric of mass M.

**2.2 Translation.** Fix a large T. In the late region put τ = t\*−T. H1's construction, with all its cut-offs and its function 𝔱\*, is applied with τ in place of t\*. Since g_{b₀} is stationary, *H1 is used without any change, and its constants do not depend on T.* H1's slab {1 ≤ 𝔱\* ≤ 2} lies in {0 < τ ≤ τ₁} with a fixed τ₁, since δτ ≤ 𝔱\* ≤ τ. Let
- S_T := {0 ≤ τ ≤ τ₁+1, r ≥ M_f}.

**2.3 Boosts.** φ_s is the diffeomorphism of H1 (3.42) (flow of a b-vector field V(s)), in the translated coordinates. It is the identity for r ≤ 5M_f. The label s ∈ 𝐒₁ is small, |s| ≤ s₁, with s₁ independent of T. H1 needs an early solution for every such s.

**2.4 What H1 needs from the early solution.** H1 (its (11.94b), Definition 11.66, Lemma 12.7, and Step 3 of the proof of Theorem 13.1) uses a family h_{−s} on {1 ≤ 𝔱\* ≤ 2}, smooth in s, small, with orders (⟨𝓔^C⟩,3+ε_𝓘) at 𝓘⁺. It uses the equation of h_{−s} only to know that the nonlinear operator vanishes for 𝔱\* ≤ 7/4 when h = 0. V2, Lemma 1.4 uses this already.

**2.5 A choice of cut-off.** 𝔱\* contains ρ^{1/2} near 𝓘⁺. I take χ₋ to be a smooth function on M that is 1 on {𝔱\* ≤ 7/4}, is supported in {𝔱\* ≤ 2} up to a region where τ ≤ 1.9 near 𝓘⁺, and depends only on τ near 𝓘⁺. This is possible since 𝔱\* = τ+O(ρ^{1/2}) there. So χ₋ creates no new exponents.

**2.6 Index sets.** 𝓔₀ is that of 𝒳, enlarged by the logarithms of V2, Lemma 7.1. 𝓔^C is as in H1, Definition 5.3. It contains (j,0) for all integers j ≥ 2. ⟨(2,0)⟩₀ ⊂ ⟨𝓔^C⟩ is the class of tensors with integer exponents, ≥ 1 for the (11) and trace-free components, ≥ 2 for the others.

---

## 3. The gauge (G)

**The question.** H1 obtains the early solution from a Cauchy surface that ends at space-like infinity. The late slab S_T is not close to such a surface, since the mass outside u = const is larger than M_f by a fixed amount. V2 therefore asked for a new solution of the gauge-fixed equation with data on {𝔱\* = T}.

**The answer.** A gauge condition Υ(g,g⁰) = ϑ with *any* prescribed 1-form ϑ is as good as Υ = 0, if ϑ has the correct orders. So choose ϑ equal to the gauge 1-form that the early solution has.

**Definition 3.1.** Let g^e_s, φ^e_s be a family of solutions of Ric(g) = 2dφ⊗dφ, □_gφ = 0 on S_T, with g^e_s = φ_{−s}\*g_{b₀}+h^e_s. Put
- (3.1) ϑ^e(s) := χ₋·Υ_{E^Υ}(φ_{−s}\*g_{b₀}+h^e_s, φ_{−s}\*g_{b₀}),
- (3.2) P^♯(h,p,q) := P(h,p,q)+δ\*_{g⁰,E^C}ϑ^e(s)−2d(χ₋φ^e_s)⊗d(χ₋φ^e_s),

with P from V2 (1.5) and h_{−s} replaced by h^e_s.

**Lemma 3.2 [PROVED].** *Suppose that h^e_s has orders (⟨𝓔^C⟩,3+ε_𝓘), φ^e_s has orders (𝓔^φ,3+ε_𝓘), and*
- *(3.3) ϑ^e_0, ϑ^e_a have orders (𝓔^C+1,4+ε_𝓘), and ϑ^e_1 has orders ((2,0)∪(𝓔^C+1),4+ε_𝓘),*

*smoothly in s, all small. Then:*
1. *P^♯ = 0 for 𝔱\* ≤ 7/4 if h = 0, for all s and all p, q. If h = 0 for 𝔱\* ≤ c ∈ [1,7/4], then P^♯ = 0 for 𝔱\* ≤ c.*
2. *D_hP^♯ = D_hP. The new terms have support in 𝔱\* ≤ 2, and at 𝓘⁺ they have the orders (⟨𝓔^C+1⟩′,4+ε_𝓘) of 𝓕.*
3. *H1's Lemma 12.7, Theorem 12.8, and Corollary 11.69 hold for P^♯ as V2, Lemma 1.4 states.*
4. *If P^♯(h,p,q)−(remaining scalar stress) = 0 and □_gφ = 0, with h = 0 near 𝔱\* = 1, then Ric(g) = 2dφ⊗dφ for all 𝔱\* ≥ 1.*

*Proof.*
1. For 𝔱\* ≤ 7/4 the parameters p, q do not enter except s (their terms vanish for 𝔱\* ≤ 10). So P^♯ = Ric(g^e_s)−δ\*(Υ−ϑ^e)−2dφ^e_s⊗dφ^e_s = 0. The second claim follows since P^♯ is a differential operator in h.
2. The first two claims are clear. For the orders of δ\*_{g⁰,E^C}ϑ, ϑ = ϑ^e: ∂₀ gains one power, ∂₁ gains none, r^{−1}∂_a gains one, and Christoffel symbols of g⁰ and E^C have a factor r^{−1}. So (01) ∋ ∂₁ϑ₀, (1a) ∋ ∂₁ϑ_a: exponents 𝓔^C+1 by (3.3). (11) ∋ ∂₁ϑ₁: exponents (2,0)∪(𝓔^C+1), which is allowed in the (11) component (H1, label `EqExFwSrc11`: 1+(𝓔^C∪(1,0)∪…)). Every other term has one more power: exponents (3,0)∪(𝓔^C+2) ⊂ 𝓔^C+1, since (2,0) ⊂ 𝓔^C.
3. The three H1 statements use the early solution only through item 1 and through smallness. The derivative in s of the new terms is a small element of 𝓕-type with support in 𝔱\* ≤ 2; by item 1 the full s-derivative vanishes for 𝔱\* ≤ 7/4. The rest is the proof of V2, Lemma 1.4.
4. Put η := Υ_{E^Υ}(g,g⁰)−ϑ_tot(p)−κ(p)−ϑ^e(s). The equation is Ric(g)−2dφ⊗dφ = δ\*_{g⁰,E^C}η. By V2, Lemma 1.1, η solves a linear homogeneous wave equation. η vanishes near 𝔱\* = 1 by (3.1). So η = 0. *No constraint equation on the slab has to be solved: it holds because g^e_s is a solution.* ∎

**Why (3.3) is a real condition.** ϑ₀ contains −2∂₁h₀₀-type terms, of order 𝓔^C and not 𝓔^C+1. A cut-off χ₋(τ) then produces a term χ₋′ϑ₀ in the (01) component that is not in 𝓕. So an arbitrary metric of class ⟨𝓔^C⟩ is *not* enough. The next lemma shows that the metrics of Section 4 satisfy (3.3).

**Lemma 3.3 [PROVED].** *Let ḡ be a spherically symmetric metric on S_T that near 𝓘⁺ has the form*
- *(3.4) ḡ = −γ̂²(1−2m/r)dU²−2γ̂dUdr+r²ω̸, U = t\*+c₀+O(ρ) smooth in ρ, m = m₀(U)+O(ρ), γ̂ = 1+O(ρ²), smooth in ρ.*

*Let k have orders (⟨𝓔^C⟩,3+ε_𝓘), and let g = φ_{−s}\*ḡ+k satisfy Υ_{E^Υ}(g,φ_{−s}\*ḡ) = 0 near 𝓘⁺. Then h := g−φ_{−s}\*g_{b₀} has orders (⟨𝓔^C⟩,3+ε_𝓘), and Υ_{E^Υ}(g,φ_{−s}\*g_{b₀}) satisfies (3.3) (before the cut-off).*

*Proof.*
1. ḡ−g_{b₀} = A dU²+B dUdr with A = 2(m−M_f)/r+O(ρ²), B = O(ρ²). H1's t\* differs from the exact Eddington–Finkelstein time by a smooth function of ρ, so dU = dx¹+O(ρ²). So ḡ−g_{b₀} ∈ ⟨(2,0)⟩₀. φ_{−s} is a diffeomorphism of M that is smooth up to 𝓘⁺, it preserves smooth scattering tensors (H1 (3.42)), and φ_{−s}\*dt\* = a(ω)dt\*+O(ρ) (H1, proof of Lemma 3.18). So φ_{−s}\*(ḡ−g_{b₀}) ∈ ⟨(2,0)⟩₀.
2. By H1, label `Eq1Ups0`, Υ₀(g,g₁)_λ = g_{λκ}g^{μν}(Γ(g)−Γ(g₁))^κ_{μν}. So with g₂ = φ_{−s}\*ḡ, g₁ = φ_{−s}\*g_{b₀}, and C := Γ(g₂)−Γ(g₁),
 - (3.5) Υ₀(g,g₁)_λ−Υ₀(g,g₂)_λ = g_{λκ}g^{μν}C^κ_{μν}.
 **The right side contains no derivative of k.** This removes the bad term of the remark above.
3. For s = 0 (`check.py` 1): the trace with k = 0 is Υ₀(ḡ,g_{b₀}) = O(ρ²)dU+O(ρ³)dr. In the frame, C_{λμν} has order 1 only in the component dU⊗dU⊗dU, and order ≥ 2 in all others. Pull back with φ_{−s}: Υ₀ is natural, and dU ↦ a dx¹+O(ρ). So the trace part is O(ρ²)dx¹+O(ρ³), and C has order 1 only in (111).
4. Terms with k: k^{μν}C_{λμν}. The order-1 part of C enters only for λ = 1, with k^{11} ~ k₀₀ ∈ 𝓔^C: exponents 𝓔^C+1. All other terms have exponents ≥ 𝓔^tot+2 ⊂ 𝓔^C+1, since 𝓔^tot+1 ⊂ 2𝓔^tot ⊂ 𝓔^C.
5. The zeroth order part of Υ_{E^Υ} is −E^Υ_{g₁}𝖦_{g₁}(g−g₁), E^Υ ~ r^{−1}. The difference of the two versions is −E^Υ𝖦(g₂−g₁) plus products of r^{−1}, g₂−g₁, and k. The leading part of g₂−g₁ is a multiple of r^{−1}(dx¹)², which has trace O(ρ²) relative to it, and contraction with 𝔠^Υ = r^{−1}dt gives a multiple of r^{−2}dx¹. The rest has order ≥ 3 in every component, with exponents in 𝓔^C+1. ∎

**Remark 3.4 (a shortcut that fails).** One cannot take φ_{−s}\*g for the family, where g is the solution for s = 0. φ_{−s}\* maps the r^{−1} trace-free part of a metric (gravitational radiation) to a tensor with an r^{−1} part in the (1a) component (`check.py` 5), and this is not in ⟨𝓔^C⟩. H1 notes the same problem in its Section 5.6. So the perturbed solution is computed in Section 4 separately for each s.

---

## 4. Stability up to 𝓘⁺ for bounded retarded time (F)

**The background.** Let (ḡ,φ̄) be the development of x₀. Outside the domain of influence of supp φ̄ it is a Schwarzschild metric of mass M_i (Birkhoff). So φ̄ = 0 and ḡ = g_{M_i} for t\* ≤ u₀, r large, in Bondi coordinates (t\*,r). For all bounded t\* the metric ḡ has the form (3.4), smooth in ρ (Lemma 5.1.3, whose proof does not use decay for bounded t\*).

Let x ∈ 𝒳 have distance ε from x₀. By V2, Lemma 7.1, applied near infinity, one may take v = 0 in (7.2). The coordinate change is O(ε)-close to the identity on compact sets. Since 𝓔₀ contains (2,k) and (3,k), also 𝔞₁ = 0 may be assumed. So x is near infinity a perturbation of g_{𝔪₁}, |𝔪₁−M_i| ≤ ε, of orders (𝓔₀,3+ε₀).

**Background with the correct mass.** Let 𝔤 := ḡ+χ₁·2(𝔪₁−M_i)r^{−1}(dt\*)², where χ₁ = 1 for {t\* ≤ u₀−1, r ≥ R′+1} and χ₁ = 0 for t\* ≥ u₀−½ or r ≤ R′. (In exact Eddington–Finkelstein form.) So 𝔤 = g_{𝔪₁} for t\* ≤ u₀−1, r ≥ R′+1. For large r, 𝔤 is an outgoing Vaidya metric in the transition region. Its Ricci tensor is there a multiple of (𝔪₁−M_i)χ₁′r^{−2}(dt\*)². This is O(ε) and in the class ⟨𝓔^C+1⟩′.

**Boosted problem.** Fix T. Let Θ_s be a family of diffeomorphisms of the region {τ ≤ τ₁+2}, smooth in s, Θ₀ = id, equal to φ_{−s} on S_T, given near I⁰∪𝓘⁺ by the flow of the vector field of φ_{−s} (a boost about the event τ = 0), and arbitrary for bounded r in the past of S_T. Near I⁰∪𝓘⁺ this field is the sum of a boost about t = 0 and T times a translation. It is a b-vector field, tangent to Y⁺, and an isometry of the Minkowski metric. These are the only properties used in H1, Lemmas 3.17 and 3.18. So these lemmas hold for Θ_s.

**Theorem 4.1 [PROVED, given H1 Section 5 and V2 Section 3].** *Fix x₀, T, and a number d. There are ε_T, C_T, d′ such that for each x ∈ 𝒳 with distance ε < ε_T from x₀ (in the norm with d′ derivatives) and each |s| ≤ s₁ there are solutions (g_s,φ_s) of the Einstein–scalar equations on S_T, isometric to a region of the maximal development of x by isometries that are compatible for different s, with*
- *(4.1) g_s = φ_{−s}\*ḡ+k_s, φ_s = φ̄∘φ_{−s}+f_s,*

*k_s of orders (⟨𝓔^C⟩,3+ε_𝓘), f_s of orders (𝓔^φ,3+ε_𝓘), with norms ≤ C_Tε (d derivatives), smooth in s, and Υ_{E^Υ}(g_s,φ_{−s}\*ḡ) = 0 near 𝓘⁺.*

*Proof.*

**Step 1. The problem.** Solve for (g,φ) on Θ_s^{−1}(𝒟), 𝒟 = J⁺(Σ₀)∩J⁻(S_T):
- (4.2) Ric(g)−2dφ⊗dφ−δ\*_{Θ_s\*𝔤,E^C}Υ_{χ₀E^Υ}(g,Θ_s\*𝔤) = 0, □_gφ = 0,

χ₀ = 0 near Θ_s^{−1}(Σ₀) and 1 near 𝓘⁺ (as in H1, label `EqExBoGauge`). Data: the pullback by Θ_s of the data of x on Σ₀, with gauge data constructed as in H1, Proposition 5.25, relative to Θ_s\*𝔤. That proof is algebraic and pointwise, so it holds for each background. Θ_s^{−1}(Σ₀) is space-like for Θ_s\*𝔤, automatically. The 1-forms 𝔠^C, 𝔠^Υ are extended smoothly by zero toward the center r = 0. For x = x₀ the solution is Θ_s\*(ḡ,φ̄). V2, Lemma 1.1 gives the Einstein equations and the gauge condition.

**Step 2. Compact part.** 𝒟∩{r ≤ R₁+2} is a compact subset of the globally hyperbolic development of x₀. Cauchy stability for (4.2) gives O_T(ε) bounds there, for each fixed R₁.

**Step 3. Region t\* ≤ u₀−½ (before the radiation), r ≥ R₁.** V2, Theorem 3.2, with background Θ_s\*g_{𝔪₁} and the small source from Step 0 (mass transition). This is H1, Theorems 5.17, 5.21, and 5.23, with the scalar field added.

**Step 4. Region u₀−1 ≤ t\* ≤ T+τ₁+2, r ≥ R₁: linear estimate with large coefficients.** Extend the solution of Steps 2 and 3 by cut-offs; the rest vanishes near t\* = u₀−1 and near r = R₁. Let 𝓛 be the linearization of (4.2) at Θ_s\*(𝔤,φ̄)+(small element of the class). For w = r·(unknown) one has (V2 (3.1), (1.14), H1 Proposition 5.11)
- (4.3) 2r𝓛r^{−1} ≡ 4∂₀∂₁+r^{−2}Δ+2r^{−1}A∂₁+2r^{−1}B modulo r^{−1}·(x C^∞+𝒞)Diff²_eb, x = r^{−1/2},

A lower triangular with diagonal entries ≥ 0, B strictly lower triangular. **A and B are bounded, but not small.** (The algebraic structure in H1, Proposition 5.11 does not use smallness. The background enters through ∂₁(rφ̄) and through its (11) component, which is of order r^{−1}, as the class allows.)

*Multiplier:* W = a∂₁+b∂₀, a = e^{−Nt\*}r^{−η}, b = νar, η ∈ (0,1). With J, K as in V2 (3.3), (3.4), up to factors 1+O(1/r) (`check.py` 3):
- (4.4) K = 2η(a/r)|∂₁w|²+(4N+2(1−η)r^{−1})νar|∂₀w|²+(N+½ν(1+η)−O(1/r))ar^{−2}|∂_ωw|².

Both fluxes through space-like surfaces are positive. Constants are chosen in the order ϑ, ν, N, R₁.
- (a) *The function.* ∂₁(e^{−Nt\*}r^{−1−η}|w|²) integrated gives N∫(a/r)|w|² ≤ 2∫(a/r)|w||∂₁w|, so ∫(a/r)|w|² ≤ 4N^{−2}∫(a/r)|∂₁w|².
- (b) *A∂₁w·a∂₁w:* with the fiber inner product Σϑ^{2j}w_j² this is ≥ −Cϑ(a/r)|∂₁w|². Absorbed for small ϑ, *whatever the size of A*.
- (c) *A∂₁w·b∂₀w:* ≤ Cνa|∂₁w||∂₀w| ≤ ¼η(a/r)|∂₁w|²+Cη^{−1}ν²ar|∂₀w|². The second term is absorbed by 4Nνar|∂₀w|² for large N.
- (d) *B:* ≤ C(a/r)|w|(|∂₁w|+νr|∂₀w|). Absorbed by (a) and large N.
- (e) *Error terms in (4.3), and the difference of the exact current from (4.4):* ≤ C(1+N)(x+‖𝒞‖)(a/r)(|∂₁w|²+|r∂₀w|²+|r^{−1/2}∂_ωw|²). Absorbed for R₁ large and ‖𝒞‖ small, both after N. (r < R₁ belongs to Step 2.)

So ∫(a/r)(|∂₁w|²+|r∂₀w|²+|r^{−1/2}∂_ωw|²+|w|²) ≤ C∫(a/r)|r·r𝓛(r^{−1}w)|². This is the estimate in H_b(ρ^{1−η/2}) with a source in H_b(ρ^{2−η/2}).

*Higher derivatives.* Commute with ∂_{t\*}|_r, rotations, and r∂₀. The first two commute with the constant coefficient part of (4.3) except for derivatives of A and B, and these give r^{−1}(∂A)∂₁w, which contains one derivative less than the top order. [·,r∂₀] is V2 (3.6): small for large r. So the estimate closes at each order, with tame dependence.

**Step 5. Expansion at 𝓘⁺.** Integrate the leading part −(ρ∂_ρ−(1+A_h))∂₁+… component by component, in the triangular order (V2, Theorem 3.2, items 1 and 4). t\* is bounded, so all integrals in t\* are harmless. The exponents depend on the algebraic structure only. Result: orders (⟨𝓔^C⟩,3+ε_𝓘), (𝓔^φ,3+ε_𝓘).

**Step 6. Nonlinear problem and dependence on s.** The unknown is the perturbation of an exact solution, up to the O(ε) source of the mass transition. The map (4.2) is tame between these spaces (Lemma 1.5 of V2 for φ, H1 Corollary 5.15; the background does not have to be vacuum, since one subtracts its equation). So the iteration of V2, Theorem 3.2.2 applies for ε < ε_T. Differentiation in s gives a linear problem of the same type, as in H1, Theorem 5.23. ∎

*Remark.* The term that would normally prevent an estimate around a large solution is (b). It has the decay r^{−1} of the bulk term itself. It is absorbed only because A is triangular (weak null condition).

---

## 5. The spherical solution on one late slab (D)

DR uses null coordinates (u,v) with v ~ r on the initial cone and ∂_ur → −1 at 𝓘⁺; H1's t\* corresponds to 2u, up to a smooth function of ρ and a constant. ν = ∂_ur, λ = ∂_vr = κ(1−μ), μ = 2ϖ/r, θ = r∂_vφ, ζ = r∂_uφ; ϖ is the Hawking mass (charge 0). ψ = rφ, so ∂_vψ = θ+λφ.

**What DR proves [CITED: gr-qc/0309115, Propositions of Section 5, (deutkalu), Theorems final1, final2, for ω = 3].** For data with compactly supported φ and a trapped surface, for each ε > 0:
- (5.1) for r ≤ δv, up to the horizon: |φ|, |θ|, |∂_vψ| ≤ C(v^{−3+ε}r^{−1}+v^{−3});
- (5.2) for r ≥ δv: |θ| ≤ Cv^{−1}u^{−2+ε}, |ζ| ≤ Cu^{−3+ε}, |ψ| ≤ Cu^{−2};
- (5.3) |∂_vψ| ≤ Cr^{−3} everywhere; 0 < ĉ ≤ κ ≤ 1, |ζ/ν| ≤ C; ϖ₊−ϖ(∞,v) ≤ Cv^{−5}. Put M_f = ϖ₊ > 0.

The trapped surface gives DR's hypothesis (their Theorem 1.1, case 1). In charge 0 the alternative "extremal in the limit" cannot occur, since ϖ₊ > 0.

**Lemma 5.1 [PROVED, given DR].** *Let ε′ > 0. For large T there are coordinates (τ,r,ω) on S_T in which, with constants independent of T,*
1. *for M_f ≤ r ≤ 2R: |∂^αφ̄| ≤ C_αT^{−3+ε′}, |∂^α(ḡ−g_{M_f})| ≤ C_αT^{−5+ε′}, for all derivatives in τ, r;*
2. *for r ≥ R: |(r∂_r)^k∂_τ^nφ̄| ≤ C T^{−3+ε′}(1+r/T)^{−1};*
3. *for r ≥ R, ḡ has the form (3.4), smooth in ρ, and for r ≥ δT: |∂_ρ^k∂_τ^n(rφ̄)| ≤ C T^{k−2}, |∂_ρ^k∂_τ^n(m−M_f)| ≤ CT^{k−5+ε′}, |∂_ρ^k∂_τ^n(γ̂−1)| ≤ CT^{k−6+ε′}. For R ≤ r ≤ δT, (r∂_r)^k∂_τ^n of m−M_f and γ̂−1 are ≤ CT^{−5+ε′}.*

*Proof.* The identities are in `check.py` 2, 2b.

**(i) Derivatives transversal to the horizon, r ≤ R.** Let Y = ν^{−1}∂_u (the derivative ∂_r at fixed v), F_n = Y^n(ζ/ν), c = 2κϖ/r². Then [∂_v,Y] = −cY, and
- (5.4) ∂_vF_n = −(n+1)cF_n+G_n,

G_n a polynomial in F₀,…,F_{n−1}, φ, θ, κ, ϖ, 1/r without constant term in (F,θ). (Yθ = −r^{−1}(ζ/ν)λ, Yκ = r^{−1}(ζ/ν)²κ, Yϖ = ½(1−μ)(ζ/ν)² are algebraic in F₀.) In the exterior c ≥ c₀ > 0 for r ≤ R. An outgoing curve in {r ≤ R}, followed to the past, stays in {r ≤ R} until a fixed cone v = v_I, where F_n is bounded by smoothness. So F_n = O(v^{−3+ε}) by induction and (5.1).

**(ii) Inside the horizon, M_f ≤ r ≤ r_𝓗.** The development contains, for each v ≥ v_I, all r > 0 on the ingoing ray: a first singularity in the trapped region has r = 0 (Christodoulou; Kommemi's extension principle for charge 0; cited from memory, not read today). For uniform bounds let r̲ ≥ M_f be the infimum of the radii such that F₀ is bounded on {r ≥ r̲, v ≥ v_I}. There κ is bounded below (Yκ), ϖ ≥ ϖ_𝓗 > 0 (Yϖ = ½(1−μ)(ζ/ν)² ≤ 0 since 1−μ ≤ 0, so ϖ increases toward smaller r), so c ≥ c₀. By (5.4), n = 0, and Yθ = −r^{−1}F₀λ, a Gronwall argument in r (to the past along outgoing curves r increases inside the black hole) gives F₀, θ = O(v^{−3+ε}) on this region. If r̲ > M_f, take v₀ large, so that |F₀|, |θ| are as small as desired on {v ≥ v₀, r ≥ r̲}. By continuity |F₀(v₀,·)| is small down to r̲−δ. The same Gronwall argument, now with small data, bounds F₀ on {v ≥ v₀, r ≥ r̲−δ}, and {v_I ≤ v ≤ v₀} is compact. This contradicts the choice of r̲. So the bounds hold down to r = M_f. The case n ≥ 1 is linear in F_n.

**(iii) ∂_u-derivatives, r ≥ R.** ∂_u∂_vψ = 2νκϖr^{−3}ψ. So ∂_u^nψ, n ≥ 1, is the value at r = R, which is O(u^{−3+ε}) by (i), plus ∫O(r^{−3})(|ψ|+…+|∂_u^{n−1}ψ|)dv. By (5.1), (5.2) the integral of r^{−3}|ψ| is O(u^{−3+ε}). So |∂_u^nψ| ≤ Cu^{−3+ε}. (log(−ν) = −∫_v^∞2κϖr^{−2} has bounded u-derivatives, of size O(1/r), by the same induction.)

**(iv) ∂_v-derivatives, r ≥ R.** Claim: for k ≥ 1, r^k|∂_v^kψ| ≤ C(v^{−3+ε}+rv^{−3}) for r ≤ δv, and ≤ Cr^{−2} for r ≥ δv. For k = 1 this is (5.1), (5.3). For k ≥ 2, ∂_u(∂_v^kψ) = ∂_v^{k−1}(2νκϖr^{−3}ψ), and each ∂_v on the coefficient gains r^{−1} (∂_vν = O(r^{−2}), ∂_vϖ = θ²/2κ, and ∂_v^ilog κ = O(r^{−i−1}) from the u-integral of ζ²/(r|ν|)). Integrate at fixed v from the initial cone, where φ = 0. The last term is ≤ ∫r^{−2−k}|ψ|du′. On r ≥ δv it is ≤ Cr^{−2−k}. For r ≤ δv add ∫_r^{δv}r′^{−2−k}(v^{−3+ε}+r′v^{−3})dr′ ≤ C(r^{−1−k}v^{−3+ε}+r^{−k}v^{−3}), and v^{−2−k}r^k ≤ Crv^{−3}. The other terms are smaller by induction. For r ≤ R, integrate in r from R at fixed v (bounded length, Gronwall).

**(v) Expansion at 𝓘⁺.** Let Z = r²λ^{−1}∂_v = −∂_ρ at fixed u, y_k = Z^kψ. Then
- (5.5) ∂_uy₁ = (2ν/r)(1−ϖ/(r(1−μ)))y₁+2νϖ(r(1−μ))^{−1}ψ,

and, applying Z (Zρ = −1), ∂_uy_k = O(ρ)y_k+O(1)(|y_{k−1}|+…+|y₀|), for k = 1 with ρ|y₀|. The coefficients contain Z^jϖ and Z^jγ̂, which are products of y_i by Zϖ = r²θ²/(2κλ), Z log γ̂ = ρ(rθ)²λ^{−2}, rθ = ρλy₁−λψ, so they are bounded by u^{j−5+ε} and smaller. At fixed v and r ≥ δv, ∫ρdu ≤ C, and φ = 0 initially. So by Gronwall |y₀| ≤ Cu^{−2}, |y₁| ≤ Cu^{−1}, |y₂| ≤ C, |y_k| ≤ Cu^{k−2}. ∂_u-derivatives follow from the equations. For bounded u the same argument gives smoothness in ρ.

**(vi) The metric.** For r ≥ R use (t\*,r), dt\* = 2du: ḡ = −γ̂²(1−2ϖ/r)dt\*²−2γ̂dt\*dr+r²ω̸, γ̂ = −ν/(1−μ), ∂_vlog γ̂ = θ²/(rλ), γ̂ → 1 at 𝓘⁺. So 1−γ̂ = ∫_v^∞ = O(u^{−4+2ε}r^{−2}) for r ≥ δv, O(v^{−6+3ε}) in all of r ≥ R. ϖ(u,∞)−M_f = ∫_u^∞ζ²/(2|ν|)(1−μ)du ≤ Cu^{−5+2ε}, and ϖ(u,∞)−ϖ(u,v) = ∫θ²/(2κ)dv ≤ Cu^{−5+2ε}. For r ≤ 2R use (v̂,r), dv̂ = 2κ|_{r=R}dv: ḡ = −κ̂²(1−2ϖ/r)dv̂²+2κ̂dv̂dr+r²ω̸, κ̂ = exp∫_R^rr′^{−1}(ζ/ν)²dr′ = 1+O(T^{−6+2ε}). On R ≤ r ≤ 2R one has γ̂dt\* = κ̂dv̂−2(1−μ)^{−1}dr. So v̂−t\*−2r_\*(r;M_f) is constant up to O(T^{−5+ε′}) on the slab, whose length is bounded, and the two coordinate systems are glued with an error of this size. **Since only a slab is considered, no normalization of v̂ for all times is needed.** Derivatives: (i)–(v). ∎

**5.2 Norm of the slab data.** For γ > 1 let N_γ(φ) be the norm in which φ has at 𝓘⁺ an expansion Σ_{z<γ}c_zρ^z and a remainder of order γ (all derivatives up to a fixed number). On S_T:
- (5.6) N_γ(φ̄) ≤ CT^{γ−3+ε′}, 1 < γ ≤ 3+ε_𝓘; metric: ‖ḡ−g_{b₀}‖ ≤ CT^{−3+ε_𝓘+ε′} in the norm of (⟨(2,0)⟩₀,3+ε_𝓘).

*Proof.* For r ≥ T use Taylor's formula in ρ and Lemma 5.1.3: |c_j| ≤ T^{j−3}, remainder after ρ³ ≤ Tρ⁴ ≤ T^{ε_𝓘}ρ^{3+ε_𝓘}. For r ≤ T each term c_jρ^j and φ̄ itself are ≤ T^{γ−3+ε′}ρ^γ (Lemma 5.1.2). The metric has the coefficients T^{−5+ε′}, T^{−4+ε′}, T^{−3+ε′} of ρ, ρ², ρ³, and the remainder is estimated in the same way. ∎ The same bounds hold for φ̄∘φ_{−s} and φ_{−s}\*(ḡ−g_{b₀}) and their s-derivatives, uniformly for |s| ≤ s₁, since for bounded τ the map φ_{−s} is ρ ↦ aρ plus powers of τρ.

**5.3 Rates needed and available**

| quantity | needed for smallness on the slab | available | margin |
|---|---|---|---|
| metric, remainder order 3+ε_𝓘 | T^{−c}, c > 0 | T^{−3+ε_𝓘+ε′} | almost 3 |
| φ, orders γ < 3 | T^{−c} | T^{γ−3+ε′} | 3−γ |
| **φ, remainder order 3+ε_𝓘** | T^{−c} | **T^{+ε_𝓘+ε′}** | **fails, by ε_𝓘+ε′** |
| φ·φ, as it enters the metric equation (order 4+ε_𝓘) | T^{−c} | T^{−2+ε_𝓘+2ε′} | almost 2 |

The failure is real: φ ~ T^{−3}Φ(r/T) has the r^{−4} coefficient ~T. For Section 6 a rate |φ| ~ T^{−β₁} with β₁ > 5/2+ε_𝓘 is sufficient; DR gives β₁ = 3−ε′.

---

## 6. Large remainder norm of φ, and uniformity (N)

H1 has no T. So (N) reduces to Sections 1, 4, 5 of V2, where φ was assumed small in the norm with remainder order 3+ε_𝓘.

**Weighted norm.** Fix β ∈ (3/2,z\*), κ, η₀ as in V2 (1.12), and γ₋ with β < γ₋ < z\*. (z\* = min(2,min Re 𝓔₀).) Let Γ ⊂ [γ₋,3+ε_𝓘] be a finite set that contains both end points, avoids Re 𝓔^φ, and is fine enough that each gap contains at most one real part of an exponent and has length ≤ s₀ (small). Let
- (6.1) a(γ) = ½−(γ−γ₋)/(3+ε_𝓘−γ₋), so a(γ₋) = ½, a(3+ε_𝓘) = −½.

Y_T is the space Y of V2 (1.13) with the norm max_{γ∈Γ}T^{a(γ)}‖φ‖_{Y,γ}, where ‖·‖_{Y,γ} is the norm of V2 with remainder order γ in place of 3+ε_𝓘. Z_T is defined in the same way, with remainder order γ+1 at 𝓘⁺. Metric spaces are not changed.

**Lemma 6.1 [PROVED].** *With constants independent of T:*
1. *(slab)* ‖χ₋φ̄∘φ_{−s}‖_{Y_T} ≤ Cλ, λ := T^{−1/2+ε_𝓘+ε′};
2. *(products)* ‖dφ⊗_sdψ‖_𝓕 ≤ C‖φ‖_{Y_T}‖ψ‖_{Y_T}*, and the same with the weaker orders of V2, Lemma 1.5.4;*
3. *(coupling)* ‖(D_g□)(u)φ‖_{Z_T} ≤ C‖u‖‖φ‖_{Y_T}*, with the orders of V2, Lemma 1.5.3;*
4. *(scalar equation)* *V2, Lemmas 4.1, 4.2, and Proposition 4.3 hold as bounded maps Z_T → Y_T.*

*Proof.*
1. (5.6): the exponent γ−3+ε′+a(γ) is linear in γ. At the ends it is γ₋−5/2+ε′ < −½+ε′ and ε_𝓘−½+ε′ (`check.py` 4).
2. Only 𝓘⁺ needs a proof: at ι⁺ and 𝓚⁺ the orders are those of V2 in each norm. Let e = 4+ε_𝓘 be the required order in the (11) component. Write ∂₁φ∂₁ψ and expand φ first: c_zρ^z times ψ, then ψ up to order ≥ e−z. |c_z| ≤ CN_γ(φ) for each γ ∈ Γ, γ > z. The remainder of φ of order 3+ε_𝓘 is multiplied by ψ = O(ρ)N_{γ₋}(ψ). So the product is bounded by the sum of N_γ(φ)N_{γ′}(ψ) with γ+γ′ ≤ e+s, s ≤ 2s₀, where exponents below γ₋ are controlled by γ₋. For these pairs a(γ)+a(γ′) ≥ 0: if both exceed γ₋ the sum is 1−(γ+γ′−2γ₋)/(3+ε_𝓘−γ₋), which is ≥ 0 if and only if γ₋ ≥ γ+γ′−3−ε_𝓘, and this holds since γ₋ > 3/2 > 1+s. If one is γ₋, then a(γ₋) = ½ ≥ |a|. In all other components the required sum of orders is smaller by 1 (one more derivative ∂₀ or r^{−1}∂_a, or a Christoffel symbol).
3. u₀₀ and the other components have exponents ≥ 1 and remainder order 3+ε_𝓘, without weights. For the order γ+1 in the source, φ enters with order ≤ γ (V2, proof of Lemma 1.5.3), and a is non-increasing. The remainder of u is multiplied by φ = O(ρ)N_{γ₋}, a(γ₋) = max a.
4. Apply the proofs of V2 for each γ ∈ Γ separately. The solution is unique, so all bounds are for the same function. The only place where the order at 𝓘⁺ enters is the condition of H2, Proposition 13.9: (order of the source) ≥ (β′+2)−min(β_𝓚,1−ε). With order γ+1 and the values (β′,β_𝓚) used in V2, Proposition 4.3, namely (min(β,5/4),½+½ε_𝓚), (β,κ−3/2) and (β, close to β), it follows from γ ≥ γ₋ > β and small ε, η₀, ε_𝓚. (H2 states the case without expansion in its Remark on linear scalar waves, label `RmkDpLinear`: 1 < β_𝓚 < β₊ < β_𝓘 < 2 is sufficient. γ₋ ∈ (β,2) is in this range.) The set Γ is finite, so the constants are uniform. The perturbation term (□_g−□_{g_b})ψ is estimated as in item 3. ∎

**Lemma 6.2 [PROVED].** *Lemmas 5.1, 5.2, and Theorem 5.3 of V2 hold with Y_T, Z_T, for ‖U‖ and ‖φ‖_{Y_T} ≤ ε₁, with ε₁ and all tame constants independent of T, for P^♯ from (3.2).*
*Proof.* I go through the places where φ is used.
1. *Admissibility (H2, Definition 5.18).* It needs the coupling coefficients small in norms with *low* order at 𝓘⁺ (restriction to 𝓘⁺, plus a remainder of positive order), order > 0 at ι⁺, and order > 2 at 𝓚⁺. These norms are controlled by N_{γ₋}(φ) ≤ T^{−1/2}‖φ‖_{Y_T}.
2. *Orders at 𝓘⁺ of the coupled solution (V2, Lemma 5.1, item 4).* The components (00), (0a), trace, (01), (1a), trace-free do not contain φ in their leading equations. Then ψ is obtained with the source ½(D_g□)(u)φ: Lemma 6.1.3 and 6.1.4. Then the (11) component contains ∂₁φ∂₁ψ: Lemma 6.1.2. The errors of higher order are products of the types in Lemma 6.1.
3. *G = 4dφ⊗_sdψ+4dφ̃⊗_sdφ^{e}′.* ‖G‖ ≤ C‖φ‖_{Y_T}(‖ψ‖_{Y_T}+|p′|) ≤ C‖φ‖_{Y_T}(‖f‖+‖f_φ‖_{Z_T}+|p′|), by Lemma 6.1.2–4. So the parts of G that are linear in the finite-dimensional parameters are small, and the two fixed point arguments (V2, Lemma 5.2 and Theorem 5.3, item 1) hold without change.
4. *Tame estimates.* Each product estimate has a tame form, with the T-weights as constants. ∎

---

## 7. Proof of Theorem C′

1. *Normal form of x₀.* By Birkhoff's theorem x₀ is a slice in a Schwarzschild metric of mass M_i outside a compact set. Change the slice near infinity to the static one. This does not change the development near the relevant region. (If x₀ is not static near infinity, 𝒳 is understood relative to such a slice.) M_i > 0, since a trapped surface forms.
2. *Choice of T.* Lemma 5.1, (5.6), and Lemma 6.1.1 give for x₀, on S_T, a metric perturbation of size CT^{−3+ε_𝓘+ε′} and λ = T^{−1/2+ε_𝓘+ε′}. Fix T so large that these are below the thresholds of H1 and Lemma 6.2 with a margin. **T depends on x₀ only.**
3. *Early solution of x.* Theorem 4.1 gives (g_s,φ_s), |s| ≤ s₁, with errors C_Tε. Put h^e_s = φ_{−s}\*(ḡ−g_{b₀})+k_s, φ^e_s = φ_s. For ε < ε_T these are still below the thresholds (for fixed T the norms with and without T-weights are equivalent). Lemma 3.3 gives (3.3). So Lemma 3.2 applies.
4. *Nash–Moser.* The map 𝒫 of V2 (1.7), with P^♯ from (3.2), from a neighborhood of 0 in 𝔇^∞×Y_T^∞ to 𝓕^∞×Z_T^∞. Mapping property: V2, Theorem A step 2(a), Lemma 3.2.2, Lemma 6.1. Starting error 𝒫(0,0): support in {𝔱\* ≥ 7/4} and in supp χ₋, size C(T^{−3+ε_𝓘+ε′}+λ). Right inverse: Lemma 6.2. Smoothing on Y_T: use convolution along b-vector fields that near 𝓘⁺ include ρ∂_ρ. Such operators act on ρ^z(log ρ)^j within the same finite-dimensional space, so they are bounded in every norm N_γ separately, with the usual bounds. Supports: as in V2, step 2(e). All constants are independent of T. So for the T fixed in step 2 there is a solution (U,φ̃), and h = 0, φ̃ = 0 near 𝔱\* = 1.
5. *Einstein equations.* Lemma 3.2.4. The solution agrees near 𝔱\* = 1 with (g_s,φ_s), s = the boost component of U. By Theorem 4.1 this is a region of the development of x. By uniqueness of the maximal development, the solution for 𝔱\* ≥ 1 belongs to it.
6. *Conclusions 1–3.* As in V2, Theorem A, items 2–5, and Theorem B, steps 4–7. For completeness of null infinity one needs in addition nothing at early times: ingoing null geodesics that start at late retarded time from r₁ → ∞ have affine length ≥ r₁/8, and this is Christodoulou's condition for the cone τ = const, with the same null infinity; for geodesics that start earlier, the region of bounded t\* only adds length, by the bounds of Theorem 4.1. Trapped spheres: near r = M_f in S_T. Incompleteness: Penrose's theorem, Σ₀ noncompact.
7. *No trapped surface at the start.* Suppose that x_n → x₀ contain closed trapped surfaces in Σ₀. For large r the spheres r = const are barriers, uniformly for x near x₀. So the boundaries of the trapped regions are marginally outer trapped surfaces in a fixed compact set, with uniform curvature and area bounds (Andersson–Metzger; cited from memory, not read today). A subsequence converges to a closed marginally outer trapped surface in x₀. This contradicts the hypothesis. The limit is only marginal, so the hypothesis cannot be weakened by this argument to "no trapped surface". ∎

---

## 8. The main gap: what must be true, and what follows

**What had to be true for (G).** The late solution must have coordinates in which (i) its difference from g_{b₀} has the componentwise orders ⟨𝓔^C⟩ at 𝓘⁺, for every small boost; and (ii) its gauge 1-form decays one order faster in the components 0 and a. (i) is a statement on radiation: an r^{−1} part is allowed only in the (11) and trace-free components. For spherical solutions it holds exactly in Bondi coordinates: a change of the Bondi mass is an r^{−1} term in the (11) component only (`check.py` 1, 2b). So the loss of a *large* mass by radiation is compatible with the class. (ii) follows from (3.5).

**What follows from Theorem C′.**
1. In 𝒳 the set of data with the conclusion of weak cosmic censorship contains a neighborhood of every smooth spherical datum with compactly supported φ that forms a trapped surface.
2. With Christodoulou's theorem (generic spherical data disperse completely or form a trapped surface; stated for his classes of data) and the known stability of dispersing spherical solutions (Luk–Oh, WCC_NEAR.md, Theorem 2; other function spaces), a possible open set of naked singularities near spherical data can only accumulate at the exceptional set of Christodoulou. This is a consequence for smooth compactly supported data; I did not match the function spaces.
3. It gives no information on data near the threshold, since T is expected to tend to ∞ and the radius of 𝒰 to 0 there (not proved).
4. It is not a proof of weak cosmic censorship.

---

## 9. Evidence level of each step

| step | level |
|---|---|
| Lemma 3.2, 3.3 (gauge source) | proved here in full; the frame orders of C and Υ₀ also by computer algebra |
| Theorem 4.1 (bounded retarded time) | proved here, given H1 Section 5 and V2 Section 3. Step 6 (nonlinear iteration, dependence on s) refers to the scheme of H1 and is not repeated |
| Lemma 5.1 (slab) | proved here, given DR and the extension principle in the trapped region. DR's theorems were read in TeX; their proofs were not checked |
| Lemmas 6.1, 6.2 | proved here, given V2 Sections 4, 5 |
| Theorem C′ | proved, given H1, H2, DR |
| numerical evidence | none used |

**Corrections to V2, Section 8.** (a) The unnecessary step is not the translation in time but the demand that φ be small in the norm with remainder order 3+ε_𝓘. Both routes are possible; with the translation (N) disappears. (b) (G) is not an initial value problem. (c) (D) is needed on one slab only.

## 10. What a referee should check first
1. **2.4 and Lemma 3.2.3:** that H1 uses the equation of the early family only through the vanishing of P for 𝔱\* ≤ 7/4. I checked all occurrences of the family in H1's TeX (Sections 11.3, 11.7, 12.2, 13.1), not the estimates.
2. **Lemma 3.3, items 3–5**, for s ≠ 0.
3. **Theorem 4.1, step 4 (e):** order of the constants N, R₁, and that r < R₁ is a compact region of the development of x₀ for each R₁.
4. **Lemma 6.1.4:** the condition of H2, Proposition 13.9 with the lower order γ₋+1 at 𝓘⁺. I read this condition and H2's Remark `RmkDpLinear` in TeX; both agree with the use here.
5. **Lemma 6.2.2:** that no equation of the block (00)…(trace-free) contains φ linearly at leading order (V2 (1.14)).
6. **Lemma 5.1 (ii):** bounds inside the horizon down to r = M_f.
7. The class of data of DR (compact support of φ on a complete one-ended slice).

## 11. Open items, in order of weight
1. H1 and H2 are unrefereed; H1 needs the repair of V2, 1.3.
2. An independent review of this file.
3. Round data with φ not compactly supported. The method needs |φ| ~ T^{−β₁}, β₁ > 5/2+ε_𝓘. DR's class |φ+θ/λ| ≤ Cr^{−ω} with ω > 5/2+ε_𝓘 gives this rate, but Lemma 5.1 (v) needs in addition an expansion of the data. Not done.
4. Data without expansion at infinity: the obstruction of H1.
5. A neighborhood with a size that is uniform up to the threshold.

**First unproved statement.** Among (G), (F), (D), (N): none remains, given the cited papers. The first statement in the chain that is not established independently is H1, Corollary 11.69 and Theorem 12.8 for the repaired operator (V2, 1.3), that is, the vacuum theorem itself.
