# Inversion of the vertex and the cone (ambient) picture (2026-12-30)

One author (AI), no second reader. Scripts and logs in `inversion/`: `spin2.py`, `symbolic.py`, `filling.py`, `mode.py`.
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC** (exact computation); **NUMERICAL** (double precision); **CONDITIONAL**; **CITED**; **CONJECTURE**; **OPEN**; **REFUTED**.
[BC] = BOTH_CONES.md, [C] = CENTER.md, [VV] = VACUUM_VERTEX.md, [Mod] = MODULI.md, [2+2] = TWO_PLUS_TWO.md, [ID] = IDEA_DYNAMICS.md, [Int] = INTERFERENCE.md, [HD] = HIGHER_DIM.md.
O, P, N, H, K as there; L_Kg = 2g. A perturbation of rate ν has size s^ν relative to g at distance s from O; λ = −ν. D = spacetime dimension, n = D−2.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | On flat space, inversion maps rate λ at O to rate 2−λ. It maps N to past null infinity, H to future null infinity, and O to timelike or spatial infinity. For spin 2 this local conformal covariance holds in D = 4 only | PROVED; dimension test SYMBOLIC (Section 1) |
| 0.2 | The pairing λ ↔ 2−λ is realized by inversion on flat space. Inside P one must compose with x → −x. The logarithm of [Mod] at N is the known failure of peeling for news ~ v⁻² | PROVED at linear order; the comparison is CITED (1.3, 1.4) |
| 0.3 | [Int] 2.1 is **not** the statement that small data scatter. Scattering permits the inverted echo, which is a decaying tail. Smoothness of null infinity excludes it | PROVED (1.5) |
| 0.4 | **There is no nonlinear inversion in D = 4.** If g and Θ²g are both Ricci-flat with Θ not constant, g is flat or has a parallel null vector field. In D ≥ 5 exactly one more class exists: cones over Einstein metrics. Some are not flat, and inversion is exact on them | PROVED (Theorem 1). Brinkmann's theorem; the D = 4 part is classical |
| 0.5 | In every dimension, a vacuum metric with a non-null homothety orthogonal to hypersurfaces is a cone over an Einstein metric. In D = 4 it is flat | PROVED (Theorem 2). D = 4 is McIntosh's theorem, already in [BC] 1.2 |
| 0.6 | **The An–Zhang solutions in D = 6 are cones** over 5-dimensional Einstein metrics on B³×S². This gives a structural proof of [HD] 3.2 (smooth at N ⇔ equal radii). An independent code reproduces the smooth members | PROVED; NUMERICAL (3.2, 3.3) |
| 0.7 | The smooth naked members are **not** smooth at H. The radii differ there, so a term w² log w occurs | NUMERICAL + PROVED criterion (3.3) |
| 0.8 | **Theorem 3 (instability of cones).** In D ≥ 5, a nonflat vacuum cone with regular center and smooth N, whose section of N carries an Einstein metric in its conformal class, has a smooth physical growing mode of rate exactly D−3. This explains the rate 3/2 that [HD] 4.1 found in all smooth members without a proof | PROVED, one step on regularity in outline; SYMBOLIC and NUMERICAL checks |
| 0.9 | In D = 4 a nonflat vertex has a homothety with twist. On the quotient it is a 3-dimensional Einstein equation with a massive one-form A. Where K is timelike, two **positive** integral identities hold. They have boundary terms | PROVED, checked on Kasner (Section 4) |
| 0.10 | The inverted Bondi mass is monotone near O, but it has scale weight 3. It tends to 0 for every echo and gives no compactness | PROVED at linear order (5.1) |
| 0.11 | A monotone quantity whose equality case is "cone": the volume density along rays into O, divided by τ^{D−1}. If it is bounded, rescaled limits are cones, so flat in D = 4 | PROVED given limits (Theorem 5). No bound is known |
| 0.12 | (C) and (S) stay **OPEN** | – |

**Plain meaning.** We turned the singular point inside out, so that it sits at infinity, where gravity is well understood. For weak waves this works exactly and explains several earlier findings. For strong gravity in four dimensions no such map exists. The same calculation shows what is special in six dimensions: the known visible singularities there have a simple cone shape. We proved that a class of these cones, which includes all the smooth ones computed so far, is always unstable. In four dimensions the cone shape exists only in empty flat space.

**Implication:** the six-dimensional examples use a mechanism that four dimensions excludes. The four-dimensional problem is only the twisted case, and inversion says nothing about it. **Verdict: good for understanding the six-dimensional examples, neutral for (C) and (S).**

---

## 1. Flat inversion: exact dictionary

### 1.1 The maps
Signature (−+++), x·x = r²−t², I(x) = x/(x·x), J(x) = −x/(x·x), Ω = 1/|x·x|. Then I\*η = J\*η = Ω²η. With u = t−r, v = t+r one has x·x = −uv.

| region near O | map | image | point or cone near O | image |
|---|---|---|---|---|
| P (u<0, v<0) | J: u′ = 1/v, v′ = 1/u | P | O | past timelike infinity |
| | | | N (v → 0) | past null infinity, advanced time v′ = 1/u < 0 |
| exterior (u<0<v) | I: u′ = −1/v, v′ = −1/u | exterior | O | spatial infinity |
| | | | N | past null infinity, v′ > 0 |
| | | | H (u → 0) | future null infinity, u′ < 0 |

*Correction of the task text:* I alone maps P to the **future** of O. To stay in P one must add x → −x. On P = {τy: τ > 0, y ∈ ℍ³}, J is τ → 1/τ with y fixed.

### 1.2 Fields
> **Proposition 1 [PROVED; spin 2 also SYMBOLIC].** *(i) If □φ = 0 then φ̃ = Ω·(φ∘J) satisfies □φ̃ = 0, and (r′φ̃)(x′) = (rφ)(x), x = J(x′). (ii) Let D = 4 and let W_abcd be a linearized Weyl field (divergence and Bianchi equations on flat space). Then W̃ = Ω^{−1}J\*W (all indices down) is one too. (iii) If φ, or the metric perturbation behind W, has rate ν, the image has rate −2−ν, that is λ ↦ 2−λ.*

*Proof.* (i) Conformal covariance of □ in dimension 4, and r′ = r/|x·x|. (ii) In spinors φ_ABCD ↦ Ω^{−1}φ_ABCD preserves the massless equation, and each of the two ε in W gives a factor Ω. (iii) J reverses scaling. The components of W in a fixed frame have degree m = ν−2. So J\*W has weight −(m+4), W̃ has weight −(m+2), and its frame components have degree −m−6. Hence ν′ = m′+2 = −2−ν. ∎

- *Dimension* (`spin2.py`, one exact plane-wave field in each of D = 4, 5, 6). Try W̃ = Ω^wJ\*W. In D = 4 the exponent w = −1 solves both equations. In D = 5, 6 the divergence equation needs w = 0, 1, and then the Bianchi equation fails. **So linearized gravity has this local inversion symmetry in D = 4 only.** On single modes the reflection ν ↔ −n−ν exists in every dimension (3.4).

### 1.3 Regularity
Because rφ is invariant, with y = distance to N and r′ ~ 1/y along a line v′ = const:

| near O | near infinity |
|---|---|
| smooth at N | r′φ̃ smooth in 1/r′ at past null infinity (peeling to all orders) |
| y log y, or y^p | log r′/r′, or r′^{−p} |
| regular center before O, rate ν | regular center, decay of φ̃ like (distance)^{−2−ν} at timelike infinity |
| O a regular point (ν = 0, 1, 2, …; for W degree k ≥ 0) | decay exponents 2, 3, 4, … at timelike infinity; for W̃ degree −6−k |
| smooth at H | smooth at future null infinity near spatial infinity |

**(i) The pairing.** Inside P the image of a mode τ^νF(y) is τ^{−2−ν}F(y), with the same F. F smooth at N for ν (no singular branch) gives |v|^{−1−ν} at N for the partner, with zero smooth branch. This is the rule A′ = 0 of [2+2] 2.2. Divided by Γ(−ν) and extended by zero, it is the supported dual solution of [ID] Theorem 2. *Check:* a harmonic polynomial p of degree k gives p·δ^{(k)}(x·x), multiplicity (k+1)². This is the first row of the table in [ID] 2.4 [PROVED].
- So the pairing is not inversion plus time reversal of the physical solution. J reverses the direction of *scaling*. In log τ it is the time reversal of the static metric τ^{−2}g.
- **Range of validity.** This uses that τ^{−2}g is static, that is, K is orthogonal to hypersurfaces. This holds for flat space, test potentials, and spherically symmetric matter models. A nonflat vacuum vertex in D = 4 never has it (Theorem 2). There the pairing persists, since it needs only the weight of the symplectic form, but no map realizes it.

### 1.4 The logarithm at N is the failure of peeling
> **Proposition 2 [PROVED, linear].** *Let α = R(∂_u,·,∂_u,·) on N, ζ = the perturbation of the conformal class of the sections of N, so rα = c(uζ)″, r = |u|/2. Let 𝒩(v′) be the news of W̃ at past null infinity, with 𝒩 → 0 as v′ → −∞. Then, up to the same constant c,*
>  (1.1) 𝒩(1/u) = −[u³ζ′(u) − ∫₀^u s²ζ′(s)ds].

*Proof.* The component of W̃ at null infinity is r′α̃ = r u⁴α, and it is d𝒩/dv′ with d/dv′ = −u²d/du. Differentiate (1.1). ∎ (SYMBOLIC check.)
- For scale-invariant data ζ′ = a(ϑ)/u, a = trace-free part of L_Yγ for a drift Y. So 𝒩 = −½a u² = **−½a/v′²**.
- In [Mod] Theorem 1 and [2+2] (2.2) this datum gives a logarithm at N, and Weyl components ~1/y. The image is a news function ~v⁻² and loss of one power of r in the peeling hierarchy. This is the rate in Christodoulou's argument against smooth null infinity: mass loss given by the quadrupole formula for infalling masses (CITED through arXiv:2105.08079, introduction read; the power v⁻² is from memory).
- **So the answer to (ii) is yes:** [Mod]'s logarithm is the standard logarithm caused by a tail of the news. The difference is that in [Mod] the condition concerns *all* smooth data, and at infinity it concerns generic physical data.
- The scalar coefficient ½Δf of [Mod] (1.2) is the critical conformally covariant operator (order 2 on the 2-sphere). It is the residue at n of the scattering operator of hyperbolic space (Graham–Zworski, CITED from memory).

### 1.5 Echoes and scattering
An echo at O has ν = iω. Its image has size (distance)^{−2+iω}, so it **decays**. News of the form v⁻²·(periodic function of log|v|) is small and integrable. Scattering theory and the stability of Minkowski space do not exclude it. The exclusion in [Int] Proposition 1 is that *null infinity is not smooth* for this news, by the same tail as in 1.4.
- So (iii) of the task is REFUTED in the proposed form. The correct translation: "no echoing linear wave is smooth at center and N" ⇔ "a scale-periodic tail at timelike infinity makes null infinity non-smooth".
- The statement that *does* correspond to small-data global existence is Cauchy stability of the regular point O. For conformally covariant equations the two are the same theorem (conformal method; CITED from memory).
- **Main asymmetry.** Rate 0 at O is neutral, so the nonlinear problem at O has strong field at every scale. Its image has rate 2, so the nonlinear terms at infinity die out. Inversion exchanges a critical problem and a subcritical one. For this reason the good theory at infinity does not transfer.

---

## 2. No nonlinear inversion in dimension four

> **Theorem 1 [PROVED].** *Let (M^D,g), D ≥ 3, be Ricci-flat, s > 0 not constant, and s^{−2}g Ricci-flat. Then ∇²s = φg with φ constant, and |∇s|² = 2φs. Either*
> *(a) φ ≠ 0: X = ∇s/φ is a gradient homothety, g is a cone over an Einstein metric where X is not null, and s^{−2}g is the same cone with radial variable 1/ρ, up to a constant; or*
> *(b) φ = 0: ∇s is null and parallel.*
> *If D = 4, then g is flat in case (a). If D ≥ 5, nonflat examples exist in case (a).*

*Proof.* Ric(s^{−2}g) = Ric(g)+(D−2)s^{−1}∇²s+[s^{−1}□s−(D−1)s^{−2}|∇s|²]g. The trace-free part gives ∇²s = φg. The rest gives 2φs = |∇s|². Commuting derivatives gives (D−1)∇φ = −Ric(∇s) = 0. In (a), ∇X = id, so g = ±dρ²+ρ²h with h Einstein, s = φX²/2 is proportional to ρ², and s^{−2}g is the inverted cone. For D = 4, h is a 3-dimensional Einstein metric. It has constant curvature, so g is flat. For D ≥ 5 take h Einstein without constant curvature. ∎

- **Consequence.** A nonflat vacuum vertex in the sense of [BC] (Z) in D = 4 has no conformal map to a second vacuum metric. (Case (b), plane-fronted waves, is not of type (Z): there K vanishes on a generator, [BC] Theorem 1.)
- *Friedrich's equations.* They remain regular for the triple (Θ²g, Θ, Weyl tensor), with Θ = ρ^{−2}. But they describe the *same* metric g, near its own vertex. For a homothetic g the end τ → ∞ is isometric up to scale to τ → 0. So "infinity" of g is not asymptotically flat. It is a second copy of the vertex problem. No smallness is gained.

---

## 3. Cones over Einstein metrics

### 3.1 Dictionary and dimension count
> **Theorem 2 [PROVED, D ≥ 3].** *Let g be Ricci-flat, L_Kg = 2g, K non-null and orthogonal to hypersurfaces. Then g = ε dρ²+ρ²h, K = ρ∂_ρ, Ric(h) = εn·h, with n = D−2. If D = 4, g is flat.*

*Proof.* Choose T with K = ∂_T and slices orthogonal to K. Then g = e^{2T}(εN²dT²+h̄) with N, h̄ independent of T. The mixed component of the Ricci tensor is n∂_iN/N = 0. So N is constant. ∎

| region | K | section metric h (dimension n+1) | D = 4 (n = 2) | D = 6 (n = 4) |
|---|---|---|---|---|
| P | timelike, ε = −1 | Riemannian, Ric = −n h: Poincaré–Einstein filling | hyperbolic ℍ³ | 5-dimensional, not rigid |
| exterior | spacelike, ε = +1 | Lorentzian, Ric = +n h: de Sitter type | de Sitter dS₃ | 5-dimensional, not rigid |
| N, H | null | conformal infinity, dimension n | S² | 4-manifold |

- **Correction of the task text.** In D = 4 the conformal infinity has dimension **2**, not 3. The undetermined term has order n = 2 in the defining function x, and x² ~ distance to N. So it is of order one at N and causes no logarithm. There is no obstruction tensor for n = 2.
- For a cone, the undetermined term is trace-free **and** divergence-free. On S² such a tensor is zero. So a cone has no free data, and STRAIN_TRAP's free data (γ,Y) are data for metrics that are *not* cones. The trace-free tensors h without divergence condition of Rodnianski–Shlapentokh-Rothman (1705.09674) give a homothety that is null on N but not orthogonal to hypersurfaces off N.
- In D = 6 the obstruction to smoothness at N is the Bach tensor of the 4-dimensional section. The undetermined term has order 4.

### 3.2 The An–Zhang solutions are cones
With symmetry SO(3)×SO(3) the orbits have codimension 2. K commutes with the symmetry and is tangent to the 2-dimensional orthogonal space, so K♭∧dK♭ = 0. By Theorem 2, each homothetic vacuum solution in this class is a cone wherever K is not null [PROVED]. In P: h = dr²+a²dΩ+b²dΩ̄ on B³×S², a(0) = 0, b(0) = b₀, Ric = −4h.
- *Smoothness at N ⇔ the conformal class of S²×S² with radii (a:b) is Bach-flat ⇔ equal radii.* [HD] 3.2 found this from a linearization and called the geometric reason "consistent, not used". Here it follows from the Fefferman–Graham expansion.

### 3.3 Independent computation [NUMERICAL], `filling.py`
Six roots of "equal radii" were found for 3·10⁻⁵ < b₀ < 2. I continue r → η+iπ/2 through complex r. A logarithm at N would give a complex result.

| b₀ | largest imaginary part | exterior | S/R at H | y at H = (2/3)(1+R²/S²) | [HD] 3.3 |
|---|---|---|---|---|---|
| 0.465664 | 10⁻¹⁴ | singular before H | – | – | member 0, trapped |
| 0.0802024 | 10⁻¹⁵ | singular before H | – | – | member 1, trapped |
| 0.0157436 | 10⁻¹⁵ | reaches H | 1.27288 | 1.0781 | 1.0781 |
| 0.00310771 | 10⁻¹⁵ | reaches H | 0.97920 | 1.3620 | 1.3620 |
| 0.000613585 | 10⁻¹⁵ | reaches H | 1.00185 | 1.3309 | 1.331 |
| 0.000121147 | 10⁻¹⁵ | reaches H | 0.99984 | 1.3335 | 1.334 |
| 0.0188924 (control, unequal radii) | 5·10⁻⁸ | reaches H | 1.348 | 1.033 | – |

Ratios of successive b₀²: 25.6643, 25.6525, 25.6521 at the end; predicted exp(4π/√15) = 25.6520.
- **New:** the radii at H are not equal. So H carries a term w² log w for all four naked members (this answers [HD] 8.5). No solution in this list is smooth at both N and H.

### 3.4 A growing mode on every such cone
> **Theorem 3 [PROVED; regularity at N in outline].** *Let g = −dτ²+τ²h be a Ricci-flat cone, D = n+2 ≥ 5, h complete with Ric = −n h, regular interior, N smooth, and let the conformal class at N contain an Einstein metric g₀. Then g is flat, or the linearized vacuum equations have a smooth solution on P∪N, regular at the center, that is not a gauge solution and grows relative to g like τ^{−(D−3)}.*

*Proof.*
1. *Gauge solution of rate 1.* Let Δ_hf = (n+1)f, f ~ x^{−1} at infinity, where x is the defining function for g₀. It exists and is unique, since Δ_h−(n+1) is negative. The field X = ∇(τf) gives ½L_Xg = τk, **k = ∇²f−f h**. Its trace is 0 by the equation. Its divergence is ∇Δf+Ric(∇f)−∇f = (n+1−n−1)∇f = 0. So k is transverse and trace-free.
2. *Reflection.* For transverse trace-free k the tensor τ^{2+s}k solves the linearized equations iff s(s+n) is a fixed eigenvalue. Since s = −1 solves, **s = −(n−1) solves too**. So τ^{3−n}k is a solution of rate n−1 = D−3.
3. *Not gauge.* For D ≥ 5, s ≠ 0, −1. If τ^{2+s}k = L_Xg with X of degree s+1, the ττ part gives X^τ = 0 and the τi part gives X = 0. (A general X can be made homogeneous, modulo Killing fields.)
4. *k ≠ 0.* If k = 0 then ∇²f = f h, and f > 0 has a minimum. So h = dr²+sinh²r dω² by completeness, h is hyperbolic, and g is flat.
5. *Smooth at N.* A solution of rate −s must have the branch x^{−s} = x^{n−1} in an orthonormal frame, times a smooth even function of x. For Einstein g₀ with constant c: the metric is h = x^{−2}(dx²+(1−cx²)²g₀+x^ng_n+…), g_n trace-free and divergence-free, and f = x^{−1}(1+cx²)+O(x^{n+1}). The first part of h with the first part of f gives k = 0. So the possible branch x¹ vanishes, and k = x^{n−1}(const·g_n+(term of f of order x^{n+1})+…). The trace of the correction starts at order x^{2n}, so the resonance at x^{n+1} in f gives no logarithm for n ≥ 3. Smoothness of N excludes odd or logarithmic terms in h. ∎

- *Checks.* SYMBOLIC reduction, evaluated exactly to 15 digits at one point of the constraint surface (`symbolic.py`): on dr²+a²dΩ+b²dΩ̄ the linearized Ricci tensor vanishes for s = −1 and s = −3, and not for the control s = −2. NUMERICAL (`mode.py`): on the four smooth cones tested, e^{3r}k tends to a nonzero constant. At unequal radii it grows, as step 5 predicts.
- **Comparison.** For D = 6 the rate is 3 in 6-dimensional proper time, so 3/2 in the units of [HD]. [HD] 4.1 found 3/2 to 10⁻¹¹ and had no proof. The theorem also explains why [HD] saw other values for a non-integer dimension of the inner sphere: there smoothness at N does not select an Einstein conformal class.
- *Meaning.* The mode is the inverted image of the shift of O. In flat space the shift has k = 0. The rate D−3 is that of a mass term M/r^{D−3}.
- *D = 4.* The reflection fixes the rate 1, and k = 0. **The argument gives nothing in D = 4**, and it needs nothing, since all cones are flat.
- *Scope.* Cones whose class at N contains no Einstein metric are not covered.

### 3.5 Is this the dimension-four input that [HD] asks for?
**Partly.**
- *Yes:* the property is "3-dimensional Einstein metrics have constant curvature". It is false in dimension 5. It removes, in D = 4, the whole mechanism of the D = 6 examples. It is a statement that holds in dimension four and fails in dimension six.
- *No:* it is McIntosh's theorem and was already used in [BC] 1.2. It says nothing on homotheties with twist (dK♭ ≠ 0), and Kasner shows that these exist with smooth P∪N.
- **So the D = 6 examples are no evidence for or against twisted vertices in D = 4.** The demand "a proof must use dimension four or stability" is met for cones by Theorem 2. For twisted vertices no D = 6 test case is known.

---

## 4. Homotheties with twist: the reduced system

### 4.1 Equations
Where K is not null, choose T with g = e^{2T}(ε(dT+A)²+q), K = ∂_T, q a metric and A a one-form on the 3-dimensional quotient (dimension n+1 in general), F = dA, |F|² = F_ijF^ij. No scalar remains, since a shift of T absorbs |K|². This is the form used in [Rep] (through [BC] 1.3).
> **Proposition 3 [PROVED; residuals < 10⁻²⁰ on Kasner (−1,2,2)/3 at one point of each region].** *Ric(g) = 0 is equivalent to*
>  (4.1) div A = n|A|² − (ε/4)|F|²,
>  (4.2) D^jF_ij = nF_ijA^j + 2nεA_i,
>  (4.3) Ric(q)_ij = nε q_ij + (ε/4)|F|²q_ij + (ε/2)F_ikF_j^k − n(D_(iA_j)+A_iA_j).
> *A = 0 if and only if g is a cone.*

*Proof.* Conformal change with factor e^{2T} and the reduction formulas for a unit Killing field. The Hessian of T has components 0, (ε/2)F_ijA^j, −D_(iA_j). ∎

### 4.2 Positive identities in the region where K is timelike
There ε = −1 and q is Riemannian. Contract (4.2) with A; the term F_ijA^iA^j is zero:
 (4.4) **div A = n|A|²+¼|F|²**, (4.5) **−D_j(F^ijA_i) = ½|F|²+2n|A|².**
> **Corollary 4 [PROVED, every D].** *Let U be a compact region of the quotient on which K is timelike up to the boundary, containing the center. If ∮_{∂U}A(ν) ≤ 0, or if A(ν) or F(ν,A) vanishes on ∂U, then g is a cone over U. In D = 4 it is flat there.*

- These have a sign without any smallness, unlike the balance integrals of [BC] 3.1. They hold in all dimensions. The dimension enters only in the last step.
- *Where it stops.* With μ = −|K|², A(ν) = (dT+A)(ν)−½∂_ν log μ. At the surface K² = 0 the term −½∂_ν log μ is positive and diverges. So the boundary term can always pay. This surface lies inside P or on N, and by [VV] Corollary 2 K is spacelike in a part of P for every nonflat vertex.
- *Control:* flat space with K = scaling + rotation has A ≠ 0 and satisfies (4.4) with a positive boundary term. So the identity alone gives no contradiction.

### 4.3 Where K is spacelike
ε = +1, q Lorentzian. For a null vector ℓ of q: Ric(q)(ℓ,ℓ) = ½|F(ℓ,·)|² − n(D_ℓA_ℓ+A_ℓ²). The first term is ≥ 0. The second has no sign. (4.4) becomes div A = n|A|²−¼|F|², without sign. **So the reduced system is not Einstein gravity with matter that satisfies an energy condition.** Positivity theorems and 3-dimensional rigidity do not apply directly [conclusion for this form of the reduction]. In dimension 3, q has no wave degrees of freedom of its own. Both degrees of freedom are in A.

---

## 5. Mass loss, monotone quantities, and (C)

### 5.1 Inverted Bondi mass
For a scalar field the energy flux at past null infinity becomes ∫|∂_{v′}(r′φ̃)|²dv′ = ∫_N u²|∂_u(rφ)|²du dω. This is the flux of the special conformal field u²∂_u+v²∂_v. For gravity (1.1) gives
 (5.1) ∫|𝒩|²dv′ = ∫_N |u³ζ′−∫₀^us²ζ′ds|² u^{−2}du [PROVED, linear].

| quantity on N | form (r ~ \|u\|) | scale weight | behavior on an echo |
|---|---|---|---|
| curvature energy ([C] 3.1) | ∫r²\|α\|² | −1 | must grow; gives gain = 1+loss |
| log of dr/ds (focusing) | ½∫r\|σ\|² | **0** | grows linearly in log scale |
| mass flux through N | ∫r²\|σ\|² | 1 | tends to 0 |
| inverted mass flux (5.1) | ~∫r⁴\|σ\|² + nonlocal term | 3 | tends to 0 |

- All of them are monotone, since their densities are ≥ 0. Compactness needs weight ≤ 0 **and** an a priori bound. The inverted mass has the bound and the wrong weight. The focusing functional has the right weight and no bound.
- *Reason.* Mass has weight 1. At infinity the rescaled mass M/R tends to 0, so every blow-down of an asymptotically flat end is flat. At O the same quantity m/R is not controlled as R → 0. Inversion of the field does not change this. **So the known compactness at infinity has no counterpart at O.**
- Beyond linear order (5.1) has no meaning, by Theorem 1.

### 5.2 A monotone quantity with cones as equality case
Let τ(p) = supremum of lengths of causal curves from p to O. Let V be an open set in P, foliated by the normal geodesics of the level sets of τ down to τ = 0, with τ smooth on V. Put ω = (area density of the level sets along a ray)/τ^{D−1}, σ = trace-free part of ∇²τ, θ = its trace, ϕ = D−1−τθ.
> **Theorem 5 [PROVED].** *In vacuum ϕ ≥ 0, so ω does not decrease toward O, and*
>  (5.2) **∫₀^{τ₀}τ|σ|²dτ ≤ ϕ(τ₀)+log(ω(0⁺)/ω(τ₀)).**
> *If ω is bounded on V, and rescalings of g converge in C² on V together with τ and the rays, each limit is a cone −dτ²+τ²h there, h Einstein. **In D = 4 the limit is flat on V.** In D = 6 it need not be: ω is constant on every An–Zhang interior.*

*Proof.* θ′ = −θ²/(D−1)−|σ|² along rays. If θ > (D−1)/τ at one point, θ is infinite at a positive smaller τ, a contradiction. So ϕ ≥ 0 and d log ω/d log τ = −ϕ. Next, dϕ/d log τ = −τθϕ/(D−1)+τ²|σ|². Integrate, with τθ ≤ D−1. For a limit, σ = 0 and ϕ = 0 at every scale, so ∇²(τ²/2) is pure trace; Theorem 2 applies. ∎

- *Relation to known theory.* This is the Lorentzian volume comparison (Treude–Grant, 1201.4249, search extract read), used backward from O. It is the analog of "noncollapsed tangent cones of Ricci-flat spaces are metric cones".
- *Relation to [C] Proposition 4.* No contradiction: ω depends on the labels of the rays. On Kasner (−1,2,2)/3, ray x = 0: density ~τ, so ω ~ τ^{−2} → ∞, ϕ = 2, τ²|σ|² = 2/3.
- *Use for (C).* In D = 4 a vertex with a smooth nonflat rescaled limit on V has **unbounded** ω there. So "ω bounded" implies that O is regular as seen from V. No estimate for ω is known, and Kasner shows that smoothness on P∪N does not give one.
- It does not replace (C): the existence of limits is assumed.

---

## 6. Verdict

**Strongest theorems.** Theorem 3 (every nonflat vacuum cone vertex of its class in D ≥ 5 is unstable, with rate exactly D−3) and Theorem 1 (no nonlinear inversion in D = 4 except on plane-fronted waves and flat space).

| target | new handle? |
|---|---|
| (S), D ≥ 5, cones with Einstein class at N | **yes:** a growing mode always exists (Theorem 3; step 5 is an outline) |
| (S), D = 4 | **no.** Cones are flat. For twisted vertices inversion does not exist. The new tool is the pair (4.4), (4.5), which has a sign only where K is timelike |
| (C) | **no.** Inversion turns the critical problem into a subcritical one. Theorem 5 is a conditional criterion with a dimension-four conclusion |

**Statements that hold in D = 4 and fail in D = 6.**
1. A homothety orthogonal to hypersurfaces implies flat (Theorem 2).
2. No nonflat vacuum metric other than plane-fronted waves is conformal to a second vacuum metric (Theorem 1).
3. Bounded ω implies flat limits (Theorem 5).
4. Local inversion symmetry of linearized gravity (1.2).
Items 1 to 3 rest on one fact, the rigidity of 3-dimensional Einstein metrics. All of them stop at twist.

> **First unproved line [OPEN].** *Let g be a homothetic vacuum vertex in D = 4, smooth on P∪N, with regular center and A ≠ 0, and no trapped sphere around O. Then the boundary terms of (4.4) and (4.5) at the surface K² = 0 are incompatible with smoothness at N.*

Without the condition on trapped spheres this is false (Kasner).

**Useful next problems.**
1. In D = 4 look for the replacement of Theorem 3: a solution built from the background K and A in place of f. In a cone the growing mode is the partner of the shift of O. In D = 4 the partner rate of the shift is again 1. So a slow or fast growing mode must have another source.
2. Evaluate the boundary term of (4.4) at K² = 0 on Kasner.
3. A twisted homothetic vertex in D = 6 (for example S²×S² replaced by a space with less symmetry). This would be the correct test case for D = 4 ideas.

---

## 7. Prior work
Searched 30 December 2026: eight web searches (one names Hexagon and Physics Commons; nothing relevant, not searched directly), Zenodo (three queries: two unrelated, one failed), GitHub repositories (three, none), and two code searches in SRestia/strong-cosmic-censorship ("McIntosh", "Kelvin": no output; weak evidence). The search is short.

| source | relation | read |
|---|---|---|
| Brinkmann; [hep-th/0512188](https://arxiv.org/abs/hep-th/0512188), [1212.1179](https://arxiv.org/abs/1212.1179) | conformal maps between Einstein metrics. **Theorem 1 is essentially contained there** | extracts |
| McIntosh 1976 ([link](https://link.springer.com/article/10.1007/BF00763435)), [gr-qc/9806048](https://arxiv.org/abs/gr-qc/9806048) | Theorem 2 for D = 4 | extracts |
| Rodnianski–Shlapentokh-Rothman [1705.09674](https://arxiv.org/abs/1705.09674); [2205.11715](https://arxiv.org/abs/2205.11715) | self-similar vacuum and the Fefferman–Graham expansions; homotheties not null on N | extracts, project files |
| Mars–Sánchez-Pérez [2510.21646](https://arxiv.org/abs/2510.21646) | straight ambient metrics have a conformal completion; expansion at the homothetic horizon related to the one at infinity. Nearest source to Section 1 for cones | extract |
| Kehrberger [2105.08079](https://arxiv.org/abs/2105.08079) | failure of peeling, review of Christodoulou's argument | introduction |
| Friedrich; [2103.02389](https://arxiv.org/abs/2103.02389), [2209.12247](https://arxiv.org/abs/2209.12247) | cylinder at spatial infinity; inversion coordinates; logarithms | extracts |
| Hall–Haslhofer–Siepmann [1111.4981](https://arxiv.org/abs/1111.4981) and related papers | stability of Riemannian Ricci-flat cones, unstable below dimension 10 for products | extracts |
| Lee 1995; Qing 2003 | the function f and the tensor ∇²f−f h on Poincaré–Einstein spaces | memory |
| Treude–Grant [1201.4249](https://arxiv.org/abs/1201.4249) | volume comparison | extract |

Not found: Theorem 3, the statement that the An–Zhang solutions are cones over fillings of S²×S², (4.4) and (4.5) in this use, Theorem 5 at a singular vertex. **No claim of novelty.** The ingredients are standard.

## 8. Points for a second reader
1. Theorem 3, step 5: absence of logarithms in f and k for general (not cohomogeneity-one) sections; the full index analysis for the components of k normal to N.
2. Theorem 3, step 3: reduction to homogeneous X.
3. (1.1): the constant of integration, and gauge at null infinity. Linear order only.
4. Theorem 5: smoothness of τ is assumed. At a singular O the function τ can fail to be C² (on Kasner near x = 0 not checked).
5. Corollary 4: the center is an interior point of the quotient. Regularity of q there is clear when K is timelike.
6. 1.2, dimension test: one field and one point per dimension. It proves failure in D = 5, 6. Success in D = 4 rests on the spinor argument.
