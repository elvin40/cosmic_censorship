# Mode hypothesis for non-spherical perturbations of solution 1 (2026-12-30)

## 0. Results

Labels: PROVED (argument written here; "computer-assisted" names the arithmetic) / NUMERICAL (no error bounds) / FORMAL. No second reader. No second program for the verifier.

| no. | statement | label |
|---|---|---|
| 0.1 | **Axial sector, all l ≥ 2: no multiplier with \|z\| ≥ 1.** One certificate for l = 2, one for all l ≥ 3 together | **PROVED, computer-assisted** (ball arithmetic plus double precision with explicit remainder bounds) |
| 0.2 | Explicit l₀ for the axial sector: **l₀ = 2**. No list of remaining axial computations | PROVED (same) |
| 0.3 | Eigenfunctions need not be analytic: the method works with three derivatives up to the cone (1.3.2) | PROVED, given IP Theorem 2 |
| 0.4 | A closed first-order system for the polar sector in RT data; it reproduces all known rates (Section 3) | derivation from equations (a)–(e), rates NUMERICAL |
| 0.5 | Polar l = 3: a periodic quadratic energy with negative derivative was found; margins 1e−4 to 9e−4 at all tested times. The verifier was not run | NUMERICAL, **not proved** |
| 0.6 | Polar, large l: no l₀. First failing line in 4.3 | open |
| 0.7 | **Polar l = 1: the physical rate is −1.046.** The published −0.09 is not confirmed | NUMERICAL, two codes and two data sets agree |
| 0.8 | Polar l = 2: rate −0.0174, modulus 0.9704; needed precision in 5.1 | NUMERICAL |

- 0.9 **(M′) is not proved.** What is missing is the whole polar sector (l ≥ 1) and the spherical count. The codimension-one theorem stays conditional.
- 0.10 **Plain meaning.** Rotational (axial) disturbances of solution 1 of every angular number die out; this is now a theorem with computer assistance. The other half of the disturbances, which couple to the scalar field, is still known only from numerics, and it contains the hardest case.


## 1. Setting and the method

### 1.1 Null variables
Notation of IP (INTERIOR_PROOF.md): T, X, R of IP 3.1; u = T−X, v = T+X. The past cone is v = 0, the center is u = v. L = l(l+1), m̂ = 2m/r. On a cone u = const < 0 use **s = 1−v/u ∈ [0,1]** (s = 0 center, s = 1 past cone) and t = −log(−u) = μσ. Then X = |u|s/2, T = −|u|(2−s)/2, ξ = s/(2−s), τ = σ−μ^{-1}log(1−s/2). The background functions
- q = s²u²/R² = 4h², h = 1+ξ(ω₁−ω₂−ω₂⁺)/(2μ); β = s·∂_s log r = 1−ξω₂⁺/μ; β·n = s∂_sφ = ξω₄⁺/μ, n = r∂_rφ; q·m̂ = 4(h²−(1−ξω₂/μ)(1−ξω₂⁺/μ)), with ω_i⁺(ξ) = −ω_i(−ξ),

are analytic for s ∈ [0,1] and 2π-periodic in σ (n is antiperiodic). They come directly from the Reiterer–Trubowitz (RT) fields ω₁,…,ω₄. Check: the Raychaudhuri equation sβ′ = β²−β−2βsρ′/ρ−(βn)², ρ = h^{-1}, holds to 9e−10 for this choice of signs and fails for the other three.

### 1.2 Growth in these variables
r = e^{−p₀t}·(periodic), **p₀ = 1/(1−κ) = 1.62904848**. A perturbation field F with the dimension of r·(scalar) that belongs to the multiplier z behaves as F(t+2πμ) = z e^{−2πμp₀}F(t) in the variable s. So |z| ≥ 1 means that F decays at most as e^{−p₀t}.

### 1.3 The principle
Let F(t,s) be a mode. For smooth weights w_k put E(t) = ∫₀¹(w₃F‴²+w₂F″²+w₁F′²)ds (derivatives in s). **If E > 0 and d/dt(e^{2p₀t}E) < 0 for every solution F ≠ 0, then |z| < 1 for every mode**, complex modes included (take real and imaginary part): e^{2p₀t}E(t) is multiplied by |z|² over one half period.
- 1.3.1 Only the closed past cone and its interior are used. No boundary condition at C and no region outside C is needed. The flux through C has a sign that is part of the proof.
- 1.3.2 **Function class.** E needs only three derivatives of F in L² up to s = 1. By IP Theorem 2, eigenfunctions with |z| ≥ 1 are smooth up to and beyond C, because e^{Ks_4} < 1. So every eigenfunction has finite E. The question of IP 7.3 item 2 (are smooth eigenfunctions analytic?) does not occur in this method.
- 1.3.3 Why three derivatives: a function that is only rough at C, F ~ |v|^p with p > k−1/2, is allowed by k derivatives. One needs k−1/2 > p₀, so k ≥ 3.
- 1.3.4 Three derivatives in s near the center need F = O(s³), that is l ≥ 2. (F ~ s^{l+1}.)

## 2. Scalar field and axial sector

### 2.1 Equation [PROVED]
F_uv = −(L+c m̂)F/(4R²), with c = 1 for the test field (NEXT_INTERIOR 6.1) and **c = −3 for the axial master function**.
*Proof for c = −3.* The gauge-invariant axial field h_a satisfies ∇^a(r⁴∇_{[a}(h_{b]}/r²))·2 = (L−2)h_b, without a source, since the perturbation of a scalar field has no axial part. Ψ = r³ε^{ab}∂_a(h_b/r²) then satisfies ∇^a(r^{−2}∇_a(rΨ)) = (L−2)r^{−3}Ψ, so □₂Ψ = [(L−2)−r□₂r+2|∇r|²]Ψ/r². With |∇r|² = 1−m̂ and r□₂r = m̂ (Einstein equations, massless field) the bracket is L−3m̂. ∎ (In Schwarzschild this is the Regge–Wheeler potential.) If Ψ = 0, the perturbation is pure gauge for l ≥ 2.

In the variables of 1.1, with the factor u^{−p₀} removed:
 (2.1) ∂_tF = (1−s)F′+p₀F+Φ, Φ′ = −(Lq+c q m̂)F/(4s²), Φ(0) = 0.

### 2.2 The identity [PROVED]
Put z = (F/s³, F′/s², F″/s, F‴), q₁ = sq′−2q, q₂ = s²q″−4sq′+6q, and the same for the function q m̂. Write Q = Lq+c q m̂ and Q₁, Q₂. For a rate p ≥ p₀:
 d/dt(e^{2pt}E)e^{−2pt} = −w₃(0)F‴(0)² + ∫₀¹ s^{−1}[ s r₃z₃²+s³r₂z₂²+s⁵r₁z₁² − ½w₃z₃(Qz₂+2Q₁z₁+Q₂z₀) − ½s²w₂z₂(Q₁z₀+Qz₁) − ½s⁴w₁Qz₁z₀ ]ds,
 r_k = (1+2p−2k)w_k−(1−s)w_k′+∂_tw_k.
For every symmetric matrix K(t,s) one may add 0 = ∫(zᵀKz)′ds−[zᵀKz]₀¹ (z₀,z₁,z₂ only), with s z₀′ = z₁−3z₀, s z₁′ = z₂−2z₁, s z₂′ = z₃−z₂. So it is sufficient that, for every t,
- (2.2) the 4×4 matrix N(t,s) of the integrand times s, with the terms of K, is negative definite for 0 < s ≤ 1;
- (2.3) K(t,1) ≥ 0;
- (2.4) at s = 0 the boundary term has the right sign. For l ≥ 3, z(0) = 0 and it vanishes. For l = 2, z(0) = a(1,3,6), and it is a²(z*ᵀK(0)z*−36w₃(0)), z* = (1,3,6).
K may depend on t in any way, also discontinuously, because it only rewrites the integral at a fixed time.

### 2.3 All large l at once [PROVED implication]
Give the weights the factors w₃, xw₂, x²w₁ with x = L/L₀, and K = K₀+xK₁+x²K₂+x³K₃. Then N is a polynomial of degree 3 in x. If all its Taylor coefficients at x = 1 are negative definite (on the variables that occur: 4, 3, 2, and 1 of them) and those of K(t,1) are positive definite, then (2.2), (2.3) hold for **all** L ≥ L₀. No high-frequency (Gårding) constant appears, because every term is a pointwise quadratic form with explicit coefficients.

### 2.4 Theorem A [PROVED, computer-assisted]
**Theorem A.** *Solution 1 has no axial mode with |z| ≥ 1, for any l ≥ 2.* (For l = 1 every regular axial perturbation is gauge, gr-qc/9809059.)

There are two certificates. Each consists of explicit double-precision weights w₁, w₂, w₃ (polynomials in s of degree 8 or 12, trigonometric of degree 1 in σ) and null forms K, constant in σ on each of 64 or 96 cells. The rate used is p = 1.63 > p₀ = 1.62905, so the proof gives λ ≤ 1−1.63(1−κ) < −0.0005 in all sectors. (The true rates are −0.673 and lower. The gap was not optimized.)

| certificate | sectors | boxes checked | failures | w_k > 0 | K(t,1) > 0 |
|---|---|---|---|---|---|
| `ax2.npz` | l = 2 (L = 6) | 21,236 | 0 | yes | yes |
| `ax3.npz` | **all l ≥ 3 at once** (L₀ = 12, Section 2.3) | 146,284 | 0 | yes | yes |

**So l₀ = 2 for the axial sector: no sector is left for a separate computation.**

- 2.4.1 *Arithmetic.* `axver.py` and `tm.py`. The RT fields are expanded in s and σ on each box in ball arithmetic (Arb, 160 bits). Data: the file RefAplusB of arXiv:1203.3766, true solution within 2^{−277}; the coefficients that we drop have weighted norm below 2e−18, and this error is included with Cauchy estimates. After that the program uses double precision with explicit remainder bounds: every sum and product adds 2^{−46} times the sum of the absolute values. Definiteness: smallest eigenvalue at the four corners of the affine part, minus a bound for everything else, minus 1e−9.
- 2.4.2 *What is assumed:* IEEE arithmetic, correct Arb and LAPACK (symmetric eigenvalues of matrices of size ≤ 4, error far below 1e−9), and no bug.
- 2.4.3 *Exact zeros.* At s = 0 the matrix is singular in the direction of F = s³ (and F = s² at the level x²). The constants K(t,0) that make the quotient regular are fixed by algebra: with c = L₀, κ₀₀ = −(3/2)κ₀₁−48c w₃(0), κ₁₁ = 10c w₃(0)−κ₀₁/6, and for the level x²: κ₀₀ = 6c w₂(0)s²+O(s³). For l = 2 the boundary term (2.4) is then exactly 0.
- 2.4.4 *Tests.* (a) dE/dt computed directly from (2.1) for random F agrees with the matrices of the verifier to 4e−10, for l = 2 and 3 (`check_identity.py`). (b) With the false rate p = 2.8, which is beyond the true mode, the verifier reports failures. (c) A first certificate for l = 2 was rejected because w₁ had a small negative region. It was replaced.
- 2.4.5 The mode equation enters only through m̂, R and F. The same program with c = 1 treats the test field; this was not run to the end, since the test field is not part of (M′).
- 2.4.6 No second reader and no second program has checked the verifier.

## 3. The polar system in the same variables

Bondi gauge with a regular center, equations (a)–(e) of STEP4.md 6.2. F = r·(scalar perturbation), X = r·(traceless shear J). B, y, u, V are r times the lapse perturbation, r²U_r-type, shift, and mass-type variables. With 1.1 and the factor u^{−p₀} removed (β, n, q, m̂ from RT data; the factor r drops out):
- (3.1) sB′ = βB+n(sF′−βF); sy′ = −βy+2n(sF′−βF)−4βB−(1−L/2)(sX′−βX)+4βnF; su′ = (1+β)u+qy/2;
 sV′ = (1−β)V+(q/2)[(2+L)B+L(L−2)X/4]−2Lβu−(L/4)qy;
- (3.2) F_t = (1−s)F′+p₀F+Φ, s²Φ′ = −(q/4)(L+m̂)F+½[(2β−1)nV+n sV′+s n′V−βnV]+(L/2)βn u;
- (3.3) X_t = (1−s)X′+p₀X+Ψ, s²Ψ′ = −(q/4)m̂X+qB−2βu−(q/2)y.

3.4 *Rates (NUMERICAL, `polar.py`, 40 nodes; per unit of −log r_C).* All published values are reproduced by a code that shares neither the background data nor the coordinates with ROUTE_NEAR.md (it shares equations (a)–(e)).

| sector | l = 2 | l = 3 | l = 4 |
|---|---|---|---|
| polar | −0.0174, −0.747 | −0.4810, −0.975 | −0.8754, −1.254 |
| axial | −0.6732 | −0.9556 | – |
| test field (l = 1: −0.3713) | −0.6407 | −0.9297 | – |

3.5 **Polar l = 1 (NUMERICAL, `l1.py`).** Here X = 0, and the center is placed on a geodesic. With 40 and 50 nodes: 0.5000 (phase 0.867), then **−1.044 and −1.046 (phase 1)**, then values near −1.5 to −1.6 that are not converged. The pair at 0.5 is the shift of the central geodesic: geodesic deviation predicts exactly this rate and phase (ROUTE_NEAR 3.6.2). So it is gauge. The published value −0.09 was marked by its authors as noisy, with a scatter of 0.17 in κΔ, and in our two codes nothing appears between 0.5 and −1.04. **I take −1.046 as the physical rate and −0.09 as a numerical artifact.** I did not reproduce the artifact, so this last point is an inference.

## 4. Polar sector: the same method

4.1 *Construction.* E = ∫jᵀΩ(t,s)j ds with j = (F′,F″,F‴,X′,X″,X‴) and a 6×6 weight Ω. The equations (3.1) along the cone are linear ordinary differential equations in s for the ten quantities Y = (F,F′,F″,X,X′,X″,B,y,u,V) with inputs F‴, X‴. So a null form YᵀK(t,s)Y with a 10×10 matrix K treats the nonlocal terms exactly, and dE/dt < 0 becomes a pointwise 12×12 matrix inequality. The cross weight of F‴X‴ must vanish at s = 0, and K(t,0) is fixed by 34 linear equations up to 21 free numbers (`ptie.py`, exact rational algebra).
- 4.1.1 The verifier `pver.py` exists. Test with a random certificate: dE/dt computed directly agrees with its matrices to 6e−3, 6e−5, 4e−7 for 34, 44, 56 nodes (`check_polar.py`). Measured cost: about 0.02–0.03 s per box.

4.2 *Polar l = 3 (NUMERICAL).* Weights of degree 9 in s and 3 harmonics in σ (`p3b.npz.w.npz`) give margin 0.0064 at 12 sampled times (18 points in s). On a finer grid (32 points), between the samples, and on two σ cells of length 0.013, the best null form still has positive margin: 0.00014 to 0.0009 (`polar_cells.py`, 6 tests at 32 points). So a certificate probably exists, but its margins are 50 to 100 times smaller than in the axial sector. Null forms for the full circle were not computed. A first attempt with 48 cells and weaker weights failed at the first cell.

4.3 **First failing line for large l.** At a single time, with Ω and ∂_tΩ free (a necessary condition for this construction; `polar_scan.py`, one resolution):

| l | 3 | 4 | 6 | 10 | 20 |
|---|---|---|---|---|---|
| largest margin at σ = 0 | 0.037 | 0.0076 | −0.0004 | −0.0008 | −0.0011 |
| at σ = 2 | 0.055 | 0.010 | 0.0002 | −0.0008 | not run |

 So the construction in the variables (F,X) gives no uniform statement, and it probably ends near l = 5. A negative number here can also come from the scaling of the search, so this is not a proof of impossibility. *Reason (FORMAL):* the Bondi amplitude F contains a gauge part of size X/√L that is singular for rays almost tangent to the cone u = const, so the forcing of F by X is large and cancels only after integration along the cone.
- 4.3.1 The natural replacement of X is the perturbation of the Coulomb component of the curvature. In flat space Q = L(L−2)X/4−(L/2)u−V/2 satisfies Q_uv = −LQ/(4R²) exactly (`qflat.py`, rational arithmetic, L = 6 to 30). On solution 1 its obvious generalization does **not** satisfy an equation that is local in the ten quantities (`qlocal.py`, residual of order 1). **The first missing item is a pair of gauge-invariant polar variables on this background with a local second-order system whose coupling is bounded by lower-order terms.** With it, the method of Section 2.3 applies.

## 5. The hard cases

5.1 **Polar l = 2.** `resolvent.py`, norm ∫(F‴²+X‴²)ds, finite sections of degree 16, 22, 28 (NUMERICAL):

| | norm of the half-period map S | largest ‖(z−S)^{-1}‖ on \|z\| = 1 | leading moduli |
|---|---|---|---|
| l = 2 | 15.5 | 405 to 433 (median 17) | 0.970, 0.276 |
| l = 3 | 6.0 | 9 | 0.437, 0.186 |

- 5.1.1 So the period map must be enclosed with an operator error below about **2·10⁻³** for l = 2 and 10⁻¹ for l = 3. This is mild. The number asked for in IP 7.3 item 3 is now known (numerically).
- 5.1.2 The obstacle is not precision but the tail. In this norm S is not close to a finite matrix, because its essential spectral radius is bounded by about e^{−0.535K} = 0.40 only. One needs a splitting: finite part verified, contraction on the complement, small coupling. The local energy of Section 4 supplies the contraction on the complement if its derivative is ≤ −ε‖·‖²+C·(finitely many functionals)². This is a design; I did not implement it.
- 5.1.3 A weight that is local in s, as in Section 4, will not close l = 2: the true exponent is 1.6575 against the needed 1.6290, and for l = 3 the margin is already small although the true exponent is 2.41.
- 5.1.4 Zenodo 24845615 claims this sector under stated assumptions. It is one unrefereed source. The rule of several independent sources is **not** met.

5.2 **Polar l = 1.** No growing physical mode numerically. A proof must first divide out the gauge pair with rate 0.5. The method of Section 1.3 cannot be applied before that, because the pair grows. Not done.

## 6. State of all sectors and run plan

| sector | state | what is needed |
|---|---|---|
| axial l = 1 | gauge (literature) | – |
| **axial, all l ≥ 2** | **PROVED** | second reader, second program |
| polar l = 3 | numerical certificate, thin margins | (1) null forms on about 480 σ cells: about 10 s each (measured), 1–2 h; (2) verifier: 0.03 s per box (measured); with these margins I estimate 10⁶–10⁷ boxes, that is **10–80 processor hours**. The box count is a guess from the margin, not a measurement. Better weights would lower it strongly; each search step takes 2–6 min and 1.7 GB |
| polar l = 4 (and 5) | feasible at single times only | the same, not tried for a full period |
| polar l ≥ 5 or 6 | open | **new idea**: variables of 4.3.1 |
| polar l = 2 | open | splitting of 5.1.2. **No cost measured, so I give none** |
| polar l = 1 | open | gauge-free variables, then as l = 3 |
| l = 0 count | claimed by several unrefereed sources (INPUTS_YU.md) | – |

So it is **not** true that everything except a finite list of computations is closed. The polar sector for large l is the first blocking item.

## 7. Prior work (2026-12-30)

2 web searches, 5 Zenodo queries, 3 GitHub queries, 3 arXiv queries (the arXiv interface returned nothing, so they do not count). Physics Commons and Hexagon were not queried today; PRIOR_WORK_5.md 3 covers them. **I found no proof for the axial sector, for polar l ≥ 3, or uniform in l.** The sources remain: Martín-García–Gundlach gr-qc/9809059 (numerical, all sectors decay) and Zenodo 24845615 (polar l = 2, conditional). This is weak evidence of novelty.

## 8. Incident and limits
- 8.1 Two of my early search runs (a modeling layer, cvxpy) used far more memory than I had estimated. I stopped my process. The long run in `rigor/` had ended at 12:45 and is complete. Every search and verification program now has a watchdog (`guard.py`, 4 GB footprint, 2 GB free disk), and the certificates come from a direct model that needs 0.3 to 1.3 GB.
- 8.2 Not checked: the derivation of (a)–(e) again; the claim that axial l = 1 is gauge; Theorem 2 of IP, which is used for the regularity of eigenfunctions.

## 9. Files (`modes/`)
- Data: `pack.py` → `refAB.pkl`. Background: `base.py`, `polar.py`.
- Axial proof: `axcert.py` (search), `fixcells.py`, `tm.py`, `axver.py` (verifier), `ax2.npz`, `ax3.npz`, `*.ver.json`, `ax2_ver.log`, `ax3_ver.log`, `check_identity.py`. Reproduce: `../rigor/.venv/bin/python axver.py ax3.npz 160` (about 7 minutes; l = 2 about 2 minutes).
- Polar: `ptie.py`, `gsdp.py`, `pcert.py`, `pver.py`, `check_polar.py`, `polar_scan.py`, `qlocal.py`, `resolvent.py`, `l1.py`, `qflat.py`.
