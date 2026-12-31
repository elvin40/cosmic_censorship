// Numerical diagnostic only. Supply emit(line) as in the workspace runner.
emit("samples,largest_common_gain_on_circle,smallest_best_eigenvalue_over_sign_square")
for(const n of [41,101,401,1001]){
  let gain=-Infinity, eig=Infinity
  for(let i=0;i<n;i++){
    const t=2*Math.PI*(i+0.37)/n
    const x=Math.cos(t), y=Math.sin(t)
    gain=Math.max(gain,.8*(x*x+y*y)-Math.abs(x*x-y*y)-Math.abs(2*x*y))
    for(let j=0;j<n;j++){
      const a=2*i/(n-1)-1,b=2*j/(n-1)-1
      const u=.8-a,v=.8+a,w=-b
      const top=(u+v+Math.hypot(u-v,2*w))/2
      eig=Math.min(eig,top)
    }
  }
  emit([n,gain,eig].join(","))
}
