# 57.6 Barrier stress test

**NUMERICAL.** I evaluated the sign used in 57A directly in V8. [Code](code/vlasov5.js) and [output](code/vlasov5.jsonl) are plain text. I used $N=1$ and scanned 2,049 logarithmically spaced radii between $R$ and $10^5 R$, and 201 equally spaced enclosed masses from zero to one. The quantity minimized was
\[
 (r-2)\left[\frac{L_0}{L_0+r^2}-(1-x)\frac{m}{r-2m}-x r F'(r)\right],
 \qquad x=\tanh\left(F(r)-\tfrac12\log(1-2m/r)\right).
\]
This is the worst angular momentum, ignoring the nonnegative matter integral at contact. It is a test of the barrier and not a spacetime simulation. The two residuals in the data are positive when (57.1) passes.

| $R$ | $\delta$ | $L_0$ | $D$ | minimum | first grid radius allowing $x=-0.8$ initially even at $m=1$ |
|---|---|---|---|---|---|
| 3.1 | .05 | 1e8 | 300 | .05052 | 25.81 |
| 3.5 | .2 | 1e7 | 200 | .20043 | 25.46 |
| 4 | .5 | 1e6 | 100 | .50018 | 27.05 |
| 6 | 1 | 1e5 | 60 | .99555 | 31.15 |
| 3.1 | .05 | 100 | 300 | −.83819 | none |
| 3.1 | 2 | 1e8 | 300 | −.80476 | 70.99 |

**NUMERICAL.** The last two choices intentionally violate the sufficient hypotheses. The small angular momentum case fails at large radius. The large exponent case fails at the inner edge. Neither failure demonstrates a counterexample to censorship.
