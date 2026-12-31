// Evaluate third boosted moment response of the Legendre mode P_l.
function poly(n,x){
 let a=1,b=x;
 for(let i=2;i<=n;i++){let c=((2*i-1)*x*b-(i-1)*a)/i;a=b;b=c}
 return [b,n*(a-x*b)/(1-x*x)];
}
function response(l,n,v){
 let sum=0;
 for(let i=0;i<n;i++){
  let x=Math.cos(Math.PI*(i+.75)/(n+.5));
  for(let j=0;j<7;j++){let [p,d]=poly(n,x);x-=p/d}
  let d=poly(n,x)[1], w=2/((1-x*x)*d*d);
  sum+=w*poly(l,x)[0]*(x-v)**3/(1-v*x)/(1-v*v)
 }
 return sum;
}
function row(l){
 return {l,tests:[.6,.9,.99].map(v=>({v,order128:response(l,128,v),order256:response(l,256,v)}))}
}
if(typeof console!=="undefined")for(let l of [4,8,16,24,32])console.log(JSON.stringify(row(l)))
