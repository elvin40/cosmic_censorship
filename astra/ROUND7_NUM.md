# 75.0 Conditioning of angular recovery

**NUMERICAL.** [Code](code/inverse7.js) and [saved rows](code/inverse7.jsonl). I used double precision V8 with Gauss–Legendre quadrature at 128 and 256 nodes, saving after each degree. For the Legendre mode $P_l$ the measured quantity is the boosted third moment from 71.1,
\[
 \int_{-1}^1 P_l(x)(x-v)^3/((1-v^2)(1-vx))\,dx .
\]
This is a local angular calculation, with no spacetime simulation.

| Degree | $v=0.6$ | $v=0.9$ | $v=0.99$ |
|---:|---:|---:|---:|
| 4 | .022298 | .010808 | .00059860 |
| 8 | .00020339 | .0012431 | .00025939 |
| 16 | 2.2443e−8 | 2.1560e−5 | 6.1826e−5 |
| 24 | 2.816e−12 | 4.2369e−7 | 1.6510e−5 |
| 32 | unresolved | 8.7868e−9 | 4.6361e−6 |

**NUMERICAL.** The degree 32 value at speed .6 changes sign across the quadratures at magnitude below $4\cdot10^{-16}$. It cannot be reliably read as zero. **HEURISTIC.** Modest boosts lose sensitivity to high angular frequencies. This suggested testing strong recovery directly with oscillating data.
