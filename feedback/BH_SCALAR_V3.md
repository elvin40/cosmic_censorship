# Einstein–massless scalar field with Λ > 0: stability, spherical collapse, and an open set of data without symmetry (version 3, 2026-12-30)

This version replaces BH_SCALAR_V2.md and answers REVIEW_BH_SCALAR_V2_ASTRA.md (called "the report" below; item numbers refer to it). It is self-contained apart from the cited theorems, which are listed with their exact use in Section 7. It was written in one session by one author. **No second reader has checked the new proofs in Sections 1.4, 1.6, 3.3, 4, and 5.4.**

Computer checks: `bh_scalar_v3/check_v3.py`, log `check_v3.log` (all identities marked [S] below; under one second). No numerical result is used in a proof.

**Evidence levels.**
- *Proved*: a full argument is written here. It may use results listed in Section 7 as cited theorems; these are named in brackets.
- *Conditional on X*: the argument is complete only if the named statement X holds.
- *Not resolved*: no complete argument is given.

## 0. Status table

| report item | what was done | status |
|---|---|---|
| 1.2, 6.16: signature, M > 0, identification of data with the Hintz–Vasy data map | 1.1 | proved |
| 1.6, 6.14: the literal high-norm Lipschitz condition (5.32) of Hintz–Vasy is too strong | condition replaced by the ordinary tame difference estimate; all uses of (5.32) in their Section 5.2 reviewed (1.4) | proved [Hintz–Vasy Theorem 5.14] |
| 1.7: scalar resonances, regular singular points, logarithm | written out (1.5) | proved |
| 1.9, 6.15: smallness in the Nash–Moser argument uniform in the data | fixed map, variable right side; full induction with exponents (1.6) | proved |
| 1.11: massive field | constants may depend on the mass (1.7) | proved |
| 2.1–2.3, 6.19: Theorem 2 | both parts of the gravitational assumption quoted; zero-frequency case of the shift added; statement about human experts removed | conditional on Assumption 1.2 of Hintz–Petersen–Vasy |
| 3.2: smoothing of the exterior mean curvature function | k_T is approximated everywhere (3.1) | proved |
| 3.3.7: trace-free tensors for a varying metric | projection chart (3.2, step 7) | proved |
| 3.3.9, 6.12: Theorem 3(b), parametrization is onto | exterior residual modified as proposed (3.2, step 3) | proved |
| 3.4, 6.13: Theorem 3(c), global assertion | proof with the spacetime Killing transport equation (3.3) | proved |
| 3.4, 6.13: Theorem 3(c), assertion on arbitrarily small open sets | proved by real analyticity on a subannulus. The statement is restricted to a neighborhood of a subannulus | proved [analytic regularity of elliptic systems, Cauchy–Kovalevskaya] |
| 4.5, 6.18: extension principle and the artificial boundary of the ball | full proof written for this system, with the condition V′ < v_K (4.3) | proved |
| 4.6, 6.5: false volume bound | withdrawn. Signed identity on full rectangles (4.4) and Lemma 4.8 | proved |
| 4.7.3–4.7.10, 6.6: geometry of the horizon rectangle | new argument without a first-zero argument (Lemmas 4.3–4.6) | proved |
| 4.7.11, 6.7: which horizons | defined as the two boundary components of the past of the complete timelike curve r = r₀ (Theorem 4, Lemmas 4.4–4.6, 4.10) | proved |
| 4.8.1: constants in the bound of ζ, backward geometry | Lemma 4.7 | proved |
| 4.8.2: infinite normalized time | Lemma 4.8 | proved |
| 4.8.3, 4.8.4: limits, affine completeness | Lemmas 4.9, 4.10 | proved |
| 4.9.4, 4.9.6: limsup, asymmetry of the two sides | Proposition 4.11 | proved |
| 4.10, 6.1, 6.2: collars beyond both horizons | bootstrap with integrating factor, continuation, and exponential transverse growth (Proposition 4.12). The width depends only on Λ, M₀, and the final mass M | proved |
| 4.11, 6.3: higher derivatives | radial induction, commutator algebra on the overlap, induction in time with moving endpoint (Proposition 4.13) | proved |
| 4.11.4: the two lapses in the two charts | κ only in the inner chart, γ only in the outer chart | statement corrected |
| 4.12, 6.4: the limit of φ | conserved current on an L-shaped characteristic region (Proposition 4.14) | proved |
| 4.13, 6.8: time drift between the charts | one global map with û(σ) as reparametrization (4.11) | proved |
| 4.14, 6.20: numerical interpretation | "a plausible explanation"; not used | corrected |
| 4.15: weaker exterior condition | **the exact exterior is not needed in Theorem 4.** Replaced by max_K ϖ < 1/(3√Λ); the condition on r_K is kept | proved |
| 5.1: restricted meaning of the black hole region | r_c = r₀ fixed; restrictions listed (5.1) | corrected |
| 5.2: Cauchy stability to the late slice | compactness, gauge, regularity, constant written (5.2) | proved [Cauchy stability] |
| 5.3: trapped band, no return | 5.2, step 2 | proved |
| 5.4, 6.10: initial ball | extra hypothesis kept in every statement; chronological relation used | proved |
| 5.8, 6.11: neighborhoods near the threshold | old claim withdrawn; distance statement (5.3) | corrected, proved |
| 5.9, 6.9: data far from trapped | Costa's theorem quoted verbatim; construction of the ball (Proposition 5.2) | proved [Costa 2005.03434, Theorem 1] |
| 5.10, 6.17: glued example | no longer used, because Proposition 5.2 gives examples. The repaired version is stated in 5.5 | conditional on the backward strip construction for the glued solution |
| Λ = 0 list (Section 8 of version 2) | removed; it is a separate problem and nothing here applies to it | not resolved, not claimed |

**Results in one paragraph.** Theorem 1 (stability near slowly rotating Kerr–de Sitter), Theorem 3 (constrained data), Theorem 4 (every spherical solution in an explicit class that forms a trapped sphere converges in all derivatives to a subextremal Schwarzschild–de Sitter black hole, with one limit of φ), Theorem 5 (open set without symmetry), and Proposition 5.2 (examples with arbitrarily small initial mass ratio) are proved, given the cited theorems. Theorem 2 is conditional. No priority is claimed for any of them.

**System.** Ric(g) = Λg+2dφ⊗dφ, □_gφ = 0, signature (−,+,+,+), Λ > 0. Put r₀ := Λ^{−1/2} and F_M(r) := 1−2M/r−Λr²/3. For **M > 0 and 9ΛM² < 1**, F_M has exactly two positive zeros r₋(M) < r₀ < r₊(M), and F_M > 0 exactly between them, since F_M(r₀) = 2/3−2M√Λ > 0. r₋ increases and r₊ decreases in M. At a zero, F_M′(r) = (1−Λr²)/r [S], so F_M′(r₋) > 0 > F_M′(r₊).

---

# 1. Theorem 1: stability near slowly rotating Kerr–de Sitter

HV = Hintz–Vasy, arXiv 1606.04014. Y = [r₋−ε_M, r₊+ε_M]×S² with ε_M > 0 small, Ω° = [0,∞)_{t\*}×Y, Σ₀ = {t\* = 0}. H̄_b^{s,α} = functions equal to e^{−αt\*} times a function with s derivatives in (t\*,x) in L². (h_{b₀},k_{b₀}) = data induced on Σ₀ by the Schwarzschild–de Sitter metric g_{b₀} of mass M. D^{s,α} = H̄_b^{s,α}(Ω)⊕H̄^{s+1}(Σ₀)⊕H̄^s(Σ₀) (HV, Definition 5.6).

**Theorem 1 [proved, given the theorems of HV listed in Section 7].** *Let Λ > 0, M > 0, 9ΛM² < 1. There are ε, α > 0 such that for every c₀ ∈ ℝ the following holds. Let (h,k,φ₀,φ₁) be smooth on Σ₀, satisfy the Einstein–scalar constraints (2.1), (2.2), and*
*‖h−h_{b₀}‖_{H²¹}+‖k−k_{b₀}‖_{H²⁰}+‖φ₀−c₀‖_{H²¹}+‖φ₁‖_{H²⁰} < ε.*
*Then there are Kerr–de Sitter parameters b near b₀, a constant c, and (g̃,φ̃) ∈ H̄_b^{∞,α} such that g = g_{b₀,b}+g̃, φ = c+φ̃ solve the system on Ω° with these data. Here g_{b₀,b} = g_{b₀} for t\* ≤ 1 and = g_b for t\* ≥ 2. In particular g−g_b and φ−c are O(e^{−αt\*}) with all derivatives. ε does not depend on c₀.*

No symmetry is assumed. This is the uncharged case of a remark of Hintz (1612.04489, Remark 1.2, read): "Using the techniques developed in this paper, one can couple a massless neutral scalar field into the Einstein–Maxwell system and prove the global non-linear stability of the slowly rotating KNdS family with constant scalar field." Theorem 1 is a written proof of that remark for zero charge.

## 1.1 Conventions
HV use signature (+,−,−,−). Let g_HV = −g. The Levi-Civita connection and the covariant Ricci tensor do not change, so the system becomes
- (1.1) Ric(g_HV)+Λg_HV = 2dφ⊗dφ, □φ = 0.

The induced metric changes sign: h_HV = −h. HV define the second fundamental form by k_HV(X,Y) = g_HV(∇_XY,N) (their (3.39)). With the same future unit normal N, k_HV(X,Y) = −g(∇_XY,N) = g(∇_XN,Y) = k(X,Y) for k = ½𝓛_Nh. So the data (h,k) of Section 2 enter the HV data map i_{b₀} (HV, Proposition 3.10) as (−h,k). All norms are unchanged. **In the rest of Section 1, g is the HV metric**, □_g = −∇^μ∇_μ, G_gr = r−½(tr_gr)g, (δ_gr)_μ = −∇^νr_{μν}, δ_g\* = symmetric gradient, Υ(g) = the HV gauge 1-form, δ̃\* = the HV modification of δ\* (constraint damping).

## 1.2 Gauge-fixed system and constraint propagation
Unknowns: g = g_{b₀,b}+g̃, φ = c+φ̃. Equations:
- (1.2) Ric(g)+Λg−2dφ̃⊗dφ̃−δ̃\*(Υ(g)−Υ(g_{b₀,b})−θ) = 0,
- (1.3) ½□_gφ̃ = 0.

θ lies in the HV finite-dimensional space of compactly supported gauge modifications.

**Lemma 1.1.** *On a solution of (1.2), (1.3), η := Υ(g)−Υ(g_{b₀,b})−θ satisfies δ_gG_gδ̃\*η = 0. If the data satisfy the constraints and are inserted by i_{b₀}, then η = 0, so (1.1) holds.*

*Proof.* G_g(2dφ⊗dφ) = 2dφ⊗dφ−|dφ|²g, and δ_g of it is 2(□_gφ)dφ, because the Hessian terms cancel. This vanishes by (1.3). δ_gG_gRic(g) = 0 (Bianchi) and δ_gg = 0. Apply δ_gG_g to (1.2). By HV Proposition 3.10, i_{b₀} gives η = 0 on Σ₀ and does not use the constraints. Apply G_g to (1.2) and contract with the normal N: the constraints give (G_gδ̃\*η)(N,·) = 0 on Σ₀. Tangential derivatives of η vanish there, so this equation gives the vanishing of the normal derivative (HV, proof of Theorem 11.2). Uniqueness for the linear wave equation δ_gG_gδ̃\*η = 0 gives η = 0. ∎

(The exponential stability of the modified constraint propagation operator, HV Theorem 4.2, is used separately, inside the linear theory of the tensor block.)

## 1.3 The linearized operator
The linearization of (1.2), (1.3) at (b,g̃,φ̃) in the direction (q,ψ) is
- (1.4) 𝓛(q,ψ) = ( L_{b,g̃}q−4dφ̃⊗_sdψ , ½□_gψ+½(D_g□)(q)φ̃ ), (D_g□)(q)φ̃ = q^{μν}∇_μ∂_νφ̃+(∇^μq_{μν}−½∂_ν tr q)∂^νφ̃,

with L_{b,g̃} the HV operator. It acts on sections of the stationary bundle E = S²T\*M⊕ℝ.

**Lemma 1.2.** *The stationary part of 2𝓛 at g̃ = 0, φ̃ = 0 is 2L_b⊕□_{g_b}. It satisfies the hypotheses of HV Section 5.1 with β̂ ≥ 0. The remaining part of 2𝓛 has coefficients in H̄_b^{s,α} if (g̃,φ̃) ∈ H̄_b^{s+2,α}.*

*Proof.* The off-diagonal terms have order at most one in (q,ψ), so the principal symbol is G⊗Id. They vanish at φ̃ = 0. At the radial points of the horizons HV have β̂ ≥ 0 for the tensor block (their Section 9.2) and β̂ = 0 for the scalar wave operator; for the direct sum one takes the minimum. At the trapped set, take the conjugating operator Q of HV on the tensor block and 1 on the scalar block, whose skew-adjoint part is zero. The new coefficients are dφ̃, ∂²φ̃, and products of smooth functions of g with ∂g·∂φ̃; H̄_b^{s,α} is an algebra for s > 2, and α > 0. ∎

## 1.4 The coefficient condition of the linear theorem
HV Theorem 5.14 (read) concerns operators L_w+L̃_{w,w̃}, w in a finite-dimensional ball around w₀, w̃ in the set W̃^s = {‖w̃‖_{H̄_b^{14,α}} < ε}∩H̄_b^{s,α}, s ≥ 14, with L̃_{w₀,0} = 0. It assumes (5.32): ‖L̃_{w₁,w̃₁}−L̃_{w₂,w̃₂}‖_s ≤ C_s(|w₁−w₂|+‖w̃₁−w̃₂‖_s), with C_s uniform on W̃^s. Nonlinear coefficient maps do not satisfy this for s > 14 (example of the report: u ↦ u²).

**Lemma 1.3.** *HV Theorem 5.14 and its estimates (5.36), (5.37) hold if (5.32) is replaced by*
- (1.5) *‖L̃₁−L̃₂‖_s ≤ C_s[ |w₁−w₂|+‖w̃₁−w̃₂‖_s+(‖w̃₁‖_s+‖w̃₂‖_s)(|w₁−w₂|+‖w̃₁−w̃₂‖₁₄) ].*

*Proof.* The condition enters HV Section 5.2 in three ways.
1. *Size of the coefficients in the tame estimates* (Propositions 5.16 and 5.19, and (5.37)). Only the case (w₂,w̃₂) = (w₀,0) is used: ‖L̃_{w,w̃}‖_s ≤ C_s(|w−w₀|+‖w̃‖_s) for bounded low norm. (1.5) gives this.
2. *Continuity in the low norm*, s = 14 (the construction of the bases of the parameter space, and the perturbation of the surjectivity condition (5.33)). For s = 14 the norms ‖w̃_i‖₁₄ are bounded by ε, so (1.5) is a Lipschitz estimate.
3. *Continuity of the solution maps in H̄^{∞}* (end of the proofs of Proposition 5.16 and Theorem 5.14). There one needs L̃₁−L̃₂ → 0 in every fixed norm s as (w₁,w̃₁) → (w₂,w̃₂) in all norms. (1.5) gives this.

I read the proofs of Propositions 5.16 and 5.19, Lemma 5.20, and Theorem 5.14 for this purpose, and found no other use of (5.32). ∎

*Application.* The coefficients of 𝓛 are smooth functions of (g̃,∂g̃,∂²g̃,∂φ̃,∂²φ̃,b), linear in second derivatives. The product and composition estimates (HV Lemma 5.17) give (1.5) with w = b, w̃ = (g̃,φ̃), and an index shift by 2. This is the shift that HV use (their Remark 5.13).

## 1.5 Scalar resonances and the finite-dimensional modification
**Lemma 1.4.** *On Schwarzschild–de Sitter space the finite sums Σ_je^{−iσt\*}t\*^ju_j(x), u_j ∈ C^∞(Y), Im σ ≥ 0, in the kernel of □ are the constants.*

*Proof.* Use spherical harmonics of degree l and F = F_M, dr\* = dr/F.
1. *Behavior at the horizons.* At r = r₋, r₊ the radial equation has a regular singular point. In the coordinate t\*, which is smooth across the horizon, one exponent is 0, and the other is a nonzero multiple of iσ, or 0 with a logarithm if σ = 0. If the difference of exponents is an integer the second solution may contain a logarithm. A solution smooth across the horizon is determined on both sides by its Taylor series there; a nonzero solution has finite order of vanishing. Hence a smooth solution that vanishes on one side vanishes on the other side.
2. *Im σ > 0, no power of t\*.* In static time the mode is e^{−iσt}v(r) with −(Fr²v′)′+l(l+1)v = σ²(r²/F)v and v = O(e^{−Im σ|r\*|}) at both ends. Multiply by v̄ and integrate: ∫Fr²|v′|²+l(l+1)∫|v|² = σ²∫(r²/F)|v|². So v = 0, or σ² ≥ 0; the latter is impossible for Im σ > 0.
3. *σ real, nonzero.* Im(Fr²v′v̄) is constant. It equals σr₊²|v|² at r₊ and −σr₋²|v|² at r₋. So the leading coefficients vanish at both ends, and v = 0.
4. *σ = 0.* v is smooth on [r₋,r₊]; the logarithmic solution is excluded. Multiply (Fr²v′)′ = l(l+1)v by v̄ and integrate; the boundary terms vanish because F(r_±) = 0. So v′ = 0 and l = 0.
5. *Powers of t\*.* The leading coefficient is a mode. For σ ≠ 0 it vanishes. For σ = 0 it is a constant, and after differentiation in t\* it is enough to exclude Ct\*+f(r), C ≠ 0. The flux r²(Ff′+C g(dr,dt\*)) is independent of r. At r_± the first term vanishes, and g(dr,dt\*) has opposite signs and modulus 1. So (r₊²+r₋²)C = 0. ∎

(The same conclusion follows from Dyatlov 1010.5201, Theorem 1, read: solutions of □u = f decay exponentially modulo a constant Π₀f on a region beyond both horizons.)

**Modification.** HV use z_HV(b,g̃,(b′,b₁′,**c**)) with 4+4+N_Θ parameters. Add one real parameter c′ and set
- (1.6) z = ( z_HV, ½(D_g□)(χg_b′(b′))φ̃ ; Cauchy data (0,0) for q and (c′,0) for ψ ),

where χ is the cutoff in g_{b₀,b}. The second entry is the b-derivative of (1.3); its norm of order s+3 is bounded by |b′| times the norm of φ̃ of order s+5 and lower-order products, within the bound allowed in (5.37). HV Theorem 5.14 allows values in D^{s,α}, which contains Cauchy data.

**Lemma 1.5.** *(1.6) satisfies the surjectivity condition (5.33) at (b₀,0).*
*Proof.* At φ̃ = 0 the operator and z are block diagonal. For the tensor block see HV, proof of Theorem 11.2. For the scalar block take α so small that no resonance satisfies −α ≤ Im σ < 0. By Lemma 1.4 the space of dual resonant states with Im σ > −α is one-dimensional. The data (1,0) have the solution ψ = 1. If their pairing with the dual state were zero, HV Proposition 5.7 would give a decaying solution, a contradiction. ∎

**Consequence.** Let x = (b−b₀,b₁′,**c**,c,g̃,φ̃), with ‖x‖_s the norm in ℝ^n⊕H̄_b^{s,α}. Let P(x) be the left sides of (1.2), (1.3) together with (γ₀(g̃), γ₀(φ̃)+(c,0)), γ₀ = Cauchy data. P does not contain the initial data, and P(0) = 0. For smooth x with ‖x‖₁₆ ≤ δ there is a linear right inverse R(x) of DP(x) with
- (1.7) ‖R(x)d‖_s ≤ C_s( ‖d‖_{D^{s+3,α}}+(1+‖x‖_{s+6})‖d‖_{D^{13,α}} ), s ≥ 10.

## 1.6 Nonlinear iteration with a threshold that depends only on low norms
The equation is P(x) = f with f = (0,0; i_{b₀}(−h,k)−γ₀(g_{b₀}); (φ₀−c₀,φ₁′)), where φ₁′ = ∂_{t\*}φ is the combination of φ₁ and dφ₀ given by lapse and shift. ‖f‖_{D^{20,α}} ≤ Cε.

**Proposition 1.6.** *There is ε₀ > 0 such that for every f of this form in D^{∞,α} with ‖f‖₂₀ ≤ ε₀ there is x ∈ ∩_sH̄_b^{s,α} (plus parameters) with P(x) = f and ‖x‖₁₆ ≤ C‖f‖₂₀. ε₀ does not depend on higher norms of f.*

*Proof.* Let S_j be smoothing operators at frequency 2^j: ‖S_ju‖_s ≤ C2^{j(s−t)₊}‖u‖_t, ‖(1−S_j)u‖_s ≤ C2^{−j(t−s)}‖u‖_t for s ≤ t, and ‖(S_j−S_{j−1})u‖_s ≤ C2^{j(s−t)}‖u‖_t for all s,t. They act as the identity on parameters. Put x₀ = 0, E_{−1} = E_{−2} = 0, S_{−1} = 0, and
- h_j = R(S_jx_j)d_j, x_{j+1} = x_j+h_j, e_j = P(x_j+h_j)−P(x_j)−DP(S_jx_j)h_j, E_j = Σ_{k≤j}e_k,
- d_j = S_j(f−E_{j−1})−S_{j−1}(f−E_{j−2}).

Summing, P(x_{j+1}) = f−(1−S_j)(f−E_{j−1})+e_j. So P(x_j) → f if e_j → 0 and E_j converges.

Let p = 16.5, e := ‖f‖₂₀. *Claim:* ‖h_j‖_s ≤ Ke2^{j(s−p)} for 10 ≤ s ≤ 24. Assume it for indices below j. Then:
1. ‖x_j‖_s ≤ CKe2^{j(s−p)₊} for 10 ≤ s ≤ 24, s ≠ p. So ‖S_jx_j‖₁₆ ≤ CKe ≤ δ, and ‖S_jx_j‖_{s} ≤ C_sKe2^{j(s−p)₊} for all s ≥ 10. Also ‖(1−S_j)x_j‖_s ≤ CKe2^{j(s−p)} for s ≤ 24.
2. P is a second-order differential expression, so for bounded low norm its second derivative satisfies ‖P″(x)(a,b)‖_s ≤ C_s(‖a‖_{s+2}‖b‖₁₀+‖a‖₁₀‖b‖_{s+2}+(1+‖x‖_{s+2})‖a‖₁₀‖b‖₁₀). The trace parts of P are linear and do not enter e_j. With 1 and the claim, for k < j,
 ‖e_k‖_s ≤ C(Ke)²2^{k(s+12−2p)}, 8 ≤ s ≤ 22.
 (The term with ‖x_k‖_{s+2} is allowed since (s+2−p)₊ ≤ s−8.)
3. d_j = (S_j−S_{j−1})(f−E_{j−2})−S_je_{j−1}. Since 22+12−2p = 1 > 0, ‖E_{j−2}‖₂₂ ≤ C(Ke)²2^{j}. So for all s ≥ 10
 ‖d_j‖_{s+3} ≤ C[ e2^{j(s−17)}+(Ke)²2^{j(s+15−2p)} ], and ‖d_j‖₁₃ ≤ C[e2^{−7j}+(Ke)²2^{−8j}].
4. By (1.7), ‖h_j‖_s ≤ C(1+K²e)e[2^{j(s−17)}+2^{j(s−18)}+2^{j((s+6−p)₊−7)}]. Every exponent is at most s−p: the last one because (s+6−p)₊−7 ≤ s−p for s ≥ 10 and 16 < p ≤ 17 [checked in the script]. So ‖h_j‖_s ≤ C(1+K²e)e2^{j(s−p)}. Take K = 2C, then e small.

For j = 0, h₀ = R(0)S₀f satisfies the claim. So the claim holds for all j. Since p > 16, x_j converges in H̄_b^{16,α}, and P(x) = f.

*Smoothness.* Let f be smooth. Suppose ‖h_j‖_s ≤ C_s2^{j(s−p)} for some p > 16, first for 10 ≤ s ≤ 24. Repeat 1–4, with the f-term replaced by C_{s,n}2^{−nj} for every n and with constants that may depend on f. This gives ‖h_j‖_s ≤ C_s(2^{j(s+15−2p)}+2^{j((s+6−p)₊+25−2p)}) for all s ≥ 10, and the second exponent is at most the first. So the bound holds for all s ≥ 10 with p′ = 2p−15 > p. Starting from 16.5, the values are 18, 21, 27, …, → ∞. No smallness is used in this step. (In step 2 use high enough s, so that the sums over k grow geometrically.) So x ∈ H̄_b^{s,α} for all s. ∎

*End of the proof of Theorem 1.* Replace φ by φ−c₀. Proposition 1.6 gives a solution of (1.2), (1.3) with the prescribed data, Lemma 1.1 gives (1.1), and weighted Sobolev embedding gives the pointwise bounds. The linear theorem is stated over ℂ. The operators, the data, and z are real, so real parts may be taken. ∎

## 1.7 Two remarks
1. *Massive field.* For Ric+Λg = 2dφ⊗dφ−m²φ²g, □_gφ = m²φ, m > 0 fixed, the divergence of the trace-reversed matter term is 2(□_gφ−m²φ)dφ = 0. In Lemma 1.4 the term m²∫r²|v|² is added on the left, so there is no mode with Im σ ≥ 0. Theorem 1 holds with c = 0, without the parameter c′, and with ε, α, and the admissible rotation depending on m.
2. Theorem 1 does not claim smooth dependence of the solution on the data.

**Theorem 2 [conditional on Assumption 1.2 of Hintz–Petersen–Vasy, arXiv 2508.06620].** *Let b₀ be a subextremal Kerr–de Sitter parameter for which that assumption holds. Then the statement of Theorem 1 holds near b₀, with a sufficiently high Sobolev norm in place of H²¹×H²⁰.*

The assumption (read) has two parts, with T = ∂_{t\*}+c∂_{φ\*}: "(1) Let σ ∈ ℂ with Im(σ) ≥ 0 and σ ≠ 0, and suppose that u ∈ C^∞(M;S²T\*M) is such that (DRic_g−Λ)u = 0, (𝓛_T+iσ)u = 0. Then there exists a 1-form ω ∈ C^∞(M;T\*M) such that u = δ_g\*ω. (2) Let k ∈ ℕ₀ and suppose that u ∈ C^∞(M;S²T\*M) is such that (DRic_g−Λ)u = 0, (𝓛_T)^ku = 0. Then there exist a b′ ∈ T_b𝔅 and a 1-form ω […] such that u = g′(b′)+δ_g\*ω". Both parts are needed.

*Proof, given the assumption.* Repeat Section 1 with the abstract theorem of that paper, which is stated for bundles with finite-dimensional modifications, and with the coefficient condition (1.5). The scalar input is Hintz 2608.25868, Theorem 1.1 (read): "there do not exist […] nontrivial outgoing mode solutions e^{−iσt}u(r,θ,ϕ), u ≠ 0, at frequencies σ ∈ ℂ with Im σ ≥ 0, σ ≠ 0; and the space of generalized outgoing mode solutions at frequency 0 is spanned by the constant function 1." For azimuthal number m, passing from ∂_{t\*} to T changes σ by a real multiple of m. Im σ is unchanged. A mode with T-frequency 0 has a real ∂_{t\*}-frequency; it is excluded if that frequency is nonzero, and is constant (so m = 0) otherwise. Conversely the constant has frequency 0 for both. ∎

Theorem 2 is not used below.

# 2. Data on a ball

K = closed ball with smooth boundary. Data (h,k,φ₀,φ₁), k = ½𝓛_Nh, φ₁ = Nφ, τ = tr k. Constraints:
- (2.1) R_h−|k|²+τ²−2Λ = 2φ₁²+2|dφ₀|²,
- (2.2) div_hk−dτ = 2φ₁dφ₀.

For N ≥ 4, 𝒞^N(K) = set of (h,k,φ₀,φ₁) ∈ H^N×H^{N−1}×H^N×H^{N−1}(K), h Riemannian, that satisfy the constraints, with the norm topology. 𝒞^∞(K) = its smooth elements with the topology of N = 22. **"Open" always means open in 𝒞^∞(K) for the topology of H²²×H²¹×H²²×H²¹.** Higher derivatives of nearby data can be arbitrarily large. "Extension of the data" means a constrained extension to a larger initial surface; by finite speed of propagation it does not influence the future domain of dependence of K.

# 3. Existence of constrained data

## 3.1 Spherical data
**Lemma 3.1 [proved, S].** *Let r be the area radius, used as coordinate on K, and y(r) = N(r) = rk_T. The solutions of (2.1), (2.2) with regular center are given by three free even functions φ₀(r), φ₁(r), k_T(r):*
- *ϖ solves the linear equation ϖ′ = r²[½x²φ₀′²+½φ₁²−yφ₀′φ₁], x² := 1−2ϖ/r−Λr²/3+y², ϖ(0) = 0;*
- *h = x^{−2}dr²+r²dσ², k = k_sds²+k_Tr²dσ², ds = dr/x, k_s = k_T+rk_T′+rφ₁φ₀′.*

*The data are smooth on K if the three functions are smooth and even and x² > 0. They depend continuously on the three functions, from C^{N+2} to 𝒞^N(K).*

*Proof.* The script verifies both constraints. x² contains ϖ linearly, so the equation is linear in ϖ. ϖ is r³ times a smooth even function, and x²−1, k_s−k_T are r² times smooth even functions. So h, k are smooth at the center. ∎

With x > 0 the null derivatives of r are positive multiples of
- (3.1) r_v ∼ y+x, r_u ∼ y−x. So where F := 1−2ϖ/r−Λr²/3 > 0 we have x > |y|, and r_v > 0 > r_u for every choice of y.

*Smoothing.* Let x₀ be a spherical datum of finite regularity C^k, k ≥ N+3. Approximate all three functions, **including k_T on the exterior**, by smooth even functions; on an interval where φ₀ is constant and φ₁ = 0 keep these two properties. Then ϖ is constant there, and by Birkhoff's theorem the data are Schwarzschild–de Sitter there, with a slightly different mass.

## 3.2 Prescribed scalar field and other free data
**Theorem 3.** *Let x₁ = (h₁,k₁,φ₀¹,φ₁¹) ∈ 𝒞^∞(K), N ≥ 4.*
- *(a) [proved] For each smooth (φ₀,φ₁) close to (φ₀¹,φ₁¹) in H^N×H^{N−1}(K) there is (h,k) with (h,k,φ₀,φ₁) ∈ 𝒞^∞(K), and (h,k) → (h₁,k₁) in H^N×H^{N−1} as (φ₀,φ₁) → (φ₀¹,φ₁¹).*
- *(b) [proved] More generally there is a continuous map from free data ζ = (ĥ,Â,τ,φ₀,φ₁) on K near those of x₁ (ĥ a metric, Â a trace-free symmetric tensor for ĥ) into 𝒞^N(K), smooth free data give smooth constrained data, and every element of 𝒞^∞(K) near x₁ is in the image. Here Â is the trace-free seed; the trace-free part of the resulting k is u^{−2}(Â+LW), not Â.*
- *(c) [proved] Let x₁ be spherical. Assume that on an annulus A = {r_a < r < r_b} ⊂ K, on which r is a coordinate, φ₀¹ is constant, φ₁¹ = 0, and ϖ = M ≠ 0. Then every neighborhood of x₁ in 𝒞^∞(K) contains a datum with the following property. There are a subannulus A′ ⊂ A and a neighborhood 𝒰 of A′ in the development, such that no nonempty open subset of 𝒰 carries a nonzero Killing vector field. In particular the development has no nonzero Killing vector field.*

[Inputs: Fredholm theory on closed manifolds, the implicit function theorem, Aronszajn's unique continuation theorem for systems; for (c) also analytic regularity for elliptic systems and the Cauchy–Kovalevskaya theorem.]

*Proof of (a), (b).*
1. *Closed manifold.* Let K ⊂ N³ = S³. Extend the free data of x₁ (ĥ = h₁, Â = trace-free part of k₁, τ, φ₀¹, φ₁¹) smoothly to N³, and call the result ζ₁. The constraints need not hold outside K.
2. *Equations.* For functions u > 0 and vector fields W put h = u⁴ĥ, σ = Â+LW, k = u^{−2}σ+(τ/3)h, (LW)_{ij} = ∇_iW_j+∇_jW_i−(2/3)div W ĥ_{ij}. The constraints for (h,k,φ₀,φ₁) are 𝒫_ζ(u,W) = 0 with
 - (3.2) 𝒫¹ = −8Δu+R̂u−|σ|²u^{−7}+((2/3)τ²−2Λ−2φ₁²)u⁵−2|dφ₀|²_ĥu,
 - (3.3) 𝒫² = div_ĥσ−(2/3)u⁶dτ−2u⁶φ₁dφ₀.
 
 φ₀, φ₁ are the physical values.
3. *Residual.* Let 𝓔 be a bounded extension operator from K to N³, on all Sobolev spaces used, that preserves smoothness. Put
 - (3.4) f_ζ := 𝒫_ζ(1,0)−𝓔(𝒫_ζ(1,0)|_K).
 
 f_ζ vanishes on K, depends smoothly on ζ, and f_{ζ₁} = 𝒫_{ζ₁}(1,0).
4. *Linearization of 𝒫_{ζ₁} at (1,0).* 𝒜(u′,W′) = (−8Δu′+c₁u′−2⟨Â,LW′⟩, div LW′+u′θ), c₁ = R̂+7|Â|²+5((2/3)τ²−2Λ−2φ₁²)−2|dφ₀|², θ = −4dτ−12φ₁dφ₀. The principal part (−8Δ, div L) is elliptic; the coupling has lower order. Scaling the lower-order terms to those of (−8Δ+1, div L−1), which is invertible, shows that 𝒜: H^{s+2} → H^s has index 0. The cokernel is spanned by smooth (ν_i,X_i), i ≤ n, in the kernel of
 - (3.5) 𝒜\*(ν,X) = (−8Δν+c₁ν+⟨θ,X⟩, div LX+4div(νÂ)).
5. *Unique continuation.* Put p = ∇ν, q = div X. Since div LX = ΔX+(1/3)∇q+Ric·X: Δν = O(ν,X); Δp = O(ν,p,X,∇X); ΔX = O(∇q,X,ν,p); and, taking the divergence of the second equation, (4/3)Δq = O(X,∇X,ν,p,∇p), because div div(νÂ) contains second derivatives of ν only through ∇p. So the components of U = (ν,p,X,q) satisfy |ΔU| ≤ C(|U|+|∂U|) in local coordinates, with the same scalar principal part in every component. Aronszajn's theorem holds for such systems (Remark 3 of his 1957 paper, read: "Our main theorem can be immediately extended to systems (u₁,…) of m functions satisfying a system of m inequalities […] With an operator A (the same for each u_i)"; the formula is damaged in the scan). So U = 0 on N³ if U = 0 on a nonempty open set.
6. *Correction outside K.* By 5 the (ν_i,X_i) are linearly independent on N³∖K. So there are z₁,…,z_n ∈ C_c^∞(N³∖K) with det⟨(ν_i,X_i),z_j⟩ ≠ 0. Let Z be their span and V the L²-orthogonal complement of ker 𝒜. Then (w,z) ↦ 𝒜w−z is an isomorphism from (V∩H^{s+2})⊕Z to H^s, for each s ≥ 0.
7. *Implicit function theorem.* Let s = N−2 ≥ 2. Parametrize pairs (ĥ,Â) near (h₁,Â₁) by (ĥ,B), B trace-free for h₁, Â = the ĥ-trace-free part of B; this is a local isomorphism of Sobolev spaces. The map (ζ;u,W,z) ↦ 𝒫_ζ(u,W)−f_ζ−z is smooth into H^{N−2}, by the algebra property of H^{N−1}(N³), N−1 ≥ 3. Its derivative in (u,W,z) at (ζ₁;1,0,0) is the isomorphism of 6. So for ζ near ζ₁ there is a unique small (u−1,W,z) ∈ V⊕Z with 𝒫_ζ(u,W) = f_ζ+z, and it depends smoothly on ζ.
8. *On K*, f_ζ = z = 0, so the constraints hold. h ∈ H^N, k ∈ H^{N−1}, and both are close to x₁. For smooth ζ, elliptic regularity gives smooth (u,W).
9. *(a):* extend (φ₀,φ₁)−(φ₀¹,φ₁¹) to N³ by a bounded smoothness-preserving extension operator, and leave the other free data unchanged. *(b), image:* let x ∈ 𝒞^∞(K) be near x₁. Extend its own free data to N³, close to ζ₁. Then 𝒫_ζ(1,0)|_K = 0, so f_ζ = 𝒫_ζ(1,0), and (u,W,z) = (1,0,0) solves the equation. By uniqueness the map returns x. ∎

## 3.3 Proof of Theorem 3(c)
1. *Analytic base point on a subannulus.* Let A″ ⊂ A be a smaller annulus and y = rk_T for x₁. Choose a polynomial P(r) close to y in C^{N+2} on A″, and replace y by y+χ(P−y), χ a cutoff supported in A and equal to 1 on A″. ϖ = M on A does not change, because φ₀′ = φ₁ = 0 there. The new datum x₁′ is smooth, spherical, constrained, and close to x₁. On A″ we have x² = F_M+P², so h and k are real analytic there. Shrink A″ so that x² > 0 and F_M ≠ 0 on its closure.
2. *Perturbation.* Let 𝒴 be the restriction to S² of αx₁²+βx₂²+γx₃² with distinct α, β, γ. If Ω is an infinitesimal rotation and Ω𝒴 is constant, then Ω𝒴 = 0, since its mean over S² is zero; then Ω = 0, because the three axes are distinct. Let m(r) be one of the functions 1, r such that x(r)m(r) is not constant on A″. For small ε > 0 let χ₁ be a cutoff on K with χ₁ = 1 on A″, supported in A, and take
 φ₀^ε = φ₀¹+εχ₁𝒴, φ₁^ε = φ₁¹+εχ₁m.
 Part (a) at x₁′ gives constrained smooth data x^ε → x₁′ in 𝒞^N(K).
3. *Analyticity.* In A″ the free data ĥ, Â, τ, φ₀^ε, φ₁^ε are analytic, and f_ζ = z = 0. (3.2), (3.3) is an elliptic system with principal part (−8Δ, div L), analytic in all arguments. Its smooth solutions are analytic (Morrey 1958). So x^ε is analytic on A″. By the Cauchy–Kovalevskaya theorem for the reduced system in wave gauge, propagation of the gauge, and geometric uniqueness, the development of x^ε is an analytic Einstein–scalar solution, in an analytic atlas, on a neighborhood 𝒰 of a smaller closed annulus A′. Take 𝒰 diffeomorphic to A′×(−δ,δ). It is connected and simply connected.
4. *Extension of local Killing fields in 𝒰.* A Killing field Z corresponds to a parallel section (Z,∇Z) of T𝒰⊕Λ²T\*𝒰 for the connection given by ∇_aZ_b = ω_{ab}, ∇_aω_{bc} = R_{cba}{}^dZ_d (up to the sign convention for R). The connection is analytic. Let B ⊂ 𝒰 be a geodesically convex ball, and let a Killing field be given on an open subset B₀ of B. Take p ∈ B₀ and transport (Z,∇Z)(p) parallel along the geodesics from p. This gives an analytic section s on B. Its covariant derivative is analytic and vanishes near p, so it vanishes on B. So the Killing field extends to B, uniquely. Hence local Killing fields continue uniquely along all curves in 𝒰, and since 𝒰 is simply connected they extend to 𝒰.
5. *No Killing field on 𝒰 for small ε.* Suppose that for a sequence ε → 0 there is a nonzero Killing field Z_ε on 𝒰_ε. It preserves Ric, so 𝓛_Z(dφ⊗dφ) = 0. Where dφ ≠ 0 this gives d(Zφ) = 0. In the interior of {dφ = 0} it holds trivially, and by continuity it holds everywhere. So Z_ε(φ) is constant on 𝒰_ε. Fix p ∈ A′ and normalize |(Z_ε,∇Z_ε)(p)| = 1. The restriction of (Z_ε,∇Z_ε) to A′ solves a linear transport system along A′. Its coefficients involve the connection and curvature of the spacetime on A′, that is, by the Gauss–Codazzi equations and the field equations, at most two derivatives of h and one of (k,φ₀,φ₁). They converge uniformly, because H⁴ ⊂ C² and H³ ⊂ C¹ in dimension 3. So a subsequence of (Z_ε,∇Z_ε) converges uniformly on A′ to a nonzero solution for x₁′. This solution is the jet along A′ of a nonzero Killing field Z of Schwarzschild–de Sitter space of mass M.
6. *Killing fields of the limit.* The Weyl invariant proportional to M²/r⁶ is preserved, so Zr = 0. So Z is tangent to the surfaces {r = const}, whose metric is −F dt²+r²dσ², and it commutes with ∇r. Killing fields of such a product are a∂_t+Ω, and a and Ω do not depend on r because Z commutes with ∇r. So Z = a∂_t+Ω.
7. *Conclusion.* On A′ write Z_ε = ν_εN+X_ε. Since φ₀^ε = const+ε𝒴 and Nφ^ε = εm on A′, ν_εm+X_ε𝒴 is constant on A′. In the limit
 - (3.6) aν₀(r)m(r)+Ω𝒴 = const,
 
 with ∂_t = ν₀N+(radial vector). The radial part does not act on 𝒴. From ∂_tr = 0 and g(∂_t,∂_t) = −F one gets ν₀ = ±x. The mean of (3.6) over each sphere gives axm = const, so a = 0. Then Ω𝒴 = 0 and Ω = 0. This contradicts Z ≠ 0. So for all small ε there is no nonzero Killing field on 𝒰_ε, and by 4 none on any nonempty open subset. ∎

*Remark.* The statement does not exclude Killing fields on open sets outside 𝒰.

# 4. Theorem 4: spherical collapse converges to Schwarzschild–de Sitter

## 4.1 Setting
Metric g = −Ω²du dv+r²dσ², u and v increasing to the future, outgoing rays u = const, ingoing rays v = const. K is a smooth spherical datum on a ball with regular center. On K moving outward means u decreasing and v increasing. The quotient 𝒬 of the future maximal development of (the interior of) K is a subset of the (u,v) plane, with K as past boundary, the center Γ = {r = 0} as a smooth timelike boundary curve, and with v < v_K, where v_K is the label of the boundary sphere of K. Labels are chosen smooth across K and Γ, so the plane set has bounded range. We use:
- 𝒬 is relatively open in J⁺(K)∩{v < v_K};
- if p ∈ 𝒬, then J⁻(p)∩J⁺(K) is a compact subset of 𝒬.

Definition of the renormalized mass: F := −4r_ur_v/Ω² =: 1−2ϖ/r−Λr²/3.

**Hypotheses (C1)–(C4)** on the datum:
- **(C1)** r increases strictly along K from 0 to r_K > √(3/Λ), and r_v > 0 on K.
- **(C2)** r_u < 0 at all points of K with r ≤ r₀.
- **(C3)** M₀ := max_Kϖ < 1/(3√Λ).
- **(C4)** 𝒬 contains a point p_t with r_v(p_t) ≤ 0 (a trapped or marginally trapped sphere in the future development of K).

Version 2 required an exact Schwarzschild–de Sitter exterior of mass M₀. This implies (C3), and it is not needed.

**Theorem 4 [proved; the only inputs are standard local existence theorems].** *Let K satisfy (C1)–(C4). Then {r = r₀}∩𝒬 is one timelike curve 𝒯. It has infinite proper time. Its causal past in 𝒬 is {u < u_H, v < v_C}, where the cones {u = u_H, v < v_C} and {v = v_C, u < u_H} lie in 𝒬, and v_C < v_K. Both cones are future affinely complete. There are M ∈ (0,M₀], c ∈ ℝ, and ε > 0 with the following properties.*
1. *r → r₋(M) along u = u_H and r → r₊(M) along v = v_C.*
2. *There is a smooth spherically symmetric embedding E of [T₀,∞)_{t\*}×[r₋(M)−ε, r₊(M)+ε]×S² into the interior of the domain of dependence of K, which preserves r, such that E\*g → g_M and E\*φ → c as t\* → ∞, uniformly in r, together with all derivatives in (t\*,r). Here g_M is the Schwarzschild–de Sitter metric in the horizon-regular coordinates (t\*,r) of Section 1.*
3. *In particular, for every j and every ε′ > 0 the data induced on E({t\* = T}), T large, are ε′-close in C^j to the data of Σ₀ for the mass M, with constant scalar c.*

*No rate is asserted. The limit r₋ = r₊ is excluded, because M ≤ M₀ < 1/(3√Λ).*

*Meaning of "horizon" here.* The two cones are the boundary components of the causal past of the complete observers 𝒯. No statement is made about a global conformal boundary.

## 4.2 Equations
All identities are checked [S]. Put a(r) := (1−Λr²)/r, κ := Ω²/(−4r_u) where r_u < 0, γ := Ω²/(4r_v) where r_v > 0, ζ := φ_u/r_u, ξ := φ_v/r_v.
- (4.1) (rr_u)_v = (rr_v)_u = −(Ω²/4)(1−Λr²).
- (4.2) (r_v/Ω²)_v = −rφ_v²/Ω² ≤ 0, (r_u/Ω²)_u = −rφ_u²/Ω² ≤ 0.
- (4.3) ϖ_v = −2r²r_uφ_v²/Ω², ϖ_u = −2r²r_vφ_u²/Ω². Where defined: ϖ_v = r²φ_v²/(2κ), ϖ_u = −r²φ_u²/(2γ).
- (4.4) r_v = κF, r_u = −γF, (log κ)_u = rζ²r_u, (log γ)_v = rξ²r_v.
- (4.5) ζ_v = −φ_v/r−κaζ, ξ_u = −φ_u/r+γaξ.
- (4.6) (rφ_v)_u = −r_vφ_u, (rφ_u)_v = −r_uφ_v, (rφ)_{uv} = (r_{uv}/r)rφ.
- (4.7) (r²φ_v)_u+(r²φ_u)_v = 0.
- (4.8) (rr_u)_v = κa·rr_u, (rr_v)_u = −γa·rr_v.

The system is invariant under u ↔ v, (κ,γ,ζ,ξ) ↔ (−γ,−κ,ξ,ζ). The function a is positive for r < r₀ and negative for r > r₀. So ζ is damped to the future along outgoing rays in r < r₀ (where κ > 0), and ξ is damped to the future along ingoing rays in r > r₀ (where γ > 0).

*Consequence of (4.2), used often:* along an outgoing ray, once r_v ≤ 0, it stays ≤ 0; r has no strict interior minimum. The same holds for ingoing rays and r_u.

## 4.3 Extension principle
**Lemma 4.1 [proved].** *Let R = [U,U′]×[V,V′], V′ < v_K, with R∖{(U′,V′)} ⊂ 𝒬. Assume 0 < c ≤ r ≤ C there and ∬_RΩ²du dv < ∞. Then (U′,V′) ∈ 𝒬.*

This is the statement called "Generalised C^k extension principle with Λ > 0" in arXiv 2611.34542, Section 7 (read), which refers to Kommemi 1107.0949, Theorem 1.8 (read; Λ = 0). A direct proof for the massless field:

*Proof.* C denotes constants that may depend on the solution.
1. The edges [U,U′]×{V} and {U}×[V,V′] are compact subsets of 𝒬. By (4.1), |rr_u|(u,v) ≤ C+C∫_V^{V′}Ω²(u,v′)dv′ =: A₁(u), and |rr_v|(u,v) ≤ B₁(v), with A₁, B₁ integrable.
2. By (4.1), |r_{uv}/r| ≤ C(A₁(u)B₁(v)+Ω²) ∈ L¹(R). Move U, V closer to (U′,V′) so that its integral is at most ½. For w = rφ, (4.6) gives w(u,v) = w(u,V)+w(U,v)−w(U,V)+∬(r_{uv}/r)w. On every truncated rectangle sup|w| ≤ C+½sup|w|. So φ is bounded.
3. Integrate w_{uv} in v: |w_u| ≤ C+C∫|r_{uv}/r|dv. So |φ_u| ≤ A₂(u), and similarly |φ_v| ≤ B₂(v), with integrable A₂, B₂.
4. (log Ω²)_{uv} = −2φ_uφ_v+Ω²/(2r²)+2r_ur_v/r² is in L¹(R), so log Ω² is bounded above and below.
5. Now Ω² is bounded, so A₁, B₁, r_{uv}, w_u, w_v, and after one more integration (log Ω²)_u, (log Ω²)_v are bounded. The unknowns ψ = (r,log Ω²,φ) satisfy ψ_{uv} = 𝒩(ψ,ψ_u,ψ_v), bilinear in (ψ_u,ψ_v). Differentiate in u: ψ_{uu} satisfies a linear equation in v with bounded coefficients, so it is bounded. Inductively all derivatives are bounded.
6. Take (U′−δ,V′−δ) as corner of a characteristic initial value problem. Since 𝒬 is open, the edges extend slightly beyond u = U′ and v = V′, within v < v_K. The local existence time for this problem depends only on bounds of ψ and finitely many derivatives. These are uniform in δ. For small δ the solution exists on a neighborhood of (U′,V′) in the future of the two edges. So a globally hyperbolic development of K contains (U′,V′), and by maximality (U′,V′) ∈ 𝒬. ∎

## 4.4 The signed volume identity
**Lemma 4.2 [proved, S].** *On a rectangle R = [U,U′]×[V,V′] ⊂ 𝒬,*
- (4.9) *¼∬_RΩ²(1−Λr²)du dv = −½[r²(U′,V′)−r²(U,V′)−r²(U′,V)+r²(U,V)].*

*Proof.* (r²/2)_{uv} = (rr_u)_v, and (4.1). ∎

*Consequences.* (i) If 0 < r ≤ C and 1−Λr² has a fixed strict sign on R, |1−Λr²| ≥ c, then Vol(R) := ∬_RΩ² ≤ C(c). (ii) If R = R₁∪R₂, |1−Λr²| ≥ c with fixed sign on R₂, and Vol(R₁) ≤ C, then Vol(R₂) ≤ C′. **There is no bound for the volume of a set R∩{r ≤ ρ} alone:** in Schwarzschild–de Sitter space the set {0 ≤ t ≤ T, a ≤ r ≤ b} with r₋ < a < b < r₀ has volume proportional to T. The corresponding claim of version 2 is withdrawn.

## 4.5 The region between the horizons
Assume (C1)–(C4).

**Lemma 4.3.** *(a) If p ∈ 𝒬 and r(p) ≥ r₀, then r_v(p) > 0 and ϖ(p) ≤ M₀. (b) If r(p) = r₀, then also r_u(p) < 0, and F(p) ≥ c₀ := 2/3−2M₀√Λ > 0. (c) An outgoing ray meets {r = r₀} at most once, from smaller to larger r. If it starts on K with r > r₀, then r > r₀ on it. (d) If p ∈ 𝒬, 0 < r(p) ≤ r₀, then r_u(p) < 0 and ϖ(p) ≥ 0. (e) If r(p) < r₀ and r_v(p) ≥ 0, then ϖ(p) ≤ M₀.*

*Proof.*
(a) Let I be the ingoing ray from q ∈ K to p. If r(q) < r₀, then r_u(q) < 0 by (C2), so r_u < 0 along I by (4.2), and r(p) < r₀, a contradiction. So r(q) ≥ r₀. Since r has no strict interior minimum on I, r ≥ r₀ on I. By (4.1), rr_v is nondecreasing in u along I. It is positive at q by (C1). So r_v > 0 on I. By (4.3), ϖ is nonincreasing along I, so ϖ(p) ≤ ϖ(q) ≤ M₀.
(b) F(p) ≥ 1−2M₀/r₀−1/3, and F = −4r_ur_v/Ω² with r_v > 0.
(c) At r = r₀, r_v > 0. So r−r₀ can change sign only from − to +.
(d) Let J be the outgoing ray from its starting point (on Γ or K) to p. By (c), r < r₀ on J before p. So rr_u is strictly decreasing in v along J by (4.1). It starts at 0 on Γ, or at a negative value on K by (C2). So r_u(p) < 0, and r_u < 0 on J. By (4.3), ϖ is nondecreasing along J. It is 0 on Γ. On K∩{r ≤ r₀}, r_v > 0 > r_u, so ϖ does not decrease outward and is ≥ 0. So ϖ(p) ≥ 0.
(e) On the ingoing ray I from K to p, r_v > 0 where r ≥ r₀. By (b) r passes r₀ at most once along I, downward. Where r < r₀, rr_v is decreasing in u, so it is ≥ rr_v(p) ≥ 0 at earlier points. So r_v ≥ 0 on I, and ϖ(p) ≤ M₀ as in (a). ∎

So a trapped or marginally trapped sphere has r < r₀. No first-zero argument is used.

**Lemma 4.4 (the curve 𝒯 and u_H).** *Let u₀ be the label of K∩{r = r₀}. The set of u such that the outgoing ray u meets {r = r₀} is relatively open. Let [u₀,u_H) be its component to the future of u₀ and v_\*(u) the value of v at the crossing. Then v_\* is smooth and strictly increasing. If p_t = (u_t,v_t), then u_H ≤ u_t. The outgoing ray u = u_H has a nonempty initial segment in 𝒬. The curve 𝒯 := {(u,v_\*(u)): u₀ ≤ u < u_H} is all of {r = r₀}∩𝒬.*

*Proof.* Openness and v_\*′ = −r_u/r_v > 0 follow from Lemma 4.3(b) and the implicit function theorem. We have r(p_t) < r₀ by 4.3(a). If u_t < u₀, the ray starts on K with r > r₀ and stays there by 4.3(c), a contradiction. If u₀ ≤ u_t < u_H: a crossing at v_\* ≤ v_t gives r(p_t) ≥ r₀; a crossing at v_\* > v_t is impossible because r_v ≤ 0 after p_t. So u_t ≥ u_H. The initial part of the ray u = u_H is in J⁻(p_t)∩J⁺(K) ⊂ 𝒬 (this includes its starting point on Γ, if it starts there). If {r = r₀} had a point (u,v) with u ≥ u_H, then the ingoing ray from K to it has r ≥ r₀, by the proof of 4.3(a). It starts on K at r ≥ r₀, so with a label ≤ u₀ < u_H. It meets the ray u = u_H at a point with r ≥ r₀. Since the ray u = u_H starts at r ≤ r₀, it meets {r = r₀}. By openness this contradicts the definition of u_H. For u < u₀ use 4.3(c). ∎

(In case the ray u_H starts on K, it starts with r < r₀, since u_H > u₀.) The hypothesis (C4) enters exactly here: it gives an upper bound for u_H in the regular labels. This is different from the normalized time introduced below, which is infinite.

Put v_C := lim_{u→u_H}v_\*(u), and 𝒫 := {u < u_H, v < v_C}∩J⁺(K).

**Lemma 4.5.** *𝒫 ⊂ 𝒬, and 𝒫 = J⁻(𝒯)∩J⁺(K). On 𝒫: r_v > 0, 0 ≤ ϖ ≤ M₀, r ≤ √(3/Λ). The ray v = v_C starts at an interior point of K, with r > r₀; in particular v_C < v_K.*

*Proof.* If (u,v) ∈ 𝒫 there is u′ ∈ (u,u_H), u′ ≥ u₀, with v_\*(u′) > v, so (u,v) is in the past of a point of 𝒯. The converse is clear.
*Sign of r_v.* For r ≥ r₀ use 4.3(a). If r(u,v) < r₀, then u ≥ u₀ and the ray u meets 𝒯 later, so r_v > 0 by (4.2). So ϖ ≤ M₀ by 4.3(a), (e).
*ϖ ≥ 0.* For r ≤ r₀ use 4.3(d). Let r(u,v) > r₀. The ingoing ray through (u,v) starts on K with r > r₀ (proof of 4.3(a); a start at r = r₀ has r_u < 0 and would give r(u,v) < r₀), so v is in the range (v_\*(u₀),v_C) of v_\*. So the ray meets 𝒯 at some u′. By 4.3(b) it crosses downward once, so u′ > u. Since ϖ_u ≤ 0, ϖ(u,v) ≥ ϖ(u′,v) ≥ 0.
*Bound of r.* On the ingoing ray from K to 𝒯 let r be maximal at a point with r > r₀. There r_u = 0, or the point is on K and r_u ≤ 0. So F ≥ 0. With ϖ ≥ 0 this gives r² ≤ 3/Λ.
So for v < v_C the point of K with label v has r ≤ √(3/Λ). By continuity this holds for v_C, and √(3/Λ) < r_K gives v_C < v_K. Since v_\* increases strictly, v_C > v_\*(u₀), so r > r₀ at the start. ∎

**Lemma 4.6.** *The cones 𝓗 := {u = u_H, v < v_C}∩J⁺(K) and 𝓒 := {v = v_C, u < u_H}∩J⁺(K) lie in 𝒬. On 𝓗, r < r₀ and r_v ≥ 0. On 𝓒, r > r₀ and r_v > 0. On both, 0 ≤ ϖ ≤ M₀. The corner i := (u_H,v_C) is not in 𝒬.*

*Proof.*
*𝓗.* By Lemma 4.4 an initial segment is in 𝒬. Let v₁ < v_C be the first missing value. Choose V < v₁ in the segment with r(u_H,V) > 0 and U < u_H close to u_H with v_\*(U) > v₁ and [U,u_H]×{V} ⊂ 𝒬. The rectangle [U,u_H]×[V,v₁] without its corner is in 𝒬. On it r ≤ r(U,v₁) < r₀: r_v > 0 on the ray U, and r_u < 0 for r < r₀. By continuity r_v ≥ 0 on u = u_H, so r ≥ r(u_H,V) > 0. By (4.9) the volume is finite. Lemma 4.1 gives (u_H,v₁) ∈ 𝒬, a contradiction. r < r₀ on 𝓗, since otherwise the ray u_H meets {r = r₀}.
*𝓒.* The starting point is an interior point of K. Let u₁ < u_H be the first missing value. Choose U < u₁ in the existing segment, and V < v_C close to v_C, with V > v_\*(u₁) if u₁ ≥ u₀. The rectangle [U,u₁]×[V,v_C] without its corner is in 𝒬. On it r_v ≥ 0, so r ≥ min_{[U,u₁]}r(·,V) > r₀, and r ≤ √(3/Λ). By (4.9) the volume is finite, v_C < v_K, and Lemma 4.1 gives a contradiction. r_v > 0 by 4.3(a). r > r₀ since r_v > 0 on 𝒫 and r ≥ r₀ just before.
*The bounds of ϖ* follow by continuity.
*Corner.* If i ∈ 𝒬, continuity along 𝒯 gives r(i) = r₀. So the ray u_H meets {r = r₀}, a contradiction. ∎

## 4.6 Uniform bounds, infinite time, and limits
**Choices.** Fix ρ₁ < r₀ < ρ₂ and c₁ > 0 with F_{M₀} ≥ c₁ on [ρ₁,ρ₂]. So r₋(M₀) < ρ₁, ρ₂ < r₊(M₀). Fix U₁ ∈ (u₀,u_H), V₁ := v_\*(U₁), and 𝒟 := ([U₁,u_H]×[V₁,v_C])∖{i} ⊂ 𝒬. On 𝒟:
- r_v ≥ 0, 0 ≤ ϖ ≤ M₀, and 0 < r_min := r(u_H,V₁) ≤ r ≤ √(3/Λ) (for r ≤ r₀: r(u,v) ≥ r(u_H,v) ≥ r_min).
- On {ρ₁ ≤ r ≤ ρ₂}: F ≥ c₁, so r_v > 0 > r_u. With 4.3(d): r_u < 0 on {r ≤ ρ₂}, so κ > 0 is defined there. r_v > 0 on {r ≥ ρ₁}, so γ > 0 is defined there.
- An outgoing ray enters 𝒟 with r ≤ r₀, and r is nondecreasing. An ingoing ray enters with r ≥ r₀. Once r ≤ ρ₂ on it, r decreases.
- a ≥ a₀ > 0 for r ≤ ρ₁, a ≤ −a₀ for r ≥ ρ₂, |a| ≤ a₁.

**Normalization.** Choose v with κ(u_H,v) = 1, v(V₁) = 0, and u with γ(u,v_C) = 1, u(U₁) = 0. The new ranges are [0,v_∞) and [0,u_∞). All identities of 4.2 keep their form. C denotes constants that depend on the solution, but not on the point of 𝒟.

**Lemma 4.7.** *On 𝒟∩{r ≤ ρ₂}: |ζ| ≤ C, 1 ≤ κ ≤ C. On 𝒟∩{r ≥ ρ₁}: |ξ| ≤ C, 1/C ≤ γ ≤ 1.*

*Proof.* Let r(u,v) ≤ ρ₁. The ray back to v = V₁ stays in r ≤ ρ₁. By (4.5) and the Cauchy–Schwarz inequality,
- (4.10) |ζ(u,v)| ≤ |ζ(u,V₁)|+r_min^{−1}(∫φ_v²κ^{−1}dv′)^{1/2}(∫κ(v′)exp(−2a₀∫_{v′}^vκ)dv′)^{1/2}.

The first integral is ∫2ϖ_vr^{−2}dv′ ≤ 2M₀/r_min². The second is (1−exp(−2a₀∫κ))/(2a₀) ≤ 1/(2a₀), **for every positive function κ**. |ζ(·,V₁)| is bounded on the compact edge, where r_u < 0. For ρ₁ ≤ r ≤ ρ₂, ∫κdv = ∫dr/F ≤ T₀ := (ρ₂−ρ₁)/c₁ along the ray, so the bound continues with a factor e^{a₁T₀} and an additional term. By (4.4), log κ(u,v) = ∫_{r(u_H,v)}^{r(u,v)}r′ζ²dr′ ∈ [0,C].
For ξ, integrate (4.5) along ingoing rays from u = U₁. |ξ(U₁,·)| is bounded on the compact edge [V₁,v_C], where r_v > 0. In r ≥ ρ₂, γa ≤ −γa₀. ∫φ_u²γ^{−1}du = −∫2ϖ_ur^{−2}du ≤ 2M₀/r_min². The rest is the same, and log γ(u,v) = −∫_{r(u,v)}^{r(u,v_C)}r′ξ²dr′. ∎

**Lemma 4.8 (infinite normalized time).** *v_∞ = ∞ and u_∞ = ∞.*

*Proof.* Suppose v_∞ < ∞. For v′ < v_∞ let R′ = [U₁,u_H]×[V₁,v′]. Then Vol(R′∩{r ≤ ρ₂}) = ∫dv∫4κ(−r_u)du ≤ Cv_∞. On the rest Λr²−1 ≥ c > 0. By (4.9) and consequence (ii), Vol(R′) ≤ C uniformly in v′. So 𝒟 has finite volume, r is bounded above and below, and v_C < v_K. Lemma 4.1 gives i ∈ 𝒬, which contradicts Lemma 4.6. Suppose u_∞ < ∞. Then Vol({r ≥ ρ₁}) = ∫du∫4γr_vdv ≤ Cu_∞, and on the rest 1−Λr² ≥ c > 0. Conclude in the same way. ∎

Write r_H(v), ϖ_H(v), φ_H(v) for the values on 𝓗, and r_C(u), ϖ_C(u), φ_C(u) for the values on 𝓒.

**Lemma 4.9 (limits).** *(i) r_H ↑ r₋(M) and ϖ_H ↑ M for some M ∈ (0,M₀]. (ii) ϖ_C ↓ M′ ∈ [0,M₀], r_C is nondecreasing, and r_C → r₊(M′).* (M′ = M follows in Proposition 4.11; r₊(0) := √(3/Λ).)

*Proof.* (i) With κ = 1: r_H′ = F ≥ 0, ϖ_H′ = ½r²φ_v² ≥ 0. Both are bounded, so F has a limit. F is integrable on [0,∞), so the limit is 0. With R = lim r_H ∈ [r_min,r₀]: F_M(R) = 0, so M = (R/2)(1−ΛR²/3) > 0. R ≠ r₀, because F_M(r₀) ≥ c₀. So R = r₋(M). (ii) With γ = 1: r_C′ = −F, ϖ_C′ = −½r²φ_u² ≤ 0. By (4.2) the sign of r_C′ changes at most once, from + to −. So r_C is eventually monotone, and it is bounded. F has a limit, which is 0 because r_C converges. The limit radius R′ ≥ r₀ satisfies F_{M′}(R′) = 0, and F_{M′}(r₀) > 0, so R′ = r₊(M′). If r_C′ < 0 at some u, then r_C′ < 0 afterwards, so r_C(u) > R′. But F > 0 at u gives r_C(u) < r₊(ϖ_C(u)) ≤ r₊(M′) = R′, a contradiction. So r_C′ ≥ 0. ∎

After increasing U₁ (and V₁ = v_\*(U₁)) we may assume r_C ≥ ρ₂ on 𝓒∩𝒟, since r₊(M′) ≥ r₊(M₀) > ρ₂. Also r_H ≤ r₋(M) ≤ r₋(M₀) < ρ₁. So for large v, r(·,v) takes all values in [r_H(v),ρ₂] on [U₁,u_H], and for large u, r(u,·) takes all values in [ρ₁,r_C(u)] on [V₁,v_C].

**Lemma 4.10 (completeness).** *𝓗 and 𝓒 are future affinely complete. 𝒯 has infinite proper time.*

*Proof.* Use on 𝓗 a transverse coordinate u that is regular at u_H (the original label). The affine length is proportional to ∫Ω²dv = 4∫|r_u|dv. By (4.8), (log|rr_u|)_v = a(r_H), which is ≥ a₀ > 0. So |r_u| grows exponentially, and the integral is infinite by Lemma 4.8. On 𝓒 the affine length is 4∫r_vdu with v regular at v_C, and (log rr_v)_u = −a(r_C) ≥ a₀. On 𝒯, dτ² = Ω²du dv = 4κ²Fdv², and κ ≥ 1, F ≥ c₀. ∎

## 4.7 Decay up to the horizons
**Proposition 4.11 [proved].** *As v → ∞: ζ → 0, κ → 1, ϖ → M uniformly on {r ≤ ρ₂, u ≤ u_H}. As u → ∞: ξ → 0, γ → 1, ϖ → M′ uniformly on {r ≥ ρ₁, v ≤ v_C}. M = M′.*

*Proof. Inner side.*
1. Let H(v) := |φ_v(u_H,v)|. ∫H²dv = ∫2ϖ_H′r^{−2} < ∞. At fixed v, (4.6) gives rφ_v(u,v) = r_Hφ_H′(v)−∫_{r_H(v)}^{r(u,v)}r_vζdr′. Since r_v = κF is bounded,
 - (4.11) |φ_v(u,v)| ≤ C(H(v)+∫₀^{s}G_v(s′)ds′), s = r(u,v)−r_H(v),
 
 where G_v(s) := sup{|ζ(u,v)| : 0 ≤ r(u,v)−r_H(v) ≤ s, r(u,v) ≤ ρ₂}. G_v is bounded by C and nondecreasing in s. Let g(s) := limsup_{v→∞}G_v(s).
2. Fix L > 0 and follow the ray u = const from v back to v−L. r is nondecreasing in v, so r(u,v−t)−r_H(v−t) ≤ s+δ_L(v), δ_L(v) := r₋(M)−r_H(v−L) → 0. Since κ ≥ 1, and the total ∫κdv spent in [ρ₁,ρ₂] is at most T₀, exp(−∫_{v−t}^vκa) ≤ Ce^{−a₀t}. So
 |ζ(u,v)| ≤ Ce^{−a₀L}+C∫₀^Le^{−a₀t}H(v−t)dt+C∫₀^Le^{−a₀t}∫₀^{s+δ_L(v)}G_{v−t}(s′)ds′dt.
3. The second term is at most CL^{1/2}(∫_{v−L}^vH²)^{1/2} → 0. (H itself need not be bounded at this stage.) In the third term replace G_{v−t} by G^A(s′) := sup_{w≥A}G_w(s′) for v ≥ A+L. G^A is bounded, monotone in s′, and decreases to g as A → ∞. Take limsup_{v→∞}, then A → ∞ by dominated convergence: g(s) ≤ Ce^{−a₀L}+C∫₀^{s+δ}g for every δ > 0, with C independent of L. Let δ → 0, L → ∞:
 - (4.12) g(s) ≤ C∫₀^sg(s′)ds′.
 
 g is bounded, so g = 0 by Gronwall's inequality. So ζ → 0.
4. log κ = ∫r′ζ²dr′ → 0, and ϖ−ϖ_H = ∫½r′²Fζ²dr′ → 0.

*Outer side.* Let Ĝ_u(s) := sup{|ξ(u,v)| : 0 ≤ r_C(u)−r(u,v) ≤ s, r ≥ ρ₁} and H_C(u) := |φ_u(u,v_C)|, which is in L² by (4.3) and the bound of ϖ. (4.6) gives |φ_u(u,v)| ≤ C(H_C(u)+∫₀^sĜ_u), s = r_C(u)−r(u,v), since r_u = −γF is bounded. Follow the ingoing ray back from u to u−t, t ≤ L. *Comparison of radii:* where r ≥ r₀, rr_u is nondecreasing in v by (4.1), so rr_u(u′,v) ≤ r_Cr_C′(u′). Where r ≤ r₀, r_u < 0. So
 ½r(u,v)²−½r(u−t,v)² ≤ ½r_C(u)²−½r_C(u−t)² → 0,
because r_C′ ≥ 0. With r_C(u−t) ≤ r_C(u) we get r_C(u−t)−r(u−t,v) ≤ s+o(1). Going back, the ray stays in r ≥ ρ₁. *Damping:* γ ≥ 1/C, a ≤ −a₀ in r ≥ ρ₂, and ∫γdu ≤ T₀ in [ρ₁,ρ₂]. So exp(∫_{u−t}^uγa) ≤ Ce^{−ct}. Steps 2–4 now hold with these changes. (The finite flux through 𝓒 is used here. It follows from 0 ≤ ϖ ≤ M₀.)

*M = M′.* On 𝒯 both v_\* → ∞ and u → ∞ as the point tends to i. Both limits of ϖ apply on 𝒯. ∎

Write R₋ := r₋(M), R₊ := r₊(M) from now on.

## 4.8 Uniform collars beyond the horizons
**Proposition 4.12 [proved].** *There is ε > 0 such that the following holds.*
*Inner collar: there are V and a regular label u_H+η > u_H such that for each v ≥ V, r(·,v) maps an interval [u_H,ū(v)] ⊂ [u_H,u_H+η] in 𝒬 monotonically onto [R₋−ε,r_H(v)]. On the set 𝒩₋ of these points r_u < 0, κ is bounded above and below, and ζ → 0, κ → 1, ϖ → M uniformly as v → ∞.*
*Outer collar: there are U and v_C+η′ < v_K such that for each u ≥ U, r(u,·) maps an interval [v_C,v̄(u)] ⊂ [v_C,v_C+η′] in 𝒬 monotonically onto [r_C(u),R₊+ε]. On the set 𝒩₊ of these points r_v > 0, γ is bounded above and below, and ξ → 0, γ → 1, ϖ → M uniformly as u → ∞.*
*ε depends only on Λ, M₀, and M.*

*Proof, inner collar.* v is normalized as before on [0,∞). u is the original regular label near u_H. Let ε ≤ R₋/4, to be fixed. C₁, C₂,… depend only on Λ, M₀, R₋, and a₀.

*Step 1: setup.* Given V (large) choose η > 0 with [u_H,u_H+η]×{V} ⊂ 𝒬 and r > R₋−ε there; this is possible if r_H(V) > R₋−ε. Let
 𝒞 := {(u,v) ∈ 𝒬 : u_H ≤ u ≤ u_H+η, v ≥ V, r(u,v) > R₋−ε}.
On 𝒞: r(u,v) ≤ r_H(v) ≤ R₋ < r₀ and r_u < 0, by 4.3(d), since r starts below r₀ at u_H and decreases. If (u,v) ∈ 𝒞, then [u_H,u]×[V,v] ⊂ 𝒞: smaller u gives larger r; along the outgoing ray r has no strict interior minimum, so r ≥ min(r(u,V),r(u,v)) > R₋−ε. On 𝒞, a ≥ a₀ > 0.

*Step 2: bootstrap.* For (u,v) ∈ 𝒞 let P = P(u,v) := max_{[u_H,u]×[V,v]}|ζ|. By (4.4), κ = exp(−∫_r^{r_H}r′ζ²dr′), so e^{−C₁P²ε} ≤ κ ≤ 1. By (4.3), at fixed v,
 ∂_rϖ+rζ²ϖ = ½r²(1−Λr²/3)ζ². Since ∂_rκ = rκζ² [S], κ is an integrating factor: ∂_r(κϖ) = ½κr²(1−Λr²/3)ζ².
Integrate from r to r_H, where κ = 1: |κϖ−ϖ_H| ≤ C₁P²ε. So, **if C₁P²ε ≤ 1**,
 - (4.13) |ϖ(u,v)−ϖ_H(v)| ≤ C₂P²ε, e^{−1} ≤ κ ≤ 1.
 
 Without the assumption C₁P²ε ≤ 1 this linear bound does not follow; this was the error in version 2. By (4.3), along an outgoing ray in 𝒞,
 ∫_V^vr²φ_v²(2κ)^{−1}dv′ = ϖ(u,v)−ϖ(u,V) ≤ M−ϖ_H(V)+2C₂P²ε.
 Insert this in the estimate (4.10) with starting time V:
 - (4.14) P ≤ Z+C₃(M−ϖ_H(V)+2C₂P²ε)^{1/2} ≤ Z+C₃(M−ϖ_H(V))^{1/2}+C₄√ε P, Z := max_{[u_H,u_H+η]}|ζ(·,V)|.

 *Order of choices.* First ε with 64C₁ε ≤ 1, C₄√ε ≤ ½. Then V so large that r_H(V) > R₋−ε, C₃(M−ϖ_H(V))^{1/2} ≤ 1, and |ζ(u_H,V)| ≤ ½, which is possible by Proposition 4.11. Then η so small that Z ≤ 1. As long as P ≤ 8, (4.14) gives P ≤ 2+½P, so P ≤ 4. P(u,v′) is continuous and nondecreasing in v′ ∈ [V,v], and P(u,V) = Z ≤ 1. So P ≤ 4 on all of 𝒞.

*Step 3: no exit from 𝒬 before r = R₋−ε.* For u ∈ (u_H,u_H+η] let v̂(u) := sup{v : {u}×[V,v) ⊂ 𝒞}. Suppose v̂(u) =: v₁ < ∞ and (u,v₁) ∉ 𝒬. Let u₁ be the smallest label in [u_H,u] with (u₁,v₁) ∉ 𝒬. It exists because 𝒬 is open and past-closed, and u₁ > u_H because v₁ < ∞ and 𝓗 ⊂ 𝒬. The rectangle [u_H,u₁]×[V,v₁] without its corner is in 𝒬. On it R₋−ε ≤ r ≤ R₋ < r₀, so its volume is finite by (4.9). Also v₁ corresponds to a label < v_C < v_K. Lemma 4.1 gives (u₁,v₁) ∈ 𝒬, a contradiction. So if v̂(u) < ∞, then (u,v̂(u)) ∈ 𝒬 and r = R₋−ε there.

*Step 4: v̂(u) < ∞ for u > u_H.* Suppose {u}×[V,∞) ⊂ 𝒞. Then {u′}×[V,∞) ⊂ 𝒞 for u_H ≤ u′ ≤ u. By (4.8), (log|rr_u|)_v = κa ≥ a₀/e. Integrate over u′ ∈ [u_H,u]:
 ½(r_H(v)²−r(u,v)²) = ∫|rr_u|(u′,v)du′ ≥ e^{(a₀/e)(v−V)}·½(r_H(V)²−r(u,V)²) → ∞,
 which contradicts the boundedness of r.

*Step 5: decay in 𝒞.* Let now s := r_H(v)−r(u,v) ∈ [0,ε+R₋−r_H(V)], and G_v(s) := sup{|ζ(u,v)| : (u,v) ∈ 𝒞, r_H(v)−r(u,v) ≤ s}. (4.6) gives (4.11) for this G_v. *Comparison of radii:* for r < r₀, (rr_v)_u = κ(1−Λr²)r_u < 0, so rr_v(u,v) ≤ r_Hr_H′(v), and ½r(u,v)²−½r(u,v−t)² ≤ ½r_H(v)²−½r_H(v−t)² → 0. With r_H(v−t) ≤ r_H(v): r_H(v−t)−r(u,v−t) ≤ s+o(1) for t ≤ L. Backward rays stay in 𝒞 for v−L ≥ V, and κa ≥ a₀/e. Steps 2–4 of the proof of Proposition 4.11 apply and give ζ → 0 uniformly on 𝒞. Then κ → 1 and ϖ → M by (4.4), (4.3).

*Step 6: the collar is filled.* Since F_M(R₋−ε) < 0, there is V\* such that F < 0 at all points of the closure of 𝒞 in 𝒬 with v ≥ V\* and r = R₋−ε. The function v̂ is nonincreasing in u, and v̂(u) → ∞ as u ↓ u_H, because {u_H}×[V,V′] ⊂ 𝒞 for every V′ and 𝒞 is relatively open. Shrink η so that v̂ ≥ V\* on (u_H,u_H+η]. Then r_v = κF < 0 at (u,v̂(u)), so v̂ is continuous. It decreases from ∞ to v̂(u_H+η). For v ≥ v̂(u_H+η) =: new V, let ū(v) be the smallest u with v̂(u) = v. Then [u_H,ū(v))×{v} ⊂ 𝒞, and r(ū(v),v) = R₋−ε. So r(·,v) maps [u_H,ū(v)] onto [R₋−ε,r_H(v)].

*Outer collar.* Now u is normalized on 𝓒 (γ = 1), and v is the original label near v_C. Choose U large and η′ with v_C+η′ < v_K, {U}×[v_C,v_C+η′] ⊂ 𝒬, r < R₊+ε there, and let 𝒞′ := {(u,v) ∈ 𝒬 : u ≥ U, v_C ≤ v ≤ v_C+η′, r < R₊+ε}. On 𝒞′:
- r_v > 0 where r ≥ r₀, by 4.3(a). So r ≥ r_C(u) ≥ r_C(U) > r₀ on 𝒞′, γ > 0, and a ≤ −a₀.
- By (4.1), rr_u is nondecreasing in v for r ≥ r₀, so rr_u(u,v) ≥ r_Cr_C′(u) ≥ 0. So r is nondecreasing in u and in v on 𝒞′, and [U,u]×[v_C,v] ⊂ 𝒞′ if (u,v) ∈ 𝒞′.
- γ = exp(∫_{r_C}^rr′ξ²dr′) ∈ [1,e^{C₁P²ε}], P := max of |ξ| on [U,u]×[v_C,v]. At fixed u, ∂_r(γϖ) = ½γr²(1−Λr²/3)ξ². So |ϖ−ϖ_C(u)| ≤ C₂P²ε if C₁P²ε ≤ 1.
- ∫_U^ur²φ_u²(2γ)^{−1}du′ = ϖ(U,v)−ϖ(u,v) ≤ ϖ_C(U)−M+2C₂P²ε. The integrating factor for ξ is exp(∫γa) with a ≤ −a₀. So (4.14) holds with ξ in place of ζ. The same order of choices closes the bootstrap, using ξ(U,v_C) → 0.
- No exit before r = R₊+ε: on a rectangle [U,u₁]×[v_C,v₁] without its corner, r₀ < r_C(U) ≤ r ≤ R₊+ε. The volume is finite, and v₁ < v_K. Lemma 4.1 applies.
- Finite exit: (log rr_v)_u = −γa ≥ a₀. Integrate over v′ ∈ [v_C,v].
- Decay: s := r(u,v)−r_C(u). Going back in u, r(u−t,v) ≤ r(u,v), and r_C(u−t) ≥ r_C(u)−o(1). So the distance is at most s+o(1), and the Volterra argument applies.
- Filling: F_M(R₊+ε) < 0, so r_u = −γF > 0 at late exit points, and the exit time is continuous. ∎

Reduce ε slightly, so that the following charts are defined with a margin:
- **inner chart** (v,r), v ≥ v̄, r ∈ I₋ := [R₋−ε,ρ₂], for the points of 𝒟∪𝒩₋;
- **outer chart** (u,r), u ≥ ū, r ∈ I₊ := [ρ₁,R₊+ε], for the points of 𝒟∪𝒩₊.

r is a coordinate at fixed v (resp. u), because r_u < 0 (resp. r_v > 0). As v → ∞, points with r ≤ ρ₂ have u → ∞ or u ≥ u_H uniformly, because r(U′,v) → r_C(U′) > ρ₂ for each U′ < u_H. The mirrored statement holds too. So on the overlap r ∈ [ρ₁,ρ₂] "v → ∞" and "u → ∞" are equivalent. κ is used only in the inner chart, γ only in the outer chart. Both exist on the overlap.

## 4.9 All derivatives
**Proposition 4.13 [proved].** *In the inner chart, ζ, φ_v|_u, κ−1, ϖ−M tend to 0 as v → ∞, uniformly in r ∈ I₋, with all derivatives in (v,r). In the outer chart, ξ, φ_u|_v, γ−1, ϖ−M tend to 0 as u → ∞, uniformly in r ∈ I₊, with all derivatives in (u,r).*

*Proof.* **Notation, inner chart:** ∂_r at fixed v, ∂_v at fixed r, β := r_v = κF, T := ∂_v+β∂_r (= the derivative in v at fixed u), ω := Tφ = φ_v|_u, ζ = ∂_rφ. Then [S]
- (4.15) ∂_rκ = rκζ², ∂_rϖ = ½r²Fζ², ∂_r(rω) = −βζ, ∂_rβ = κ(2ϖ/r²−2Λr/3), Tζ = −ω/r−κaζ, Tϖ = r²ω²/(2κ).

**Outer chart:** ∂_r at fixed u, β̂ := r_u = −γF, D := ∂_u+β̂∂_r, ω̂ := Dφ, ξ = ∂_rφ:
- (4.16) ∂_rγ = rγξ², ∂_rϖ = ½r²Fξ², ∂_r(rω̂) = −β̂ξ, ∂_rβ̂ = −γ(2ϖ/r²−2Λr/3), Dξ = −ω̂/r+γaξ, Dϖ = −r²ω̂²/(2γ).

**Step 1: radial derivatives.** *Claim: ∂_r^jζ → 0 uniformly on I₋ for each j.* j = 0 is known. Assume it for all i < j. By (4.15), ∂_r^iκ and ∂_r^iϖ (1 ≤ i ≤ j) tend to 0, and ∂_r^iβ is bounded for i ≤ j+1. By (4.11) (based at the horizon) and (4.15), |∂_r^iω(v,r)| ≤ C(H(v)+o(1)) for 0 ≤ i ≤ j, where H ∈ L². Apply ∂_r^j to the equation for Tζ, with [∂_r,T] = (∂_rβ)∂_r:
- (4.17) Tζ_j = −(κa+j∂_rβ)ζ_j+F_j, |F_j| ≤ C(H(v)+o(1)), ζ_j := ∂_r^jζ,

because F_j consists of ∂_r^j(ω/r) and of products of bounded functions with ζ_i, i < j. Let d_j := κa+j∂_rβ. As v → ∞, d_j → a+jF_M′ uniformly. Near R₋ this is close to (j+1)a(R₋) > 0. Choose ε₁ > 0 with d_j ≥ c > 0 on |r−R₋| ≤ ε₁ for large v. On I₋∩{r ≥ R₋+ε₁}, β ≥ c′ > 0. On I₋∩{r ≤ R₋−ε₁}, β ≤ −c′ < 0. This uses κ → 1, ϖ → M. So an outgoing ray crosses each of these two sets at most once, in bounded time. Rays followed backward in v stay in I₋ (4.6 and Step 1 of 4.8). So for v ≥ v̄_j, |ζ_j(v)| ≤ Ce^{−c(v−v̄_j)}max_r|ζ_j(v̄_j,r)|+C∫_0^{v−v̄_j}e^{−ct}(H(v−t)+o(1))dt. The convolution of an L² function on the half line with e^{−ct} tends to 0. So ζ_j → 0.
*Outer chart:* Dξ_j = (γa−j∂_rβ̂)ξ_j+F̂_j, and γa−j∂_rβ̂ → a+jF_M′, which is (j+1)a(R₊) < 0 at R₊. β̂ < 0 below R₊ and β̂ > 0 above R₊, away from R₊. The same argument gives ∂_r^jξ → 0.

**Step 2: overlap, ρ₁ ≤ r ≤ ρ₂.** Here F ≥ c₁/2, r_u < 0 < r_v. Let A := r_u^{−1}∂_u (= ∂_r at fixed v), B := r_v^{−1}∂_v (= ∂_r at fixed u). Then [S]
- (4.18) Bζ = −ξ/r−(a/F)ζ, Aξ = −ζ/r−(a/F)ξ, [A,B] = (a/F−1/r)(A−B), Ar = Br = 1, Aϖ = ½r²Fζ², Bϖ = ½r²Fξ².

*Claim: every word in A, B applied to ζ or ξ is a finite sum of terms f(r,ϖ)·(product of at least one factor A^iζ or B^iξ), f smooth.* It is enough that A and B preserve the class of such sums. By (4.18) this holds for derivatives of f(r,ϖ), for A(A^iζ), and for B(B^iξ). B(A^iζ): for i = 0 use (4.18). For i ≥ 1, BA^iζ = A(BA^{i−1}ζ)−(a/F−1/r)(A−B)A^{i−1}ζ; use induction on i. A(B^iξ) is symmetric. By Step 1 all words applied to ζ or ξ tend to 0 uniformly on the overlap.

**Step 3: derivatives in v at fixed r, inner chart.** On the overlap ∂_v = T−β∂_r = β(B−A). *Induction on m.* Statement S(m): for all l ≤ m and all i, ∂_v^l∂_r^i of ζ, ω, κ−1, ϖ−M tend to 0 uniformly on I₋.
*S(0):* for ζ, κ, ϖ by Step 1. For ω integrate from r = ρ₂ and not from the horizon:
- (4.19) rω(v,r) = ρ₂ω(v,ρ₂)+∫_r^{ρ₂}βζdr′, ω(v,ρ₂) = β(v,ρ₂)ξ(v,ρ₂) → 0.

So ω → 0 uniformly, also on 𝓗; the r-derivatives follow from (4.15).
*S(m−1) ⇒ S(m), m ≥ 1.* In this order:
1. ζ: ∂_vζ = −β∂_rζ−ω/r−κaζ. Apply ∂_v^{m−1}∂_r^i. The right side contains only time order ≤ m−1.
2. ϖ: ∂_vϖ = r²ω²/(2κ)−β∂_rϖ. Same.
3. κ: r_H′(v) = β(v,r_H(v)). By S(m−1) and the chain rule, the derivatives of r_H of orders 1,…,m exist and tend to 0; note β(v,r_H) = F → 0 and r_H → R₋, so inductively each derivative of r_H is a sum of products with a factor that tends to 0. (Orders 1 to m of r_H use ∂_v^l∂_r^iβ, l ≤ m−1, at r_H, where ∂_v^lβ → 0 for l ≥ 1 and F → 0; ∂_rβ enters only multiplied by r_H′ or its derivatives.) Then log κ(v,r) = ∫_{r_H(v)}^rr′ζ²dr′ can be differentiated m times. All terms contain a factor ∂_v^l∂_r^iζ with l ≤ m, which tends to 0 by 1. The r-derivatives follow from (4.15). So β = κF is controlled at time order m.
4. ω at r = ρ₂: *for every word w in A, B applied to ζ or ξ, ∂_v^lw → 0 on the overlap for l ≤ m*, because ∂_v^lw = ∂_v^{l−1}(β(B−A)w), (B−A)w is a sum of words, and only ∂_v^{l′}β with l′ ≤ m−1 occurs. So ∂_v^m(βξ)(v,ρ₂) → 0, with β at time order m from 3.
5. ω on I₋: apply ∂_v^m to (4.19), then use ∂_r(rω) = −βζ for r-derivatives.

**Step 4: outer chart.** Reflect: ∂_u at fixed r is β̂(A−B) on the overlap, the base radius is ρ₁, rω̂(u,r) = ρ₁ω̂(u,ρ₁)−∫_{ρ₁}^rβ̂ξdr′, ω̂ = β̂ζ on the overlap, and log γ = ∫_{r_C(u)}^rr′ξ²dr′ with r_C′ = β̂(u,r_C). ∎

## 4.10 The limit of the scalar field
**Proposition 4.14 [proved].** *There is c ∈ ℝ with φ → c uniformly in the inner chart as v → ∞ and in the outer chart as u → ∞.*

(Decay of all derivatives of positive order and square integrability of a time derivative are not sufficient, as f(t) = log(1+t) shows.)

*Proof.* For a point (u′,v′) ∈ 𝒯∩𝒟, v′ = v_\*(u′), integrate (4.7) over the L-shaped set 𝒟∖{u > u′, v > v′}:
- (4.20) ∫_{V₁}^{v′}r_H²φ_H′dv+∫_{U₁}^{u′}r_C²φ_C′du = I₀−∫_{v′}^{v_C}r²φ_v(u′,v)dv−∫_{u′}^{u_H}r²φ_u(u,v′)du,

where I₀ is the integral over the two past edges and does not depend on u′. The last two integrals are ∫_{r₀}^{r_C(u′)}r²ξdr and −∫_{r_H(v′)}^{r₀}r²ζdr. They tend to 0 by Proposition 4.11. So the left side J converges as u′ → u_H.
Use s = v′ as parameter. Let p(s) := φ_H(v′), q(s) := φ_C(u′), 𝖠(s) := r_H(v′)², 𝖡(s) := r_C(u′)². By Lemma 4.9, 𝖠 and 𝖡 are nondecreasing, bounded, and bounded below by a positive number. Integrating ζ and ξ along the same two null segments gives q(s)−p(s) → 0. Now dJ = 𝖠dp+𝖡dq, so
 ∫(𝖠+𝖡)dp = J+∫𝖡d(p−q) = J+[𝖡(p−q)]−∫(p−q)d𝖡.
The right side converges, because p−q → 0 and d𝖡 is a finite measure. Let 𝖫(s) := ∫^s(𝖠+𝖡)dp. Then p = const+∫(𝖠+𝖡)^{−1}d𝖫 = const+[𝖫/(𝖠+𝖡)]−∫𝖫d(1/(𝖠+𝖡)) converges, because 𝖫 converges and 1/(𝖠+𝖡) has bounded variation. So p → c and q → c. At fixed v (resp. u), φ−φ_H(v) = ∫ζdr and φ−φ_C(u) = ∫ξdr tend to 0 uniformly, also on the collars. ∎

## 4.11 One global map; end of the proof of Theorem 4
In the charts [S]
- (4.21) g = −4κ²Fdv²+4κdv dr+r²dσ², g = −4γ²Fdu²−4γdu dr+r²dσ²,
- (4.22) on the overlap: ∂_vu|_r = κ/γ, ∂_ru|_v = −1/(γF); ∂_uv|_r = γ/κ, ∂_rv|_u = 1/(κF).

For the exact solution of mass M: κ = γ = 1, v = (t+r\*)/2, u = (t−r\*)/2, with dr\* = dr/F_M and r\*(r₀) = 0. The coordinate of Section 1 is t\* = t−𝔉(r), where 𝔉′ = −1/F_M+smooth near R₋ and 𝔉′ = 1/F_M+smooth near R₊. So h₁ := 𝔉+r\* is smooth on [R₋−ε,R₊), h₂ := 𝔉−r\* is smooth on (R₋,R₊+ε], and 2v = t\*+h₁(r), 2u = t\*+h₂(r). h₁(r₀) = h₂(r₀) =: h₀.

Let û(s) be the u-label of the point of 𝒯 with v = s. By (4.22), û′ = κ/γ on 𝒯. So û′ → 1, and all higher derivatives of û tend to 0. (û(s)−s need not converge at this stage. This is the time drift.) Put σ := (t\*+h₀)/2 and define
- E₋(t\*,r): the point with v = σ+½(h₁(r)−h₀), radius r, for r ≤ ρ₂ (inner chart);
- E₊(t\*,r): the point with u = û(σ)+½(h₂(r)−h₀), radius r, for r ≥ ρ₁ (outer chart).

They agree at r = r₀. By (4.21) and Proposition 4.13, E₋\*g → g_M and E₊\*g → g_M with all derivatives, where for E₊ one uses û′ → 1.
*Comparison on ρ₁ ≤ r ≤ ρ₂.* Let e(t\*,r) be the v-coordinate of E₊ minus that of E₋. e = 0 at r = r₀, and by (4.22) ∂_re = 1/(κF)+(γ/κ)h₂′/2−h₁′/2 → 1/F_M−(r\*)′ = 0. The derivatives of κ, γ of all orders on the overlap tend to 0 in both charts: the change of charts (4.22) has derivatives of order n that involve κ, γ, F only up to order n−1, so this follows by induction from Proposition 4.13. So e → 0 with all derivatives, by integration in r over a bounded interval. Choose a cutoff χ(r), 0 near ρ₁ and 1 near ρ₂, and define E by the v-coordinate σ+½(h₁−h₀)+χe on the overlap, E = E₋ below, E = E₊ above. E is smooth, preserves r, and at fixed r its v- or u-coordinate is strictly increasing in t\* for large t\*. So E is an embedding for t\* ≥ T₀. It satisfies E\*g → g_M, and E\*φ → c by Propositions 4.13, 4.14, with all derivatives, uniformly in r. Its image has v ≤ v_C+η′ < v_K, so each slice E({t\* = T}) is a compact subset of the interior of the domain of dependence of K. The slices are space-like for large T, since {t\* = T} is space-like for g_M with a uniform margin. The induced data involve finitely many derivatives of E\*g and E\*φ. This proves items 2 and 3. Item 1 is Lemma 4.9 with M = M′. The statements on 𝒯, 𝓗, and 𝓒 are Lemmas 4.4–4.6 and 4.10. ∎

## 4.12 Comments
1. *What is used about φ at the horizons:* only that ϖ is monotone and bounded there, so that the fluxes are finite. No smallness and no rate is used.
2. *(C4) cannot be dropped in this proof.* Without a trapped sphere, u_H may be infinite in regular labels, or the center may become singular first. The first failing line is Lemma 4.4.
3. *(C3)* excludes the limit r₋ = r₊. If ϖ ≥ 1/(3√Λ) occurs on K, Lemma 4.3(b) fails. *r_K > √(3/Λ)* is used only to get v_C < v_K.
4. *Exponential rate.* It is not a result of this section. It follows from Theorem 1, applied to a late slice.
5. *Numerical illustration.* `bh_scalar_v2/collapse.py` shows for one solution a decrease of |ξ| at r = r₀ from 1.9·10⁻² to 1.4·10⁻⁴, and then a plateau. A grid effect is a plausible explanation of the plateau; no convergence study was made. This is not used.

---

# 5. Theorem 5: an open set of collapse data without symmetry

## 5.1 The restricted black hole region
Let x₁ ∈ 𝒞^∞(K) satisfy (C1)–(C4), and let M, c, E, ε be as in Theorem 4. **Fix r_c := r₀** and ε_M ∈ (0,ε] small enough for Theorem 1 at mass M. For data near x₁ let Ω_T be the region that Theorem 1 gives to the future of a late slice Σ_T (constructed below), with coordinates (t\*,r,ω) carried over by the construction. On K let r be the area radius of x₁. Put W := K∪Ω_T, A := W∩{r ≥ r₀}, and
- (5.1) 𝓑 := {p ∈ W : r(p) < r₀ and J⁺(p)∩A = ∅}.

*Limits of this definition.* 𝓑 depends on the choice of W, of the functions r and t\*, and of r_c. It is a subset of W, and does not describe the whole collapse region. It is not defined through a conformal boundary. Points of K with r ≥ r₀ are excluded by definition. For x₁ itself, on the part of W in 𝒬, p ∉ 𝓑 whenever r(p) < r₀ and u(p) < u_H, v(p) < v_C.

**Theorem 5 [proved, given HV as used in Theorem 1, Cauchy stability, and Penrose's theorem].** *Let x₁ ∈ 𝒞^∞(K) satisfy (C1)–(C4). There is an open set 𝒰 ⊂ 𝒞^∞(K) (topology H²²×H²¹×H²²×H²¹) with x₁ ∈ 𝒰, such that for each datum in 𝒰, with no symmetry assumption, and for each constrained extension beyond K:*
1. *the development contains a region Ω_T ≅ [0,∞)_{t\*}×[r₋(M)−ε_M,r₊(M)+ε_M]×S², on which g−g_b and φ−const are O(e^{−αt\*}) with all derivatives, for some slowly rotating Kerr–de Sitter metric g_b with parameters near (M,0). The curves r = r₀, ω = const in Ω_T have infinite proper time;*
2. *𝓑 is not empty and contains closed trapped surfaces;*
3. *if **in addition** the event horizon 𝓗 of x₁ does not meet K, that is, if the label u of the center of K is less than u_H, then no point of K is in 𝓑;*
4. *if the extension is a globally hyperbolic development of a noncompact connected Cauchy surface, then it is future null geodesically incomplete.*

*For every smooth scalar pair (φ₀,φ₁) sufficiently close to that of x₁ in H²²×H²¹(K), 𝒰 contains a datum with exactly this scalar pair. If φ is constant, φ₁ = 0, and ϖ ≠ 0 on some annulus of K, then every neighborhood of x₁ contains data in 𝒰 whose development has no nonzero Killing field (more precisely, the conclusion of Theorem 3(c) holds).*

Without the additional hypothesis in item 3 nothing is claimed on the initial position of the horizon. A horizon can start before any trapped sphere exists and can cross an initial ball that has no trapped sphere. 𝒰 also contains spherical data. It is not claimed that data without Killing fields are dense in 𝒰.

## 5.2 Proof
**Step 1: from K to a late slice, item 1.**
1. *Choice of the slice.* Let ε₁ be the threshold of Theorem 1 for M; it does not depend on the scalar constant. By Theorem 4 choose T with the data on Σ_T := E({t\* = T}×[R₋−ε_M,R₊+ε_M]×S²) within ε₁/2 of the data of Σ₀ in C²² (and scalar constant c).
2. *Compactness.* Σ_T is a compact subset of the interior of D⁺(K), with v ≤ v_C+η′ < v_K. Take a slightly larger compact spherical space-like hypersurface Σ′ ⊃ Σ_T in the interior of D⁺(K). In the quotient, K and Σ′ are graphs of functions with slope of modulus < 1 over the variable v−u (in suitable regular labels). Convex combinations of such functions have the same property. So the region between K and Σ′, cut off by an ingoing cone v = v₁, v_C+η′ < v₁ < v_K (or by a slightly tilted space-like surface close to it), has a smooth compact space-like foliation with Σ′ as one leaf.
3. *Gauge and stability.* On this compact region use the wave gauge relative to the smooth metric of x₁. The reduced system is a quasilinear hyperbolic system for (g,φ), and the gauge condition propagates because the constraints hold. Standard Cauchy stability (Section 7) holds in H^s×H^{s−1}, s = 22 > 5/2: data close to x₁ in H²²×H²¹×H²²×H²¹ have a solution on the region, close to that of x₁ in C⁰(H²²)∩C¹(H²¹) along the leaves. So the induced data on Σ′ are close in H²¹×H²⁰×H²¹×H²⁰, with one derivative to spare; k contains only first derivatives of g and the fixed embedding. For smooth data the solution is smooth.
4. *Application.* For data in a neighborhood 𝒰₁ of x₁ the data on Σ_T satisfy the hypotheses of Theorem 1 with c₀ = c. This gives item 1. The lateral boundaries r = R_±±ε_M are space-like with outward future direction, so Ω_T is in the future domain of dependence of Σ_T, and by uniqueness it is contained in the development.

**Step 2: item 2.** For g_M, in the band R₋−ε_M ≤ r ≤ R₋−ε_M/2 we have F_M < 0, dr is time-like, and r decreases to the future: X(r) ≤ −c₀′X(t\*) for all future causal X, with c₀′ > 0 by compactness. Both null expansions of the spheres t\*,r = const are negative. Both properties persist under small C¹ perturbations of the metric. By Theorem 1, for 𝒰₁ small they hold for g for all t\* ≥ 0 in Ω_T (the constants of the estimates give a C¹-small difference g−g_M: at the initial slice by smallness, later by |b−b₀|+‖g̃‖ small). So these spheres are closed trapped surfaces.
Let p be in this band and let γ be a future causal curve from p. In Ω_T, r decreases along γ, so γ stays in r < r₀ until it leaves Ω_T through r = R₋−ε_M. *It does not return to Ω_T:* every past-directed causal curve from a point of Ω_T stays in Ω_T until it reaches Σ_T, since the lateral boundaries are future outflow boundaries. If γ returned to a point q ∈ Ω_T, then γ followed backward from q would have to stay in Ω_T until Σ_T, but it passes a point outside Ω_T before that. *It does not return to K:* K is achronal and p ∈ D⁺(K)∖K. So J⁺(p)∩A = ∅, and p ∈ 𝓑.

**Step 3: item 3.** Consider first x₁. Points of K with r ≤ r₀ have label u at most that of the center, so u < u_H by hypothesis, and v ≤ v_\*(u₀) < v_C. So p ∈ K∩{r ≤ r₀} has both labels strictly smaller than those of some late point of 𝒯 in Ω_T. Such a point is chronologically after p: join them by a curve with du, dv > 0. K∩{r ≤ r₀} is compact, and chronological relations are open, so finitely many timelike curves, ending at points of 𝒯 with t\* ≤ T₁, give for every p ∈ K∩{r ≤ r₀} a timelike curve to a point of {r = r₀, t\* < T₁+1}. All this happens in a compact region. By Cauchy stability up to t\* = T₁+1 it persists for data in a smaller neighborhood 𝒰₂. So no point of K with r < r₀ is in 𝓑, and points with r ≥ r₀ are not in 𝓑 by definition. Only chronological relations are used, since a relation given only by a null ray may be lost under perturbation.

**Step 4: item 4.** For null L, Ric(L,L) = 2(Lφ)² ≥ 0. By item 2 there is a closed trapped surface. Penrose's theorem applies. (Nothing is said about curvature blow-up or inextendibility.)

**Step 5.** Take 𝒰 := the interior of the set of data with properties 1–4; it contains 𝒰₁∩𝒰₂. The last paragraph of the theorem is Theorem 3(a) and 3(c) with N = 22. ∎

## 5.3 Size of the neighborhoods
No lower bound for the size of the neighborhood is proved. The statement of version 2 on the threshold of black hole formation is replaced by the following.

**Remark 5.1 [proved].** Let X = 𝒞^∞(K) with the metric of the H²²×H²¹×H²²×H²¹ norm and 𝒰\* ⊂ X the union of all open sets in which conclusions 1, 2, 4 of Theorem 5 hold for some M. If x_n ∈ 𝒰\* converge to x_\* ∉ 𝒰\*, then dist(x_n,X∖𝒰\*) ≤ dist(x_n,x_\*) → 0. No claim is made that a specific threshold family has a limit outside 𝒰\*.

## 5.4 Examples: data arbitrarily far from trapped
**Costa's theorem** (arXiv 2005.03434, Theorem 1; statement and proof read). Verbatim, with ϖ for the renormalized mass, Ω²dudv as in (4.1), and the numbering of the source:

> "Theorem 1. Let (M = Q ×_r S², g, φ) be a smooth spherically symmetric solution of the Einstein-scalar field system (6)-(7) with a cosmological constant Λ > 0. Assume there exist (double null) coordinates (u, v) : Q → ℝ², with ∂_u and ∂_v future oriented and g = −Ω²(u,v)dudv + r²(u,v)g̊, (1) where g̊ is the metric of the round 2-sphere. Assume also that C₀⁺ = {u = 0, v ≥ 0} is a future complete null line emanating from the timelike curve Γ := {r = 0} ⊂ Q and that Q⁺ := J⁺(C₀⁺) ∩ J⁺(Γ) coincides with the future maximal globally hyperbolic development of the data induced on C₀⁺. Let 0 < v₁ < v₂ be such that: (i) (0, v₁) ∈ J⁻(Γ̄), where Γ̄ is the closure of Γ in ℝ², (ii) r(0, v₂) < 1/√Λ, (iii) ∂_u r(0, v) < 0 and ∂_v r(0, v) > 0, for all 0 ≤ v ≤ v₂, and consider the dimensionless size δ₀ := (r(0, v₂) − r(0, v₁))/r(0, v₁), (2) and the dimensionless renormalized mass content η₀ := 2(ϖ(0, v₂) − ϖ(0, v₁))/r(0, v₂), (3) where ϖ : Q → ℝ is the renormalized Hawking mass (see (14)). Then, there are constants c₁, δ₁ > 0 such that, if δ₀ < δ₁ and η₀ > c₁δ₀ log(1/δ₀), (4) there exists u\* > 0 for which (u\*, v₂) ∈ Q⁺ is a marginally trapped sphere, i.e., ∂_v r(u\*, v₂) = 0, and all (u, v₂) ∈ Q⁺, with u > u\*, are trapped spheres, i.e, ∂_v r(u, v₂) < 0. Moreover, r(u\*, v₁) > 0, i.e., the marginally trapped sphere forms, along v = v₂, before (as measured by u) the sphere (u, v₁) reachs Γ."

(In the text extracted from the PDF the first occurrence of Γ in (i) is printed twice as Γ; the bar is lost, and I restored it from the words "closure of Γ".) *Dependence of the constants.* In the proof c₁ and δ₁ depend on the data only through α₀ = (2Λ/3)r(0,v₂)²/(1−Λr(0,v₂)²) (equations (59), (79), (82), (83) there). So for fixed r(0,v₂) and Λ they are fixed numbers. The matter normalization in (6), (7) is Ric = Λg+2dφ⊗dφ, as here.

**Proposition 5.2 [proved, given Costa's Theorem 1].** *For each δ ∈ (0,1) there is a smooth spherical datum on a ball K with (C1)–(C4), such that*
- *2ϖ/r ≤ δ on K, max_Kϖ ≤ δr₀;*
- *φ is constant, φ₁ = 0, and ϖ = const > 0 on an outer annulus {R₁ ≤ r ≤ r_K}, R₁ < r₀;*
- *the event horizon does not meet K: the center of K has u < 0 < u_H in the labels below.*

*So all conclusions of Theorems 4 and 5 hold for it, including item 3 of Theorem 5 and the assertion on data without Killing fields.*

*Proof.*
1. *Data on a cone.* Let r₂ := r₀/2, so α₀ = 2/9 and c₁, δ₁ are fixed. For small δ₀ let r₁ := r₂/(1+δ₀) and η₀ := 2c₁δ₀log(1/δ₀). Choose δ₀ < δ₁ so small that η₀ ≤ δ/16. Fix ψ ∈ C_c^∞((0,1)), ψ ≠ 0, and on the cone u = 0 put φ = 𝖺ψ((r−r₁)/(r₂−r₁)) as a function of r. Along an outgoing cone, ϖ_v = r²φ_v²/(2κ) and r_v = κF give
 - (5.2) dϖ/dr = ½r²Fφ_r² = ½r²(1−Λr²/3)φ_r²−rφ_r²ϖ, ϖ = 0 for r ≤ r₁.

 This is linear in ϖ. ϖ(r₂) is continuous in 𝖺, is 0 for 𝖺 = 0, and exceeds a fixed positive number for large 𝖺 (as 𝖺 → ∞, F → 0 at points where φ_r ≠ 0 up to the end of the support). So for small δ₀ there is 𝖺 with ϖ(r₂) = m₂ := η₀r₂/2. ϖ is nondecreasing as long as F > 0, and then ϖ ≤ m₂ and F ≥ 1−1/12−2m₂/r₁ ≥ ½ for r₁ ≤ r ≤ r₂. So F > 0 there throughout. Use an affine parameter v on the cone (Ω² = const on it). (4.2) gives r_v = r_v(0)exp(−∫rφ_r²dr) > 0. For r ≥ r₂, φ is constant and r_v is a positive constant, so the cone is future complete. Since (rr_u)_v < 0 for r < r₀ and rr_u = 0 at the center, r_u < 0 on the cone for 0 < r ≤ r₂.
2. *Costa's hypotheses.* Let v₁, v₂ be the values of v at r₁, r₂. (ii), (iii) hold. The data are de Sitter data up to a point slightly beyond v₁, so the development is exact de Sitter space for v ≤ v₁, u ≥ 0, up to the regular center. So the ingoing ray v = v₁ reaches the center at a limit point of Γ, which is (i). 2(ϖ(0,v₂)−ϖ(0,v₁))/r₂ = η₀ > c₁δ₀log(1/δ₀). Costa's theorem gives u\* > 0 and trapped spheres (u,v₂), u > u\* close to u\*.
3. *A strip to the past.* Fix v₃ > v₂ with r(0,v₃) < r₀. Extend the de Sitter region {v ≤ v₁} to −e ≤ u ≤ 0, with a regular label u. Solve the characteristic problem in [−e,0]×[v₁,v₃] to the past of the cone, with the given data on u = 0 and the de Sitter data on v = v₁. For small e > 0 a smooth solution exists, because the system is regular away from r = 0. It joins the de Sitter region smoothly, since the pulse vanishes near v = v₁. The constraint equations (4.2) propagate. As e → 0, the values of r, r_u, r_v, F, ϖ at (u,v) converge to their values at (0,v), uniformly in v ∈ [v₁,v₃].
4. *A space-like curve.* Let K₃ be a smooth space-like curve in −e < u < 0 from the center to v = v₃, smooth at the center, with u decreasing outward. For small e: r_v > 0 > r_u, F ≥ ⅓, 0 ≤ ϖ ≤ 2m₂, and 2ϖ/r ≤ δ/2 on K₃ (ϖ = 0 for v ≤ v₁). So r increases along K₃. Let r̃₂ be its radius at v = v₂ and r̃₃ < r₀ at v = v₃. Since r_u < 0, r̃₂ ≥ r₂.
5. *Exact exterior.* Let (φ₀,φ₁,k_T)(r), r ≤ r̃₃, be the functions of Lemma 3.1 for K₃. For small w > 0 let χ(r) = 1 for r ≤ r̃₂+w and = 0 for r ≥ r̃₂+2w. Replace φ₀′ by χφ₀′ and φ₁ by χφ₁, keep k_T for r ≤ r̃₂+2w, and solve for ϖ. Nothing changes for r ≤ r̃₂+w. For r̃₂+w ≤ r ≤ r̃₂+2w the right side of the ϖ-equation is bounded independently of w (it contains φ₀′ and φ₁ but no derivatives of them, and no derivative of k_T), and it is ≥ 0 where F ≥ 0, since x² ≥ y². So the added mass is O(w). Fix w so that ϖ ≤ 3m₂ and F > 0 there, and put R₁ := r̃₂+2w < r₀. For r ≥ R₁, φ is constant, φ₁ = 0, and ϖ = M₀′ ∈ (0,3m₂]. Here M₀′ ≥ ϖ(v₂ on K₃) > 0. For r ≥ R₁ continue y = rk_T smoothly to some r_K > √(3/Λ), with y arbitrary for r ≤ r₀, and y > 0, y² > −F_{M₀′} for r ≥ r₀. This is possible, because F_{M₀′}(r) > 0 for R₁ ≤ r ≤ r₀. By (3.1): r_v ∼ y+x > 0 on K, and r_u < 0 for r ≤ r₀. This is the datum K.
6. *(C1)–(C4).* (C1), (C2) are clear. max_Kϖ = M₀′ ≤ 3m₂ = 3η₀r₀/4 ≤ δr₀/16, and 2ϖ/r ≤ δ on K, since r ≥ r₁ where ϖ > 0. So M₀′ < 1/(3√Λ) = r₀/3, (C3). *(C4):* K is unchanged for r ≤ r̃₂+w, which contains K∩{v ≤ v₂} in its interior. So the development of K contains the development of K₃∩{v ≤ v₂}. This consists of the strip and of Costa's Q⁺∩{v ≤ v₂}. So it contains the trapped spheres (u,v₂), u > u\* near u\*.
7. *The horizon starts after K.* Let u_H, v_C, M be as in Theorem 4 for K. By Lemma 4.5 the ray v = v_C starts on K with r > r₀, and K has r = r̃₂ < r₀ at v = v₂, so v₂ < v_C. Suppose u_H ≤ 0. Let q be the first point of the ray u = u_H with v ≥ v₂. If q ∈ K, then r(q) ≥ r̃₂ ≥ r₂. Otherwise q = (u_H,v₂), and r(q) ≥ r(0,v₂) = r₂, since r_u < 0 for r < r₀ (Lemma 4.3(d)). r is nondecreasing on 𝓗 with limit r₋(M) ≤ r₋(M₀′). So r₋(M₀′) ≥ r₂. But F_{M₀′}(r₂) = 11/12−2M₀′/r₂ > 0 and r₂ < r₀, so r₋(M₀′) < r₂, a contradiction. So u_H > 0. The center of K has u < 0. ∎

*Remark.* For this datum the trapped sphere forms in the evolution, all points of K are outside 𝓑, and the same holds for all nearby data without symmetry.

## 5.5 The glued example
Version 2 mentioned a datum obtained by characteristic gluing. **It is not used any more.** The repaired version is: by arXiv 2611.34542, Theorem B1 (read: "For any k ∈ ℕ, m ≥ 0, c₁, c₂ ∈ [0,1], with c₁ < c₂, and r_H(c₁) < R_i < r_H(c₂), the Schwarzschild–de Sitter static sphere of extremality index c₁ and radius R_i […] can be characteristically glued to the Schwarzschild–de Sitter black hole horizon sphere of extremality index c₂ […] to order k within the Einstein-scalar field model"; Theorem C1 there concerns the cosmological horizon), a de Sitter sphere can be glued to a black hole horizon sphere. One then needs a solution in a strip to the past of the glued cone of a width that is uniform as the last sphere is moved slightly inside the horizon, a space-like ball in it, an exact exterior continued beyond √(3/Λ) (as in step 5 above), and constrained smoothing (3.1). *Status: conditional on the uniform backward strip construction*, which I have not written.

# 6. What kind of weak cosmic censorship statement this is

Theorem 5 gives stable examples of gravitational collapse with a regular future exterior, for Λ > 0, with a matter field, and under perturbations without symmetry. The spherical solution may have a long nonlinear phase before the trapped sphere forms. The result is not:
1. a statement on generic data. The open set is a union of neighborhoods of spherical data; no density is proved;
2. a statement for Λ = 0;
3. a statement on completeness of a conformal boundary at infinity. The region Ω_T ends slightly beyond the cosmological horizon;
4. an exclusion of singularities visible from other parts of an exterior extension;
5. a statement on data that do not satisfy (C4), on data at the threshold of trapped surface formation, on the interior, or on strong cosmic censorship.

Formation of a trapped sphere and absence of the horizon from the initial ball are separate properties. Proposition 5.2 gives data with both.

# 7. Inputs

| input | used for | read at the source? |
|---|---|---|
| Hintz–Vasy 1606.04014: Theorem 5.4, Proposition 5.7, Theorem 5.14 with the proof in Section 5.2, Proposition 3.10, proof of Theorem 11.2 | Theorem 1 | yes: statements, and Section 5.2 except the details delegated there to Hintz–Vasy 2016 |
| Hintz–Vasy: mode stability, constraint damping, spectral gap (their Section 4, proofs in Sections 7–10), radial and trapping computations (Section 9) | Theorem 1 | statements only; proofs not checked |
| Hintz 1612.04489, Remark 1.2 | context only | yes |
| Dyatlov 1010.5201, Theorem 1 | second proof of Lemma 1.4 | statement yes |
| Hintz–Petersen–Vasy 2508.06620, Assumption 1.2, Theorem 1.4; Hintz 2608.25868, Theorem 1.1 | Theorem 2 only | statements yes. The assumption itself is not verified |
| Aronszajn 1957, main theorem and Remark 3 | Theorem 3 | Remark 3 yes, in a scan with damaged formulas; proof not checked |
| Analyticity of smooth solutions of analytic nonlinear elliptic systems (Morrey 1958; Douglis–Nirenberg); Cauchy–Kovalevskaya theorem | Theorem 3(c) | not opened (textbook results); not checked |
| Local existence for the characteristic problem of the spherical system away from r = 0 | Lemma 4.1, Proposition 5.2 | standard, not opened |
| 2611.34542 Section 7; Kommemi 1107.0949 Theorem 1.8 | origin of Lemma 4.1. Not needed, since a proof is given | statements yes |
| Cauchy stability for quasilinear wave equations in H^s×H^{s−1}, s > 5/2, with propagation of the wave gauge; geometric uniqueness | Theorem 5 | standard, not opened |
| Penrose's incompleteness theorem | Theorem 5, item 4 | standard, not opened |
| Costa 2005.03434, Theorem 1 | Proposition 5.2 | yes: statement and proof, except the breakdown criterion cited there (Costa–Girão–Natário–Silva) |

Christodoulou's 1991 paper is no longer used.

# 8. Final statements and exact hypotheses

- **Theorem 1 [proved, given Hintz–Vasy].** Λ > 0, M > 0, 9ΛM² < 1. Smooth constrained data on Σ₀, with no symmetry, within ε of (h_{b₀},k_{b₀},c₀,0) in H²¹×H²⁰×H²¹×H²⁰, ε independent of c₀, have a solution on [0,∞)_{t\*}×Y that converges exponentially, in all derivatives, to a slowly rotating Kerr–de Sitter metric and a constant scalar.
- **Theorem 2 [conditional on Assumption 1.2 of Hintz–Petersen–Vasy at b₀].** The same near any subextremal b₀, in a sufficiently high Sobolev norm.
- **Theorem 3 [proved, given the elliptic and analytic inputs].** x₁ smooth constrained data on a closed ball, N ≥ 4. (a) Every smooth scalar pair near that of x₁ in H^N×H^{N−1} is attained by smooth constrained data near x₁. (b) A continuous parametrization by free conformal data is onto a neighborhood. (c) If x₁ is spherical with an annulus on which r is a coordinate, φ is constant, φ₁ = 0, and ϖ ≠ 0, then arbitrarily near x₁ there are data for which no nonempty open subset of some neighborhood of a subannulus has a nonzero Killing field.
- **Theorem 4 [proved].** Smooth spherical data on a ball with regular center and: (C1) r strictly increasing from 0 to r_K > √(3/Λ), r_v > 0; (C2) r_u < 0 where r ≤ Λ^{−1/2}; (C3) max ϖ < 1/(3√Λ); (C4) a sphere with r_v ≤ 0 in the future development. Then the region between the two horizons and uniform collars beyond both exist for all time, the horizons are affinely complete, and (g,φ) converges in all derivatives to (g_M,c), 0 < M ≤ max ϖ, with one constant c. No rate.
- **Theorem 5 [proved, given Theorems 1, 3, 4, Cauchy stability, Penrose's theorem].** Each datum of Theorem 4 has a neighborhood in all smooth constrained data on K, open for H²²×H²¹×H²²×H²¹, in which the exterior exists forever and converges exponentially to Kerr–de Sitter, closed trapped surfaces exist in the restricted region (5.1), and noncompact extensions are future null incomplete. If the horizon of the spherical datum does not meet K, no point of K is in the region (5.1), for all data in the neighborhood.
- **Proposition 5.2 [proved, given Costa's Theorem 1].** Data as in Theorem 5, with horizon disjoint from K and exact Schwarzschild–de Sitter annulus, exist with sup 2ϖ/r as small as desired.

*Not resolved or not claimed:* Assumption 1.2 in Theorem 2; the glued example (5.5); size of the neighborhoods; density; generalization of (C1) to smaller balls; Λ = 0.

# 9. What a referee should check first

1. **Proposition 4.12, Step 2**: the order of choices ε, V, η, and the claim that P depends continuously on v and starts below 1. Then Steps 3, 4, and 6 (the collar is filled).
2. **Lemma 4.3 and Lemma 4.4.** They replace all first-zero arguments of version 2, and they remove the exact exterior from the hypotheses. The point to test is (a): the ingoing ray from K to a point with r ≥ r₀ stays in r ≥ r₀.
3. **Proposition 4.13, Step 3**: in the induction, κ at time order m is found before ω at time order m, and the boundary value at ρ₂ needs β only up to order m−1, except in the last product βξ.
4. **Proposition 4.14**: signs in (4.20) and monotonicity of r_H and r_C (Lemma 4.9).
5. **Proposition 4.11**: the comparison of radii on the outer side.
6. **Lemma 1.3**: that (5.32) of Hintz–Vasy is used only in the three ways listed. **Proposition 1.6**: the exponents.
7. **Theorem 3(c), steps 3 and 4**: analyticity on the subannulus and simple connectedness of 𝒰.
8. **Proposition 5.2, steps 2, 6, and 7**, and that Costa's constants depend only on Λr(0,v₂)².
9. The status of Cauchy stability as used in 5.2 (compact region, lateral boundary).
