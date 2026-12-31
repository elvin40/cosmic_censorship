# k-self-similar naked singularities: mode analysis for non-small k

Date: 2026-12-27. Labels: [R] read verbatim in the source, [D] derived or computed here, [U] unverified.
Numbers are floating-point evidence. They are not a proof.

## 1 Outcome

1. The positive control in the task has two parts. Part one passed: the detector reproduces the gauge modes and the published modes. Part two failed: the papers claim no growing mode at small k, and the detector finds one [D].
2. The mode is real, at sigma* = -1 + omega*, with omega* > 0. omega*/k^2 tends to 2 as k tends to 0 [D, numerical, plus the leading-order argument in 5.2].
3. The scan was gated on the control, so the scan was NOT run and there is no scan.csv. Section 7 has the command and the measured cost.
4. Section 5 gives a specific step in Singh-Zheng that looks wrong. If this is correct, their Theorems 3.1 and 3.2 and Zheng's Theorem 3.1 are false as stated for small k. This needs an independent expert check before anyone relies on it.

## 2 Sources

1. arXiv:2605.16095, Singh and Zheng, "... II: linearized stability", 2026-05-15. Main theorems: Theorem 3.1 (at threshold), Theorem 3.2 (above threshold). Theorem 1.2 is the rough version. [R]
2. arXiv:2605.16235, Zheng, "... I: main results". Theorem 1.3 (informal), Theorem 3.1 (precise). [R] The identifiers and theorem numbers in the task are correct.
3. The mode definition is in Section 5: (5.100), Definitions 5.30 and 5.33; the location of the resonance is Section 5.8. [R]
4. Neither paper prints the background ODE system. They cite Christodoulou 1994, which was not read. The system in 4.1 is derived from (2.3)-(2.7) and the self-similar ansatz [D].
5. Section 9 has the verbatim extracts.

## 3 Literature check

1. No mode scan over (0, 1/3) was found on arXiv, GitHub, or Zenodo. The search was by keyword. The INSPIRE citation lists returned unrelated papers and were not usable.
2. Brady, Choptuik, Gundlach, Neilsen, gr-qc/0207096 (https://arxiv.org/abs/gr-qc/0207096) computed modes at two isolated values [R]. Their 4 pi kappa^2 equals k^2 [D].
   - 4 pi kappa^2 = 1/3 (Christodoulou's closed-form solution): "we also searched for unstable modes of the CSS solution with 4 pi kappa^2 = 1/3, but found only the two gauge modes as expected."
   - 4 pi kappa^2 ~ 0.577: one physical unstable mode, lambda = 1.0654 +- 0.0005 (shooting), 1.055 +- 0.01 (matrix).
   - Both backgrounds are analytic at the light cone, so these results do not cover (0, 1/3), where the background has a t^(1/(1-k^2)) term.
3. Brady, gr-qc/9409035: background only; stability to non-homothetic perturbations is called "an open question" [R].
4. Li, arXiv:2508.07655: interior instability strictly below threshold [R, abstract]. Li-Li, arXiv:2609.15107: non-spherical, below threshold [R, abstract]. An-Wu, arXiv:2609.04723: instability of non-spherical approximately self-similar solutions [R, abstract].
5. Frolov, gr-qc/9704040: perturbations of the Roberts solution, a different background [U, title only].
6. GitHub marcoshernanz/critical-collapse (computer-assisted proof for the Choptuik solution) and nmoinvaz/choptuik-large-d (matter/CSS_STABILITY.md, complex-field CSS) treat other backgrounds [R, README level]. Zenodo 24355964 treats the vacuum case [R, abstract].

## 4 Method

1. Background [D]. t = -z, th = t d/dt, q = 1-k^2, kap = k^2/q, r = e^-s R, phi = Phi + k s, m = e^-s M, g = mu/(1-mu), N = q th R - R, P = k + q th Phi:
   - q th^2 R = th R (1 + g N/R)
   - q th^2 Phi = th Phi - (2 q th R th Phi + k th R)/R
   - g = -R P^2/N + q R (th Phi)^2/th R
   - Center t=1: R=0, Phi_x = k/(2q). Light cone t=0: R=1, Phi=0, Phi_z/R_z = 1/k, mu = k^2/(1+k^2).
2. Linear system [D]: linearization of the r, Psi, and v-mass equations, state (r, th r, W, th W, m), W = Psi. It equals the printed (5.2) to 1e-15.
   - Printed (5.3) needs two corrections: the coefficient of d_z r is -(... Psi_k (d_s r_k + 2 q z d_z r_k)/r_k^2 - k). The sign of k then agrees with the paper's own (5.8).
   - Printed (5.4) needs (1-mu) (d_s + q z d_z)phi_k * ringphi in the r-term, in place of (1-mu) ringphi. With these corrections the match is 1e-15. These look like typing errors.
3. Center: Taylor series in x = 1-t (50 terms), two regular solutions. Light cone: double series in t^i (t^kap)^j, two outgoing solutions with leading data (1,-k) and (0, 1+sigma/q). Matching at t = tm.
4. Mode function D(sigma) = det[center, outgoing] / ((sigma - V(tm)) (sigma - k^2)) on (r, th r, W, th W). D is holomorphic for Re sigma > max(-2q, -2+k^2). The zeros of D are the resonances of Definition 5.33.
   - The paper evaluates its determinant at z=-1. There a generic solution has a log term in r, because m(-1) is not 0. The estimates (5.12)-(5.13) do not show this 1/r_k^2 singularity [D]. Matching at an interior point avoids it.
5. Growth: background fields scale as e^-s, so Re sigma > -1 is growth relative to the background, at rate omega = sigma+1.
6. matrix_check.py: Legendre collocation of the (s,z) evolution in (r_z, W_z). It uses no light-cone series for the perturbation and does not use the u-constraint.
7. nonlinear_check.py: full nonlinear evolution. Polynomials do not resolve t^kap, so the constant residual of the exact background is subtracted. Without this the background drifts away (first attempt, discarded).

## 5 Positive control

1. Results [D]. Run `.venv/bin/python scan.py check`.

| Check | Result |
|---|---|
| Exact pure-gauge solution, any sigma, lies in the center-regular space | residual 1e-13 or less |
| u-constraint on all four solutions | 1e-9 (k^2=0.02) to 1e-14 |
| Outgoing series against ODE between tm and 0.6 tm | 1e-12 |
| Translation mode, matrix method | -1.0000004 at k^2=0.1 |
| k^2=1/3: background analytic (c=0) | c = 1e-10 size |
| k^2=1/3: only zero above -1 is sigma=-1/3=-k^2, and it is pure gauge | agrees with gr-qc/0207096 |
| Second analytic background | k^2 = 0.576132 (published "~0.577") |
| Unstable mode at k^2=0.577 | lambda = 1.06528 (published 1.0654 +- 0.0005) |
| Unstable mode at k^2=0.576132 | lambda = 1.06396, outside the published error bar; consistent with the published rounding of k^2 |
| Small k: no growing mode | FAILED, see table 2 |

| k^2 | sigma* (shooting) | omega*/k^2 | matrix, n=64 | zeros in box | non-gauge part |
|---|---|---|---|---|---|
| 0.01 | -0.979810107 | 2.0190 | -0.97973 | 1 | 0.96 |
| 0.02 | -0.959281395 | 2.0359 | -0.95915 | 1 | 0.92 |
| 0.05 | -0.896270201 | 2.0746 | -0.89607 | 1 | 0.81 |
| 0.1 | -0.789627701 | 2.1037 | -0.78949 | 1 | 0.67 |
| 0.2 | -0.583459642 | 2.0827 | -0.58344 | 1 | 0.44 |
| 0.3 | -0.393308011 | 2.0223 | -0.39331 | not counted | 0.14 |

   Box: -1 < Re sigma < 3, |Im sigma| < 10 (k^2=0.2: Re < 5, |Im| < 30), argument principle. sigma* is stable to 1e-10 for (N,tm) = (11,0.07), (14,0.1), (17,0.1) at k^2 = 0.1 and 0.2. "Non-gauge part" is the relative size after projection off the exact gauge solution at t=tm; it depends on tm and tends to 0 at k^2=1/3.
   A first version of the zero count gave 15 at k^2=0.2. The cause was phase aliasing on the contour. It is fixed.

2. Where the paper's argument appears to fail [D, by hand from printed formulas].
   - Proposition 5.38 says (0, ringr) at sigma=-1 is outgoing by Lemma 5.36, so W(-1)=0. Lemma 5.36 says an ingoing part always lowers the regularity.
   - At sigma=-1 the first ingoing exponent is -(sigma+k^2)/q = 1, an integer. So r_in = (-z)(1, 1/k)(...) is not singular at leading order, and the regularity test does not exclude it.
   - The paper's own expansion contradicts the claim. From (5.44), Psi_out has first component a~_1 (-z), with a~_1 = -2 k lambda_0 (1+k^2)(1+sigma/q)/(sigma-k^2). At sigma=-1 this is -2 k^3 lambda_0/q, which is not 0. But (0, ringr) has first component 0. So (0, ringr) is not a multiple of Psi_out; it contains r_in.
   - Lemma 5.35 (exactly one zero near -q) is consistent with these numbers. The one zero is not at -1. Using A~_1 = k^2 lambda_0 (sigma+k^2+2)/(q(sigma-k^2)), with lambda_0 -> 1, the second component at the center is about (1+sigma/q) - k^2. Its zero is sigma = -1 + 2k^2 + o(k^2). The error term is heuristic. The numbers give ratios 2.019, 2.036, 2.075.
   - Numerically D(-1) is not 0, and D changes sign between -1 and -1+4k^2.
   - The translation mode still has rate e^-s. It then has to come from a pole of the Green integrals at sigma=-1, not from W [U].
   - Theorem 4.1 is not contradicted: its rate -q+k^(1/8) is weaker than sigma*.
   - For the scalar wave equation of Singh 2024 this problem does not occur, because its only ingoing exponent at sigma=-1 is 1/q, not an integer [D].

3. Nonlinear runs [D]. Data: r unperturbed, Psi perturbed by eps*30(1+z)z^4, which is smooth, so it is above threshold. Measured rate of |2m/r - k^2/(1+k^2)| at v=0:

| k^2 | measured rate | omega* | eps>0 | eps<0 |
|---|---|---|---|---|
| 0.1 | 0.209-0.211 | 0.2104 | 2m/r reaches 0.88 in the last sample, then the code stops | 2m/r -> 0 |
| 0.2 | 0.416-0.417 | 0.4165 | 2m/r exceeds 1 | 2m/r -> 0 |
| 0.3 | 0.606-0.607 | 0.6067 | 2m/r exceeds 1 | 2m/r tends to a small value |

   Both n=32 and n=48 were run at k^2=0.2. The residual subtraction is justified near the background only, so the late stage is qualitative.

## 6 Where small k is used in the papers

1. Mode count: Lemmas 5.34, 5.35, Proposition 5.38 (Rouche with error O(k)). [R]
2. High frequency: Lemma 5.34 excludes |Im sigma| >= 1 by the same O(k) bound. [R]
3. Energy estimate, separately from the mode count: Theorem 4.1 through Propositions 4.12-4.15, closed at (4.84) with delta = k^(1/100), rho = k^(1/8), a = k^(1/4). It gives the a priori decay that puts the contour in Re sigma < 0. Proposition 4.16 uses it again to go from the axis to the full interior. [R]
4. Coefficient bounds: Proposition 2.1 (mu <= C k^2, and so on), Proposition 5.2 (0 <= V < O(k^2), needed to avoid sigma in the range of V), Proposition 5.3, Proposition 5.26. [R]
5. Zheng's nonlinear paper: small k also enters its own weighted energy estimates ("since k is sufficiently small", twice in the proof of the higher-order estimate), although the text says the restriction "comes from the linear analysis". [R]

## 7 Scan: not run

1. Command: `.venv/bin/python scan.py run 0.02 0.04 ... 0.32 0.33`. Results are appended to scan.csv per k; finished values are skipped.
2. Measured cost: 10.8 s CPU for one row (k^2=0.2, older zero count). 17 values need about 3 min CPU; 33 values need about 6 min. That row was a timing test and its CSV was deleted.
3. Disclosure: during debugging, before the control was assembled, a real-axis sign-change run was made at k^2 = 0.1, 0.2, 0.25, 0.3, 0.33, 0.4, 0.5 (no result), 0.577. Linear interpolation gave a zero in (-1,0) at -0.793, -0.586, -0.49, -0.398, -0.343 for the five values below 1/3. These are not scan results.

## 8 Not verified

1. No mode result between the listed k^2 values, no lower bound on k, and no interval arithmetic.
2. The analytic argument in 5.2 is not a proof. The O(k) remainder terms were not bounded.
3. The effect on Zheng's nonlinear theorem is inferred from the linear mode and three nonlinear runs. The nonlinear proof was not checked line by line.
4. Equivalence of the numerical class (polynomials in z, C^2 outgoing solutions) with the exact localized Hoelder class was argued, not proved.
5. Zeros outside the listed boxes. No large-|sigma| bound was made.
6. Christodoulou 1994 and Singh arXiv:2402.00062 were not read. The authors were not contacted, and no erratum search beyond arXiv v1 was made.

## 9 Verbatim extracts

### 9.1 Singh-Zheng 2.2: background, Proposition 2.1

The coordinate system in the original construction of the $k$ -self-similar spacetime in Christodoulou (1994) was under the so-called Bondi coordinates. In this section, we give a quick review of these spacetimes under the global double-null coordinates. For a more detailed review, we refer to Section 2.2 in the companion paper Zheng () or Appendix B of Singh (2024a).
First, we recall the scaling and translation symmetries of the Einstein-scalar field equations. Under the spherical double-null coordinates $(\hat{u},\hat{v},\theta,\varphi)$
$g=-\frac{1}{2}\Omega^{2}d\hat{u}\otimes d\hat{v}-\frac{1}{2}\Omega^{2}d\hat{v}\otimes d\hat{u}+r^{2}d\sigma^{2},$
if $(r,\Omega^{2},\phi)$ is a solution, then $(r_{a},\Omega_{a}^{2},\phi_{a,b})$
$r_{a}(\hat{u},\hat{v}):=ar\left(\frac{\hat{u}}{a},\frac{\hat{v}}{a}\right),\quad\Omega_{a}^{2}(u,v):=\Omega^{2}\left(\frac{\hat{u}}{a},\frac{\hat{v}}{a}\right),\quad\phi_{a,b}(\hat{u},\hat{v}):=\phi\left(\frac{\hat{u}}{a},\frac{\hat{v}}{a}\right)+b$
is also a solution. Taking $b=-k\log a$ and assuming the solution spacetime $(\mathcal{M},g,\phi)$ is invariant under scaling and translation
$r(\hat{u},\hat{v})=ar\left(\frac{\hat{u}}{a},\frac{\hat{v}}{a}\right),\quad\Omega^{2}(\hat{u},\hat{v})=\Omega^{2}\left(\frac{\hat{u}}{a},\frac{\hat{v}}{a}\right),\quad\phi(\hat{u},\hat{v})=\phi\left(\frac{\hat{u}}{a},\frac{\hat{v}}{a}\right)+k\log a,$
then the resulting solution $\left(r,\Omega^{2},\phi\right)$ to (2.1)-(2.2), known as the $k$ -self-similar solution, takes the form of
(2.13)
$r\left(\hat{u},\hat{v}\right)=\left(-\hat{u}\right)\mathring{r}\left(\hat{z}\right),\quad\Omega^{2}\left(\hat{u},\hat{v}\right)=\mathring{\Omega}^{2}\left(\hat{z}\right),\quad\phi(\hat{u},\hat{v})=\mathring{\phi}\left(\hat{z}\right)-k\log(-\hat{u}),$
where $\hat{z}$ is called the self-similar coordinate, defined as
$\hat{z}:=-\frac{\hat{v}}{\hat{u}}.$
Christodoulou’s original construction of the $k$ -self-similar naked singularity took advantage of the $k$ -self-similarity (2.13), under which the Einstein-scalar field equations can be reduced to a system of ODEs. Immediately from the form (2.13), one can show that the curvature blows up at $(\hat{u},\hat{v})$ . Therefore, the point $(0,0)$ corresponds to the naked singularity $\mathcal{O}$ . We can further fix the gauge choice of the center $\Gamma$ to be $\Gamma=\{\hat{z}=-1\}$ . Then the interior region $\mathcal{Q}^{(in)}$ of the naked singularity spacetime will be $\{-1\leq\hat{z}\leq 0\}$ , while the exterior region $\mathcal{Q}^{(ex)}$ becomes $\{\hat{z}\geq 0\}$ .
However, the ODE analysis in the original paper by Christodoulou Christodoulou (1994) was carried out in Bondi coordinates. For double-null coordinates $(\hat{u},\hat{v})$ , the analogous ODE analysis will show that under the $k$ -self-similar assumption (2.13), $(\hat{u},\hat{v})$ will no longer be a global double-null coordinate system. More precisely, one can show that $\mathring{\Omega}^{2}(\hat{z})$ , $\frac{d\mathring{\phi}(\hat{z})}{d\hat{z}}$ , and $\frac{d\mathring{r}}{d\hat{z}}(\hat{z})$ will blow up at the rate $|\hat{z}|^{-k^{2}}$ as $\hat{z}\rightarrow 0$ . Therefore, to work under a global double-null gauge and extend spacetime beyond the cone $\hat{z}=0$ , we introduce the following renormalized double-null coordinates
$u=\hat{u},\quad(-v)=(-\hat{v})^{q_{k}},\quad(-z)=(-\hat{z})^{q_{k}},$
where $q_{k}:=1-k^{2}$ , which will be frequently used later. Let $p_{k}:=\frac{1}{q_{k}}$ . The constant- $u$ hypersurface is called the outgoing cone and is denoted as $\Sigma_{const}$ , while the constant- $v$ hypersurface is called the ingoing cone and is denoted as $\underline{\Sigma}_{const}$ . The ingoing cone emanating from the naked singularity will play an important role in the later analysis. We refer to this cone as singular horizon. Although Christodoulou’s original construction of those naked singularity spacetimes does not proceed via solving an initial value problem for the Einstein-scalar field equations, one can nevertheless view the $k$ -self-similar naked singularity spacetime as arising from some initial data prescribed on the outgoing null cone $\Sigma_{-1}$ .
We collect the quantitative properties of the interior of the $k$ -self-similar naked singularity spacetime in Christodoulou (1994) under the double-null coordinates $(u,v)$ in the following proposition:
Proposition 2.1 (Christodoulou (1994); Singh (2024a); Zheng ()).
Assume that the spacetime solution $(\mathcal{M}_{k},g_{k},\phi_{k})$ is a $k$ -self-similar solution to the spherically symmetric Einstein-scalar field equation (2.1)–(2.2). Then $(r_{k},\Omega^{2}_{k},\phi_{k},m_{k},\mu_{k})$ takes the form of
$r_{k}=(-u)\mathring{r}(z),\quad\Omega^{2}=(-u)^{k^{2}}\mathring{\Omega}^{2}(z),\quad\phi_{k}=\mathring{\phi}(z)-k\log(-u),\quad m_{k}=(-u)\mathring{m}(z),\quad\mu_{k}=\mathring{\mu}(z).$
Let $\nu_{k}=\partial_{u}r_{k}$ and $\lambda_{k}=\partial_{v}r_{k}$ . Then we have
$\nu_{k}=\mathring{\nu}(z)=-\mathring{r}(z)+q_{k}z\frac{d\mathring{r}}{dz},\quad\lambda_{k}=(-u)^{k^{2}}\mathring{\lambda}(z)=(-u)^{k^{2}}\frac{d\mathring{r}}{dz}.$
Moreover, we can fix the gauge freedom of $(r_{k},\phi_{k},m_{k})$ to be $r(u,0)=(-u)$ and $\phi_{k}(u,0)=-k\log(-u)$ . In the interior region $\mathcal{Q}^{(in)}$ of the $k$ -self-similar naked singularity spacetime, we have the following properties on the regularity and quantitative estimates of $(r_{k},\Omega_{k}^{2},\phi_{k},m_{k},\mu_{k})$ :
(1)
The spacetime $\left(\mathcal{M}_{k},g_{k},\phi_{k}\right)$ is smooth in the region
$\{-1\leq u<0,v<0\}.$
In other words, the $k$ -self-similar spacetime is smooth away from the singular horizon.
(2)
The low regularity nature of the spacetime only arises at the singular horizon $\{v=0\}$ . In the interior region $\{-1\leq u<0,\ -1\leq z\leq 0\}$ , we have
$\mathring{m},\ \mathring{\Omega},\ \mathring{\phi}\in C^{1,p_{k}k^{2}}\left([-1,0]\right),\quad\mathring{r}\in C^{2,p_{k}k^{2}}([-1,0]),$
with the estimates
$\left||z|^{j-1-p_{k}k^{2}}\partial_{z}^{j+1}\mathring{r}\right|+\left||z|^{j-1-p_{k}k^{2}}\partial_{z}^{j}\mathring{\Omega}\right|+\left||z|^{j-1-p_{k}k^{2}}\partial_{z}^{j}\mathring{m}\right|+\left||z|^{j-1-p_{k}k^{2}}\partial_{z}^{j}\mathring{\phi}\right|\lesssim_{k}1,\quad j\geq 2.$
Moreover, the finite regularity for the scalar field $\mathring{\phi}$ is sharp in the sense that
$\frac{d\mathring{\phi}}{dz}\sim\frac{1}{k},\quad\frac{d^{2}\mathring{\phi}}{dz^{2}}\sim|z|^{-1+p_{k}k^{2}},\quad z\rightarrow 0.$
(3)
In the region $\mathcal{Q}^{(in)}$ , we have the following estimates on the geometric quantities:
$\mathring{r}(-1)=0,\quad\mathring{r}\approx 1-\left|z\right|,\quad(-\nu_{k})\approx 1.\quad\lambda_{k}\approx(-u)^{k^{2}},$
$\Omega_{k}^{2}\approx(-u)^{k^{2}},\quad 0<\frac{\mathring{m}}{\mathring{r}^{3}}\lesssim k^{2},\quad 0<\frac{\mathring{\mu}}{\mathring{r}^{2}}\lesssim k^{2}.$
(4)
In the region $\mathcal{Q}^{(in)}$ , we have the following estimates on the quantities related to the scalar field:
$\mathring{\phi}^{\prime}(z=0)=\frac{C}{k},\quad\left\|\mathring{\phi}^{\prime}\right\|_{L^{\infty}([-1,-\frac{1}{2}])}\lesssim k^{2},\quad\left\||z|^{\epsilon}\mathring{\phi}^{\prime}\right\|_{L^{\infty}([-1,0])}\lesssim\frac{k}{\epsilon},\quad k\ll\epsilon<1.$
(4)
As a consequence of Property $(4)$ and our gauge choice of $\phi_{k}$ , we have
$\left|\mathring{\phi}\right|\lesssim\frac{k}{\epsilon}\left|z\right|^{1-\epsilon}.$
(5)
For the higher order derivatives, we have
$|z|^{1+\epsilon}\left|\mathring{\phi}^{\prime\prime}\right|\lesssim\frac{k^{2}}{\epsilon},\quad|z|^{\epsilon}\left|\frac{d^{2}\mathring{r}}{dz^{2}}\right|+|z|^{1+\epsilon}\left|\frac{d^{3}\mathring{r}}{dz^{3}}\right|\lesssim\frac{k^{2}}{\epsilon^{2}},$
$\left|z\right|^{\epsilon}\left|\frac{\partial_{z}\mathring{\mu}}{(1+z)}\right|+|z|^{1+\epsilon}\left|\partial_{z}^{2}\mathring{\mu}\right|\lesssim\frac{k^{2}}{\epsilon^{2}},\quad|z|^{\epsilon}\left|\frac{\partial_{z}\mathring{m}}{(z+1)^{2}}\right|+|z|^{1+\epsilon}\left|\frac{\partial_{z}^{2}\mathring{m}}{z+1}\right|\lesssim\frac{k^{2}}{\epsilon^{2}}.$

### 9.2 Singh-Zheng 2.3-2.4: coordinates and linearized system (2.14)-(2.29)

2.3 Self-similar coordinates
We use the same self-similar coordinates $(s,z)$ as in Zheng ()
(2.14)
$s:=-\log(-u),\quad z=\frac{v}{(-u)^{q_{k}}}.$
In these coordinates, the center $\Gamma$ in the quotient spacetime $\mathcal{Q}$ corresponds to the curve $\{z=-1\}$ , the singular horizon $\mathcal{H}$ corresponds to $\{z=0\}$ , and the interior region $\mathcal{Q}^{(in)}$ corresponds to $\{-1\leq z\leq 0\}$ . Moreover, we have the following relations
(2.15)
$\partial_{u}=e^{s}\partial_{s}+q_{k}ze^{s}\partial_{z},\quad\partial_{v}=e^{q_{k}s}\partial_{z},$
(2.16)
$\partial_{s}=(-u)\partial_{u}+q_{k}(-v)\partial_{v},\quad\partial_{z}=(-u)^{q_{k}}\partial_{v}.$
2.4 Deriving the linearized system for the interior region
In this section, we derive the linearized system on the interior of the $k$ -self-similar background $(r_{k},\phi_{k},m_{k})$ . For a technical reason arising in the later analysis of the scattering theory—namely, the need for the coefficients in the linearized system under self-similar coordinates $(s,z)$ to be independent of $s$ , we introduce the following renormalized quantity. Let
(2.17)
$\Psi=r\phi+k\log(-u)r.$
Then we can write down the equations for $(\Psi,r,m)$ :
(2.18)
$\partial_{u}\partial_{v}r-\frac{\mu}{1-\mu}\frac{\partial_{u}r\partial_{v}r}{r}$
$=0,$
(2.19)
$\partial_{u}\partial_{v}\Psi+\frac{k}{(-u)}\partial_{v}r-\frac{\partial_{u}\partial_{v}r}{r}\Psi$
$=0,$
(2.20)
$\partial_{u}m+\frac{r}{\partial_{u}r}(\partial_{u}\phi)^{2}m$
$=\frac{1}{2}\frac{r^{2}}{\partial_{u}r}(\partial_{u}\phi)^{2},$
(2.21)
$\partial_{v}m+\frac{r}{\partial_{v}r}(\partial_{v}\phi)^{2}m$
$=\frac{1}{2}\frac{r^{2}}{\partial_{v}r}(\partial_{v}\phi)^{2}.$
We keep $\phi$ in the transport equations for $m$ under the new formulation $(r,\Psi,m)$ to reduce the algebraic complexity in the later study. We can schematically write the above Einstein-scalar field equations as $\mathcal{F}(r,\Psi,m)=0$ . Then the $k$ -self-similar spacetime $(r_{k},\Psi_{k},m_{k})$ is the kernel of the nonlinear operator $\mathcal{F}$ . Let
$r=r_{k}+r_{p},\quad\Psi=\Psi_{k}+\Psi_{p},\quad m=m_{k}+m_{p}.$
Then we have
$0=\mathcal{F}(r_{k}+r_{p},\Psi_{k}+\Psi_{p},m_{k}+m_{p})-\mathcal{F}(r_{k},\Psi_{k},m_{k}).$
Taylor expanding the above expression and taking out the first-order terms of $(r_{p},\Psi_{p},m_{p})$ , we can derive the following linearized operator.
(2.22)
$\partial_{u}\partial_{v}r_{p}-\frac{\mu_{k}}{1-\mu_{k}}\frac{\partial_{u}r_{k}}{r_{k}}\partial_{v}r_{p}-\frac{\mu_{k}}{1-\mu_{k}}\frac{\partial_{v}r_{k}}{r_{k}}\partial_{u}r_{p}+\frac{\mu_{k}(2-\mu_{k})}{(1-\mu_{k})^{2}}\frac{\partial_{u}r_{k}\partial_{v}r_{k}}{r_{k}^{2}}r_{p}=\frac{2\partial_{u}r_{k}\partial_{v}r_{k}}{(1-\mu_{k})^{2}r_{k}^{2}}m_{p},$
$\partial_{u}\partial_{v}\Psi_{p}-\frac{\mu_{k}}{1-\mu_{k}}\frac{\partial_{u}r_{k}\partial_{v}r_{k}}{r_{k}^{2}}\Psi_{p}-\left(\frac{1}{r_{k}^{2}}\frac{\mu_{k}}{1-\mu_{k}}\Psi_{k}\partial_{u}r_{k}+\frac{k}{(-u)}\right)\partial_{v}r_{p}-\frac{1}{r_{k}^{2}}\frac{\mu_{k}}{1-\mu_{k}}\Psi_{k}\partial_{v}r_{k}\partial_{u}r_{p}$
(2.23)
$=-\frac{\mu_{k}(3-2\mu_{k})}{r_{k}^{3}(1-\mu_{k})^{2}}\Psi_{k}\partial_{u}r_{k}\partial_{v}r_{k}r_{p}+\frac{2}{r_{k}^{3}}\frac{\Psi_{k}\partial_{u}r_{k}\partial_{v}r_{k}}{(1-\mu_{k})^{2}}m_{p},$
$\partial_{u}m_{p}+\frac{r_{k}}{\partial_{u}r_{k}}(\partial_{u}\phi_{k})^{2}m_{p}-(1-\mu_{k})\frac{r_{k}}{\partial_{u}r_{k}}\partial_{u}\phi_{k}\partial_{u}\Psi_{p}+(1-\mu_{k})\partial_{u}\phi_{k}\Psi_{p}$
$=-\left(\frac{1}{2}\left(\frac{r_{k}}{\partial_{u}r_{k}}\right)^{2}(\partial_{u}\phi_{k})^{2}+\frac{r_{k}}{\partial_{u}r_{k}}\partial_{u}\phi_{k}\left(\phi_{k}+k\log(-u)\right)\right)(1-\mu_{k})\partial_{u}r_{p}$
(2.24)
$\hskip 11.38092pt+\left(\frac{1}{2}\frac{r_{k}}{\partial_{u}r_{k}}(\partial_{u}\phi_{k})^{2}\mu_{k}+(1-\mu_{k})\partial_{u}\phi_{k}\left(\phi_{k}+k\log(-u)\right)+\frac{k}{(-u)}(1-\mu_{k})\frac{r_{k}}{\partial_{u}r_{k}}\partial_{u}\phi_{k}\right)r_{p},$
$\partial_{v}m_{p}+\frac{r_{k}}{\partial_{v}r_{k}}(\partial_{v}\phi_{k})^{2}m_{p}-(1-\mu_{k})\frac{r_{k}}{\partial_{v}r_{k}}\partial_{v}\phi_{k}\partial_{v}\Psi_{p}+(1-\mu_{k})\partial_{v}\phi_{k}\Psi_{p}$
$=-\left(\frac{1}{2}\left(\frac{r_{k}}{\partial_{v}r_{k}}\right)^{2}(\partial_{v}\phi_{k})^{2}+\frac{r_{k}}{\partial_{v}r_{k}}\partial_{v}\phi_{k}\left(\phi_{k}+k\log(-u)\right)\right)(1-\mu_{k})\partial_{v}r_{p}$
(2.25)
$\hskip 11.38092pt+\left(\frac{1}{2}\frac{r_{k}}{\partial_{v}r_{k}}(\partial_{v}\phi_{k})^{2}\mu_{k}+(1-\mu_{k})\partial_{v}\phi_{k}\left(\phi_{k}+k\log(-u)\right)\right)r_{p}.$
Since we will work with the self-similar coordinates later, we derive the corresponding equations.
$\partial_{s}\partial_{z}r_{p}+q_{k}z\partial_{z}^{2}r_{p}+\left(q_{k}-\frac{\mu_{k}}{1-\mu_{k}}\frac{\partial_{s}r_{k}+2q_{k}z\partial_{z}r_{k}}{r_{k}}\right)\partial_{z}r_{p}-\frac{\mu_{k}}{1-\mu_{k}}\frac{\partial_{z}r_{k}}{r_{k}}\partial_{s}r_{p}$
(2.26)
$=-\frac{\mu_{k}(2-\mu_{k})}{(1-\mu_{k})^{2}}\frac{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{2}}r_{p}+\frac{2}{(1-\mu_{k})^{2}}\frac{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{2}}m_{p},$
$\partial_{s}\partial_{z}\Psi_{p}+q_{k}z\partial_{z}^{2}\Psi_{p}+q_{k}\partial_{z}\Psi_{p}-\frac{\mu_{k}}{1-\mu_{k}}\frac{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{2}}\Psi_{p}$
$=\frac{1}{r_{k}^{2}}\frac{\mu_{k}}{1-\mu_{k}}\Psi_{k}\partial_{z}r_{k}\partial_{s}r_{p}+\left(\frac{1}{r_{k}^{2}}\frac{\mu_{k}}{1-\mu_{k}}\Psi_{k}(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})+k\right)\partial_{z}r_{p}$
(2.27)
$\hskip 11.38092pt-\left(\frac{\mu_{k}(3-2\mu_{k})}{r_{k}^{3}(1-\mu_{k})^{2}}\Psi_{k}(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}\right)r_{p}+\frac{2\Psi_{k}(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{3}(1-\mu_{k})^{2}}m_{p},$
$(\partial_{s}+q_{k}z\partial_{z})m_{p}+\frac{r_{k}\left((\partial_{s}+q_{k}z\partial_{z})\phi_{k}\right)^{2}}{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})}m_{p}$
$=(1-\mu_{k})\frac{r_{k}(\partial_{s}+q_{k}z\partial_{z})\phi_{k}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}(\partial_{s}+q_{k}z\partial_{z})\Psi_{p}-(1-\mu_{k})(\partial_{s}+q_{k}z\partial_{z})\phi_{k}\Psi_{p}$
$\quad-(1-\mu_{k})\left(\frac{1}{2}\left(\frac{r_{k}(\partial_{s}+q_{k}z\partial_{z})\phi_{k}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}\right)^{2}+\frac{r_{k}(\partial_{s}+q_{k}z\partial_{z})\phi_{k}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}(\phi_{k}-ks)\right)(\partial_{s}+q_{k}z\partial_{z})r_{p}$
(2.28)
$\quad+\left(\frac{r_{k}((\partial_{s}+q_{k}z\partial_{z})\phi_{k})^{2}}{2(\partial_{s}+q_{k}z\partial_{z})r_{k}}\mu_{k}+(1-\mu_{k})(\phi_{k}-ks)+(1-\mu_{k})\frac{kr_{k}(\partial_{s}+q_{k}z\partial_{z})\phi_{k}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}\right)r_{p},$
$\partial_{z}m_{p}+\frac{r_{k}}{\partial_{z}r_{k}}(\partial_{z}\phi_{k})^{2}m_{p}-(1-\mu_{k})\frac{r_{k}}{\partial_{z}r_{k}}\partial_{z}\phi_{k}\partial_{z}\Psi_{p}+(1-\mu_{k})\partial_{z}\phi_{k}\Psi_{p}$
$=$
$-\left(\frac{1}{2}\left(\frac{r_{k}}{\partial_{z}r_{k}}\right)^{2}(\partial_{z}\phi_{k})^{2}+\frac{r_{k}}{\partial_{z}r_{k}}\partial_{z}\phi_{k}(\phi_{k}-ks)\right)(1-\mu_{k})\partial_{z}r_{p}$
(2.29)
$+\left(\frac{1}{2}\frac{r_{k}}{\partial_{z}r_{k}}(\partial_{z}\phi_{k})^{2}\mu_{k}+(1-\mu_{k})\partial_{z}\phi_{k}(\phi_{k}-ks)\right)r_{p}.$
To simplify the notation, we abbreviate equations (2.26)-(2.29) as a linear operator:
$\mathcal{P}(r_{p},\Psi_{p},m_{p})=0.$
Using the local well-posedness result established in Christodoulou (1993), one can deduce that the linearized Einstein-scalar field equations are also well-posed. In view of the transport equations of $m_{p}$ , we can express $m_{p}$ as a non-local operator of $r_{p}$ and $\Psi_{p}$ , integrating from the center in the $z$ -direction. Therefore, the free initial data for the linearized equations is
$r_{p}|_{\Sigma_{-1}}=r_{p}^{0},\quad\Psi_{p}|_{\Sigma_{-1}}=\Psi_{p}^{0}.$

### 9.3 Singh-Zheng 2.5: function spaces and data

2.5 Function spaces
We now recall the localized Hölder-type spaces used to measure the interior perturbations.
Definition 2.2.
Let $\alpha\in(1,2)$ , $\gamma\in(-\frac{1}{2},\frac{1}{2})$ , and $I:=[-1,0]$ . We can define
(2.30)
$\mathcal{C}^{\alpha,\delta}_{N}(I):$
$=\left\{f(z):I\rightarrow\mathbb{R}|f\in C_{z}^{N}(I\backslash\{0\})\cap C_{z}^{1}(I),\ |z|^{j-\alpha}\frac{d^{j}f}{dz^{j}}\in C_{z}^{0,\delta},\ 2\leq j\leq N\right\},$
(2.31)
$ H^{\gamma}_{N}(I):$
$=\left\{f(z):I\rightarrow\mathbb{R}|f\in C_{z}^{N}(I\backslash\{0\})\cap W_{z}^{1,2}(I),\ (-z)^{j-2+\gamma}\frac{d^{j}f}{dz^{j}}\in L^{2}(I),\ 2\leq j\leq N\right\},$
associated with the norms
(2.32)
$\|f\|_{\mathcal{C}_{N}^{\alpha,\delta}}:$
$=\sum_{j=0}^{1}\left\|\frac{d^{j}f}{dz^{j}}\right\|_{L^{\infty}(I)}+\sum_{j=2}^{N}\left\||z|^{j-\alpha}\frac{d^{j}f}{dz^{j}}\right\|_{C^{0,\delta}_{z}(I)},$
(2.33)
$\left\|f\right\|_{H^{\gamma}_{N}}:$
$=\sum_{j=0}^{1}\left\|\frac{d^{j}f}{dz^{j}}\right\|_{L^{2}(I)}+\sum_{j=2}^{N}\left\||z|^{j-2+\gamma}\frac{d^{j}f}{dz^{j}}\right\|_{L^{2}(I)},$
where $\|\cdot\|_{C_{z}^{0,\delta}}$ means the standard Hölder norm. When $\delta=0$ , $C_{z}^{0,0}$ will be reduced to the standard continuous function space. We simplify the notation $\mathcal{C}_{N}^{\alpha,0}$ to be $\mathcal{C}_{N}^{\alpha}$ .
Finally, we define the function space
(2.34)
$H_{N,a}^{\gamma}=\left\{f:\mathbb{R}_{+}\times I\rightarrow\mathbb{R}|f(s,\cdot)\in H_{N}^{\gamma}(I),\ \sup_{s\geq 0}e^{(1+a)s}\left\|f(s,\cdot)\right\|_{H_{N}^{\gamma}}<\infty\right\}.$
associated with the norm
(2.35)
$\left\|f\right\|_{H_{N,a}^{\gamma}}=\sup_{s\geq 0}e^{(1+a)s}\left\|f(s,\cdot)\right\|_{H_{N}^{\gamma}}.$
Remark 2.3.
The function spaces introduced above will be used to manifest the regularity aspect of the initial data. For instance, by Proposition 2.1, the interior initial data $(r_{k},\Psi_{k},m_{k})|_{\Sigma_{-1}^{(in)}}$ of the $k$ -self-similar naked singularity spacetime constructed by Christodoulou Christodoulou (1994) belongs to the function space $\mathcal{C}_{\infty}^{2-}\times\mathcal{C}_{\infty}^{p_{k},\delta}(I)\times\mathcal{C}_{\infty}^{p_{k},\delta}(I)$ for all $\delta\in(0,1-O(k))$ . The function spaces with $\alpha>p_{k}$ are considered to be of high regularity in the paper.

### 9.4 Singh-Zheng 3.1: Theorems 3.1 and 3.2

3.1 Linearized result for the interior region
For the linearized Einstein-scalar field equations introduced in Section 2.4 with initial data $(r_{p},\phi_{p})|_{\Sigma_{-1}^{(in)}}=(r_{p}^{0},\phi_{p}^{0})$ , we can prove the following theorem.
Theorem 3.1 (Linear stability for perturbations at the threshold).
Fix $k^{2}$ to be a sufficiently small non-zero number. Let $\delta_{0}\in(0,1)$ be any value such that $\phi_{k}|_{\Sigma_{-1}^{(in)}}\in\mathcal{C}_{N}^{p_{k},\delta_{0}}$ . Then for any $\delta\in(0,\delta_{0}]$ , $\beta\in(p_{k}+\frac{1}{4},2)$ , and $N\geq 5$ , let $(r_{p},\phi_{p},m_{p})$ be the solution to the spherically symmetric Einstein-scalar field equations linearized around the $k$ -self-similar naked singularity interior with the initial data $(r_{p},\phi_{p})|_{\Sigma_{-1}^{(in)}}=(r_{p}^{0},\phi_{p}^{0})\in\mathcal{C}_{N}^{\beta}\times\mathcal{C}_{N}^{p_{k},\delta}$ . According to Lemma 2.4, we further assume that
$\phi_{p}^{0}=c_{0}\phi_{k}|_{\Sigma_{-1}^{(in)}}+\phi_{1}=c_{0}\mathring{\phi}+\phi_{1},$
with $\phi_{1}\in\bar{\mathcal{C}}_{N}^{p_{k}+\delta^{\prime}}$ for any $\delta^{\prime}\in(0,\min\{\beta-\frac{1}{4}-p_{k},\delta\})$ . Then there exist constants $c_{\infty}$ depending on the initial data and $C$ depending on $k$ , such that for any $\alpha^{\prime}\in(p_{k},\min\{\frac{3}{2},p_{k}+\delta^{\prime}\})$ , the solution $(r_{p},\phi_{p},m_{p})$ satisfies the following bounds:
(3.1)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(\phi_{p}-c_{\infty})\right|$
$\leq C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\phi_{p}^{0}\right\|_{\mathcal{C}_{N}^{p_{k},\delta}}\right)(-u)^{\alpha^{\prime}q_{k}-1-i-q_{k}j},$
(3.2)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(r_{p}-c_{0}r_{k})\right|$
$\leq C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\phi_{p}^{0}\right\|_{\mathcal{C}_{N}^{p_{k},\delta}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
(3.3)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(m_{p}-c_{0}m_{k})\right|$
$\leq C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\phi_{p}^{0}\right\|_{\mathcal{C}_{N}^{p_{k},\delta}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j}.$
Moreover, for any fixed $k$ , we have the following estimate on the constant $c_{\infty}$ in terms of the initial data
(3.4)
$|c_{\infty}|\lesssim_{k}\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\phi_{p}^{0}\right\|_{\mathcal{C}_{N}^{p_{k},\delta}}.$
The proof of the above theorem heavily relies on the following theorem, proving the linearized stability result for perturbations above the threshold.
Theorem 3.2 (Linear stability for perturbations above the threshold).
For $k\neq 0$ sufficiently small, any $\alpha\in(p_{k},\frac{3}{2})$ , and $\beta\in(\alpha+\frac{1}{4},2)$ , let $(r_{p},\phi_{p},m_{p})$ be the solution to the spherically symmetric Einstein-scalar field equations linearized around the $k$ -self-similar naked singularity interior with the initial data $(r_{p},\phi_{p})|_{\Sigma_{-1}^{(in)}}=(r_{p}^{0},\phi_{p}^{0})\in\mathcal{C}_{N}^{\beta}\times\mathcal{C}_{N}^{\alpha}$ for $N\geq 5$ . Then there exist constants $c_{\infty}$ depending on the initial data and $C$ depending on $k$ , such that for any $\alpha^{\prime}\in(p_{k},\alpha)$ , the solution $(r_{p},\phi_{p},m_{p})$ satisfies the following bounds:
(3.5)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(\phi_{p}-c_{\infty})\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\phi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-1-i-q_{k}j},$
(3.6)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}r_{p}\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\phi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
(3.7)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}m_{p}\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\phi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j}.$
Moreover, for any fixed $k$ , we have the following estimate on the constant $c_{\infty}$ in terms of the initial data:
(3.8)
$|c_{\infty}|\lesssim_{k}\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\phi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}.$
We will prove these two theorems in Section 6.

### 9.5 Singh-Zheng 3.4.3: possible extra resonances

Non-trivial coupling between the geometry and the scalar field
In the a priori energy estimates, the difficulties do not arise from the number of equations. That is, although we deal with two wave equations, once we understand how to do the energy estimate for the wave equation for $r_{p}$ , the corresponding energy estimate for $\Psi_{p}$ will follow similarly. Surprisingly, in the analysis of the scattering resonance, the presence of coupled multiple equations introduces additional challenges. Similar to the analysis in Section 3.3, the trivial solution arising from the translation symmetry to the linearized Einstein-scalar field equations $(r_{p},\Psi_{p},m_{p})=(0,r_{k},0)$ will give scattering resonance at $\sigma=-1$ . To exclude other scattering resonances, heuristically, in the construction of the outgoing solution to (3.17), the renormalization factor $1+\frac{\sigma}{q_{k}}$ in the recurrence relation (3.18) suggests that $\sigma=-1$ should be the only scattering resonance.
To illustrate the difference between one equation and a system of equations, we consider the following toy model equations:
(3.19)
$q_{k}z\frac{d^{2}f}{dz^{2}}+(1+\sigma)\frac{df}{dz}+\omega_{1}k^{2}f=0,\quad q_{k}z\frac{d^{2}g}{dz^{2}}+\left(q_{k}+\sigma\right)\frac{dg}{dz}+\omega_{2}k^{2}g=0.$
The coefficients in these equations are obtained from the linearized Einstein-scalar field equations after neglecting the coupling terms.
The corresponding Dirichlet solutions, should be a two-dimensional vector space with a basis $\{(f_{1},g_{1}),\ (f_{2},g_{2})\}$ , where $(f_{1},g_{1})$ and $(f_{2},g_{2})$ satisfy the boundary conditions
$(f_{1},f_{1}^{\prime},g_{1},g_{1}^{\prime})|_{z=-1}=(0,1,0,0),\quad(f_{2},f_{2}^{\prime},g_{2},g_{2}^{\prime})|_{z=-1}=(0,0,0,1),$
respectively. The corresponding outgoing solutions should also be a two-dimensional vector space with a basis $\{(f_{out,\sigma},0),(0,g_{out,\sigma})\}$ . The generalized notion of the scattering resonance should be the point of $\sigma$ where the determinant of the matrix
$\begin{bmatrix}f_{1}&f_{2}&f_{out,\sigma}&0\\
g_{1}&g_{2}&0&g_{out,\sigma}\\
f_{1}^{\prime}&f_{2}^{\prime}&f_{out,\sigma}^{\prime}&0\\
g_{1}^{\prime}&g_{2}^{\prime}&0&g_{out,\sigma}^{\prime}\end{bmatrix}$
is zero at $z=-1$ . Using the Dirichlet boundary conditions, this can be translated to
$f_{out,\sigma}g_{out,\sigma}(-1)=0.$
Since in the toy model equations, $f$ and $g$ decouple, using the recurrence relation to construct the corresponding outgoing solutions, renormalizing the leading order coefficients to avoid the presence of poles in the domain $\Re\sigma>-\frac{3}{2}$ , and taking $k$ to be sufficiently small, we can derive
$f_{out,\sigma}(0)\approx 1+\frac{\sigma+k^{2}}{q_{k}},\quad g_{out,\sigma}(0)\approx 1+\frac{\sigma}{q_{k}}.$
This will suggest that the equation for determining the scattering resonance $f_{out,\sigma}g_{out,\sigma}(0)=0$ is very likely to have two zero points in the domain $\Re\sigma>-\frac{3}{2}$ , resulting in the failure of the original argument in Singh (2024b).
Since the equations in the above toy model problem decouple, the preceding argument suggests that, when the equations are considered individually, each equation has only one scattering resonance in the region $\Re\sigma>-\frac{3}{2}$ . However, when the equations are considered as a system, the same argument suggests that there are essentially two scattering resonances, which may or may not be located at the same point; in the former case, this corresponds to a scattering resonance of multiplicity two. In the context of the linearized Einstein-scalar field equations, which are a system of coupled wave equations, the corresponding difficulty is expected to arise from the nontrivial coupling between the geometric quantity $r$ and the scalar field $\phi$ . On the one hand, if stability holds, one expects this system of wave equations to admit only one single scattering resonance from the translation symmetry of the Einstein-scalar field equations. On the other hand, the toy model suggests a possible additional instability mechanism arising from the interaction between the geometry and the scalar field, resulting in the presence of multiple scattering resonances.

### 9.6 Singh-Zheng Theorem 4.1 and Remark 4.3

Theorem 4.1 (Non-sharp decay estimate).
Let $(r_{p},\Psi_{p},m_{p})$ be the solution to the linearized equations $\mathcal{P}(r_{p},\Psi_{p},m_{p})=0$ with the initial data $(r_{p},\Psi_{p})|_{\Sigma_{-1}^{(in)}}=(r_{p}^{0},\Psi_{p}^{0})\in\mathcal{C}_{N}^{\beta}\times\mathcal{C}_{N}^{\alpha}$ imposed on $\Sigma_{-1}^{(in)}$ for $\alpha\in(p_{k},\frac{3}{2})$ and $\beta\in(\alpha+\frac{1}{4},2)$ . Then for any $k\neq 0$ sufficiently small, there exists a constant $C$ depending on $k$ and the initial data, such that for any $0\leq i+j\leq 1$ , we have
(4.1)
$\|\partial_{u}^{i}\partial_{v}^{j}\Psi_{p}\|_{L^{\infty}(\Sigma_{u}^{(in)})}$
$\leq C(-u)^{q_{k}-k^{\frac{1}{8}}-i-q_{k}j},$
(4.2)
$\|\partial_{u}^{i}\partial_{v}^{j}r_{p}\|_{L^{\infty}(\Sigma_{u}^{(in)})}$
$\leq C(-u)^{q_{k}-k^{\frac{1}{8}}-i-q_{k}j},$
(4.3)
$\|\partial_{u}^{i}\partial_{v}^{j}m_{p}\|_{L^{\infty}(\Sigma_{u}^{(in)})}$
$\leq C(-u)^{q_{k}-k^{\frac{1}{8}}-i-q_{k}j}.$
Equivalently, under the self-similar coordinates $(s,z)$ , for $0\leq i+j\leq 1$ , we have the following decay estimates:
(4.4)
$\left\|\partial_{s}^{i}\partial_{z}^{j}\Psi_{p}(s,\cdot)\right\|_{L_{z}^{\infty}([-1,0])}$
$\leq Ce^{(-q_{k}+k^{\frac{1}{8}})s},$
(4.5)
$\left\|\partial_{s}^{i}\partial_{z}^{j}r_{p}(s,\cdot)\right\|_{L^{\infty}_{z}([-1,0])}$
$\leq Ce^{(-q_{k}+k^{\frac{1}{8}})s},$
(4.6)
$\left\|\partial_{s}^{i}\partial_{z}^{j}m_{p}(s,\cdot)\right\|_{L^{\infty}_{z}([-1,0])}$
$\leq Ce^{(-q_{k}+k^{\frac{1}{8}})s}.$
To prove Theorem 4.1, we apply the energy estimates to the equations (2.26)-(2.29) under the self-similar coordinates $(s,z)$ . Let
(4.7)
$\Psi_{\rho}=e^{(q_{k}-\rho)s}\Psi_{p},\quad r_{\rho}=e^{(q_{k}-\rho)s}r_{p},\quad m_{\rho}=e^{(q_{k}-\rho)s}m_{p}.$
The desired decay rate in Theorem 4.1 will follow from the boundedness of $(r_{\rho},\Psi_{\rho},m_{\rho})$ for some suitable choice of $\rho$ , while the boundedness of $(r_{\rho},\Psi_{\rho},m_{\rho})$ can be established by the standard multiplier estimates and the Sobolev embedding. One should note that the smaller values of $\rho$ will correspond to a sharper decay.
Remark 4.2.
Under the change of variables (4.7), assuming the boundedness of $(r_{\rho},\Psi_{\rho},m_{\rho})$ and their derivatives, the case $\rho=0$ corresponds to the blue-shift decay rate of $\Psi_{p}$ ; the case $\rho>0$ corresponds to a decay rate slower than the blue-shift rate for $\Psi_{p}$ ; the case $-k^{2}<\rho<0$ corresponds to a decay rate between the self-similar rate and the blue-shift rate for $\Psi_{p}$ ; and $\rho<-k^{2}$ corresponds to a rate faster than the self-similar rate.
Remark 4.3.
If the stability of the $k$ -self-similar spacetime is expected under the high-regularity perturbations, one may ask whether there exists an energy approach that pushes the value of $\rho$ below the threshold $\rho=-k^{2}$ , thereby yielding a (linearized) stability result directly. We explain why the decay rate in Theorem 4.1 is not sharp and cannot be made sharp solely by energy estimates. The Einstein-scalar field equations are invariant under the translation $(r,\phi,m)\rightarrow(r,\phi+c,m)$ . Accordingly, the linearized equations $\mathcal{P}(r_{p},\Psi_{p},m_{p})=0$ are also invariant under the translation $(r_{p},\Psi_{p},m_{p})\rightarrow(r_{p},\Psi_{p}+cr_{k},m_{p})$ . From the viewpoint of the evolution problem, this translation changes the initial data $(r_{p},\Psi_{p})\bigl|_{\Sigma_{-1}}$ by a multiple of $r_{k}$ , which will not affect the regularity class of the initial data since $r_{k}$ is at least $C^{2}$ . In other words, the regularity restriction of the initial data alone can not distinguish two essentially equivalent sets of initial data modulo this translation. Moreover, in self-similar coordinates, $r_{k}$ decays only at the rate $e^{-s}$ . For general high-regularity perturbations, observing improved decay with $\rho<-k^{2}$ therefore requires considering the renormalized quantity $(r_{p},\Psi_{p}-cr_{k},m_{p})$ for a suitable choice of $c$ . Hence, without a priori knowledge of the correct value of $c$ , one cannot expect to close the energy estimate for $(r_{\rho},\Psi_{\rho},m_{\rho})$ when $\rho<-k^{2}$ .

### 9.7 Singh-Zheng 5, (5.1)-(5.15)

(4.97)
$\sum_{0\leq i+j\leq 2}\left|\partial_{u}^{i}\partial_{v}^{j}r_{p}\right|\Bigl|_{\Gamma}\leq$
$ C(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
$\sum_{0\leq i+j\leq 2}\left|\partial_{u}^{i}\partial_{v}^{j}\left(\Psi_{p}-c_{\infty}r_{k}\right)\right|\Bigl|_{\Gamma}\leq$
$ C(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}m_{p}\right|\Bigl|_{\Gamma}\leq$
$ C(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
then (4.97) also holds in the whole region of the interior $\mathcal{Q}^{(in)}$ with $\alpha^{\prime}$ replaced by any $\widetilde{\alpha}<\alpha^{\prime}$ .
Proof.
By the translation invariance of the linearized Einstein-scalar field equations, we have that
$\left(r_{p},\widetilde{\Psi}_{p},m_{p}\right):=(r_{p},\Psi_{p}-c_{\infty}r_{k},m_{p})$
also solves the linearized equation (2.22)-(2.25).
Under the self-similar coordinates $(s,z)$ , the estimates (4.97) can be written as
$\sum_{0\leq i+j\leq 1}\left|\partial_{s}^{i}\partial_{z}^{j}r_{p}\right|\Bigl|_{\Gamma}\leq$
$ Ce^{-\alpha^{\prime}q_{k}s},$
$\sum_{0\leq i+j\leq 1}\left|\partial_{s}^{i}\partial_{z}^{j}\left(\Psi_{p}-c_{\infty}r_{k}\right)\right|\Bigl|_{\Gamma}\leq$
$ Ce^{-\alpha^{\prime}q_{k}s},$
$\sum_{0\leq i+j\leq 1}\left|\partial_{s}^{i}\partial_{z}^{j}m_{p}\right|\Bigl|_{\Gamma}\leq$
$ Ce^{-\alpha^{\prime}q_{k}s}.$
Hence, we have the boundedness of $\int_{\Gamma}(\partial_{z}r_{\rho})^{2}$ and $\int_{\Gamma}(\partial_{z}\widetilde{\Psi}_{\rho})^{2}$ for $\rho>(1-\alpha^{\prime})q_{k}$ .
Applying Proposition 4.15 to $(r_{\rho},\widetilde{\Psi}_{\rho},m_{\rho})$ and using the assumption (4.97) to control the boundary terms on the right-hand side for $\rho>-q_{k}(\alpha^{\prime}-1)$ , we have the weighted $L^{2}$ -boundedness of $\partial_{z}^{2}r_{\rho}$ and $\partial_{z}^{2}\widetilde{\Psi}_{\rho}$ for any $\rho>-q_{k}(\alpha-1)$ . The proof can be concluded by the first-order energy estimate and the fundamental theorem of calculus.
∎
The remaining part of the linear analysis in this paper will be devoted to the proof of (4.97).
5 Scattering theory for the linearized system on the naked singularity background
In Section 6, we shall take the Fourier–Laplace transform of $(r_{p},\Psi_{p},m_{p})$ under the self-similar:
(5.1)
$\hat{r}_{p}(\sigma,z):=\int_{0}^{\infty}e^{-\sigma s}r_{p}(s,z)ds,\quad\hat{\Psi}_{p}(\sigma,z):=\int_{0}^{\infty}e^{-\sigma s}\Psi_{p}(s,z)ds,\quad\hat{m}_{p}(\sigma,z):=\int_{0}^{\infty}e^{-\sigma s}m_{p}(s,z)ds.$
This motivates the study of the following equations:
$ q_{k}z\partial_{z}^{2}\hat{r}_{p}+\left(q_{k}+\sigma-\frac{\mu_{k}}{1-\mu_{k}}\frac{\partial_{s}r_{k}+2q_{k}z\partial_{z}r_{k}}{r_{k}}\right)\partial_{z}\hat{r}_{p}+\left(-\frac{\mu_{k}}{1-\mu_{k}}\frac{\partial_{z}r_{k}}{r_{k}}\sigma+\frac{\mu_{k}(2-\mu_{k})}{(1-\mu_{k})^{2}}\frac{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{2}}\right)\hat{r}_{p}$
(5.2)
$=$
$\frac{2}{(1-\mu_{k})^{2}}\frac{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{2}}\hat{m}_{p},$
$ q_{k}z\partial_{z}^{2}\hat{\Psi}_{p}+(q_{k}+\sigma)\partial_{z}\hat{\Psi}_{p}-\frac{\mu_{k}}{1-\mu_{k}}\frac{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{2}}\hat{\Psi}_{p}-\left(\frac{1}{r_{k}^{2}}\frac{\mu_{k}}{1-\mu_{k}}\Psi_{k}(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})+k\right)\partial_{z}\hat{r}_{p}$
(5.3)
$=$
$-\left(\frac{\mu_{k}(3-2\mu_{k})}{r_{k}^{3}(1-\mu_{k})^{2}}(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}-\frac{\partial_{z}r_{k}}{r_{k}^{2}}\frac{\mu_{k}}{1-\mu_{k}}\sigma\right)\Psi_{k}\hat{r}_{p}+\frac{2\Psi_{k}(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{3}(1-\mu_{k})^{2}}\hat{m}_{p}$
$\sigma\hat{m}_{p}+\left(\frac{r_{k}}{\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k}}\left((\partial_{s}+q_{k}z\partial_{z})\phi_{k}\right)^{2}-q_{k}z\frac{r_{k}}{\partial_{z}r_{k}}(\partial_{z}\phi_{k})^{2}\right)\hat{m}_{p}$
$=$
$(1-\mu_{k})\frac{r_{k}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}(\partial_{s}+q_{k}z\partial_{z})\phi_{k}(\sigma+q_{k}z\partial_{z})\hat{\Psi}_{p}-q_{k}z(1-\mu_{k})\frac{r_{k}}{\partial_{z}r_{k}}\partial_{z}\phi_{k}\partial_{z}\hat{\Psi}_{p}$
$-(1-\mu_{k})(\partial_{s}+q_{k}z\partial_{z})\phi_{k}\hat{\Psi}_{p}+(1-\mu_{k})q_{k}z\partial_{z}\phi_{k}\hat{\Psi}_{p}$
$-(1-\mu_{k})\left(\frac{1}{2}r_{k}^{2}\left(\frac{(\partial_{s}+q_{k}z\partial_{z})\phi_{k}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}\right)^{2}+\frac{r_{k}(\partial_{s}+q_{k}z\partial_{z})\phi_{k}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}\mathring{\phi}\right)(\sigma+q_{k}z\partial_{z})\hat{r}_{p}$
$+q_{k}z\left(\frac{1}{2}\left(\frac{r_{k}}{\partial_{z}r_{k}}\right)^{2}(\partial_{z}\phi_{k})^{2}+\frac{r_{k}}{\partial_{z}r_{k}}\partial_{z}\phi_{k}\mathring{\phi}\right)(1-\mu_{k})\partial_{z}\hat{r}_{p}$
$+\left(\frac{r_{k}\mu_{k}}{2}\frac{((\partial_{s}+q_{k}z\partial_{z})\phi_{k})^{2}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}+(1-\mu_{k})\mathring{\phi}+(1-\mu_{k})\frac{kr_{k}(\partial_{s}+q_{k}z\partial_{z})\phi_{k}}{(\partial_{s}+q_{k}z\partial_{z})r_{k}}\right)\hat{r}_{p}$
(5.4)
$-q_{k}z\left(\frac{1}{2}\frac{r_{k}}{\partial_{z}r_{k}}(\partial_{z}\phi_{k})^{2}\mu_{k}+(1-\mu_{k})\partial_{z}\phi_{k}\mathring{\phi}\right)\hat{r}_{p}.$
Remark 5.1.
The above equations can be obtained informally by taking the Fourier–Laplace transform (5.1) of equations (2.26)-(2.29) and applying integration by parts with the assumption that $(r_{p},\Psi_{p},m_{p})|_{s\leq 0}=0$ . However, since the initial data $(r_{p},\Psi_{p},m_{p})|_{s=0}$ is indeed non-trivial, in reality, we shall commute the equations (2.26)-(2.29) with a cut-off function supported away from $s=0$ first. This procedure will generate some inhomogeneous terms on the right-hand side of (5.2)-(5.4). The corresponding equations will be studied in Section 6. In this section, we will only focus on the linear homogeneous equations (5.2)-(5.4).
Since the last equation (5.4) for $\hat{m}_{p}$ can be viewed as an algebraic equation, we can substitute $\hat{m}_{p}$ into the first two equations (5.2)-(5.3). Schematically, the above linearized system for $(\hat{r}_{p},\hat{\Psi}_{p},\hat{m}_{p})$ can be written as
(5.5)
$\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0,$
where $\mathcal{L}$ is a linear differential operator.
In the following subsections, we will establish the scattering theory for the linear operator $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})$ .
5.1 Preliminary estimates for $\mathcal{L}$
In this section, we will focus on the estimates for the coefficients of the linear operator $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})$ .
Proposition 5.2.
Let:
$V(z):=-\left(\frac{r_{k}}{\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k}}\left((\partial_{s}+q_{k}z\partial_{z})\phi_{k}\right)^{2}-q_{k}z\frac{r_{k}}{\partial_{z}r_{k}}(\partial_{z}\phi_{k})^{2}\right).$
Then $V(z)>0$ for all $z\in[-1,0]$ . Moreover, we have the following estimate for the size of $V(z)$ :
(5.6)
$0\leq V(z)<O(k^{2}).$
Proof.
Straightforward computation using Proposition 2.1.
∎
Note that for $\sigma\in Im{V}([-1,0])$ , the coefficient of $\hat{m}_{p}$ will be degenerate for some $z$ . To avoid this degeneracy, we restrict $\sigma$ in the region $\Re\sigma<-\eta$ , for some $\eta\in(0,\frac{1}{2})$ which will be chosen later. We define
$\mathbb{I}_{[-1-\eta,-\eta]}:=\{\sigma\in\mathbb{C}|-1-\eta\leq\Re{\sigma}\leq-\eta\}.$
Recall that $\lambda_{0}:=\frac{d\mathring{r}}{dz}(0)$ . Then we can reduce the equations (5.2)-(5.4) in a convenient schematic form in the following proposition:
Proposition 5.3.
The equations (5.2)-(5.4) can be written as:
(5.7)
$ q_{k}z\frac{d^{2}\hat{r}_{p}}{dz^{2}}+(1+\sigma)\frac{d\hat{r}_{p}}{dz}+d_{1}\hat{r}_{p}+d_{2}\hat{\Psi}_{p}=$
$ N_{1}(\sigma,z)\frac{d\hat{r}_{p}}{dz}+N_{2}(\sigma,z)\frac{d\hat{\Psi}_{p}}{dz}+h_{1}(\sigma,z)\hat{r}_{p}+h_{2}(\sigma,z)\hat{\Psi}_{p},$
(5.8)
$ q_{k}z\frac{d^{2}\hat{\Psi}_{p}}{dz^{2}}+k\frac{d\hat{r}_{p}}{dz}+(q_{k}+\sigma)\frac{d\hat{\Psi}_{p}}{dz}+d_{3}\hat{\Psi}_{p}=$
$ N_{3}(\sigma,z)\frac{d\hat{r}_{p}}{dz}+N_{4}(\sigma,z)\frac{d\hat{\Psi}_{p}}{dz}+h_{3}(\sigma,z)\hat{r}_{p}+h_{4}(\sigma,z)\hat{\Psi}_{p}.$
where $d_{i}$ are constants
(5.9)
$ d_{1}=-\left(k^{2}(2+k^{2})+k^{2}\sigma\right)\lambda_{0}\frac{\sigma+1}{\sigma-k^{2}},$
(5.10)
$ d_{2}=-\frac{2k\lambda_{0}(1+k^{2})}{\sigma-k^{2}}(\sigma+1),$
(5.11)
$ d_{3}=k^{2}\lambda_{0},$
and $N_{i}(\sigma,z)$ are complex-valued functions depending on $\sigma,k$ and the background spacetime, satisfying the following estimate:
(5.12)
$|N_{i}(\sigma,z)|\lesssim_{\eta}\frac{k}{\epsilon}(-z)^{1-\epsilon}.$
Here $h_{i}(\sigma,z)$ are holomorphic functions of $\sigma$ and $z$ for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , satisfying:
(5.13)
$|h_{1}(\sigma,z)|\lesssim_{\eta}\frac{k|\sigma|}{\epsilon}(-z)^{1-\epsilon},\quad|h_{2}(\sigma,z)|\lesssim_{\eta}\frac{k}{\epsilon}(-z)^{1-\epsilon},\quad|h_{3}(\sigma,z)|\lesssim_{\eta}\frac{k|\sigma|}{\epsilon}(-z)^{1-\epsilon},\quad|h_{4}(\sigma,z)|\lesssim_{\eta}\frac{k}{\epsilon}(-z)^{1-\epsilon}.$
Proof.
The proof follows from straightforward computation using Proposition 2.1 and the null structure of the Einstein-scalar field equations.
∎
Motivated by the schematic form of the equations (5.7)-(5.8), in order to keep track of the $k$ -smallness of the solutions, we have the following definition:
Definition 5.4.
Define $\mathcal{L}_{p}(\hat{r}_{p},\hat{\Psi}_{p})$ to be the differential operator
(5.14)
$\mathcal{L}_{p}(\hat{r}_{p},\hat{\Psi}_{p}):=q_{k}z\frac{d^{2}}{dz^{2}}\begin{bmatrix}\hat{r}_{p}\\
\hat{\Psi}_{p}\end{bmatrix}+\begin{bmatrix}1+\sigma&0\\
k&q_{k}+\sigma\end{bmatrix}\frac{d}{dz}\begin{bmatrix}\hat{r}_{p}\\
\hat{\Psi}_{p}\end{bmatrix}+\begin{bmatrix}d_{1}&d_{2}\\
0&d_{3}\end{bmatrix}\begin{bmatrix}\hat{r}_{p}\\
\hat{\Psi}_{p}\end{bmatrix}$
We have the following relation between $\mathcal{L}_{p}$ and $\mathcal{L}$ :
Proposition 5.5.
The equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ is equivalent to the following form
(5.15)
$\mathcal{L}_{p}(\hat{r}_{p},\hat{\Psi}_{p})=\begin{bmatrix}N_{1}(\sigma,z)&N_{2}(\sigma,z)\\
N_{3}(\sigma,z)&N_{4}(\sigma,z)\end{bmatrix}\frac{d}{dz}\begin{bmatrix}\hat{r}_{p}\\
\hat{\Psi}_{p}\end{bmatrix}+\begin{bmatrix}h_{1}&h_{2}\\
h_{3}&h_{4}\end{bmatrix}\begin{bmatrix}\hat{r}_{p}\\
\hat{\Psi}_{p}\end{bmatrix}.$
It is straightforward to check that $z=0$ is a regular singularity of the linear differential equations $\mathcal{L}=0$ . However, due to the low regularity nature of the coefficients, one cannot directly apply the standard theory of regular singularities. We construct explicit solutions to $\mathcal{L}=0$ in the next several sections.

### 9.8 Singh-Zheng Definition 5.7

Definition 5.7.
We call a solution $(f,g)$ to (5.16)-(5.17) with the leading order term when $z\rightarrow 0$ spanned by $(1,0)$ and $(0,1)$ an outgoing solution; $(f,g)$ with leading order term when $z\rightarrow 0$ spanned by
$((-z)^{-\frac{k^{2}+\sigma}{q_{k}}},\frac{1}{k}(-z)^{-\frac{k^{2}+\sigma}{q_{k}}}),\quad(0,(-z)^{-\frac{\sigma}{q_{k}}})$
an ingoing solution.

### 9.9 Singh-Zheng Proposition 5.14 with proof

Proposition 5.14.
For $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}\backslash\{-q_{k}\}$ , there exist two linearly independent outgoing solutions
$\mathbf{r}_{+,\sigma}=\begin{bmatrix}\mathbf{r}_{+,\sigma}^{(1)}\\[5.0pt]
\mathbf{r}_{+,\sigma}^{(2)}\end{bmatrix},\ \mathbf{\Psi}_{+,\sigma}=\begin{bmatrix}\mathbf{\Psi}_{+,\sigma}^{(1)}\\[5.0pt]
\mathbf{\Psi}_{+,\sigma}^{(2)}\end{bmatrix}$
to the equation $\mathcal{L}_{p}(f,g)=0$ , having the following expansions:
(5.39)
$\mathbf{r}_{+,\sigma}=\begin{bmatrix}\mathbf{r}_{+,\sigma}^{(1)}\\[5.0pt]
\mathbf{r}_{+,\sigma}^{(2)}\end{bmatrix}$
$=\begin{bmatrix}1\\
\frac{kq_{k}}{\sigma}\end{bmatrix}+(-z)\left(\sum_{n=1}^{\infty}\begin{bmatrix}\bar{a}_{n,\sigma}\\
\bar{A}_{n,\sigma}\end{bmatrix}(-z)^{n-1}\right),$
(5.40)
$\mathbf{\Psi}_{+,\sigma}=\begin{bmatrix}\mathbf{\Psi}_{+,\sigma}^{(1)}\\[5.0pt]
\mathbf{\Psi}_{+,\sigma}^{(2)}\end{bmatrix}$
$=\begin{bmatrix}0\\
1+\frac{\sigma}{q_{k}}\end{bmatrix}+(-z)\left(\sum_{n=1}^{\infty}\begin{bmatrix}\widetilde{a}_{n,\sigma}\\
\widetilde{A}_{n,\sigma}\end{bmatrix}(-z)^{n-1}\right),$
where $\bar{a}_{n,\sigma},\bar{A}_{n,\sigma},\widetilde{a}_{n,\sigma},\widetilde{A}_{n,\sigma}$ are holomorphic functions in $\sigma$ for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ and satisfy the estimates:
(5.41)
$|\bar{a}_{n,\sigma}|\leq C\frac{k^{n}}{n!},\quad|\bar{A}_{n,\sigma}|\leq C\frac{k^{n}}{n!},\quad|\widetilde{a}_{n,\sigma}|\leq C\frac{k^{n}}{n!},\quad|\widetilde{A}_{n,\sigma}|\leq C\frac{k^{n}}{n!}.$
Proof.
The proof will follow similarly to the proof of Proposition 5.9. To construct $\mathbf{r}_{+,\sigma}$ , we take $(a_{0},A_{0})=\left(1,-\frac{k(1+2k^{2})}{2(2+k^{2})}\right)$ and $(\bar{a}_{n},\bar{A}_{n})=(a_{2n},A_{2n})$ , where $(a_{2n},A_{2n})$ is determined inductively by the algebraic relations (5.23)-(5.24). To construct $\mathbf{\Psi}_{+,\sigma}$ , we take $(a_{0},A_{0})=(0,1)$ and $(\widetilde{a}_{n},\widetilde{A}_{n})=(a_{2n},A_{2n})$ , where $(a_{2n},A_{2n})$ again is determined inductively by the algebraic relations (5.23)-(5.24).
Since in the region $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , the coefficients
$(q_{k}n+1+\sigma)(n+1),\quad(q_{k}(n+1)+\sigma)(n+1)$
of $a_{n+1}$ and $A_{n+1}$ in (5.23)-(5.24) can only be zero if $n=0$ , we write down the algebraic equations for $a_{1}$ and $A_{1}$ explicitly:
$(1+\sigma)a_{1}$
$=d_{1}a_{0}+d_{2}A_{0},$
$(q_{k}+\sigma)A_{1}+ka_{1}$
$=d_{3}A_{0}.$
Substituting the values of $\alpha_{i}$ (5.18) in $\mathcal{L}_{p}$ , we have
(5.42)
$(1+\sigma)a_{1}=-\left(k^{2}\sigma+k^{2}(2+k^{2})\right)\lambda_{0}\frac{\sigma+1}{\sigma-k^{2}}a_{0}-\frac{2k\lambda_{0}(1+k^{2})}{\sigma-k^{2}}(\sigma+1)A_{0},$
(5.43)
$(q_{k}+\sigma)A_{1}+ka_{1}=k^{2}\lambda_{0}A_{0}.$
By (5.42), the dangerous coefficient $1+\sigma$ will be canceled. Hence, we have
(5.44)
$ a_{1}$
$=-\left(k^{2}\sigma+k^{2}(2+k^{2})\right)\frac{\lambda_{0}}{\sigma-k^{2}}a_{0}-\frac{2k\lambda_{0}(1+k^{2})}{\sigma-k^{2}}A_{0},$
(5.45)
$ A_{1}$
$=\frac{\lambda_{0}(k^{2}A_{0}+k^{3}a_{0})}{(\sigma-k^{2})(q_{k}+\sigma)}\left(\sigma+(2+k^{2})\right).$
Hence, if $(a_{0},A_{0})=\left(1,\frac{kq_{k}}{\sigma}\right)$ , we have
$\bar{a}_{1,\sigma}=a_{1}=-k^{2}\lambda_{0}\frac{\sigma+2+k^{2}}{\sigma-k^{2}}-\frac{2k^{2}\lambda_{0}(1+k^{2})q_{k}}{(\sigma-k^{2})\sigma},\quad\bar{A}_{1,\sigma}=A_{1}=\frac{\lambda_{0}k^{3}}{(\sigma-k^{2})\sigma}(\sigma+k^{2}+2),$
which shows that $\bar{a}_{1,\sigma}$ and $\bar{A}_{1,\sigma}$ are holomorphic functions for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ . Similarly, if $(a_{0},A_{0})=\left(0,1+\frac{\sigma}{q_{k}}\right)$ , we have
$\widetilde{a}_{1,\sigma}=a_{1}=-\frac{2k\lambda_{0}(1+k^{2})}{\sigma-k^{2}}\left(1+\frac{\sigma}{q_{k}}\right),\quad\widetilde{A}_{1,\sigma}=A_{1}=\frac{k^{2}\lambda_{0}(\sigma+k^{2}+2)}{q_{k}(\sigma-k^{2})},$
which shows that $\widetilde{a}_{1,\sigma}$ and $\widetilde{A}_{1,\sigma}$ are holomorphic functions for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ . The holomorphicity of $\bar{a}_{n,\sigma},\bar{A}_{n,\sigma},\widetilde{a}_{n,\sigma},\widetilde{A}_{n,\sigma}$ and the estimate (5.41) follow inductively. This concludes the proof.
∎

### 9.10 Singh-Zheng Proposition 5.26

Proposition 5.26.
For $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}\backslash\{-q_{k}\}$ , there exist two linearly independent solutions
$\hat{\mathbf{r}}_{out,\sigma}=\begin{bmatrix}\hat{\mathbf{r}}_{out,\sigma}^{(1)}\\
\hat{\mathbf{r}}_{out,\sigma}^{(2)}\end{bmatrix},\quad\hat{\mathbf{\Psi}}_{out,\sigma}=\begin{bmatrix}\hat{\mathbf{\Psi}}_{out,\sigma}^{(1)}\\
\hat{\mathbf{\Psi}}_{out,\sigma}^{(2)}\end{bmatrix}$
to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ , having the following expansions:
(5.86)
$\hat{\mathbf{r}}_{out,\sigma}$
$=\begin{bmatrix}\hat{\mathbf{r}}_{out,\sigma}^{(1)}\\
\hat{\mathbf{r}}_{out,\sigma}^{(2)}\end{bmatrix}=\begin{bmatrix}1\\
\frac{kq_{k}}{\sigma}\end{bmatrix}+\begin{bmatrix}Z_{1,\sigma}\\
Z_{2,\sigma}\end{bmatrix}(z),$
(5.87)
$\hat{\mathbf{\Psi}}_{out,\sigma}$
$=\begin{bmatrix}\hat{\mathbf{\Psi}}^{(1)}_{out,\sigma}\\
\hat{\mathbf{\Psi}}_{out,\sigma}^{(2)}\end{bmatrix}=\begin{bmatrix}0\\
1+\frac{\sigma}{q_{k}}\end{bmatrix}+\begin{bmatrix}Z_{3,\sigma}\\
Z_{4,\sigma}\end{bmatrix}(z),$
where $Z_{i,\sigma}(z)$ are holomorphic functions of $\sigma$ in the region $\mathbb{I}_{[-1-\eta,-\eta]}$ with the estimate:
(5.88)
$\left|Z_{i,\sigma}(z)\right|\leq\frac{C}{\epsilon}k(-z)^{1-2\epsilon}.$
Moreover, we have the following estimates for $\hat{\mathbf{r}}_{out,\sigma}$ and $\hat{\mathbf{\Psi}}_{out,\sigma}$ :
(5.89)
$\left|\partial_{z}^{p}\hat{\mathbf{r}}_{out,\sigma}\right|\leq C|\sigma|^{p},\quad 0\leq p\leq 2,$
(5.90)
$\left|\partial_{z}^{p}\hat{\mathbf{\Psi}}_{out,\sigma}\right|\leq C|\sigma|^{p}\left(\left|1+\frac{\sigma}{q_{k}}\right|+k|z|^{1-2\epsilon}\right),\quad 0\leq p\leq 2.$

### 9.11 Singh-Zheng Definitions 5.27, 5.30

Definition 5.27.
For any $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , the Dirichlet solution $\mathbf{f}_{dir,\sigma}$ is the unique solution to (5.46) with the boundary condition
$(f,g,,f^{\prime},g^{\prime})|_{z=-1}=(0,0,1,0);$
the Dirichlet solution $\mathbf{g}_{dir,\sigma}$ is the unique solution to (5.46) with the boundary condition
$(f,g,f^{\prime},g^{\prime})|_{z=-1}=(0,0,0,1).$
The existence of the Dirichlet solutions in the whole region $z\in[-1,0]$ is given by the following proposition:

### 9.12 Singh-Zheng Definition 5.30

Definition 5.30.
For fixed $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , we define the Wronskian of the Dirichlet solutions and outgoing solutions to be
(5.100)
$\mathcal{W}(\sigma,z)=\det\begin{bmatrix}\hat{\mathbf{r}}_{dir,\sigma}&\hat{\mathbf{\Psi}}_{dir,\sigma}&\hat{\mathbf{r}}_{out,\sigma}&\hat{\mathbf{\Psi}}_{out,\sigma}\\
\hat{\mathbf{r}}_{dir,\sigma}^{\prime}&\hat{\mathbf{\Psi}}_{dir,\sigma}^{\prime}&\hat{\mathbf{r}}_{out,\sigma}^{\prime}&\hat{\mathbf{\Psi}}_{out,\sigma}^{\prime}\end{bmatrix}.$

### 9.13 Singh-Zheng Definition 5.33 and Section 5.8

Definition 5.33.
For any $(F_{1},F_{2})\in\partial_{z}\mathcal{C}_{N}^{\widetilde{\beta}}\times\partial_{z}\mathcal{C}_{N}^{\beta}$ , $\rho(z)R(\sigma)(F_{1},F_{2})$ is a meromorphic function for $\sigma\in\mathbb{I}_{[-\beta_{*},-\eta]}$ with poles at the zero set of $\mathcal{W}(\sigma,-1)$ .
We define any $\sigma_{*}\in\mathbb{I}_{[-\beta_{*},-\eta]}$ such that $\mathcal{W}(\sigma_{*},-1)=0$ to be a scattering resonance. The order of vanishing is called the multiplicity of the resonance.
5.8 Location of the scattering resonance
In this section, we consider the equation $\mathcal{W}(\sigma,-1)=0$ , the solution of which corresponds to the scattering resonance. First, we show that for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}\cap\{|\Im\sigma|\geq 1\}$ , $\mathcal{W}(\sigma,-1)$ can never be zero.
Lemma 5.34.
For $k$ sufficiently small, the region $\mathbb{I}_{[-1-\eta,-\eta]}\cap\{|\Im\sigma|\geq 1\}$ is free of scattering resonance.
Proof.
By the definition of the Dirichlet boundary conditions, we have
(5.107)
$\mathcal{W}(\sigma,-1)=\det\begin{bmatrix}\hat{\mathbf{r}}_{out,\sigma}&\hat{\mathbf{\Psi}}_{out,\sigma}\end{bmatrix}(-1).$
By (5.86), (5.87), and (5.88), we have the estimates
(5.108)
$\begin{aligned} \hat{\mathbf{r}}_{out,\sigma}=\begin{bmatrix}\hat{\mathbf{r}}_{out,\sigma}^{(1)}\\
\hat{\mathbf{r}}_{out,\sigma}^{(2)}\end{bmatrix}=\begin{bmatrix}1\\
\frac{kq_{k}}{\sigma}\end{bmatrix}+O(k(-z)^{1-2\epsilon}),\end{aligned}$
(5.109)
$\begin{aligned} \hat{\mathbf{\Psi}}_{out,\sigma}=&\begin{bmatrix}\hat{\mathbf{\Psi}}_{out,\sigma}^{(1)}\\
\hat{\mathbf{\Psi}}_{out,\sigma}^{(2)}\end{bmatrix}=\begin{bmatrix}0\\
1+\frac{\sigma}{q_{k}}\end{bmatrix}+O(k(-z)^{1-2\epsilon}),\end{aligned}$
Taking $k$ sufficiently small, we have
$\mathcal{W}(\sigma,-1)$
$=\det\begin{bmatrix}1&0\\
\frac{kq_{k}}{\sigma}&\left(1+\frac{\sigma}{q_{k}}\right)\end{bmatrix}+O(k)$
$=\left(1+\frac{\sigma}{q_{k}}\right)+O(k)\neq 0,\quad\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}\cap\{|\Im\sigma|\geq 1\}.$
∎
Moreover, for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , we can show that $\mathcal{W}(\sigma,-1)$ has exactly one zero point.
Lemma 5.35.
For $k$ sufficiently small and $|\eta|\leq\frac{1}{10}$ , in the region $\mathbb{I}_{[-1-\eta,-\eta]}\cap\{|\Im\sigma|\leq 1\}$ , $\mathcal{W}(\sigma,-1)$ has only one solution $\sigma=\sigma_{*}$ .
Proof.
By the estimate (5.109), on the boundary of the region $\mathbb{I}_{[-1-\eta,-\eta]}\cap\{|\Im\sigma|\leq 1\}$ , we have
(5.110)
$\det\begin{bmatrix}\hat{\mathbf{r}}_{out}&\hat{\mathbf{\Psi}}_{out}\end{bmatrix}(-1)=\left(1+\frac{\sigma}{q_{k}}\right)+O(k).$
Since for $\sigma\in\partial\left(\mathbb{I}_{[-1-\eta,-\eta]}\cap\{|\Im\sigma|\leq 1\}\right)$ and $|\eta|\leq\frac{1}{10}$ , we have
(5.111)
$\left|1+\frac{\sigma}{q_{k}}\right|\geq\frac{1}{2}\eta.$
Hence, we have
(5.112)
$\left|\mathcal{W}(\sigma,-1)-\left(1+\frac{\sigma}{q_{k}}\right)\right|\leq O(k)\leq\frac{1}{2}\eta\leq\left|1+\frac{\sigma}{q_{k}}\right|,\quad\sigma\in\partial\left(\mathbb{I}_{[-1-\eta,-\eta]}\cap\{|\Im\sigma|\leq 1\}\right).$
It is obvious that $\mathcal{W}(\sigma,-1)$ is a holomorphic function of $\sigma$ . Hence, according to Rouché Theorem, in the region $\mathbb{I}_{[-1-\eta,-\eta]}\cap\{|\Im\sigma|\leq 1\}$ , $\mathcal{W}(\sigma,-1)$ has the same number of zero point as $1+\frac{\sigma}{q_{k}}$ . Since $1+\frac{\sigma}{q_{k}}$ has a single zero point at $\sigma=-q_{k}$ , we can conclude the proof of this lemma.
∎
Now, we determine the exact location of the zero of $\mathcal{W}(\sigma,-1)$ . We need two more preliminaries.
First, by our construction of the outgoing and ingoing solutions to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ , any solution $(\hat{r}_{p},\hat{\Psi}_{p})$ will be a linear combination of $\hat{\mathbf{r}}_{out,\sigma},\hat{\mathbf{\Psi}}_{out,\sigma},\hat{\mathbf{r}}_{in,\sigma},\hat{\mathbf{\Psi}}_{in,\sigma}$ . In particular, near $z=0$ , the asymptotic behavior of $(\hat{r}_{p},\hat{\Psi}_{p})$ will be given by the linear combination of the asymptotic behaviors of the outgoing and ingoing solutions. More precisely, the asymptotic behavior of $(\hat{r}_{p},\hat{\Psi}_{p})$ will be
$\hat{r}_{p}$
$\approx A_{1}+B_{1}(-z)^{-\frac{\sigma}{q_{k}}}+C_{1}(-z)^{-\frac{k^{2}+\sigma}{q_{k}}},$
$\hat{\Psi}_{p}$
$\approx A_{2}+B_{2}(-z)^{-\frac{\sigma}{q_{k}}}+C_{2}(-z)^{-\frac{k^{2}+\sigma}{q_{k}}}.$
Since for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , if $A_{1}\neq 0,A_{2}\neq 0$ , the asymptotic behavior of the outgoing branch will be the leading order. In other words, it is not enough to tell whether a solution $(\hat{r}_{p},\hat{\Psi}_{p})$ to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ is outgoing or not by only looking at the leading order asymptotic behavior at $z=0$ . In the analysis of the scattering resonance, to show $\mathcal{W}(\sigma,-1)=0$ for some $\sigma$ , our approach is to construct a special solution to $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ that satisfies the Dirichlet boundary condition at $z=-1$ and the outgoing boundary condition at $z=0$ . In view of this purpose, we shall establish a sharp criterion for functions $(f,g)$ to satisfy the outgoing boundary condition. Therefore, we provide the following lemma, which connects the outgoing solution with its regularity on the outgoing cone $\{u=-1\}$ under self-similar coordinates.
Lemma 5.36 (Regularity perspective on outgoing boundary conditions).
Fix $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}\backslash\{-q_{k}\}$ . Then $(\hat{r}_{p},\hat{\Psi}_{p})$ satisfies the outgoing boundary condition if and only if $(\hat{r}_{p},\hat{\Psi}_{p})\in C_{z}^{\alpha}$ up to $z=0$ , where $\alpha$ is the smallest integer larger than $-\frac{\sigma+k^{2}}{q_{k}}$ .
Proof.
By our construction of the outgoing and ingoing solutions to $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ , we can expand the solution $(\hat{r}_{p},\hat{\Psi}_{p})$ as
(5.113)
$\begin{bmatrix}\hat{r}_{p}\\
\hat{\Psi}_{p}\end{bmatrix}=A\hat{\mathbf{r}}_{out,\sigma}+B\hat{\mathbf{\Psi}}_{out,\sigma}+C\hat{\mathbf{r}}_{in,\sigma}+D\hat{\mathbf{\Psi}}_{in,\sigma}.$
Using the expansion of the outgoing and ingoing solutions, for $\sigma\neq-q_{k}$ , we have
$\hat{\mathbf{r}}_{out}=\begin{bmatrix}\mathcal{E}_{1}(z)\\
\mathcal{O}_{1}(z)\end{bmatrix},\quad\hat{\mathbf{\Psi}}_{out}=\begin{bmatrix}\mathcal{E}_{2}(z)\\
\mathcal{O}_{2}(z)\end{bmatrix},$
$\hat{\mathbf{r}}_{in}=(-z)^{-\frac{k^{2}+\sigma}{q_{k}}}\begin{bmatrix}\mathcal{E}_{3}(z)\\
\mathcal{O}_{3}(z)\end{bmatrix},\quad\hat{\mathbf{\Psi}}_{in}=(-z)^{-\frac{\sigma}{q_{k}}}\begin{bmatrix}\mathcal{E}_{4}(z)\\
\mathcal{O}_{4}(z)\end{bmatrix},$
where $\mathcal{E}_{i}(z)$ and $\mathcal{O}_{i}(z)$ are $C^{2}$ functions up to $z=0$ . It is immediate to see that if $(\hat{r}_{p},\hat{\Psi}_{p})$ is outgoing, then $(\hat{r}_{p},\hat{\Psi}_{p})$ is $C^{2}$ up to $z=0$ . However, if $(\hat{r}_{p},\hat{\Psi}_{p})$ has the ingoing branch, then due to the presence of $(-z)^{-\frac{\sigma}{q_{k}}}$ , the regularity of $(\widetilde{r}_{p},\widetilde{\Psi}_{p})$ at $z=0$ will be strictly less than $C_{z}^{\alpha}$ . Hence, we can conclude the proof of this lemma.
∎
Second, as we have mentioned above, to show that the solutions $\hat{\mathbf{r}}_{out,\sigma},\hat{\mathbf{\Psi}}_{out,\sigma},\hat{\mathbf{r}}_{dir,\sigma},\hat{\mathbf{\Psi}}_{dir,\sigma}$ are linearly dependent for some $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , we use some special solutions to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ . The following lemma provides a family of special solutions we will need.
Lemma 5.37.
For any $c\in\mathbb{R}$ , $(r_{p},\Psi_{p},m_{p})=(0,cr_{k},0)$ is a special solution to the linearized Einstein-scalar field equations (2.22)-(2.25).
Proof.
We observe that the Einstein-scalar field equations (2.3)-(2.7) are translation invariant. More precisely, since only the derivatives of $\phi$ appear in the equations, if $(r,\phi,m)$ is a solution, then for any $c\in\mathbb{R}$ , $(r,\phi+c,m)$ is also a solution. Thus, in the $(r_{p},\phi_{p},m_{p})$ -formulation of the linearized system, $(r_{p},\phi_{p},m_{p})=(0,c,0)$ is a special solution. Since $\Psi_{p}=r_{k}\phi_{p}+\frac{\Psi_{k}}{r_{k}}r_{p}$ , we have $(r_{p},\Psi_{p},m_{p})=(0,cr_{k},0)$ is a special solution to the linearized equations (2.22)-(2.25).
∎
Now, we can determine the precise location of the zero of $\mathcal{W}(\sigma,-1)$ . We have the following proposition:
Proposition 5.38.
Let $k$ be sufficiently small. In the region $\mathbb{I}_{[-1-\eta,-\eta]}$ , $\mathcal{W}(\sigma,-1)$ has only one zero at $\sigma=-1$ .
Proof.
Recall that $r_{k}=(-u)\mathring{r}(z)=e^{-s}\mathring{r}(z)$ . Substituting $(r_{p},\Psi_{p},m_{p})=(0,r_{k},0)$ in the equation (2.26)-(2.29), we have
(5.114)
$q_{k}z\frac{d^{2}\mathring{r}}{dz^{2}}+(q_{k}-1)\frac{d\mathring{r}}{dz}-\frac{\mu_{k}}{1-\mu_{k}}\frac{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{2}}\mathring{r}=0$
Therefore, $(\hat{r}_{p},\hat{\Psi}_{p},\hat{m}_{p})=(0,\mathring{r}(z),0)$ solves the equations (5.2)-(5.4) with $\sigma=-1$ . Then $(\hat{r}_{p},\hat{\Psi}_{p})=(0,\mathring{r}(z))$ is a special solution to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ . Moreover, since $z=-1$ corresponds to the center of the spacetime, we have $(\hat{r}_{p},\hat{\Psi}_{p})(-1)=(0,\mathring{r}(-1))=(0,0)$ , which means that $(0,\mathring{r}(z))$ satisfies the Dirichlet boundary condition. Since $\mathring{r}\in C^{2}_{z}$ , we have that $(0,\mathring{r})$ also satisfies the outgoing boundary condition by Lemma 5.36.
Then by our construction, $\begin{bmatrix}0\\
\mathring{r}(z)\end{bmatrix}$
is a multiple of $\hat{\mathbf{\Psi}}_{out,-1}$ and a multiple of $\hat{\mathbf{\Psi}}_{dir,-1}$ . Therefore, $\hat{\mathbf{\Psi}}_{out,\sigma}$ and $\hat{\mathbf{\Psi}}_{dir,\sigma}$ is linearly dependent at $\sigma=-1$ . Then we have $\mathcal{W}(-1,-1)=0$ . Since by Lemma 5.35, $\mathcal{W}(\sigma,-1)$ has only one zero in $\mathbb{I}_{[-1-\eta,-\eta]}$ , we can conclude the proof of this Proposition.
∎
The above proof motivates the following definition:
Definition 5.39.
For $\sigma=-1$ , define two constants $a_{*}$ and $b_{*}$ such that $\hat{\mathbf{\Psi}}_{out,-1}=(0,a_{*}\mathring{r})$ and $\hat{\mathbf{\Psi}}_{dir,-1}=(0,b_{*}\mathring{r})$ .

### 9.14 Zheng, range of k

The study of the (in)stability of the interior of the $k$ -self-similar naked singularity spacetimes was initiated by Singh Singh (2024b), where the linear wave equation $\Box_{g_{k}}\phi=0$ on this background was analyzed. For the linear wave equation on the $k$ -self-similar naked singularity spacetime, Singh (2024b) established stability for perturbations above the threshold and instability for perturbations below the threshold. This instability result was subsequently extended to the nonlinear Einstein-scalar field equations by Li Li (2025) for perturbations below the threshold, exploiting the blue-shift instability mechanism. However, the stability aspect of the linear wave equation alone is insufficient to deduce an expectation for nonlinear stability under perturbations at or above the threshold, as it does not capture the influence of the background scalar field or the coupling between the geometry and the scalar field. Indeed, the analysis of the linearized Einstein-scalar field operator in the companion paper Singh and Zheng () reveals several additional instability mechanisms and uncovers new structures of the $k$ -self-similar spacetimes that eliminate those mechanisms; see Section 1.3 and Section 3.7 of the companion paper Singh and Zheng () for further discussion. The nonlinear stability result in this paper crucially relies on the linearized stability result in the companion paper Singh and Zheng ().
Methodology and the role of $0<k^{2}\ll 1$
The nonlinear argument in this paper heavily uses the linearized stability result in the companion paper Singh and Zheng () (see also Theorem 2.17), where $0<k^{2}\ll 1$ plays an important role in the analysis of the corresponding unbounded non-self-adjoint linearized Einstein-scalar field operator. Although Christodoulou’s original construction of $k$ -self-similar naked singularities Christodoulou (1994) applies for all $0<k^{2}<1/3$ , the restriction of $0<k^{2}\ll 1$ in our main result comes from the linear analysis. Assuming the validity of the linearized result in Singh and Zheng (), the nonlinear stability will hold for a larger range of $k$ . We do not attempt to optimize the admissible range of $k$ in the present paper. It would be an interesting open problem to generalize the current nonlinear stability results to all $0<k^{2}<1/3$ .

### 9.15 Zheng, related open problems

Some related open problems
In this paragraph, we list several open problems related to the present work.
•
Fix the initial gauge choice and consider the one-parameter family of initial data $\lambda\phi_{k}|_{C_{out}}$ . The previous small-data dispersion results Christodoulou (1993); Luk and Oh (2015) suggest the existence of a threshold $\lambda_{*}$ such that, for all $\lambda\in(0,\lambda_{*})$ the MGHD of the initial data $\lambda\phi_{k}|_{C_{out}}$ disperses to Minkowski. On the other hand, the result in this paper shows that $\lambda\in(1-\epsilon,1+\epsilon)$ lies in the stability regime of the naked singularity; see Figure 3. It is therefore natural to investigate the intermediate regime $\lambda\in[\lambda_{*},1-\epsilon]$ in Figure 3, which is expected to exhibit a transition between dispersion and naked singularity formation.
•
It is also of interest to understand the regime $\lambda>1+\epsilon$ in Figure 3, at least for sufficiently large $\lambda$ , where one expects the formation of trapped surfaces.
•
Motivated by the scenarios in Figure 4, one can also study the transition phenomenon when $\delta\in[\delta_{1},\delta_{2}]$ .
•
Although we show that the $k$ -self-similar naked singularity spacetimes are stable for initial data in the localized Hölder $\mathcal{C}_{loc}^{1,k^{2}/(1-k^{2})}$ , it remains an open problem to determine whether an instability leading to dispersion can occur within the broader BV framework.
Organization of the rest of the introduction
The remainder of the introduction aims to situate our result within the literature on the Weak Cosmic Censorship conjecture and singularity formation on hyperbolic PDEs. We introduce a rigorous definition of naked singularities in Section 1.1, recall some properties of the $k$ -self-similar naked singularity spacetimes constructed in Christodoulou (1994), and review the previous (in)stability results on naked singularities in Section 1.3. In Section 1.4, we review some related works, particularly the naked singularity construction for Einstein equations in Section 1.4.1 and (stable) singularity formation results for other types of nonlinear wave equations in Section 1.4.2.

### 9.16 Zheng Theorem 2.17, Remarks 2.18-2.19

Theorem 2.17 (Linearized stability for perturbations above the threshold in Singh and Zheng ()).
For $k$ sufficiently small, any $\alpha\in(p_{k},\frac{3}{2})$ , and $\beta\in(\alpha+\frac{1}{4},2)$ , let $(r_{p},\Psi_{p},m_{p})$ be the solution to the spherically symmetric Einstein-scalar field equations $\mathcal{P}=0$ linearized around the $k$ -self-similar naked singularity interior with the initial data
$(r_{p},\Psi_{p})|_{\Sigma_{-1}^{(in)}}=(r_{p}^{0},\Psi_{p}^{0})\in\mathcal{C}_{N}^{\beta}\times\mathcal{C}_{N}^{\alpha}$
for $N\geq 5$ . Then there exist constants $c_{\infty}$ depending on the initial data and $C$ depending on $k$ , such that for any $\alpha^{\prime}\in(p_{k},\alpha)$ , the solution $(r_{p},\Psi_{p},m_{p})$ satisfies the following bounds:
(2.44)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(\Psi_{p}-c_{\infty}r_{k})\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\Psi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
(2.45)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}r_{p}\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\Psi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
(2.46)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}m_{p}\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\Psi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j}.$
Moreover, for any fixed $k$ , we have the following estimate on the constant $c_{\infty}$ in terms of the initial data:
(2.47)
$|c_{\infty}|\lesssim_{k}\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\Psi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}.$
In the near-axis region $-1\leq z\leq-e^{-2q_{k}}$ , we have the following second-order estimates
(2.48)
$\sum_{0\leq i+j\leq 2}\left|\partial_{u}^{i}\partial_{v}^{j}(\Psi_{p}-c_{\infty}r_{k})\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\Psi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
(2.49)
$\sum_{0\leq i+j\leq 2}\left|\partial_{u}^{i}\partial_{v}^{j}r_{p}\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\Psi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j},$
(2.50)
$\sum_{0\leq i+j\leq 2}\left|\partial_{u}^{i}\partial_{v}^{j}m_{p}\right|\leq$
$ C\left(\left\|r_{p}^{0}\right\|_{\mathcal{C}_{N}^{\beta}}+\left\|\Psi_{p}^{0}\right\|_{\mathcal{C}_{N}^{\alpha}}\right)(-u)^{\alpha^{\prime}q_{k}-i-q_{k}j}.$
Remark 2.18.
Due to the constraint equations of the Einstein-scalar field equations under the spherically symmetric assumption, the regularity of $r$ is closely related to the regularity of the scalar field $\phi$ . In particular, in the nonlinear problem, once the initial regularity of $\phi$ is given, the regularity of both $\phi$ and $r$ is consequently fixed. Therefore, one should distinguish the regularity of the nonlinear problem and the freedom of imposing $r_{p}^{0}$ in the linearized problem. The aforementioned regularity freedom of $r_{p}^{0}$ in the linearized problem should be interpreted as follows: in estimating the decay rate of solutions to the linearized Einstein-scalar field equations, only the $\mathcal{C}_{N}^{\beta}$ -norm of $r_{p}$ enters the analysis. This does not imply that, in the nonlinear problem, the regularity of $r_{p}$ can be below $C^{2,k^{2}p_{k}}$ .
Remark 2.19.
The constant $c_{\infty}$ in the above theorem arises from the translation invariance of the Einstein-scalar field equations. In other words, if $(r,\Psi,m)$ is a solution to the Einstein-scalar field equations, then so is $(r,\Psi+cr,m)$ for any $c\in\mathbb{R}$ . Therefore, the linearized operator $\mathcal{P}$ admits a kernel $(r,\Psi,m)=(0,cr_{k},0)$ , the regularity of which is above the threshold. The presence of this non-trivial kernel obstructs improved decay estimates for $\Psi_{p}$ , and cannot be eliminated solely by the regularity constraint of the initial data. One of the main difficulties in the analysis of the linearized operator is to exclude this kernel in terms of the initial data.

### 9.17 Zheng Theorem 3.1

Theorem 3.1.
For $k\neq 0$ sufficiently small, let $(r,\phi,m)$ be the solution to the spherically symmetric Einstein-scalar field equations (1.1)-(1.2) with the initial data $(r,\phi)|_{\Sigma_{-1}}=(r_{k},\phi_{k}+\phi_{p}^{0})$ , where $\phi_{p}^{0}\in\bar{\mathcal{C}}_{N}^{p_{k},\delta}$ for $N\geq 6$ and $0<\delta\leq\delta_{0}$ . According to Lemma 2.9, we can decompose $\phi_{p}^{0}$ as
$\phi_{p}^{0}=c_{0}\mathring{\phi}+\phi_{1},$
with $\phi_{1}\in\bar{\mathcal{C}}_{N}^{p_{k}+\delta^{\prime}}$ for any $\delta^{\prime}\in(0,\delta)$ . Then there exists $\epsilon_{0}$ sufficiently small depending on $k$ , such that for any $\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}\leq\epsilon_{0}$ , the maximal globally hyperbolic development of this initial data is asymptotically flat, contains no trapped surface, and has incomplete future null infinity.
Moreover, there exists a constant $c_{\infty}$ depending on the initial data with the bound
(3.1)
$|c_{\infty}|\lesssim_{k}\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}},$
such that for any $\alpha\in\left(p_{k},\min\{p_{k}+\delta,\frac{3}{2}\}\right)$ , the solution $(r,\phi,m)$ satisfies the following quantitative bounds:
•
(Bounds in the interior region) The solution asymptotically converges to the $k$ -self-similar solutions as $u\rightarrow 0$ in the interior region $\{-1\leq u<0,\ -(-u)^{1-k^{2}}\leq v\leq 0\}$ under the renormalized gauge defined in Section 2.2.1:
(3.2)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(\phi-\phi_{k}-c_{\infty})\right|\lesssim_{k}$
$\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}(-u)^{\alpha q_{k}-1-i-q_{k}j},$
(3.3)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(r-(1+c_{0})r_{k})\right|\lesssim_{k}$
$\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}(-u)^{\alpha q_{k}-i-q_{k}j},$
(3.4)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(m-(1+c_{0})m_{k})\right|\lesssim_{k}$
$\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}(-u)^{\alpha q_{k}-i-q_{k}j},$
(3.5)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(\mu-\mu_{k})\right|\lesssim_{k}$
$\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}(-u)^{\alpha q_{k}-1-i-q_{k}j}.$
•
(Self-similar rate in the exterior neighborhood of $\{v=0\}$ ) In the exterior neighborhood $\left\{0\leq z\lesssim 1\right\}$ of the singular horizon $\{v=0\}$ , the following bounds hold:
(3.6)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(\phi-\phi_{k}-c_{\infty})\right|\lesssim_{k}$
$\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}(-u)^{\alpha q_{k}-1-i-q_{k}j},$
(3.7)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(r-(1+c_{0})r_{k})\right|\lesssim_{k}$
$\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}(-u)^{\alpha q_{k}-i-q_{k}j},$
(3.8)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(m-(1+c_{0})m_{k})\right|\lesssim_{k}$
$\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}(-u)^{\alpha q_{k}-i-q_{k}j},$
(3.9)
$\sum_{0\leq i+j\leq 1}\left|\partial_{u}^{i}\partial_{v}^{j}(\mu-\mu_{k})\right|\lesssim_{k}$
$\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}(-u)^{\alpha q_{k}-1-i-q_{k}j}.$
•
(Convergence to the $k$ -self-similar naked singularity spacetime in the region near $\{u=0\}$ ) Let $U=-\left|u\right|^{1-k^{2}},\ V=v^{p_{k}}$ , then there exist two constants $0<\eta,s<1$ sufficiently small, the solution asymptotically converges to the $k$ -self-similar naked singularity spacetime with the rates:
(3.10)
$\sum_{0\leq i+j\leq 1}\left|\partial_{U}^{i}\partial_{V}^{j}(\phi-\phi_{k}-c_{\infty})\right|$
$\lesssim\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}^{1-s}V^{\eta-i-q_{k}j},$
(3.11)
$\sum_{0\leq i+j\leq 1}\left|\partial_{U}^{i}\partial_{V}^{j}(r-(1+c_{0})r_{k})\right|$
$\lesssim\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}^{1-s}V^{1+\eta-i-q_{k}j},$
(3.12)
$\sum_{0\leq i+j\leq 1}\left|\partial_{U}^{i}\partial_{V}^{j}(m-(1+c_{0})m_{k})\right|$
$\lesssim\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}^{1-s}V^{1+\eta-i-q_{k}j},$
(3.13)
$\sum_{0\leq i+j\leq 1}\left|\partial_{U}^{i}\partial_{V}^{j}\left(\mu-\mu_{k}\right)\right|$
$\lesssim\left\|\phi_{p}^{0}\right\|_{\bar{\mathcal{C}}_{N}^{p_{k},\delta}}^{1-s}V^{\eta-i-q_{k}j}.$
•
(Asymptotic flatness) The spacetime $(r,\phi,m)$ is asymptotically flat in the sense that
$\lim_{v\rightarrow\infty}r(u,v)=\infty,\quad\lim_{v\rightarrow\infty}m(u,v)<\infty,\quad\left|\partial_{v}^{i}\phi\right|(u,v)\lesssim v^{-1-i},\ 1\leq i\leq 2,\quad-1\leq u<0.$
In this paper, we break down the proof of this main theorem into two parts: the proof of the nonlinear result for the interior region (Theorem 3.2), and the gluing for the exterior region (Theorem 3.3). In the next few sections, we state the main results for each step.
3.2 Nonlinear stability result for the interior region

