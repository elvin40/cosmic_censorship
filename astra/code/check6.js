// Streaming numerical checks for 60, 61 and 62. No packages.
function evaluate(j) {
  const h=.06, k=2*h/(1-2*h), v=.99;
  const N=2**j;
  let S=0;
  for(let i=1;i<N;i++) S+=1/Math.sin(Math.PI*i/N);
  let axial=1,equatorial=1,split=0;
  for(let i=1;i<N;i++){
    const a=Math.PI*i/N,b=1/(Math.tan(a)*S),w=1/(S*Math.sin(a));
    axial+=w/(.65-b);
    equatorial+=w/Math.hypot(.65,b);
    split+=3*w*b*b/(36+b*b)**2.5;
  }
  const B=10**(-j), tTransition=B**.25, twist=4*Math.sqrt(B)/(1+B);
  return {N,outerPole:1/(Math.tan(Math.PI/N)*S),
    fractionalAxis:axial/(1+1/.65)-1,fractionalEquator:equatorial/(1+1/.65)-1,
    hessianSplit:split,twist,tTransition,
    logCoefficient:2*h+4*h*(1+k)/(1-k)+4*k/v};
}
if(typeof console!=="undefined") for(const j of [5,8,11,14,17]) console.log(JSON.stringify(evaluate(j)));
