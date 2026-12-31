# Weak cosmic censorship without symmetry: program, tests, and a random-data theorem (2026-12-30)

One author, no second reader. Scripts and logs: `wcc/`. No other file was changed.
Labels: PROVED (argument written here), CITED (statement read at the source or in a named campaign report; proof not checked), FORMAL, NUMERICAL (double precision), CONJECTURE, UNVERIFIED (not opened, or from memory).

## 0. Results

| no. | statement | label |
|---|---|---|
| 0.1 | **Theorem 1.** Spherical symmetry. Fix the interior of the past cone N of a first singular point O. Let N have bounded a and a uniform blueshift gap. If two exteriors with this interior are both naked, their initial data differ in mean square on [0,v] by at most C·e^{−γ(T(v))}. For blueshift index e this is about v^e. | PROVED |
| 0.2 | **Theorem 2.** The same without any assumption on N, with a weaker bound: C·e^{−γ(T)/2}(1+γ(T))^{1/2} at v = e^{−T−10γ(T)}. | PROVED |
| 0.3 | **Theorem 3 (random data).** Let W be an explicit Gaussian process of regularity C^{p−}. For **every** spherical datum h₀, the datum h₀ + W almost surely has no naked first singular point with blueshift index above p. So this part of the naked set is shy in C^{j,β}, j+β < p. | PROVED |
| 0.4 | So data that are naked with echoing solution n as limit are shy in C^{j,β} for j+β < e_n: h in C^{0,0.62}, C^{1,0.94}, and C^{3,0.30} for n = 1, 2, 3. | PROVED for every solution with these properties; existence and e_n NUMERICAL |
| 0.5 | **Theorem 4 (reduction without symmetry).** If fresh exterior noise almost surely destroys nakedness for each fixed interior, then the full data are almost surely not naked. Independence comes from finite speed of propagation. No sequence of pulses is needed. | PROVED (abstract); its hypothesis is open outside symmetry |
| 0.6 | On a flat past cone (no blueshift), a scale-invariant or echoing linear field that is regular at the center is never smooth at the cone, for every ℓ ≥ 1 and every growth rate ≥ 0. | PROVED |
| 0.7 | No functional of the form ∫(weight)·(scale-invariant density) along the past cone is monotone on an echoing solution, if the weight is Gaussian (or has a Fourier transform without zeros) and the density is not constant there. | PROVED (2.1.3) |
| 0.8 | The formulas 5.1 and 5.2 of IDEAS_ASTRA.md are correct. In the first tests, concentration of a beam beats a gain of comparable rate. | PROVED (algebra), NUMERICAL (tests) |

0.9 **What is not proved.** Nothing here proves weak censorship for smooth data, or for data without symmetry. Theorem 3 uses rough noise. For C^∞ noise the method excludes no known singularity (3.7.1). In rough classes the case "index = regularity of the noise" stays open.

0.10 **Plain meaning.** The region outside the past cone of a singular point never influences the inside. So noise there is fresh and independent. A naked singularity permits only one outside datum, up to a very small error. Fresh rough noise misses this one datum with probability one. This converts known instability results "with fixed interior" into statements on almost all data. That was a stated gap (ROUTE_TRAP.md 5.5).

---

# Part 1. The program

## 1.1 Formulation

- 1.1.1 *Data.* Complete one-ended asymptotically flat data for vacuum, or for Einstein–scalar, in a separable space X. For Theorem 4 the better choice is characteristic data on a future light cone. The free data (shear in a parallel frame, and ∂_vφ) then form a linear space. The constraints are ordinary differential equations along the generators, solved from the vertex outward.
- 1.1.2 *Conclusion.* The maximal development has a complete future null infinity.
- 1.1.3 *Genericity.* Three versions: the bad set is meager; shy; or of positive codimension. They are different (AUDIT_ASTRA.md 4.3). I use "shy": one probability measure P exists with P(x + bad set) = 0 for every x (Hunt–Sauer–Yorke, math/9210220).
- 1.1.4 *The three sets.* D: complete, dispersing. T: a closed trapped surface exists. N: the rest. T is open by Cauchy stability. A neighborhood of Minkowski data is in D (Christodoulou–Klainerman; Lindblad–Rodnianski). **Large dispersing data are open only in suitable classes** (PRIOR_WORK_3.md 3.1). So "D is open" is not free.
- 1.1.5 *Correction of the frame.* "N is thin" and "T implies complete null infinity" are not sufficient if they are proved separately. A datum in T can have a second, naked, singular point elsewhere. The local version in 1.2 repairs this.

## 1.2 The chain

Let O be a *first singular boundary point*: an ideal point whose causal past in the development is regular up to O. Let N_O be the boundary of this past.

| link | precise statement | proved in the literature | this campaign adds | missing estimate | proof in 2 y / 10 y |
|---|---|---|---|---|---|
| **L1** local well-posedness and continuation | X has a unique development. It continues while a scale-invariant quantity is locally small | L² curvature, half a derivative above scaling (STEP4.md 4.3) | – | continuation at critical scaling without symmetry | 3 % / 15 % |
| **L2** geometry of N_O | Every first singular point has a past cone with regular sections. Its rescaled norms are bounded on many scales | Spherical symmetry only, in part | LIMITS.md: collar bounds under two hypotheses. Theorem 2 needs neither | **any bound at all without symmetry** | < 1 % / 3 % |
| **L3** no blueshift implies regular | If B(t) = ∫ r(abs(χ̲̂)² + Ric(L̲,L̲)) grows slowly, O is regular | Spherical: γ bounded implies extension (Christodoulou; An–Chen–He 2610.20469, 2612.33501) | linear test 2.2.3 | a critical regularity theorem (ε-regularity) | 1 % / 8 % |
| **L4** blueshift gives exterior instability, interior fixed | For fixed N_O with B → ∞, exteriors without trapped surfaces near O form a null set for one fixed noise law | Li–Liu 1710.02422 (every spherical N with μ not → 0; first category; C⁰ shear). An 2401.02003. Li–Li 2609.15107. An–Wu 2609.04723 (nearly round N) | **Theorems 1 and 2**: spherical exteriors, with a sharp exponent | existence up to size one of σL², and the trapping step, for general N and random shear | spherical N, shear noise: 45 % / 85 %; general N given L2: 6 % / 30 % |
| **L5** from fixed interior to generic data | L4 for every interior implies "almost surely not naked" | only for fixed N, or as codimension | **Theorem 4** | none in rough classes; in C^∞ it gives nothing | PROVED (rough) |
| **L6** trapped surfaces near each first singular point imply complete null infinity | If trapped surfaces accumulate at every first singular point, null infinity is complete | Spherical: yes (Dafermos gr-qc/0403032, abstract). Without symmetry: "not known" (2609.23357) | logical repair 1.1.5 | control of the region near null infinity for large data | 1 % / 10 % |
| **L7** late-time description | T-data settle to finitely many Kerr black holes plus radiation | near slowly rotating Kerr: Klainerman–Szeftel 2104.11857, Giorgi–Klainerman–Szeftel 2205.14808. Near Schwarzschild in codimension 3: 2104.08222. Full subextremal range: Hintz 2606.28253 (preprint). Unrefereed or not checked by me | – | large data; scalar field version | 0 % / 1 % (final state conjecture) |
| **L8** smooth class: interior instability | In C^∞, each naked interior has a growing direction inside N_O | Choptuik solution, spherical (2026 claims, computer-assisted) | mode counts, ordering, countability, exclusion of self-similar limits (SHARP2.md, LIMITS.md, ROUTE_NEAR.md) | all smooth naked singularities, also in spherical symmetry | < 1 % / 5 % |

- 1.2.1 *Two ways to the end.* Rough class: L1 to L6. Smooth class: L1, L2, L3, L6, L8. L7 is stronger than necessary. It is the only known mechanism for L6 outside symmetry.
- 1.2.2 *Penrose's theorem* gives incompleteness only. The usual statement "a trapped surface is not visible from infinity" assumes predictability from infinity. That is close to the conclusion.
- 1.2.3 *Exact form of L6.* Let the development of a datum in X contain, for each first singular boundary point O and each neighborhood of O, a closed trapped surface in that neighborhood. Then each generator of null infinity has infinite affine length. CONJECTURE. I know no argument that a naked singular *surface*, or a singular set that comes in from infinity, is excluded. So L6 also needs a statement on the singular set as a whole.
- 1.2.4 *Total.* My probability for a proof of the full conjecture: smooth class below 0.1 % in 2 years, about 1 % in 10 years. Some rough class: below 0.2 % and about 2 %.

## 1.3 The picture near known threshold solutions

- 1.3.1 Let Z be an echoing or self-similar solution with exponent e = ⟨a⟩/(1−⟨a⟩). Let the data have total regularity m = j+β.
- 1.3.2 **Two complementary regimes.**
 - m < e: exterior noise destroys the solution. The data that lead to Z are shy (Theorem 3), at least in spherical symmetry.
 - m > e: rough exterior perturbations decay. The data that lead to Z should form a manifold of finite codimension. The codimension is the number of growing smooth modes. FORMAL (ROUTE_TRAP.md 3.6.5).
 - m = e: threshold class. OPEN. The dispute on the k-family in this class (LIT.md 3.1.5) is of this type.
- 1.3.3 *Numbers.* e = 0.63, 1.95, 3.30, and about 4.69 for solutions 1 to 4. If the ladder continues with steps near 1.38, then in C^m only the first m/1.38 + 1 solutions, about, need a mode count. NUMERICAL extrapolation.
- 1.3.4 *Without symmetry.* Solution 1 has one growing mode; all resolved non-spherical modes decay. Solution 2 has at least 157 growing directions (ROUTE_NEAR.md). More growing directions make a set thinner. They also open exits toward unknown non-spherical threshold solutions.
- 1.3.5 *Network.* Orbits near solution 2 can leave to D, to T, or to solution 1. In a class with m < e₂, all of this happens on a shy set. So **roughness removes the upper part of the network.** This is the main use of Theorem 3 for the program.

## 1.4 The hardest link

**L2 is the hardest link.** Reasons:
- 1.4.1 It is an a priori statement on arbitrary singularities. Spherical symmetry gives a monotone mass, a central world line, and one point to blow up. None of these exists in general.
- 1.4.2 The scale-invariant quantities are not monotone (2.1). The conserved energy is subcritical: it does not bound the solution at small scales.
- 1.4.3 The first singular boundary can fail to contain a point with a regular past cone. A cone can have caustics at every scale. Oscillatory (BKL) behavior is the heuristic picture for spacelike singularities. It says nothing on a first singular point.
- 1.4.4 L3 and L6 are almost as hard. L4 and L5 are the realistic part.

## 1.5 Is the conjecture expected to be true?

- 1.5.1 *Smooth vacuum or scalar data, 3+1.* No generic counterexample is known. I expect it to be true (75 %). This is a judgment.
- 1.5.2 *Known vacuum examples* (1912.08478, 2204.09891) have metric regularity C^{1,s} across one cone. Naked singularities from smooth or C² vacuum data are listed as open (ROUTE_TRAP.md 2.5).
- 1.5.3 *Dependence on the class.* The scalar field shows that the answer can change with the topology. In a rough class, genericity is easier to prove. In a very rough class, arbitrarily small data form trapped surfaces (2611.34283, abstract).
- 1.5.4 *Known doubts.* Dust is a counterexample in its own class, but dust is singular without gravity. Larson–Penston collapse of a fluid shows no growing smooth spherical mode in the numerical counts (PROPERTIES.md 3.2.4), so it may be a fluid counterexample in spherical symmetry. The pinch-off after the Gregory–Laflamme instability is in 5 or more dimensions, and is not evidence in 3+1.
- 1.5.5 *Extremal horizons.* They can occur at the threshold without a trapped surface (2402.10190). So "no trapped surface" must not be read as "naked".

---

# Part 2. Tests of ideas for the hardest links

Notation (spherical): t = −log r on N, μ = 2m/r, a = μ/(1−μ) on N, ζ = −r∂_tφ/ν, γ = ∫a dt.

## 2.1 (a) Scale-critical monotone quantities

- 2.1.1 *Mass ratio.* m decreases along N. But μ′ = μ − (1−μ)ζ² has no sign. On the k-family, μ is constant. On echoing solution 1, a moves between 0.27 and 0.50, so μ moves between 0.21 and 0.33 forever. In Vaidya spacetime along an ingoing ray, ζ = 0 and μ grows like e^t until the ray is trapped. So μ is monotone only without outgoing radiation. PROVED, from (2.3) of LIMITS.md and THIRD.md 4.1.
- 2.1.2 *Any strictly monotone, scale-invariant quantity* that is continuous on the phase space cannot exist: it would be periodic on an echoing solution (LIMITS.md 6.3).
- 2.1.3 **Smoothed quantities also fail.** Let Q(t) = ∫Φ(t′−t)q(t′)dt′ with Φ ≥ 0 integrable, ∫Φ = 1, and q continuous and scale-invariant. This is the form of a reduced volume or a Gaussian density, with the scale as weight. *Claim.* If Q is monotone on an echoing solution of period P, then Q is constant there, and Φ̂(2πn/P)·q̂_n = 0 for every n ≠ 0. If Φ has compact support or exponential tails, Φ̂ is analytic, and its real zeros are isolated.
 *Proof.* Q is P-periodic and monotone, so constant. Its Fourier coefficients are Φ̂·q̂_n. ∎
 For the periods 3.445, 7.696, 11.325, a kernel could vanish at all needed frequencies only by design, or for a kernel fitted to each period. Every Gaussian fails, because its transform has no zeros. PROVED.
- 2.1.4 *What can remain.* An almost monotone quantity must be constant along each echoing orbit and must decrease on orbits from one solution to another. It must use an average over a full period. e (the mean blueshift) has the first property. Its behavior on connecting orbits is unknown. If solution 2 goes to solution 1, e falls from 1.95 to 0.63.
- 2.1.5 *Robinson–Trautman.* These solutions have a Lyapunov functional, but no regular center and no past cone of a first singular point. So they do not test the idea. UNVERIFIED (memory).
- 2.1.6 *Verdict.* An analog of Perelman's or of Huisken's quantity along the cone is refuted in this form. Probability that some useful replacement exists: 5 %.

## 2.2 (b) A blueshift dichotomy

- 2.2.1 **First half (large blueshift).** *Statement.* If B(t) ≥ ct − C on all generators and the scale-invariant norms on N are bounded, then naked exteriors form a set that is null for fresh noise of regularity below a positive number p(c). Needs: L4. Spherical: **proved here** (Theorems 1 to 3), also without bounds on N, with weaker constants.
- 2.2.2 **Second half (small blueshift).** *Statement.* For data of regularity m > 0 there is δ(m) > 0 such that limsup B(t)/t < δ(m) implies that O is regular.
 - Spherical, γ bounded: CITED (An–Chen–He, absolutely continuous data).
 - Spherical, Hölder data, small slope: FORMAL. Reason: on the collar the C^{0,β} size of θ decays like exp(γ − β(t−γ)). There are arbitrarily late windows of fixed length in which a is small. In such a window all inner rays come from the collar, so the whole state becomes small. Then small-data regularity applies. The step at the center was not written.
 - Without symmetry: OPEN. It is an ε-regularity theorem at critical scaling.
- 2.2.3 **Linear test without symmetry [PROVED].** Take B = 0, that is, Minkowski space. Linear fields of angular order ℓ obey −Ψ_tt + Ψ_rr = ℓ(ℓ+1)Ψ/r². For ℓ ≥ 2 this is also the equation of both types of gravitational waves (standard, memory). Put Ψ = (−u)^{1−λ}F(x), x = r/(−u). A scale-invariant field has λ = 0; an echoing one has λ = iω.
 *Claim.* If Re λ > −ℓ and F is regular at the center, F is not smooth at the past cone x = ½.
 *Proof.* The equation is x²(1−2x)F″ − 2λx²F′ = ℓ(ℓ+1)F. With z = 2x, F = z^{ℓ+1}·₂F₁(ℓ+1, ℓ+λ; 2ℓ+2; z). For non-integer λ, the coefficient of (1−z)^{1−λ} is Γ(2ℓ+2)Γ(λ−1)/(Γ(ℓ+1)Γ(ℓ+λ)). It vanishes only if ℓ+λ is a nonpositive integer. For integer λ, the singular term is a logarithm or a pole, and the same factor 1/Γ(ℓ+λ) decides. For λ = 0: F, F′ > 0 up to the cone, so F″ ~ 4ℓ(ℓ+1)F(½)/(1−2x), and a term (1−2x)·log(1−2x) with nonzero coefficient appears. ∎
 `linear.py` confirms the coefficient for ℓ = 1 to 10.
 *Meaning.* At the linear level, zero blueshift and smoothness at the cone exclude every scale-recurrent singular profile. This is the test proposed in STEP4.md 5.2. The result is favorable. It is not a nonlinear theorem.
- 2.2.4 *A gap between the halves.* B can grow slower than every multiple of t, or it can depend on the generator. Then neither half applies. In spherical symmetry, Theorem 2 narrows this gap to slopes comparable to the regularity of the data.

## 2.3 (c) Genericity by random data

- 2.3.1 **The proposal works, and in a simpler form than asked.** Infinitely many independent pulses are not needed. The first singular label V is a stopping time, because the solution up to V depends only on the data up to V. So the noise after V is independent of the interior (strong Markov property).
- 2.3.2 *What a priori control is needed?* Only control for a **fixed** interior: two naked exteriors with the same interior must be close (Theorem 1). Nothing is needed on how V moves with the data.
- 2.3.3 *What does it give?* Shy. It does not give a finite-dimensional probe, and not directly codimension. For fixed interior it gives infinite codimension in the exterior data.
- 2.3.4 **Limit in Christodoulou's class [PROVED].** Let f be a random function of bounded variation, and V a random label with a density, independent of f. Then f(V+s) − f(V) = O(s) almost surely, because a function of bounded variation is differentiable almost everywhere. So fresh noise in this class acts like exponent 1 at V. By this method it can destroy only cones with e > 1. So the 1999 theorem (perturbations chosen after the datum) does not give a statement for almost all data in this way. The Hölder classes do.
- 2.3.5 *An–Luk pulses.* They need a large constant a. On a singular cone the blueshift supplies the size. On a regular background small independent pulses do not cross the threshold. So the Borel–Cantelli argument fails without blueshift.

## 2.4 (d) Angular functional, steering, local ordering (IDEAS_ASTRA.md 5.1 to 5.4)

- 2.4.1 *(5.1)* CORRECT. P(R) − L_ZR = R·abs(∇log R − Z)² ≥ 0, and L_Z is inverse-positive when its principal eigenvalue is positive. So 𝒯 is increasing, homogeneous, concave, and superadditive. Check: 100 random pairs, smallest ratio 1.0001.
- 2.4.2 *(5.2)* CORRECT. Finite differences agree to 6·10⁻⁴ or better. The adjoint form needs the kernel in the integration variable.
- 2.4.3 **First test** (`angular.py`). Total mass m of the focusing measure fixed, value of 𝒯·8π/m (1 = uniform measure, the maximum):

| profile | value |
|---|---|
| one Gaussian cap, width 0.4, 0.2, 0.1, 0.05 | 0.060, 0.0155, 0.0039, 0.0010 |
| two equal caps at the poles, width 0.2, 0.1, 0.05 | 0.459, 0.231, 0.116 |
| sin⁴θ | 0.762 |
| 200 random twist-free shear profiles (zero on the axis) | 0.36 to 0.92 |

 - So 𝒯 is about 0.39·(m/8π)·w² for one narrow cap: **concentration of energy lowers 𝒯.** The place of the minimum is far from the beam.
 - A ring that moves to the axis with speed sin θ and no gain changes 𝒯 at the rates −0.47, −0.19, −0.063 at angles 1.2, 0.6, 0.3. A gain with rate g = 1 gives +0.35, +0.10, +0.032. So steering beats a gain of the same rate.
 - So the sufficient condition after (5.2) is correct but strong. It needs an angular speed that is small compared with the gain rate.
- 2.4.4 *Zeros of the shear are harmless.* 𝒯(M) > 0 for every M that is not identically zero, and 𝒯(cM) = c𝒯(M). So an amplified shear pattern traps once its amplitude is large enough. This answers item (iii) of ROUTE_TRAP.md 4.6 at leading order.
- 2.4.5 *(5.4) Local ordering near O.* PLAUSIBLE AS A CONDITIONAL STATEMENT. Its hypotheses are the unknown part (L2). Near O the added waves follow one family of generators, and b is of size σL. So steering is small there. FORMAL.
- 2.4.6 *(5.5)* A program. ROUTE_NEAR.md shows that solution 2 has many exits. Two exits are not enough.

## 2.5 (e) Partial symmetry as a ladder of models

| link of the spherical chain | twist-free axisymmetry | with twist | no symmetry |
|---|---|---|---|
| first singular point on a central line | not known; can lie off the axis as a ring | same | no line |
| monotone mass | no | no; angular momentum is conserved, vanishing for regular vacuum data | no |
| amplitude ordering | **probably false** (STEER.md 1.5, axisymmetric example) | probably false | probably false |
| short-pulse ordering | outside a shrinking window (STAR4.md 3.4) | same | same |
| exterior instability, fixed spherical N | Li–Liu applies | applies | applies |
| exterior instability, fixed N of the same symmetry | An–Wu if nearly round | same | same |
| Theorem 4 | applies if L4 holds in the class | applies | applies |
| trapped implies complete null infinity | open | open | open |

- 2.5.1 The steering example separates the links. It uses two distant parts of the data. It refutes ordering. It does not touch Theorem 4 and L4, because these act near O on one family of generators.
- 2.5.2 So **the random-data route survives at every step of the ladder, and the ordering route does not.**
- 2.5.3 Best first model: twist-free axisymmetry with a **spherical** interior and axisymmetric exterior shear noise (4.1).

## 2.6 (f) Further ideas

- 2.6.1 **Pinning.** Combine 2.2.1 and 2.2.2. With noise of regularity p on smooth spherical data, a naked point must have index equal to p, up to the loss in the constants. FORMAL. Such a point must stay at an unstable balance between decay of the noise and blueshift at all scales. A proof that the first singular label is never of this type would give almost sure censorship in a Hölder class in spherical symmetry. This is a precise one-dimensional problem on random media. CONJECTURE.
- 2.6.2 **Interior noise for smooth data.** In C^∞ the fresh noise after V is flat at V. Then use noise on [V−2η, V−η] and the growing mode at scale η. One needs a lower bound for the change of the growing coefficient, for one random coordinate per scale (as in Wegner estimates for random operators). This needs a growing direction with a uniform lower rate in each interior, and not a classification of limits. First step: solution 1 only.
- 2.6.3 **Rigidity of the exterior germ.** Theorem 1 says that the interior determines the naked exterior up to order e. In vacuum the same statement would say that the free shear outside N is determined by N up to a finite order. The linear version is a transport computation and can be done now.

---

# Part 3. The theorem

## 3.1 Setting

- 3.1.1 *Equations.* Spherical Einstein–scalar field, Ric = 2dφdφ, Bondi labels y (cones) and v (rays), as in LIMITS.md and ANALYTIC.md. Data h = ∂_r(rφ) on the first cone, with v = r there. λ = ∂_vr, θ = r∂_vφ/λ, w = λθ.
- 3.1.2 *Class.* h in C^{0,β}([0,R]), 0 < β < ½. **Lemma 1 [PROVED].** The system K_y = e^{−K(y,y)}r^{−2}∫_y^vθ²gλdw, h_y = K_yθ, r_v = e^{−K} has a unique solution in this class for a time that depends only on bounds of K and [h]_β. It depends continuously on the data. The solution up to label v depends only on h on [0,v].
 *Proof.* Put s = v − y. On a bounded set, abs(θ) ≤ Cs^β, abs(K_y) ≤ Cs^{2β−1}, abs(h_y) ≤ Cs^{3β−1}, and abs(∂_vK_y) ≤ Cs^{2β−2}. For two labels at distance d ≤ s, the difference of h_y is at most Cd^βs^{2β−1}. For s < d it is bounded by the two values. Integrals over a y-interval of length ε are at most Cε^{2β}, and the part s < d gives at most C·min(d,ε)^{3β} ≤ Cd^βε^{2β}. So the map is a contraction for small ε. Differences of two solutions obey the same bounds. ∎
- 3.1.3 *First singular label.* V = v_*(h) is the supremum of the v for which the solution is regular on the closed triangle 0 ≤ y ≤ y′ ≤ v. By Lemma 1 this set of v is open. So the solution is singular at V if V < R. O is the end point of the ray N = {v = V}.
- 3.1.4 *Naked.* h is naked if V < R and there is v̄ > V such that ∂_vr > 0 for all y < V, V ≤ v ≤ v̄. If h is not naked and V < R, then for each v̄ > V a sphere with ∂_vr ≤ 0 exists. It is trapped immediately after, because ∂_t(r∂_vr) < 0. For fixed y < V, ∂_vr(y,V) > 0. So these trapped spheres accumulate at O. For asymptotically flat data this gives a complete null infinity (CITED: gr-qc/0403032, if this class satisfies its structural assumptions; not checked).
- 3.1.5 *Coordinates near N.* From now on v is measured from N, so N = {v = 0}. t = −log r on N, starting at t₀. σ = log(r/r_N). λ = 1 on the first cone. a, ζ, W denote the values at (t,v): a = μ/(1−μ), W = −∂_tr/r, ζ = −r∂_tφ/(rW). Index C: value on N, so W_C = 1. dσ = λdv/r. The equations are
 (3.1) ∂_tw = λζW, ∂_tlog λ = −aW,
 (3.2) ∂_σlog(1+a) = θ²−a, ∂_σlog W = a−1, ∂_σζ = −aζ−θ,
 (3.3) γ(t) = ∫_{t₀}^ta_C, ∫ζ_C²dt = ∫a_Cdt − [log(1+a_C)].

## 3.2 Lemma 2: a trapping criterion for L² data [PROVED]

Let S₁ (on N) and S₂ be spheres on one outgoing cone, r₂ = (1+δ)r₁, 0 < δ < 1. If no sphere on the ray of S₂ is trapped or marginal, then
 (3.4) 2(m₂−m₁)/r₂ ≤ (δ/(1+δ))·(2 + C₀log(1/δ)), C₀ = e/(e−1).

*Proof.* Let ν = −∂_tr, ψ = r∂_tφ, 𝒫 = (1−μ)/ν, M = 2(m₂−m₁).
- The wave equation gives ∂_vψ = ν∂_vφ. Also 2∂_vm = (1−μ)r²(∂_vφ)²/λ. ν increases in v. ν/(1−μ) increases in v, since ∂_vlog 𝒫 = −θ²λ/r. By Cauchy–Schwarz,
 (ψ₂−ψ₁)² ≤ M·∫ν²λ/(r²(1−μ))dv ≤ M·(ν₂/𝒫₂)·(1/r₁−1/r₂).
- 2∂_tm = −𝒫ψ². So ∂_tM = 𝒫₁ψ₁² − 𝒫₂ψ₂². The minimum over ψ₁ for given ψ₂−ψ₁ is −𝒫₂(ψ₂−ψ₁)²/(1−𝒫₂/𝒫₁). So ∂_tM ≥ −Mν₂(1/r₁−1/r₂)/(1−e^{−q}), q = ∫θ²dσ.
- M ≤ r₂q, and M/r₂ ≤ μ₂ < 1. So 1−e^{−q} ≥ (1−1/e)M/r₂. So ∂_tM ≥ −C₀ν₂(r₂−r₁)/r₁. If M = 0 this holds in the limit.
- ν₂ ≥ ν₁, so r₂−r₁ ≤ d := its initial value. As t grows, r₁ → 0, so r₂ reaches 2d. Until then M falls by at most C₀d∫dr₂/(r₂−d) = C₀d·log(1/δ). At r₂ = 2d no trapping gives M < 2d. So the initial M is at most d(2 + C₀log(1/δ)). Divide by r₂. ∎
This is a version of Christodoulou's 1991 criterion. A sharp and short form is in An–Tan 2402.16250, Theorem A.1 (CITED). The proof above uses only square-integrable θ.

## 3.3 Theorem 1: the exterior of a naked point is almost unique

**Hypotheses on N** (t ≥ t₀): (H2) a_C ≤ A. (H3) ∫_{t′}^t(1−a_C) ≥ c(t−t′) − C₁, c > 0.
**Definitions.** F(v) = (v^{−1}∫₀^v f²)^{1/2}. T(v) = the first t with v·e^{t−γ(t)} = σ₂, where σ₂ is a small constant that depends on A, c, C₁ only.

**Theorem 1 [PROVED].** Let two solutions have the same interior up to N and data w₁, w₂ on the first cone for v ≥ 0, square integrable. Let neither have a trapped or marginal sphere for 0 ≤ v ≤ v̄, t ≥ t₀. Put f = w₁ − w₂ at t₀. Then for all small v
 (3.5) F(v) ≤ C·e^{−γ(T(v))}.

*Proof.* C depends on A, c, C₁. Put ℓ(σ) = σ·log(e/σ).
- **Step 1, one solution.** By (3.4) and m_C, μ ≤ μ_C + Cℓ(σ). So 1−μ ≥ 1/(2(1+A)) for small σ. So (3.4) gives
 (3.6) ∫₀^σθ²dσ′ ≤ Cℓ(σ).
 With (3.2): abs(a−a_C) ≤ Cℓ(σ), abs(W−1) ≤ Cσ, abs(ζ−ζ_C) ≤ C(1+abs(ζ_C))ℓ(σ). For the last one use ∫abs(θ) ≤ (σ·Cℓ)^{1/2} ≤ Cℓ.
- **Step 2, scales.** For t ≤ T(v), (H3) gives v·e^{t−γ(t)} ≤ Cσ₂e^{−c(T−t)}. While σ is small, ∂_tlog λ = −a_C + O(ℓ(σ)). The integral of ℓ(σ) over t is at most Cℓ(σ₂). So λ = e^{−γ}(1+O(ℓ(σ₂))) and σ = v·e^{t−γ}(1+small) up to t = T(v). This holds for both solutions. The solutions exist there, since r > 0 and ∂_vr > 0.
- **Step 3, differences at fixed (t,v).** Let Λ* be the supremum over v′ ≤ v of abs(Δlog λ), Y(t,v) = (v^{−1}∫₀^v(Δw)²dv′)^{1/2}, and D = (∫(Δθ)²dσ)^{1/2}. Since Δθ = Δw/λ₁ + θ₂(λ₂/λ₁−1), (3.6) gives D ≤ C(e^γσ^{1/2}Y + ℓ^{1/2}Λ*).
 Subtract (3.2) for the two solutions. The change of dσ costs CΛ*. Cauchy–Schwarz with (3.6) and Gronwall give
 abs(Δa) + abs(ΔW) + abs(Δζ)/(1+abs(ζ_C)) ≤ C(ℓ^{1/2}D + ℓΛ*) ≤ Cℓ(σ)(e^γY + Λ*).
 The right side is, up to C, nondecreasing in v at fixed t: σ^{1/2}Y increases, and σ^{1/2}log(e/σ) does also, up to a constant.
- **Step 4, evolution of λ.** ∂_tΔlog λ = −Δ(aW), and Δlog λ = 0 at t₀. With Z(t) = sup_{t′≤t}Y(t′,v) and Step 2: Λ*(t) ≤ C∫ℓ(σ(t′))e^{γ(t′)}Z(t)dt′.
- **Step 5, evolution of w.** ∂_tΔw = Δ(λζW) is at most Ce^{−γ}(1+abs(ζ_C))(Λ* + ℓ(σ)(e^γY+Λ*)). Insert Step 4. γ is nondecreasing, so e^{γ(t″)−γ(t′)} ≤ 1 for t″ ≤ t′. By (3.3), ζ_C² has bounded integral over unit intervals. By Step 2, σ(t′) is geometric in t′. So
 (3.7) abs(Y(t,v) − F(v)) ≤ C·ℓ(σ₂)·Z(t) for t ≤ T(v).
 Take Cℓ(σ₂) ≤ ⅓. Then Z ≤ (3/2)F, so Y(T(v),v) ≥ ½F(v). **No smallness of e^γY is used.**
- **Step 6, end.** At t = T(v), (3.6) for both solutions gives D ≤ C. Also Λ* ≤ C. So e^γσ₂^{1/2}Y ≤ C(D+Λ*) ≤ C. So F(v) ≤ 2Y ≤ Ce^{−γ(T(v))}. ∎

- 3.3.1 *In powers of v.* v = σ₂e^{−(T−γ(T))}. So F(v) = O(v^p) for every p with sup_t[p(t−γ) − γ] < ∞. For an echoing or self-similar N this is p = e.
- 3.3.2 *Infinite codimension.* For fixed interior, all naked exteriors lie in one coset of 𝒟 = {f : (3.5) holds}. The functions v₊^{α_j}, α_j < e, span a space that meets 𝒟 only at 0. Theorem A of ROUTE_TRAP.md is a special case. **Its hypothesis (A3), a bounded background exterior, is not needed**, if the background is naked.
- 3.3.3 *Sharpness.* For F(v) ≤ εv^e the quantity e^γY stays of size ε while σ is small. So this mechanism stops exactly there. FORMAL.
- 3.3.4 *Relation to Christodoulou 1999.* His Theorem 3.1 [read] bounds the mean square of θ − θ₀(0) for one naked datum by e^{−γ/4} at s = e^{−t−5γ}. It needs no (H2) or (H3), but θ must have a limit at N. Theorem 1 compares two exteriors, has the sharp rate, and permits every integer part of e.

## 3.4 Theorem 2: no hypothesis on N

**Theorem 2 [PROVED].** Let O be a first singular point with γ(t) → ∞. Let w₁, w₂ be as in Theorem 1, without (H2) and (H3). Then for all large T, with v_T = e^{−T−10γ(T)},
 (3.8) F(v_T) ≤ C·e^{−γ(T)/2}(1+γ(T))^{1/2}. C depends on N.

*Proof.* Put E = e^{γ(T)}. By (3.3), 1+a_C(t) ≤ (1+a_C(t₀))e^{γ(t)} ≤ CE for t ≤ T, and ∫ζ_C² ≤ γ(T)+C.
- For v ≤ v_T: v·e^{t−γ(t)} ≤ e^{−(T−t)}E^{−10}. So σ is geometric in t, and ∫_{t₀}^Tℓ(σ)(1+abs(ζ_C))dt ≤ C(1+γ(T))²E^{−10}.
- Repeat Step 1 with 1−μ ≥ 1/(CE). Then ∫θ² ≤ CEℓ, abs(a−a_C) ≤ CE²ℓ, abs(W−1) ≤ CEσ, abs(ζ−ζ_C) ≤ CE(1+abs(ζ_C))ℓ.
- Repeat Step 3. abs(Δa) ≤ CE²ℓ(e^γY+Λ*), with the same bound for ΔW and for Δζ/(1+abs(ζ_C)). Then abs(Δ(aW)) ≤ CE³ℓ(e^γY+Λ*).
- Steps 4 and 5 give abs(Y−F) ≤ CE⁴(1+γ)^4E^{−10}Z. This is at most Z/3 for large T. The same factor controls λ = e^{−γ}(1+small).
- Step 6: D ≤ C(Eℓ)^{1/2}. So Y ≤ Ce^{−γ}(E·log(e/σ))^{1/2}. At T and v_T, log(1/σ) ≤ C(1+γ(T)). This gives (3.8). ∎

## 3.5 Theorem 3: random data

- 3.5.1 *Noise.* B = standard Brownian motion on [0,R], p > 0, W(v) = ∫₀^v(v−s)^{p−1/2}dB(s). This is W = Φ(B) with a fractional integral (or derivative of order below ½) Φ. Φ is linear and continuous from C^{0,η}₀, η < ½, to C^{j,β}, j+β = p−½+η, for non-integer values (classical, Hardy–Littlewood). Φ is causal and commutes with shifts. So W is in C^{j,β} for each j+β < p.
- 3.5.2 *Growth conditions on a first singular point.*
 - (G_p): (H2), (H3), and sup_t[γ(t) − p(t−γ(t))] = ∞.
 - (G′_p): sup_t[(½−10p)γ(t) − pt − ½log(1+γ(t))] = ∞. For p < 1/20 this holds if limsup γ(t)/t > 2p/(1−20p). No bound on N is assumed.

**Theorem 3 [PROVED].** Let h₀ be in C^{0,β′}([0,R]) for some β′ > 0. Then, almost surely, h₀ + W is not naked with a first singular point that satisfies (G_p) or (G′_p). So this set of naked data is shy in C^{j,β}([0,R]) for every j ≥ 0, 0 < β < 1, j+β < p.

*Proof.*
- **Step 1.** Let ℱ_v be the completed filtration of B. By Lemma 1, {V ≤ v} depends on h on [0,v]. So V is a stopping time. The interior, N, γ, T(·), and the conditions (G_p), (G′_p) are ℱ_V-measurable on {V < R}.
- **Step 2, resampling.** On {V < R} let B′ = B on [0,V] and B′(V+s) = B(V) + β′(s), with β′ a Brownian motion independent of B. By the strong Markov property, B′ is a Brownian motion. Given ℱ_V, B and B′ are independent with the same law. h = h₀+Φ(B) and h′ = h₀+Φ(B′) agree on [0,V]. So they have the same V and the same interior.
- **Step 3.** Let 𝒜 be the event that h is naked and satisfies the growth condition, and 𝒜′ the same for h′. Then P(𝒜 ∩ 𝒜′) = E[P(𝒜 | ℱ_V)²]. So it is sufficient to show P(𝒜 ∩ 𝒜′) = 0.
- **Step 4.** h′−h at V+s is G(s) = ∫₀^s(s−x)^{p−1/2}d(β′−β)(x), where β = B(V+·)−B(V). Given ℱ_V, β′−β is √2 times a Brownian motion. On the first cone, w = θ = h − r^{−1}∫₀^rh. So f(s) = G(s) − (V+s)^{−1}∫₀^sG. By scaling, s^{−p}F(s) converges in law, as s → 0, to Q = (∫₀¹G²)^{1/2}. Q > 0 almost surely.
- **Step 5.** On 𝒜 ∩ 𝒜′, Theorem 1 or 2 applies. (G_p) gives an ℱ_V-measurable sequence s_n → 0 with s_n^{−p}e^{−γ(T(s_n))} = ε_n → 0: take times at which γ − p(t−γ) reaches n for the first time. By (H3), T(s_n) differs from these times by a bounded amount if s_n = σ₂·exp(−max_{t′≤t_n}(t′−γ(t′))). (G′_p) gives the same with s_n = v_T and (3.8). So s_n^{−p}F(s_n) ≤ Cε_n for all large n. C is ℱ_V-measurable. By Fatou's lemma the conditional probability is at most liminf P(s_n^{−p}F(s_n) ≤ Cε_n | ℱ_V) = P(Q = 0) = 0.
- **Step 6, measurability.** {V < v̄, ∂_vr > 0 for y < V, v ≤ v̄} is Borel in h, because the solution depends continuously on h on compact parts of the regular region. The growth conditions are countable combinations of continuous functionals. So the set in the theorem is Borel. P-probability zero for every shift is the definition of shy (P can be restricted to a compact set of positive measure). ∎

- 3.5.3 *Detail in Step 5.* (H3) gives max_{t′≤t}(t′−γ(t′)) ≤ t−γ(t)+C₁. So T(s_n) ≤ t_n+C, and T(s_n) ≥ t_n − C, because t−γ increases by at least c·C − C₁ over a time C. γ changes by at most A·C there. So e^{−γ(T(s_n))} ≤ C′e^{−γ(t_n)}, and s_n^p ≥ c′e^{−p(t_n−γ(t_n))}.

## 3.6 Corollaries

- 3.6.1 **Echoing and self-similar limits [PROVED, given the solution].** Let 𝒩_Z be the naked data whose cone functions a_C are asymptotic to those of one echoing or self-similar solution with 0 < ⟨a⟩ < 1. Then 𝒩_Z is shy in C^{j,β} for each j+β < e. *Proof.* γ = ⟨a⟩t + o(t). So (G_p) holds for each p < e. ∎
 The k-family: shy in C^{0,β} for each β < k²/(1−k²).
- 3.6.2 **All strong blueshifts at once [PROVED].** For p < 1/20, the naked data with limsup γ(t)/t > 2p/(1−20p) are shy in C^{0,β}, β < p, with no assumption on the cone. With (H2) and (H3): all with limsup γ/(t−γ) > p.
- 3.6.3 **A deterministic version [PROVED].** Let 0 < β < p < 1, and let c^{0,β} be the closure of the smooth functions in C^{0,β}. There is an explicit residual set in c^{0,β} with this property: no member is naked with (H2), (H3), and γ − p(t−γ) → ∞.
 *Proof.* Let osc(V,s) = the minimum over constants c of the mean square deviation of h from c on [V,V+s]. For one naked solution, Steps 1 and 2 give abs(∂_t(w−w_C)) ≤ Ce^{−γ}(1+abs(ζ_C))ℓ(σ), and the mean square of w at T is at most Ce^{−γ(T)}. So osc(V,s) ≤ Ce^{−γ(T)} + C∫e^{−γ}(1+abs(ζ_C))ℓ(σ)dt + Cs. Let 𝒜(t) = exp(γ−p(t−γ)) → ∞. Since s ≈ σ(t)e^{−(t−γ)}, the integral divided by s^p is at most C∫σ^{1−p}log(e/σ)(1+abs(ζ_C))/𝒜 dt → 0. So osc(V,s) = o(s^p). (The difference between h and w is Lipschitz in the needed sense, O(s).) Let E_n = {h : for some V ≤ R−1/n, osc(V,s) ≤ s^p for all s ≤ 1/n}. E_n is closed. A smooth function plus εg is not in E_n, if g is a Weierstrass function with exponent p′ in (β,p). These sums are dense. So E_n has empty interior. ∎
 So: **if the datum is nowhere C^{p} in mean square, it has no naked point with (H2), (H3), and γ − p(t−γ) → ∞.** The condition on the datum can be checked without solving the equations.

## 3.7 Limits

- 3.7.1 *Smooth noise.* If the noise is C^∞, the fresh part after V is flat at V. Then (3.5) is contradicted only if γ − p(t−γ) is unbounded for every p. No known solution has this. This agrees with ROUTE_TRAP.md 3.6.3.
- 3.7.2 *Borderline.* In C^{0,β} the points with index e = β remain. See 2.6.1.
- 3.7.3 *Not full censorship in the Hölder class.* Points with slow blueshift, limsup γ/t ≤ 2p/(1−20p), are not covered. The expected statement for them is regularity (2.2.2, FORMAL).
- 3.7.4 *The word shy* concerns data on one cone in spherical symmetry. The noise is spherical. Non-spherical noise changes the interior and is not covered.

## 3.8 Theorem 4: reduction without symmetry

**Setting.** Data x on [0,R]×S² along an outgoing cone, x = x₀ + Φ(𝔅), with 𝔅 a Brownian motion with values in a separable Hilbert space ℍ of functions (or tensors) on S², acting in v, and Φ linear, causal, and shift-invariant. The solution in the domain of dependence of {v′ ≤ v} depends only on x on [0,v]. V = the first v for which this domain has a singular solution. Naked, given V < R: some neighborhood of the boundary of the domain of V contains no closed trapped surface that accumulates there. Assume that these sets are Borel.

**Hypothesis (I).** For almost every interior, every pair of naked exteriors has a difference in a Borel set 𝒟, which depends on the interior, and fresh noise satisfies P(Φ(𝔅)·√2 ∈ 𝒟) = 0.

**Theorem 4 [PROVED].** Under (I), x₀ + Φ(𝔅) is almost surely not naked.
*Proof.* Steps 1 to 3 of 3.5, with the strong Markov property in ℍ. The difference of the two exteriors is √2 times fresh noise in law. ∎

- 3.8.1 *Same result* if (I) is replaced by: for each interior and each shift z, P(z + fresh noise gives a naked exterior) = 0.
- 3.8.2 *Meaning.* Exterior instability with a **fixed** cone is sufficient for a statement on almost all data. No estimate on nearby cones is needed. This closes the gap ROUTE_TRAP.md 5.5 for rough classes.
- 3.8.3 *What (I) needs for general N.* Control of fixed N (L2), blueshift (L3), existence of the exterior up to size one of σL², and a trapping step for random shear. By 2.4.4 the angular zeros of the noise are not an obstacle at leading order.
- 3.8.4 *A set 𝒟 in place of a list of pulses.* First category results (Li–Liu) do not imply (I). Probability zero must be proved. The natural form is an inequality like (3.5) for the shear.

## 3.9 Numerical check (`wcc/noise_cone.py`)

Self-similar cone, a = 0.65, e = 1.857, smooth exterior plus noise, 20 samples each, region σ ≤ 0.05, times up to 30. The smooth background has its own horizon near σ = 0.13. So this tests the mechanism and not a naked background.

| p | amplitude | rate a−p(1−a) | trapped | time (min, median, max) | max of abs(Y/F−1), 0.001 < σ < 0.01, t < 15 |
|---|---|---|---|---|---|
| 0.5 | 1 | 0.475 | 20 of 20 | 3.6, 6.2, 7.8 | 0.031 |
| 1.0 | 1 | 0.300 | 20 of 20 | 10.7, 13.5, 18.9 | 0.029 |
| 1.5 | 20 | 0.125 | 18 of 20 | 13.1, 22.0, 29.6 | 0.027 |
| 2.5 | 20 | −0.225 | 0 of 20 | – | 0.023 |

- The transport statement (3.7) holds to 3 %, also when e^γF is as large as 2.8.
- For p = 1.5, two samples were not trapped by t = 30. The rate is positive, so later trapping is expected.
- A first run to t = 44 was not valid: the background itself left the region at t = 35 through accumulated discretization error. The table uses the shorter run.
- "Trapped" means a > 200. One grid (1600 points).

---

# 4. Next steps, ranked

| rank | step | why | probability (2 years) |
|---|---|---|---|
| 4.1 | **Shear noise outside a spherical cone.** Prove (3.5) for the shear: two exteriors of a fixed spherical cone N without trapped surfaces near O have shears that differ by at most Ce^{−γ(T(v))}, in a norm over angles. Start with ⟨a⟩ < 1/3, where Li–Li give existence | first almost-sure statement with gravitational waves; the input for Theorem 4 | 35 % |
| 4.2 | Second reading of Theorems 1 to 3. Read first: Steps 3 and 5 in 3.3, the power count in 3.4, Step 5 in 3.5 | all else depends on it | – |
| 4.3 | Second half of the dichotomy for Hölder data in spherical symmetry (2.2.2) | then only a borderline window stays | 45 % |
| 4.4 | The borderline index (2.6.1). Together with 4.3: almost sure censorship in a Hölder class, spherical | would be a complete theorem for a random-data model | 12 % |
| 4.5 | Interior noise for smooth data near solution 1 (2.6.2) | the only version that can reach C^∞ | 20 % |
| 4.6 | Vacuum: linear version of (3.5) on the cones of Rodnianski–Shlapentokh-Rothman | tests L4 on a cone that is not spherical | 40 % |
| 4.7 | Do not continue: monotone quantities along the cone in the form 2.1.3; amplitude ordering without symmetry | refuted or probably false | – |

| statement | probability (my judgment) |
|---|---|
| Theorem 1 survives a second reader (small repairs permitted) | 88 % |
| Theorem 2 survives | 85 % |
| Theorem 3 survives, given 1 and 2 | 92 % |
| Theorem 4 survives | 95 % |
| weak censorship is true for generic smooth vacuum data in 3+1 | 75 % |
| this program proves it in 10 years, smooth class | 1 % |

# 5. Literature and novelty

- 5.1 *Read here:* Christodoulou 1999, Theorems 2.1, 3.1, and 4.1 with Sections 3 and 4 (local copy). Hunt–Sauer–Yorke math/9210220: definitions only. Abstracts: 1409.6270, 1710.02422, 2104.08222, 2104.11857, 2205.14808, 2606.28253, 2609.23357, gr-qc/0403032. All other citations are through the campaign reports, with their labels.
- 5.2 *Status of Kerr stability.* One search result (2603.23437, March 2026) calls the full subextremal case open. Hintz's preprint claims it later. I did not find a referee statement.
- 5.3 *Search for prior work on random or prevalent data and naked singularities:* arXiv abstracts (11 queries), Zenodo (3), GitHub (2), and web searches (4, one aimed at alphaXiv). Found nothing for the argument of Theorem 3. Nearest: Christodoulou's Theorem 3.1; Li 2508.07655 and Li–Liu (Baire category); Cicortas 2605.19143 (open and dense, 2+1). This is not a complete search. I claim no novelty.
- 5.4 *AI-produced texts.* Zenodo 20993243 and 21706748 claim proofs of weak censorship for vacuum data (the second by its title). The abstract of the first describes a proof without evolution equations, from the Riemannian Penrose inequality and a postulated scale law. It gives no reason for the scale law. I give it no weight. The second was not opened. The repository `guoshaoyang-pku/cosmic-censorship-swarm-review` states that it claims no proof.

# 6. Not checked

- 6.1 No second reader for anything in this file.
- 6.2 Lemma 1 is written briefly: persistence of the lower bound for r/s and the continuity in the data.
- 6.3 The exterior problem with square-integrable data for r > 0 is treated as standard.
- 6.4 Whether the Hölder class satisfies the structural assumptions of gr-qc/0403032. Only the abstract was read.
- 6.5 γ → ∞ at each first singular point of Hölder data. The cited extension theorems need more regular data. Theorem 3 does not need it, because the growth condition is a hypothesis.
- 6.6 In 2.2.3, the case of integer λ ≥ 1 is argued through the factor 1/Γ(ℓ+λ) only. The reduction of both gravitational parities to this equation is from memory.
- 6.7 In 2.4.3, axisymmetric profiles and one grid (1200 cells).
- 6.8 In 3.8, Borel measurability of the naked set without symmetry, and the existence of V as a first label, are assumptions.
- 6.9 All probabilities are judgments.

# 7. Files (`wcc/`, 32 KB; run inside with `../pairing/.venv/bin/python`)

noise_cone.py (3.9), angular.py and axis.py (2.4.3), linear.py (2.2.3), and logs with the same names. Each run takes under one minute. Downloads were deleted.
