# Closed trapped spheres for every vertex of F(ε,c) (2026-12-31)

One author (AI), no second reader. Scripts, logs, and certificates: `family_spheres/`.
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **INTERVAL** (affine arithmetic in double precision, each rounding error bounded and added); **NUMERICAL**; **OPEN**.
[Fam] = FAMILY.md, [Hid] = HIDDEN.md, [Red] = FULL_WCC_REDUCTION.md. WLOG ε ≥ 0, c ≥ 0.

## 0. Result

> **Theorem.** *For every ε ≥ 0 and every 0 ≤ c < c\*(ε), F(ε,c) contains closed embedded spheres S = ∂Ω, trapped in both directions, with P∩Σ relatively compact in the interior of Ω. (P is the past set of the center curve, Σ is a spacelike slice.) By self-similarity such spheres exist at every scale.*

Level: analytic reduction (PROVED here, not refereed) plus two finite verifications (INTERVAL) that cover **all** ε ∈ [0,∞) and all c ∈ [0,c\*]. There is no gap in the parameter region. **The sub-case "every vertex in the exact family is hidden" closes, at this level.**

| no. | statement | level |
|---|---|---|
| 0.1 | Exact criterion for trapping of a surface r = u(x), σ = H(x): two inequalities (Prop. 1) | PROVED; 300 of 300 random surfaces agree with a separate 4-dimensional computation |
| 0.2 | On the null hypersurface r = u₊(x) the criterion reduces to one inequality that is uniform up to and including c = c\* (Prop. 2) | PROVED |
| 0.3 | A path of surfaces from "tube" to "disc" to "tube", plus one cap, gives closed spheres (Lemmas 3 to 6) | PROVED |
| 0.4 | The path and the cap exist on the whole parameter region, including ε → ∞ and c → 0 | INTERVAL (Section 4) |
| 0.5 | No window (c₁, c\*) without closed trapped spheres. The failure at (2, 0.97c\*) in [Fam] was a failure of the search | follows from 0.1 to 0.4 |
| 0.6 | Correction to [Fam] Proposition 4 (Section 5) | PROVED |

**Plain meaning.** For every member of this exact family that has a singular vertex with a past, light cannot escape from a closed surface around the singular point.
**Implication:** the exact family contains no visible vertex. **Verdict: good for censorship in this family, neutral for the general proof.**

---

## 1. Geometry and the criterion

M = diag(ε+c, ε−c), S = xᵀMx, D = r²+S², F = r+εS, J = rotation by 90°, W = J∇S·dx. The gauge for σ is B = −S(Jx)·dx (curl B = −4S; it differs from [Fam] by a shift of σ):
 (1.1) g = (dr+W)(dσ+B)+(F/D)(dσ+B)²+D|dx|².
Ricci = 0 at two rational points in exact arithmetic (`check4d.py`; written without the older scripts). −∂_r is null and future directed.

**Surfaces.** r = u(x), σ = H(x). Put a = ∇u+J∇S, b = ∇H+B, N = |b|²,
 (1.2) X = D+½a·b, Δ = F−¼|a|², L² = X²+ΔN.
L dx is the area element [direct computation]. The slice r = u(x) is spacelike if and only if Δ > 0. The surface is spacelike if and only if L² > 0. First variations of ∫L dx:
 (1.3) E_r = (2uX+½N)/L − ½ div((Xb−½N a)/L), E_σ = −div((½X a+Δ b)/L).

> **Proposition 1 [PROVED].** *Both future null expansions are negative if and only if*
>  (1.4) *E_r > 0 and Q := ΔE_r² − X E_r E_σ − ¼N E_σ² > 0.*

*Proof.* The metric of the normal bundle in the basis of the projections of (∂_r, ∂_σ) is (D/L²)·((−¼N, ½X),(½X, Δ)); its determinant is −D²/(4L²). The mean curvature one-form is −(E_r,E_σ)/L. Its norm is a negative multiple of Q. So Q > 0 means that the mean curvature vector is timelike. The projection of −∂_r is future timelike (−¼N < 0), and the area decreases in this direction if and only if E_r > 0. At b = 0 use continuity in the inverse metric. ∎

*Checks* (`check4d.log`).
- 300 random surfaces, 0 < ε < 3, both slice types, points with |x| ≤ 1: signs of (1.4) against null expansions from the 4-dimensional mean curvature vector with normals T±n (T = normalized projection of −∂_r, n the unit normal orthogonal to T). No disagreement.
- c = 0, slice r = 1, sphere of [Hid] Theorem 2. The product θ₊θ₋ does not depend on the normalization of the normals. [Hid] (4.1) gives (q²+(1−q²)𝒟)²−(2/R)², q = ρ/R. All 24 cases agree to 6 digits or more: ε = 0 (Kasner), 0.3, 1, 3. Example ε = 1, R = 6, ρ = 2.5: 0.90922 from both.
- So the null normals used here are correct at c = 0 and for Kasner.

## 2. The null slice

**Quadratic slices.** u = xᵀAx, C = A+JM, so ½a = Cx and X = D+Cx·b. From [Fam] Theorem 1: u₊ (matrix A₊) has |C₊x|² = F, tr C₊ = 1+k, with
 (2.1) (1−k²)(k²+4ε²) = 4c²(1+ε²), k the largest root. As c goes from 0 to c\*, k decreases from 1 to k_min(ε), k_min² = max(0, (1−4ε²)/2).
- det C₊ = ½k(1+k)+ε² > 0. tr(C₊−½) = k. det(C₊−½) = ¼(2k²−1+4ε²), which is > 0 if and only if k > k_min [direct computation]. So for c < c\* both eigenvalues of C₊−½ have positive real part.

> **Proposition 2 [PROVED].** *On r = u₊(x) (Δ = 0) let H be a function with X ≠ 0, and w = |b|²/X. In the limit Δ → 0+ the criterion (1.4) becomes*
>  (2.2) **X·[(1+½tr C)w + Cx·∇w − div b + 4u] > 0.**
> *One of the two expansions is −tr C (in the parameter of the generator −Cx) for every section.*

*Proof.* For Δ = 0 and L = |X|, (1.3) gives E_σ = −sgn(X) tr C, and Q > 0 becomes −X E_rE_σ > ¼N E_σ². Insert (1.3). ∎

**Tubes.** For H = m q, m → ±∞, (2.2) becomes (1+½tr C)w+Cx·∇w−Δq > 0 with w = |∇q|²/(Cx·∇q). For q = (xᵀQx)², Q = R_{−η}C symmetric, tan η = ε/(½tr C), the left side is **½(1−k)|∇q|²/(Cx·∇q)**. This is positive for all k < 1, also at c = c\* [PROVED from the constant angle between Cx and the ellipse; NUMERICAL check 10⁻⁹, `ell.py`].

**Why (2.2) is the right tool near c\*.** For ε > ½ the matrices A₊ and A₋ merge at c\*, so every homogeneous spacelike slice becomes null there. The factor Δ tends to 0 and a search with fixed finite resolution loses its margin. Condition (2.2) has no small parameter.

## 3. From the path to closed spheres

Homogeneous surfaces: u of degree 2, H of degree 4. Then b_D := ∇H_D+B with Cx·∇H_D = −D−Cx·B gives X = 0. H_D is a quartic polynomial, unique since C has eigenvalues with positive real part. Write H = H_D+Y, X = Cx·∇Y. A *path* is a piecewise linear curve of pairs (s,Y) (H = H_D+Y/s; s = 0 is a tube).

**Hypothesis (N).** On r = u₊: there is a path Y₊(t) with X > 0 from Y → 0+ (direction Y₁) to a tube q, and a path Y₋(t) with X < 0 from Y → 0 (direction −Y₂) to the tube −q, and (2.2) holds on both paths, including the ends. At the end Y → 0 the condition, multiplied by X/N, is
 (3.1) 1+½tr C+Cx·∇ln(|b_D|²/p) > 0, p = Cx·∇Y₁ or Cx·∇Y₂.

> **Lemma 3 (crossing X = 0) [PROVED].** *Let (N) hold and c < c\*. There is a function v > 0 on ℝ²∖0, smooth, of degree 2, such that for all small δ > 0 the slice r = u₊−δv is spacelike and (1.4) holds on a path from q to −q in it, that includes H_D.*

*Proof.*
1. Put p = Cx·∇Y₁ and m = p²/|b_D|². (b_D ≠ 0 since Cx·b_D = −D ≠ 0; D = 0 would give F = 0 = |Cx|.) Solve (C−½)x·∇v = m: v = ∫₀^∞ m(e^{−(C−½)τ}x)dτ > 0. It converges since c < c\*. Then Δ = δm−¼δ²|∇v|² > 0.
2. For |X| ≥ const the condition converges to (2.2), uniformly on compact parts and at the tube.
3. Near X = 0 take Y = tY₁, |t| ≤ t₀. Write cos β = X/L. To leading order cot β = t/√δ·const does not depend on x, by the choice of m. Put z = |b_D|/√m, y = 1+tr C+Cx·∇ln z. (1.3) gives E_r = ½ sin β·δ^{−1/2} z y(1+O(√δ)) + O(|cos β|), E_σ = −cos β tr C+O(√δ sin β). Condition (1.4) is −2(L+X)E_r/N < E_σ < 2(L−X)E_r/N. To leading order it says tr C·|κ|/(1+|κ|) < y for κ = cos β, |κ| ≤ 1. The left side is largest at |κ| = 1. There it is y > ½tr C, which is (3.1) for p. When sin β = O(√δ), the terms O(|cos β|) are those of (2.2) with small Y, so the two regimes match.
4. Condition (3.1) is linear in ln p, so it is convex. For t < 0 small, change p from Cx·∇Y₁ to Cx·∇Y₂ along ln p, with √δ ≪ |X| ≪ 1, where (3.1) is the whole condition. ∎

*Check* (`crossing.log`), nine members with c/c\* from 0.8 to 0.999, ε from 0.1 to 5, among them **(2, 0.97c\*) and (2, 0.999c\*)**: min Q/Δ is positive and converges as δ → 0. The 4-dimensional expansions at about 40 random points each are all negative.

> **Lemma 4 (cap) [PROVED reduction].** *Let H₂ be the quadratic form with Cx·∇H₂ = −2u. In the slice r = r₀+u(x) the surface σ = H_D+r₀H₂ has X = r₀² exactly.* (Homogeneity: put r₀+|x|² = 1.) *If (1.4) holds on it for u = u₊ (Δ = r₀), with the factor r₀³ removed from Q, up to |x| = ∞, then for small δ it holds in a smooth slice that equals r₀+u₊−δv for |x| ≥ 1.*

*Proof of the last statement.* Put Δ = r₀+δm. For Δ → 0: L³E_r/Δ → ½N²[1+tr C+½Cx·∇ln N−½ϑ Cx·∇ln m], with ϑ = δm/Δ ∈ [0,1]. It is linear in ϑ. At ϑ = 0 it is the cap condition at |x| = ∞, at ϑ = 1 it is y > 0 of Lemma 3. L³E_σ/Δ = O(δ+Δ), and Δ ≥ const·δ. So Q > 0. For Δ bounded below use continuity. ∎

> **Lemma 5 (closed sphere) [PROVED].** *If a homogeneous slice with Δ > 0 has a path from q to −q satisfying (1.4), and a cap asymptotic to one of its members, then there are closed embedded trapped spheres in the slice r = 1+u that contain any given compact set.*

*Proof.* Upper and lower part are graphs σ = H^±(x). Each begins with a translate of the cap. For |x| ≥ R₁ let the path parameter move slowly: H = H_{t(ln|x|/T)}(x). The derivatives of t change b and its derivatives by a relative amount O(1/T). The terms from r₀ = 1 are O(|x|^{−2}). When |t| ≥ m₁ large, continue with q(x) = R⁴G((σ−σ₀)/(m₁R⁴)), G concave: the difference from a member of the path near the tube is O(1/m₁). The condition is open and the path is compact. The upper part ends with σ decreasing in |x|, the lower part with σ increasing, and translates in σ (an isometry) make them meet. The two parts are disjoint graphs, since σ⁺−σ⁻ is decreasing in the scale and 0 at the edge. ∎

> **Lemma 6 (enclosure) [PROVED].** *For a slice as in Lemma 3, or r = 1+xᵀAx with Δ > 0 for the homogeneous part, P∩Σ is relatively compact.*

*Proof.* (a) r−u₊ is a null function on r = u₊, and future curves cross this hypersurface only toward r < u₊. The center curve x = 0 has r > 0 = u₊. So P ⊂ {r > u₊}. (b) u₊−u > 0: in Lemma 3 it is δv. For quadratic A with Δ > 0 put G = A₊−A. Then (C₊−½)ᵀG+G(C₊−½) = Δ+G² > 0 as forms, and Lyapunov's theorem gives G > 0. (c) On r ≥ u₊ let f = r−u. It controls r and |x|². The metric does not depend on σ, and K acts on {r ≥ u₊} with compact quotient in (r,x). So f is a time function with |dσ| ≤ C f|df| along causal curves. Hence |σ−σ(end)| ≤ ½C f₀² on the slice f₀ = 1. ∎

On these slices D ≠ 0: D = 0 gives r = S = 0, so F = 0, against Δ > 0. So the slice, the spheres, and Ω are regular also for c ≥ ε (possible only for ε < ½).

**Conclusion.** [Red] Proposition 3.2 and Corollary 3.3 apply as in [Hid] Corollary 1: in every asymptotically flat vacuum development whose Cauchy slice contains a copy of a neighborhood of Ω, P is not visible from a regular part of null infinity.

## 4. The two computer-assisted steps

**Program** `sph.cpp`: affine arithmetic with 5 noise symbols and an error term. Each operation adds a bound of its rounding error (10⁻¹⁵ times the magnitudes; sine and cosine: 4·10⁻¹⁵). Assumption: sin and cos of the C library have error below 4 ulp. `test_enclosure.log`: 200,000 random boxes, all sampled values inside the enclosures.
**Charts.** Chart 1: 0 ≤ ε ≤ 3. Chart 2: 0 ≤ 1/ε ≤ 1/3, with rescaled variables (H/ε, X/ε, b/ε) that are regular at 1/ε = 0. In chart 2 the part |x|² ≤ r₀ of the cap uses the extra variable arctan(ε|x|³). Both charts and an older Cartesian code agree to 10⁻¹³ (`test_scaled.py`, `test_cap.py`).

**Region S (small c).** κ = √(1−k²) ≤ min(0.5, 0.25+0.3ε); κ = 0 is c = 0. Slice u = xᵀA_mid x, A_mid = ½(A₊+A₋), with Δ = ¼−b²−d²+O(c) > 0. All surfaces are explicit: H = H_D+cot θ·(xᵀQx)², 0 ≤ θ ≤ π, and the cap of Lemma 4. No limit δ → 0 is needed.
**Region N (up to c\*).** k_min(ε) ≤ k ≤ √(1−κ²), so **c = c\* is included** in the verification of (N) and of the cap. In each cell a path is computed in floating point at the cell center. Its nodes are then fixed numbers (float32, stored in `cover_N*.jsonl`), and (2.2) is verified for all parameters in the cell, all points of the path, and all directions of x.

| region | parameters | what is verified | verified cells | smallest cell side | affine boxes |
|---|---|---|---|---|---|
| S, chart 1 | 0 ≤ ε ≤ 3, 0 ≤ κ ≤ min(0.5, 0.25+0.3ε) | path and cap, middle slice | 9,683 | 0.005 | 4.7·10⁸ |
| S, chart 2 | 0 ≤ 1/ε ≤ 1/3, 0 ≤ κ ≤ 0.5 | same | 201 | 0.0185 | 1.1·10⁷ |
| N, chart 1 | 0 ≤ ε ≤ 3, remaining k ≥ k_min | cap, null slice | 47,745 | 0.0006 | 2.7·10⁸ |
| N, chart 1 | same | path (N), null slice | 3,286 | 0.0003 | 8.3·10⁸ |
| N, chart 2 | 0 ≤ 1/ε ≤ 1/3, 0 ≤ k ≤ √0.75 | cap, null slice | 522 | 0.0185 | 4.4·10⁷ |
| N, chart 2 | same | path (N), null slice | 198 | 0.037 | 9.6·10⁶ |

**No cell failed at the finest level.** Total time about 1.7 hours on two cores. Table: `cover_summary.log`. Cells and paths: `cover_*.jsonl`. Repeat: `run.py` (resumable; it skips finished cells, so delete the `.jsonl` files for a full repetition).

**Second evaluation (`recheck.log`).**
- 24,000 random points of the stored paths were evaluated with a different code (`hom.py`, Fourier, other gauge). No violation; smallest value of the normalized left side 0.014.
- 300,000 random parameters: each lies in a verified cell of each required cover.
- *One false alarm, resolved.* A first version of this recheck reported 1 violation in 400. It differentiated |b|²/X on a Fourier grid. At this point X is small (0.002) on a part of the circle, and the quotient was not resolved: the value changed with the grid (−1.6, −6.4) and became positive (1.18) at 512 points. The corrected version differentiates |b|² and X, which are band-limited.

A cell that fails is divided into four. "Finest level" would be a cell of side 0.04/128.

## 5. Correction to [Fam] Proposition 4

On 𝓗 = {r = u₋} the generator −C₋x crosses each closed curve transversal to it from outside to inside (eigenvalues of C₋ with positive real part). So the expansion −(1−k), which is the same for every section, belongs to the **ingoing** normal. The other expansion depends on the curve. For a tube with arc length s and ψ = angle from C₋x to the tangent, 0 < ψ < π, it has the sign of
 (5.1) 2ψ′ − (2−tr C) sin ψ/|Cx|.
This is positive at some point of a sufficiently oscillating curve. So "every tube on 𝓗 is outer trapped" is false. **What holds:** tubes over the ellipses ψ = const are trapped in both directions, on r = u₋ and on r = u₊, for all 0 < c ≤ c\*. The later results of [Fam] do not use the false version.

## 6. Behavior as c → c\*

1. *The conditions do not degenerate.* (N) and the cap hold at c = c\* itself. The normalized expansions of the tubes and discs have limits: −(1+k) and −(1−k) for elliptic tubes, both −1 at c\* when ε ≥ ½.
2. *What degenerates is the slice and the size.* For ε > ½, k² is proportional to c\*−c. The spacelike homogeneous slices are between A₋ and A₊, whose distance is O(k). So u₊−u = O(k)|x|², and in the slice r = 1+u the set P∩Σ reaches to |x| ~ k^{−1/2} ~ **(c\*−c)^{−1/4}**. The spheres of this construction must be at least so large, measured by the radius of the center region. [scaling argument, for quadratic slices]
3. For ε < ½ (k_min > 0), A₊−A₋ stays finite but gets a null direction at c\* (det(C₊−½) → 0). The size diverges in this direction only.
4. *No window.* For each c < c\* the spheres exist and enclose P. So there is no member that is a visible vertex, and the question of finite-regularity visible vertices does not arise in this family. The instability of the members (growth rate 2/3, [Fam] 4) is not needed for the conclusion.
5. *Why the older search failed at (2, 0.97c\*).* Two reasons: the margin of (1.4) tends to 0 with the thickness Δ = O(k²) of the slice, and the profile q had to be the same for all α and only quartic. For small ε and c near c\* the path needs directions of Y that change with t.

## 7. Small c, large ε, ε < ½
- c → 0: region S contains c = 0 with explicit surfaces, uniformly in ε. At c = 0 on the null slice itself, tubes have outgoing expansion 0 ((1−k) = 0). This is why region S uses the middle slice.
- ε → ∞: chart 2 contains 1/ε = 0. The limit is regular after rescaling; c\* → 1.
- ε < ½: c\* = (ε²+¼)/√(1+ε²) corresponds to k = k_min > 0. The same inequality (2.2) covers it. For ε = 0 and 0 < c < ¼ the member is F(0,c), with further singular rays r = S = 0 outside the slices.

## 8. Closes / does not close
**"Every vertex in the exact family F(ε,c) is hidden": closes**, for all ε ≥ 0 and 0 ≤ c < c\*(ε).
Level: PROVED reduction (one author, not refereed) + INTERVAL. It is not a purely analytic proof.
Together with [Fam] Theorem 2 (no past cone for c > c\*), the family has no visible vertex, except that c = c\* was not examined.

**Limits of the statement.**
1. It concerns the exact solutions extended beyond the past cone to the sphere. A solution that agrees with F(ε,c) only on P∪N is covered only if the agreement (in C¹) reaches the sphere at one scale ([Hid] Corollary 2). Near c\* the required region is large (6.2).
2. P is the past set of the center curve. The other points of the singular line are translates in σ.
3. For c > c\* there is no past cone ([Fam] Theorem 2). For c = c\* existence of a vertex was not examined.

## 9. Files
`sph.cpp` (build: `clang++ -O2 -std=c++17 -ffp-contract=off -shared -fPIC sph.cpp -o sph.dylib`), `lib.py`, `npath.py` (path optimizer), `run.py` (cover), `recheck.py`, `check4d.py` (Ricci, 4-dimensional expansions), `test_scaled.py`, `test_cap.py`, `test_enclosure.py` (build `sph_test.cpp` first), `crossing.py` (Lemma 3, set HN=512), `tubes.py` (Section 5), `ell.py`, `midell.py`, `gen.py`, `stdcap.py`.

## 10. Not done, points for a second reader
1. Step 3 of Lemma 3 (matching of the two regimes) and Lemma 5 are short; error terms are named, not computed.
2. The certificate depends on one C++ program. A second implementation with Arb was not made (python-flint is not installed; I did not install packages).
3. No explicit value of δ, T, R is given in region N. In region S the slice and all surfaces are explicit, only the slowness T is not.
4. No single closed sphere was evaluated completely in 4 dimensions near c\*. Its homogeneous pieces were (Lemma 3, check).
5. No web search was made for this file. No claim of novelty.
