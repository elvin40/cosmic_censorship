// Each row can be evaluated independently. No packages.
function sample(k) {
  const t=10**(-k), tau=-Math.log(t), c=0.5;
  const A=tau-Math.log(Math.cosh(c*tau)/c);
  const velocity=1-c*Math.tanh(c*tau);
  function X(theta) {
    const U=Math.exp(A)*theta;
    return 1+velocity*(1-U*U)/(1+U*U);
  }
  return {k,axis:X(0),causal:X(t),transition:X(Math.sqrt(t)),fixed:X(0.05)};
}
const rows=[2,4,6,8,10,12].map(sample);
if(typeof console!=="undefined") for (const row of rows) console.log(JSON.stringify(row));
