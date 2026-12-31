# 50.0 Two independent checks

**NUMERICAL.** I ran [code/check4.js](code/check4.js) in plain V8 and saved [28 records](code/check4.jsonl) in batches of four. These are consistency checks, with no interval certification. They do not establish theorems.

## 50.1 Almost null diamonds

**NUMERICAL.** In $g=T(-dT^2+dx^2)$ in four dimensions take endpoints at times $1,1-h$ with spatial separation $bh$. I computed the ratio of the physical volume of the diamond to $\pi/24$ times the fourth power of the direct proper length. I integrated the conformal weight $T^2$ over flat boosted balls and found the geodesic momentum by bisection from the mean coordinate speed. I used 512-panel Simpson quadrature. For the length divided by $h$ the integrand at $T=1-hx$ was $T/\sqrt{P^2+T}$, with $P$ the conserved spatial momentum. The first implementation used the wrong radius on the upper half of the diamond and disagreed at nonzero boost. I fixed it to $\min(t,1-t)$ for the spatial moment and reran all cases. Only corrected results are in the file.

| $b$ | (ratio minus one) divided by $h^2$, $h=.01$ | small-step prediction |
|---|---:|---:|
|0|0.0589215|0.0583333|
|0.8|0.0535341|0.0530000|
|0.99|0.0506713|0.0501658|
|0.999999|0.0504995|0.0500000|

**HEURISTIC.** For this check I used the second-order expression of 46.3 with $\mathrm{Ric}_{TT}=3/2$ at the initial point and the leading displacement $h(1,b,0,0)$, predicting $(7-b^2)/120$. The predicted coefficient stays positive up to the null limit. The theorem only needs a lower bound.

## 50.2 Principal directions

**NUMERICAL.** I set $p=(-u,1+u,u(1+u))/(1+u+u^2)$ and initialized a Kasner null ray in the zero-tide direction of 49.2 at $T=1$. The output tide is the absolute screen eigenvalue difference for the electric matrix multiplied by $T^2$ before restricting. For $u=1.01,2,5,20$ the values at $T=.8$ were respectively 0.001232, 0.034209, 0.012834 and 0.001052. The near-degenerate cases illustrate why the argument takes a limit with distinct exponents.

