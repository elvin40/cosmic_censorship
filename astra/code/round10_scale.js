// Run in JavaScript with an emit(line) callback. Dimensionless scale test in section 101.
// Compare beta with theta/100 at final e. This is not the actual K h budget.
emit("e,alpha,theta_final,minus_log10_r_for_beta_eq_theta_over_100,theta_at_half_parameter,theta_at_quarter_parameter")
for(const e of [.1,.05,.02,.01,.005,.001,.0001]){
 const a=x=>2*x*x/(1+x+Math.sqrt(1+2*x-3*x*x));
 const alpha=a(e), base=x=>(1-a(x))*Math.expm1(Math.LN2*a(x));
 const theta=base(e), logr=Math.log(theta/100)/alpha;
 const signal=x=>base(x)*Math.exp((alpha-a(x))*logr)
 emit([e,alpha,theta,-logr/Math.LN10,signal(e/2),signal(e/4)].join(","))
}
