// ECMAScript. Run in node to produce one JSON object for each choice.
function screen(R,d,L,D){
  const H=r=>1-2/r;
  const F=r=>0.5*Math.log((1+L/(r*r))/(1+L/(R*R))) +
             (2+d)*0.5*Math.log(H(r)/H(R));
  const test1=L/(L+D*D)-(1+d)/(R-2);
  const test2=-Math.atanh(1/(1+d))-(F(D)-(3+d)*0.5*Math.log(H(D)));
  let min=Infinity,worstR,worstm,first=null;
  for(let i=0;i<=2048;i++){
    const r=R*Math.pow(1e5,i/2048),omega=L/(L+r*r);
    const S=(2+d)/(r-2)-omega;
    if(first===null&&Math.tanh(F(r)-0.5*Math.log(H(r)))<-.8)first=r;
    for(let j=0;j<=200;j++){
      const m=j/200;
      const x=Math.tanh(F(r)-0.5*Math.log(1-2*m/r));
      const residual=(omega-(1-x)*m/(r-2*m)-x*S)*(r-2);
      if(residual<min){min=residual;worstR=r;worstm=m}
    }
  }
  return {R,d,L,D,test1,test2,min,worstR,worstm,first};
}
const cases=[[3.1,.05,1e8,300],[3.5,.2,1e7,200],[4,.5,1e6,100],[6,1,1e5,60],[3.1,.05,100,300],[3.1,2,1e8,300]];
for(const c of cases) console.log(JSON.stringify(screen(...c)));
