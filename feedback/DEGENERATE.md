# Vanishing surface gravity: extremal black holes and degenerate compact Cauchy horizons (2026-12-30)

One author, no second reader. No computation was needed; all proofs are short and written out.
Evidence levels: **PROVED** (argument here, from named standard theorems); **THEOREM (id)** (published or posted theorem, statement read at the source, proof not checked unless stated); **CONDITIONAL**; **CONJECTURE**; **HEURISTIC**.
[Red] = FULL_SCC_REDUCTION.md, [Prob] = IDEA_PROBABILITY.md, [Comb] = COMBINE.md, [Bk] = SCC_BACKWARD.md. κ = surface gravity.

## 0. Results

| no. | result | level |
|---|---|---|
| 0.1 | **Compact case, smooth extensions: closed.** In a smooth Ricci-flat extension no compact Cauchy horizon has a future-complete generator (Theorem B). So κ ≠ 0 always, the rigidity theorems apply, and data with a smooth compact Cauchy horizon are nowhere dense | PROVED (Section 4), given cited structure and rigidity theorems. Same conclusion in two preprints that are earlier than this file (4.4); no priority claim |
| 0.2 | For asymptotically flat data the compact case is empty | PROVED (4.3) |
| 0.3 | **Black hole case.** The extremal set is nowhere dense, and shy, if two statements hold: (A1) the subextremal set is open; (A2) each extremal datum is a limit of subextremal data, for "shy" along a countable list of directions with positive density. Continuity of κ is not needed, and the square-root law of [Comb] Proposition 8 is not needed | PROVED implication (Theorem A). A1, A2 are open in vacuum |
| 0.4 | In the spherically symmetric Einstein–Maxwell–neutral scalar model the black hole case **is a theorem** near the Reissner–Nordström family | THEOREM (arXiv:2603.10378) |
| 0.5 | In vacuum with axisymmetry and one end, the final Kerr state has a = 0. So the extremal set is empty there | PROVED, given convergence to Kerr (3.5) |
| 0.6 | The premise "κ is continuous with open image, so {κ=0} is thin in every sense" is false as a general statement. A continuous *open* map can have a zero set of positive measure. Also κ is probably not continuous at some extremal data in vacuum | PROVED (3.2); second part HEURISTIC |
| 0.7 | *First line that fails:* A2. No decay result for general linear waves on extremal Kerr exists, so nothing nonlinear is known near an extremal final state | OPEN |
| 0.8 | *Not covered by black hole theory:* a noncompact null boundary piece with a trapped future-complete generator, and compact horizons of extensions that are only Lipschitz | OPEN (4.5) |

**Verdict.** The item is closed modulo black hole exterior theory only if two conditions are met: "exterior theory" includes a neighborhood of *extremal* Kerr, and extensions are smooth with a compact horizon or a black hole horizon. Subextremal stability, also in the full range, is not sufficient.

**Corrections to the task text and to earlier files.**
- arXiv:1507.06568 is a particle physics paper. Gajic's papers are 1509.06568 and 1512.08953.
- [Bk] 3.3 and [Comb] 6.2 call degenerate compact horizons open. For smooth extensions this is out of date (Section 4).
- [Comb] Proposition 8 assumes more than necessary (3.4).
- ROUND9_COMPACT.md 93.3 did not certify the D'Ambrosio preprint. I checked its vacuum case line by line, and Section 4 gives a shorter self-contained proof.

---

## 1. Literature

### 1.1 Interior of exactly extremal black holes

| source | statement | type |
|---|---|---|
| Gajic, 1509.06568, Thms 1–3 | extremal Reissner–Nordström, waves from suitably regular, decaying data: bounded, "φ admits a C⁰ extension beyond CH⁺", and "φ can be extended beyond CH⁺ as an H¹_loc function". No symmetry of φ | linear theorem |
| same, Thms 4–6 | φ spherically symmetric: C¹ extension; C² under precise late-time asymptotics. General φ: C^{0,α}, α < 1 | linear theorem |
| Gajic, 1512.08953 | same C⁰ and H¹_loc results on extremal Kerr–Newman for **axisymmetric** φ, and for all φ when \|a\| is small. Decay on the event horizon is partly an assumption | linear theorem, partly conditional |
| same series (I, 1.5) | "The extendibility of non-axisymmetric φ beyond the Cauchy horizon in C⁰ or H¹_loc remains an open problem in extremal Kerr." I found no later result | open |
| Gajic–Luk, 1709.09137, Thm 1.1 | Einstein–Maxwell–Klein–Gordon, spherical symmetry, small charge of the field, data that approach the extremal horizon fast: extension in C^{0,1/2} ∩ W^{1,2}_loc, bounded Hawking mass, extendible non-uniquely **as a solution** | nonlinear theorem, conditional on horizon decay |
| Gajic–Luk, after Thm 1.1 | "it still leaves open the possibility of some higher derivatives … blowing up" | open |
| Angelopoulos–Kehle–Unger, 2603.10378, 1.2.1 | "the existence of Cauchy data leading to any type of singularity at CH⁺ remains open, even for the linear wave equation" (extremal case) | open |
| Gajic, 1509.06568, Conj. 7 | axisymmetric vacuum near extremal Kerr: C⁰ extension with Christoffel symbols in L²_loc | conjecture |
| Gajic, 2302.06636 | azimuthal modes on the extremal Kerr *exterior*: stronger instability on the horizon, sharp tails for bounded sets of modes | linear theorem, partly conditional |

*Consequence.* On the extremal set strong censorship **fails** in the C⁰ and in the C⁰∩W^{1,2}_loc formulation in the spherically symmetric models. In vacuum this is Conjecture 7 (axisymmetric) or open. Whether it holds in C² or C^k is open. So one must show that the extremal set is thin. One cannot expect "also not extendible" there.

### 1.2 The extremal set in the space of data

| source | model | exact content |
|---|---|---|
| Kehle–Unger, 2211.15742, Thm 1 | Einstein–Maxwell–charged scalar, spherical | for any k: one-ended C^k data. The event horizon is exactly extremal Reissner–Nordström after finite advanced time. An exactly Schwarzschild apparent horizon exists earlier |
| Kehle–Unger, 2402.10190, Thm 1 | Einstein–Maxwell–Vlasov, spherical, smooth | smooth one-parameter families from dispersion to collapse; the critical solution is extremal Reissner–Nordström; no naked singularity |
| Kehle–Unger, 2402.10190, Conj. 5 | vacuum | critical collapse to extremal Kerr: conjecture |
| Angelopoulos–Kehle–Unger, 2410.16234 | Einstein–Maxwell–neutral scalar, spherical | codimension-one stability of extremal Reissner–Nordström, in the sense of tuning one parameter |
| same authors, 2603.10378, Thms I–IV | same model, neighborhood of the full family | the final ratio P_∞ = e/M is a C¹ submersion on black hole data. Its level sets are C¹ hypersurfaces up to and including extremality. The extremal leaf is the local threshold. κ ~ \|p−p\*\|^{1/2} on transversal curves |
| same, Cor. 1.12 | same | mass inflation for an open dense set of black hole data near the family; the C^{0,1} formulation of strong censorship holds in the full neighborhood |
| Luk–Oh, 1702.05715, Prop. 4.3 (Kommemi) | same model, two-ended admissible data, **large** | both event horizons are *always* subextremal. No genericity is needed |
| Crump–Gadioux–Reall–Santos, 2601.20955 | 5D vacuum | extremal rotating black holes form in finite time: numerical |
| **Czimek, 2610.35836, Thm B** | **4D vacuum, no symmetry** | one-ended data in H^{7/2−}×H^{5/2−}. Complete null infinity. An exactly Schwarzschild apparent horizon with trapped spheres, and later an exactly extremal Kerr event horizon. Preprint; the metric is C² across the interfaces. It is **not** stated for smooth data |
| Dafermos, Gen. Rel. Grav. 57 (2025) 60, Conj. 6.1, 6.2 | vacuum near extremal Kerr | the extremal set is a regular hypersurface between subextremal and noncollapsing data: conjecture. If it is false, "it could even be that M_extremal is in fact larger, … say as a fractional codimension subset" |

*Meaning for genericity.* The threshold can contain a hypersurface of extremal black holes. Extremality then has codimension one in the space of all data, the same as any other fixed ratio a/M. This is thin in every usual sense **if** the set is a C¹ hypersurface. This is proved only in the neutral scalar model.

### 1.3 Compact Cauchy horizons

*Structure.* H = compact future or past Cauchy horizon of a closed acausal hypersurface.
- Null energy condition ⇒ H is smooth and totally geodesic (Hawking, Larsson 1406.6194, Minguzzi 1406.5919; quoted as Theorem 1.3 in 1809.02580). The generators of a future horizon are past complete.
- Hounnonkpe–Minguzzi, 2506.20004, Theorem 4 and Corollary 2: H has a smooth null tangent field with ∇_n n = κn, κ **constant**, also for κ = 0. Either every generator is complete, or every generator is incomplete in the same direction.

*Nondegenerate rigidity.* Petersen–Rácz, 1809.02580, Theorem 1.2: (M,g) smooth and Ricci-flat, Σ a closed acausal topological hypersurface, H compact, κ can be normalized to a nonzero constant ⇒ a nontrivial Killing field on H ∪ D(Σ). The generators need not close. Bustamante–Reiris 2006.08934 and Gurriaran–Minguzzi 2108.04056: one incomplete generator suffices for the normalization. Petersen 1903.09135: the Killing field extends to both sides.

*Degenerate case before 2026.* Moncrief–Isenberg 1807.10141: "we do not know of an example of a degenerate Cauchy horizon (though compact, degenerate null hypersurfaces which are not Cauchy horizons can certainly exist)"; "we conjecture that such horizons do not exist at all". So no vacuum example was known. They also explain why the compactified extremal Reissner–Nordström horizon is not an example.

*2026.* D'Ambrosio, Hexagon 2612.06009, Theorem 1.1: Ric ≥ 0 on timelike vectors ⇒ every generator of a compactly generated future horizon is future incomplete. Padhi, doi:10.5281/zenodo.24025010: "We prove that every generator of H is incomplete" (3+1 smooth vacuum; abstract read, the PDF was not accessible to me). The energy condition is necessary: D'Ambrosio quotes an example of Minguzzi (1211.2685, null convergence only) and gives a periodic quotient of extremal Schwarzschild–de Sitter with Λ > 0.

### 1.4 Behavior as κ → 0

For Kerr, r_± = M ± √(M²−a²) and
κ_± = √(M²−a²)/(2M r_±), κ_−/κ_+ = r_+/r_− → 1, κ_+ = √D/(2M(1+√D)), D := 1 − a²/M². (1.1)

> **Lemma 1 (PROVED).** *Let w(v) be a transversal derivative in the Eddington–Finkelstein coordinate v, |w| ~ v^{−m}. Let W = w·dv/dV be the derivative in a coordinate V that is regular at the Cauchy horizon.*
> 1. *κ_− > 0, V = −e^{−κ_−v}: ∫|W|^q dV = ∞ for every q > 1 and every κ_− > 0.*
> 2. *κ_− = 0, V = −1/v: ∫|W|^q dV < ∞ if and only if mq − 2(q−1) > 1. For m ≥ 2, W is bounded.*
> 3. *Exponential decay |w| ~ e^{−αv} (the case Λ > 0): ∫|W|^q dV = ∞ if and only if α/κ_− ≤ (q−1)/q. For q = 2 this is α/κ_− ≤ 1/2.*

*Proof.* Up to constants the integrals are ∫|w|^q e^{(q−1)κ_−v}dv and ∫|w|^q v^{2(q−1)}dv. ∎

*Reading.*
- For Λ = 0 the blow-up class does **not** degrade gradually. It is W^{1,q} for all q > 1 at every κ_− > 0, and it is lost at κ = 0. This agrees with Gajic (m = 2 on extremal Reissner–Nordström).
- What degrades is the scale. The factor v^{−mq}e^{(q−1)κv} exceeds 1 only after v ≈ (mq/((q−1)κ)) log(1/κ). So there is no uniform estimate up to κ = 0. At the event horizon, 2603.10378 Theorem IV proves a transient instability up to time about κ^{−1}.
- For Λ > 0 the class does depend on κ, and failure near extremality is conjectured from mode computations (Cardoso et al., 1711.10502). This campaign has Λ = 0.
- Lemma 1 is linear and one-dimensional. The nonlinear vacuum statement for κ_− > 0 is the open item S3 of [Red].

---

## 2. One statement

**Definition (exponent of a null boundary piece).** Let P be a null piece of the boundary of M_d in an extension of class 𝒳, γ an end of a generator, and T a future timelike field near that end with bounded coefficients in frames adapted to the end. For a compact set this is any smooth timelike field. At the end i⁺ of a black hole it is an asymptotically stationary field. Let p′ be the affine tangent, G = −g(p′,T), and s the parameter of the tangent field with g(·,T) = −1. Put
 **κ(γ) = lim sup s^{−1} |log G(s)|.** (2.1)
- *Compact smooth horizon:* by 2506.20004 this is comparable to |κ|, with constants that depend on T only. It is zero if and only if the generators are complete in both directions.
- *Inner horizon of a black hole that settles to Kerr:* this is κ_−(M_f,a_f), up to the normalization of T. By (1.1) it vanishes if and only if |a_f| = M_f, that is, if κ_+ = 0.
- Only "zero or not zero" is used. This does not depend on the choice of T.

> **Statement (N).** *For generic d, no 𝒳-extension of M_d has a null boundary piece with a generator end for which κ is defined and equal to zero.*

- The alternative "or such pieces also fail to be extendible" is contained in (N): (N) speaks only about pieces across which an extension exists.
- (N) has no case list. The two mechanisms appear only in the proof.
- *Limit of the definition.* κ is not defined for an end that is neither trapped in a compact set nor asymptotic to a stationary region. Statement (N) says nothing about such ends. They stay in S2 and S3 of [Red].

---

## 3. Black hole case

### 3.1 Setting
X = an open subset of a separable complete metrizable vector space of data (or a manifold with such charts). 𝒮 = data whose exterior converges to Kerr with |a_f| < M_f. ℰ = data whose exterior converges to Kerr with |a_f| = M_f. With several final black holes: 𝒮 = all of them subextremal, ℰ = at least one extremal. Data without a black hole are in neither set. So "κ := 0 without a black hole" ([Comb] Proposition 8) is a bad convention for topology: {κ = 0} then has interior.

### 3.2 Why continuity of κ is not enough

> **Lemma 2 (PROVED).** *(a) A continuous function with open image can vanish on an open set. (b) A continuous open map F has a nowhere dense zero set, but the zero set can have positive measure.*

*Proof.* (a) F(x) = min(x+1,0) + max(x−1,0) on ℝ. (b) If F is open, F^{−1}(0) contains no open set, and it is closed. For the example let C be a closed Jordan curve of positive area (Osgood) and h a homeomorphism of the plane that maps C to the unit circle (Schoenflies). F = log|h|, on the plane without h^{−1}(0), is continuous and open, and F^{−1}(0) = C. ∎

So one needs openness for the topological statement, and one-sided or differentiable information for the measure statement.

### 3.3 Theorem A

> **Theorem A (PROVED implication).**
> 1. *(A1) 𝒮 is open and (A2) ℰ ⊂ closure(𝒮) ⇒ ℰ is nowhere dense.*
> 2. *(A1) and (A2′): there is a countable list h_1, h_2, … ∈ X such that for each x ∈ ℰ some n satisfies lim sup_{r→0}(2r)^{−1}|{|s| < r : x+sh_n ∈ 𝒮}| > 0 ⇒ ℰ is shy.*
> 3. *If ℰ is a countable union of pieces of C¹ hypersurfaces in a separable Banach space, then ℰ is shy and meagre.*

*Proof.* 1. Let U be a nonempty open set in closure(ℰ). U contains a point of ℰ, and by (A2) a point of 𝒮. By (A1) U∩𝒮 is nonempty and open. It does not meet ℰ, so it does not meet closure(ℰ), a contradiction. 2. Let B be the set of x ∉ 𝒮 with the density property for some n. B contains ℰ. The proof of [Prob] Theorem 2.1 uses only that 𝒮 is open. It shows that B is Borel and that B is null on each line parallel to h_n for the part with index n. So B is shy. 3. Locally such a piece is a graph over a hyperplane, and lines in the transversal direction meet it once. Use Lindelöf and [Prob] 2.4. ∎

*Not used:* continuity of κ, convergence of all other data to Kerr, the law κ ~ |ε|^{1/2}, and blueshift.

### 3.4 The square-root law
By (1.1), κ_+ ≈ √D/(2M) near extremality. If D_f(x+εh) = cε+o(ε), c ≠ 0, on the black hole side, then κ ~ |ε|^{1/2}. The exponent expresses only that κ is the wrong coordinate. D_f = 1 − a_f²/M_f² is the smooth one. The law is a theorem in the neutral scalar model (2603.10378, Theorem III). By Theorem A(2) the weaker information "subextremal for a positive proportion of small ε" is enough, with any rate. This replaces [Comb] Proposition 8.

### 3.5 What is available in vacuum

*Near exact subextremal Kerr data.* Klainerman–Szeftel 2104.11857 (small a): convergence "to another nearby Kerr spacetime … with parameters (a_∞,m_∞) close to the initial ones". **Hintz, 2606.28253, Theorems 1.1 and 13.1 (preprint, August 2026): the same for every |a₀| < m₀**, for data with a partial expansion at infinity. So the union of these neighborhoods is open and contains no extremal datum, and the final parameters are continuous *at* exact Kerr data. I did not find a statement of continuity at other data. The final parameters are identified by an iteration in both works. In Dafermos–Holzegel–Rodnianski–Taylor 2104.08222 (codimension three near Schwarzschild) they are fixed by a teleological normalization, and the word "submanifold" is in quotation marks. Regularity of the level sets is not claimed there.

*(A1) for all of 𝒮.* Let d ∈ 𝒮 be far from exact Kerr. One expects: d is close to Kerr on a late hyperboloidal slice; nearby data are also close there, by Cauchy stability up to null infinity; then apply a hyperboloidal version of Hintz's theorem. His theorem is stated for data small on an asymptotically flat slice. That slice also carries the earlier radiation, so the theorem does not apply directly. **CONDITIONAL** on that version. A method exists.

*(A2).* **First failing line.** Hintz: "even decay for solutions of the linear wave equation is presently unknown outside of axisymmetry" on extremal Kerr. So for a datum with an extremal final state no nearby solution can be described.
- *Expected sign (HEURISTIC).* At J = M², d(M²−J²/M²) = 4M(dM − Ω dJ) with Ω = 1/(2M). The bracket is the energy flux through the horizon, which is ≥ 0. So radiation that enters after the horizon has settled can only increase M²−a². This suggests that small late pulses give subextremal states for **both** signs of the amplitude. Then (A2′) holds without a transversality condition.
- *Consequence of Czimek's Theorem B.* His extremal datum has trapped spheres inside. Trapped surfaces are stable. So nearby data (in a topology in which his data are admitted) are not of the noncollapsing type. The picture "subextremal | extremal | no black hole" is false at this datum. The analogous inclusion is false for charged matter (2603.10378, 1.2.3). If all neighbors settle to Kerr, the horizon probably jumps to a smaller black hole on one side, and κ is **discontinuous** there (HEURISTIC). Theorem A is written so that this does no harm: both sides are then subextremal.

> **Proposition 3 (PROVED).** *Let d be one-ended axisymmetric vacuum data on ℝ³ (simply connected development) whose exterior converges to Kerr with the same axis, with convergence of the Komar integral on spheres. Then a_f = 0 and κ_f = 1/(4M_f).*

*Proof.* The Komar integral of the axial Killing field over a sphere does not change under homology in vacuum. A sphere in ℝ³ bounds a ball, so the integral is zero. Its limit is 8πa_fM_f up to normalization. ∎

So extremal formation in one-ended vacuum needs non-axisymmetric radiation. Czimek states the same mechanism.

### 3.6 Conditional theorem

> **Theorem C (CONDITIONAL on A1 and A2; for "shy" on A2′).** *The data with an extremal final black hole are nowhere dense (shy). So for generic data each inner horizon asymptotic to a Kerr region has κ_− > 0, and (N) holds for these ends.*

*Model where all hypotheses are theorems:* Einstein–Maxwell–neutral scalar field, spherical symmetry, near Reissner–Nordström (2603.10378). There strong censorship in C^{0,1} was made unconditional in exactly this way (Cor. 1.12). For two-ended admissible large data ℰ is empty (1702.05715, Prop. 4.3).

---

## 4. Compact case in vacuum

### 4.1 Volume lemma

> **Lemma 4 (PROVED).** *Let (M,g) be globally hyperbolic, 3+1 dimensional, Ric(X,X) ≥ 0 for timelike X. Let S be a smooth spacelike Cauchy surface, V ⊂ S compact, p ∈ I⁺(S), and d(q,p) ≥ ℓ for all q ∈ V. Then Vol(J⁺(S)∩J⁻(p)) ≥ ℓ·Area(V)/4.*

*Proof.* Each q ∈ V is joined to p by a maximizing timelike geodesic. Use past unit directions θ at p. Let E be the set of θ whose geodesic is maximizing until it meets S at a point of V, at length ρ(θ) ≥ ℓ. ρ is smooth near E, because S is spacelike. The map F(θ) = exp_p(ρ(θ)θ) sends E onto V. By the Gauss lemma the metric induced by F is h_ρ − dρ², where h_ρ is the metric of the distance sphere. So its area density is at most the radial Jacobian 𝒥(ρ(θ),θ), and Area(V) ≤ ∫_E 𝒥(ρ(θ),θ)dθ. Before the first conjugate point, Raychaudhuri gives (𝒥^{1/3})″ ≤ 0 with 𝒥^{1/3}(0) = 0. So 𝒥(t) ≥ (t/ρ)³𝒥(ρ) for t ≤ ρ. The open segments are disjoint, because they are maximizing, and they lie in J⁺(S)∩J⁻(p). So the volume is ≥ ∫_E∫_0^{ρ}(t/ρ)³𝒥(ρ)dt dθ = ∫_E ρ𝒥(ρ)/4 dθ ≥ ℓ·Area(V)/4. ∎

### 4.2 Long timelike curves
**Lemma 5 (D'Ambrosio, Lemma 2.2; proof checked).** *Let M ⊂ M̃ be an extension with metric C² up to the boundary. Let p: [0,∞) → K be a future-directed affine null geodesic in a compact set K ⊂ ∂M. Let T be a future timelike field with flow Φ and Φ_{−t}(K) ⊂ M for 0 < t ≤ t₀. Then there is t(s) ∈ (0,t₀) such that x(s) = Φ_{−t(s)}p(s) is a future timelike curve in M of infinite length.*

*Proof.* G = −g(p′,T) > 0. Compactness gives |p′| ≤ CG and |G′| = ½|(ℒ_Tg)(p′,p′)| ≤ C₂G², so 1/G ≤ 1/G(0)+C₂s. With y = tG, expansion of Φ_{−t}^*g gives g(x′,x′) ≤ 2tG′+2t′G+C(t²G²+|t′|tG) ≤ 2y′+C′y²+Ct|y′|. Take y = 1/(k(s+s₀)), s₀ = 1/(C₂G(0)). Then y′ = −ky² and t = y/G ≤ C₂/k. For large k, g(x′,x′) ≤ −y², and x′ is future directed. The length is ≥ ∫y ds = ∞. ∎

This is the exact place where κ = 0 matters. For κ ≠ 0 the affine parameter ends at finite s.

### 4.3 Theorem B

> **Theorem B (PROVED).**
> 1. *(Local.) In the setting of Lemma 5, with M globally hyperbolic and Ric ≥ 0 on timelike vectors, let S be a smooth Cauchy surface with a point of the curve x in I⁺(S). Then I⁻(x)∩J⁺(S) has infinite volume.*
> 2. *(Compact.) Let S be a connected partial Cauchy surface in a smooth Ricci-flat spacetime. If H⁺(S) has a nonempty compact component H, then S is compact, H = H⁺(S), and every generator of H is future incomplete.*

*Proof.* 1. Take V ⊂ S∩I⁻(x(s₁)) compact with positive area. For q ∈ V and s > s₁, d(q,x(s)) ≥ length(x|[s₁,s]) → ∞. Apply Lemma 4.
2. The flow of a complete timelike field T projects H into S. The projection is injective (H is achronal), continuous, and open (invariance of domain). Its image is compact, so it is all of S. So S is compact and H is a graph {τ = h(z)}, h > 0, over S. It is the whole horizon, and D⁺(S)∪H is compact with finite volume. By 1.3 H is smooth and totally geodesic, so a generator stays in H for all future time. If it is future complete, part 1 with K = H, applied in D(S) with a smooth Cauchy surface, gives infinite volume of D⁺(S), a contradiction. ∎

*Asymptotically flat data.* S is not compact, so by part 2 no compact component of a Cauchy horizon exists. The compactly generated case is also empty, because it implies compactness under the null energy condition (Minguzzi 1406.5919; D'Ambrosio, proof of Thm 1.1). **The compact case concerns only closed Σ.**

### 4.4 Consequence for genericity

> **Corollary 6 (PROVED given 2108.04056, 1809.02580, and ROUND9_COMPACT.md 93.1–93.2).** *On a closed 3-manifold, the smooth vacuum data whose development has a smooth Ricci-flat extension with nonempty compact future (or past) Cauchy horizon are nowhere dense. No hypothesis on κ is made.*

*Proof.* Theorem B gives an incomplete generator. 2108.04056 normalizes κ = const ≠ 0, and 1809.02580 gives a global Killing field. The barriers of 93.1 give a constant mean curvature Cauchy surface, and 93.2 gives nowhere density. ∎

*Does the argument of 9.3 itself need κ ≠ 0?* Yes, twice: the barriers have expansion −1/√(−2t), which uses κ = 1, and the Killing field uses Petersen–Rácz. Theorem B removes the case κ = 0 before these steps.

*Prior work.* The conclusion of Theorem B(2) is in D'Ambrosio (22 Dec 2026) and is claimed by Padhi (31 Oct 2026). D'Ambrosio's Section 5 uses the same volume comparison through Cavalletti–Mondino 2401.03949. Part 1 without symmetry is close to ROUND13_TUBE.md 131. New here, as far as I know: only the short direct form, and that one trapped generator suffices without a hypothesis of total geodesy. I checked D'Ambrosio's main argument (maximizer of area plus c·volume, and focusing) and found no gap in the vacuum case.

### 4.5 The options in the task, and what stays open
- *(i) Perturb κ away from zero:* not needed, and not available. The horizon does not persist under perturbation.
- *(ii) Ribbon argument:* it gives the dichotomy and the normalization, also for κ = 0 (2506.20004). It gives no Killing field for κ = 0.
- *(iii) Area monotonicity:* total geodesy (zero expansion) is consistent with every monotonicity formula for the area of H. The *spacetime volume* gives the contradiction, not the area.

**Open:**
1. *Noncompact piece.* A null boundary piece with a **future-complete generator trapped in a compact subset**, when H is not compact. If the generator is incomplete and the piece is smooth and totally geodesic, ROUND13_OPPOSITE.md 127 gives a local Killing field. If it is complete, Theorem B(1) requires infinite volume in I⁻(x)∩J⁺(Σ). For closed Σ this excludes all developments with finite future volume. For asymptotically flat data it excludes nothing. No example and no exclusion is known to me.
2. *Regularity and matter beyond the horizon.* The cited structure and rigidity theorems assume a Ricci-flat (or null energy) condition on the whole extension. I did not check that the inner side is enough. Also open: an extension of class C⁰∩W^{1,2} or Lipschitz. Lemma 4 needs only the interior. Lemma 5 needs a bounded derivative of g along T and a generator that solves the geodesic equation. The structure theorem in 1.3 needs smoothness.

---

## 5. Weak censorship

1. An extremal black hole has complete null infinity and a regular event horizon in every known example (2402.10190; 2603.10378; 2610.35836, Theorem 13.3(i)). Such data are **good** for weak censorship, although their set is thin.
2. The threshold of black hole formation is therefore not a set of naked singularities. "Threshold datum ⇒ visible singularity" is false for Einstein–Maxwell–Vlasov (theorem). For vacuum critical collapse the corresponding statement is Conjecture 5 of 2402.10190.
3. *Chain in FULL_WCC_REDUCTION.md:* no change is needed. Theorem A there is a density statement for "complete null infinity", and S4 speaks only about visible sets. The remark there "not enclosed does not mean visible" is correct. A step of the form "no trapped surface ⇒ bad" must not be used. In the conjectured threshold picture extremal data have no trapped surface. In vacuum they can also have trapped surfaces (Czimek), so "extremal ⇒ no trapped surface" is false too.
4. *One risk.* Dafermos (6.4) allows that the horizon instability of extremal Kerr creates naked singularities nearby, possibly for an open set of data. This would refute weak censorship. No result excludes it. So the neighborhood of extremal Kerr is a real test for weak censorship, although extremal data themselves are good.

---

## 6. Summary

**Single statement:** (N) in Section 2.

**Conditional theorem.** *Assume (A1), (A2), and consider null boundary pieces of two kinds: inner horizons asymptotic to a Kerr region, for any class 𝒳; and compact Cauchy horizons of smooth Ricci-flat extensions. Then for data outside a nowhere dense set no such piece has κ = 0.* For compact horizons the assumptions are not used.

| line | content | status in vacuum |
|---|---|---|
| 1 | compact horizons have κ ≠ 0 (smooth extension) | PROVED |
| 2 | κ ≠ 0 compact ⇒ Killing field ⇒ nowhere dense | THEOREM + ROUND9 |
| 3 | (A1) near exact subextremal Kerr | THEOREM (2606.28253, preprint) |
| 4 | (A1) at all data that settle to subextremal Kerr | CONDITIONAL on a hyperboloidal version of line 3 |
| **5** | **(A2): each extremal final state is a limit of subextremal ones** | **OPEN: first failing line. The linear theory on extremal Kerr is missing** |
| 6 | trapped complete generator in a noncompact piece; Lipschitz extensions | OPEN, independent of black hole theory |

**Is the item closed modulo exterior stability?**
- *Compact horizons:* closed for smooth extensions, without exterior theory.
- *Black holes:* closed modulo exterior theory in a neighborhood of extremal Kerr (Dafermos, Conj. 6.1 and 6.2, or only A1 and A2). Theorems about subextremal Kerr do not reach it.
- *Whole item:* no, because of line 6.

**Next step with the best ratio of value to work.** Line 6 for closed Σ: show that one trapped complete generator gives d(q,x(s)) → ∞ for *all* q ∈ Σ, and look for an upper volume bound. The analog of (A2) in the charged scalar model is the natural test for line 5.

## 7. Search record
Read at the source (statements): arXiv 1509.06568, 1512.08953, 1709.09137, 1702.05715, 1807.10141, 1809.02580, 2104.08222, 2104.11857, 2211.15742, 2302.06636, 2402.10190, 2506.20004, 2603.10378, 2606.28253, 2610.35836 (introductions and main theorems only); Dafermos's essay; Hexagon 2612.06009 (proof read). Abstracts only: 1711.10502, 1903.09135, 2006.08934, 2304.08455, 2410.16234, 2601.20955, 2612.41294, 2612.42649, Zenodo 24025010. Known through citation in these: 1406.5919, 1406.6194, 2108.04056, 2401.03949.
Channels: arXiv API (8 listings on extremal, compact horizon, third law, and threshold, and author listings); web search; GitHub repository search (nothing relevant except the repository named in [Red]). Zenodo search was blocked by a rate limit after the first queries. Semantic Scholar forward citations were blocked except for 2006.08934. The named web search for Hexagon found nothing. So the prior-work search for Theorem A and Lemma 4 is incomplete.
