# 39.0 Numerical record

**NUMERICAL throughout.** All outputs are exploratory floating-point calculations. No interval enclosures are claimed. In particular a stopped evolution does not diagnose a singularity, and finite grids do not test an infinite-time limsup. None of the proofs depends on these numbers.

## 39.1 Reproduction and data

[code/cone3.js](code/cone3.js) contains the functions. The runs used the isolated JavaScript engine, with ordinary binary64 arrays and no package imports. Each line in the JSONL files stores an expression and its result. To reproduce a line, concatenate the source text, a newline and the recorded `expr` as the body of a JavaScript function with no arguments and evaluate that function. For example the expression for one test is

    return operator(800,1.3264,80)

The individual outputs were appended after each run or small batch. The original mass file predates the addition of the G field, and the shell file predates the fourth return value. The old first three shell outputs are unchanged. The two invalid preliminary slice files are identified in 39.5.

The core evolves $\lambda,j$ from $r(0,v)=v$ on a moving triangular mesh $u=i/n$, $v=k/n$. On each cut trapezoids integrate $r$, $r\phi$, $\log(D/\lambda_{\rm axis})$ and $Y$ of 31.2. The right sides are $-\lambda Y/r^2$ and $Y(j-\phi)/r^2$. The step in $u$ uses Euler prediction and trapezoidal correction with the advanced axis index. Axis values use the regular zero limit of these right sides. The return array is maximum sampled $\mu$, last index, and smallest updated $\lambda$. Stop checks include $\mu\ge0.95$, tiny axis expansion or nonpositive predicted expansion. These checks are numerical safeguards only. All amplitude tests in this scheme are made at the same physical labels. A Gaussian is used directly on the finite interval. It need not be flat near the initial vertex.

## 39.2 Differential tests

[Amplitude data](code/amp3.jsonl) include eight amplitudes, 400 coarse random six-pulse profiles with seed 781, and three resolutions near the rapid drop of the Gaussian expansion. The random trial chooses a lower amplitude by eight bisection steps using a cutoff on compactness and minimum expansion, then compares that amplitude and 97 percent of it when positive. This is a biased sample of regular prefixes. For $t>s$ the two positive violations tested are
\[
       \lambda_t-\lambda_s,\qquad
       \lambda_t-\lambda_s+(1-\lambda_s)[(t/s)^2-1].
\]
The fields d and sharp record their maxima clipped below at zero, with locations where and wt. The largest second violation was below $2\cdot10^{-15}$. This gives no sign guarantee near zero. The two slot arrays A and B give the individual evolution diagnostics.

[Slope files](code/slope3.jsonl) and [amplitude band](code/band3.jsonl) test (29.2). Rows give $u$, $\lambda(u,1)$, $\lambda(u,u)$, maximum cut compactness, and two triples for those two expansions. Each triple is $(-\ell_s,\ell/(-\ell_s),\ell\ell_{ss}/\ell_s^2)$ using centered first and second differences. An absent triple indicates insufficient output. These are derivatives in absolute amplitude. At $s=1.3264$, $u=0.92$, step $2\cdot10^{-6}$, the results on the outer ray were

| $n$ | $\lambda$ | $-\ell_s$ | $\ell/(-\ell_s)$ | curvature ratio |
|---:|---:|---:|---:|---:|
|800|0.06716|602.8|0.0001114|−1.452|
|1600|0.05815|739.7|0.0000786|−1.392|
|2400|0.05614|776.6|0.0000723|−1.375|

Halving the parameter step at 1600 gave 739.4 and −1.392. With step $10^{-6}$, the curvature ratio stayed negative at the samples spaced $10^{-5}$ apart through $s=1.32643$ at 1600. The next sample had no complete stencil. The location of this loss varies with resolution. In particular we do not have the supremum in (29.2), a known last label, or an incomplete solution. The finite calculation supports testing sensitivity in addition to the size of the lapse.

## 39.3 The integrated cost and the signed operator

[Mass](code/mass3.jsonl) and [transfer](code/transfer3.jsonl) use the maximum over all positive grid radii on each cut in 27.1. The latter file records $G$ from 27.5 computed by differencing $\log(F/\lambda)$ at label 1. The time integral total uses trapezoids in $\log(1/r(u,1))$. The value bad estimates the time above 0.15 compactness on some sphere, min is the running minimum of total and gamma is $-\log\lambda(u,1)$. Results are in Sections 1.2 and 1.5 of the report.

[Operator](code/operator3.jsonl) uses $n/10$ time samples near midpoints in $u$ and cell weights in logarithmic time. For a fixed incoming label the map (30.1) factors into a time integral of
\[
              \frac{x b^2 a(H-3\mu)}{r^2 F^{3/2}}\,g
\]
and then on the output cut a radial integral in label with integrand multiplier $r/b$ and outer factor $\sqrt F/r$. This follows from $dy=b\,dv/x$. Here $a$ is normalized to one at the final label on each cut. This avoids interpolation between radial fractions. The vectors include square roots of the spacetime quadrature weights. The radial and time sums use half weight at the running endpoint, and the transpose reverses both sums. The code estimates the top eigenvalue of the symmetric part by 26 Lanczos steps from the actual mass vector followed by bisection on positive definiteness of the shifted tridiagonal matrix. No reorthogonalization or certification is used. Each of raw, cut and global gives the retained squared mass fraction, the pairing against the actual mass vector divided by its squared norm, and the estimated top eigenvalue. The projections remove only $B_0$ on each cut or on the whole interval. The field bnorm is squared.

| $n$ at $s=1.3264$ | raw | cut | global |
|---:|---:|---:|---:|
|400|1.433|0.721|1.139|
|800|1.469|0.746|1.163|
|1600|1.479|0.753|1.170|

[Memory](code/memory3.jsonl) evaluates the discarded term for $m=0$ in Section 33 as $\mathcal B_t R_{t-L}$ using a centered label derivative of $j$ with a backward three-point endpoint derivative. Rows give the starting $u$, log-time lag, mass norm squared, error norm squared and retained norm squared. At $n=2400$ and $u=0.8$ the full squared mass norm was 0.40345. Starting at 0.6, 0.4 and 0.2 gave squared discarded norms 0.54057, 0.05713 and 0.00160. The retained and discarded terms interfere. This tests the formula at finite times, without assuming the hypotheses of Theorem 33.


## 39.4 Trapping and last escape

[Shell](code/shell3.jsonl) integrates (35.3) directly across the packet. It uses $n$ steps on each side of the rectangle and trapezoids for the two radial integrals. The initial $j/s$ is a normalized bump proportional to $\exp(4-1/[t(1-t)])\cos(4\pi t)$ at $t=(v-1+\epsilon)/\epsilon$. The two output expansions are the minimum on the final cut and the value at its last label. The third number is the thin limit at the last label. At $B=0.6$, $z=\log(1/B)$, $n=400$ the latter limit is zero and the calculated endpoint expansions are −0.08234, −0.03840, −0.01858, −0.00914 for widths 0.04 down to 0.005 by halves.

[Brackets](code/bracket3.jsonl) bisect the last label of escape between two different finite tests. For a lower estimate require positive minimum expansion and $r(B,1)>2m(0,1)+z(\int h)^2$, using the initial mass bound in 36.2. The fourth shell output is this radius surplus. For the upper estimate use a trapped sphere on the cut. At $n=200$ the results were

| $z$ | $e^{-z}$ | width 0.02 | width 0.005 |
|---:|---:|---:|---:|
|0.49|0.612626|0.60358–0.60392|0.61036–0.61045|
|0.50|0.606531|0.59751–0.59786|0.60427–0.60436|
|0.51|0.600496|0.59151–0.59186|0.59824–0.59834|

These are numerical estimates of the two tests, not guaranteed enclosures. Resolution 100 gave differences below $3\cdot10^{-6}$ from 200 in these endpoints. The narrow-width midpoints give a centered slope of about −0.606, consistent with (37.1).

## 39.5 Exploratory fourth-order searches

[Quartic](code/quartic3.jsonl) and [thin pulses](code/pulse3.jsonl) use the formal expansion $\lambda=1-s^2 d+O(s^4)$ and $j=s h+s^3 Z+O(s^5)$. Write $M$ for the ordinary variance integral of $h$ on $[u,v]$ divided by $(v-u)^2$. The code accumulates $d_u=M$, $Z_u=M(h-\operatorname{avg} h)$, then includes the variations of both the variance and the factor $\lambda D/r^2$ using 28.1. Its outputs are quadratic coefficient, quartic coefficient and their ratio with the quadratic coefficient squared in the denominator. The grid uses left endpoints in outgoing time. Endpoint features only one or two cells wide are unreliable. Narrow pulses gave small positive total ratios. This motivated a direct calculation in the equations regular through trapping.

I also tried to assign the fourth coefficient to individual earlier times by interchanging the two time integrations. The two files slice3.jsonl and slice3corr.jsonl are **invalid** and kept as a record of failed calculations. The running tail mean depends on the outer integration variable. Those attempts froze it incorrectly. The present slice4 routine stores three moments to handle the moving mean. [Exploratory results](code/slice3final.jsonl) and [refinement](code/verify3.jsonl) use this version. The second optimized profile at 150 cells kept a negative individual contribution at 1200 cells, with a positive total ratio about 0.172. Two other apparent negatives changed sign under refinement. I did not prove a sign claim from this redistribution. It is not used in any theorem.

