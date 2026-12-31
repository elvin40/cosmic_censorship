# Referee report on BH_SCALAR_FLAT_V2.md

## 0.1. Recommendation

**Theorems A and B are not proved by the text, even if the cited preprints are accepted as stated.**

I recommend a further revision. I would not reject the underlying mathematical strategy. Several of its most substantial ideas survive independent scrutiny. In particular, the two-stage elimination of parameters is a genuine improvement over version 1.

I found two problems in the definition of the nonlinear map. One is a double insertion of the early metric. The other concerns the regularity of the early cutoff at null infinity. The second problem affects the claimed mapping properties even after the first is corrected.

I also find that the extension of the vacuum estimates to the modified operator has been asserted more strongly than established. There is a substantial distinction between verifying its principal symbol and verifying the complete nonlinear parametrization theorem for it.

The construction underlying Theorem B has better support in the literature than the manuscript indicates. Several of its remaining problems admit relatively short repairs.

I find no counterexample to the underlying stability conjecture.

## 0.2. Summary of verdicts

| Item | Verdict |
|---|---|
| 1. The original principal-symbol objection | **CORRECT** |
| 1. The full repair of H1 | **GAP** |
| 2. Subtracting the early stress tensor | **CORRECT WITH REPAIR** |
| 2. The actual nonlinear map and its asserted support and expansion properties | **WRONG** |
| 3. Two-stage parameter elimination | **CORRECT**, conditional on the appropriate metric estimates |
| 3. Threshold \(3/2\) | **CORRECT** for this method |
| 4. Scalar stationary analysis and direct sum | **CORRECT WITH REPAIR** |
| 4. Complete coupled tame inverse | **GAP** |
| 5. Constraint propagation | **CORRECT** |
| 6. The affine-length estimate stated in A.4 | **CORRECT WITH REPAIR** |
| 6. Completeness in the usual cosmic-censorship formulation | **GAP** |
| 7. Theorem B | **GAP**, with substantial parts correct |
| 8. Interpretation as weak cosmic censorship | **CORRECT WITH REPAIR** |

## 0.3. Sources and scope

I used the following primary sources.

- [H1, Hintz, Nonlinear stability of subextremal Kerr black holes, version 2](https://arxiv.org/pdf/2606.28253v2).
- [H2, Hintz, (Non-)Linear waves on asymptotically flat spacetimes II, version 1](https://arxiv.org/pdf/2606.28008v1).
- [KU1, Kehle–Unger, Gravitational collapse to extremal black holes and the third law of black hole thermodynamics, version 2](https://arxiv.org/pdf/2211.15742v2).
- [KU2, Kehle–Unger, Event horizon gluing and black hole formation in vacuum](https://arxiv.org/pdf/2304.08455).
- [CD, Chruściel–Delay, On mapping properties of the general relativistic constraints operator in weighted function spaces, version 2](https://arxiv.org/pdf/gr-qc/0301073v2).
- [Luk–Oh, Global nonlinear stability of large dispersive solutions to the Einstein equations](https://arxiv.org/pdf/2108.13379).
- [Christodoulou, The global initial value problem in general relativity](https://www.math.tecnico.ulisboa.pt/~jnatar/nonarxivpapers/Christodoulou.pdf), for the definition of completeness used in discussing censorship.

I examined the relevant statements and portions of the proofs. I did not undertake an independent verification of the several hundred pages of microlocal estimates in H1 and H2.

I read the revision, the relevant material from version 1 and the first report, the version 2 checks and their log, and Lemma 3.1 of WCC_NEAR.md. I have not used the other local documents cited by the manuscript.

The checks in the version 2 directory verify some numerical inequalities, elementary expansions, and a finite-dimensional symmetry calculation. They do not verify the analytic implications at issue here.

For clarity, the principal references in the manuscript correspond to the following numbers in the PDF of H1.

| Manuscript | H1 PDF |
|---|---|
| Corollary 11.11 | Corollary 11.10 |
| Remark 11.12 | Remark 11.11 |
| Theorem 11.13 | Theorem 11.12 |
| Proposition 11.15 | Proposition 11.14 |
| Proposition 11.17, formal solutions | Proposition 11.16 |
| Definition 11.28 | Definition 11.25 |
| Remark 11.29, alternative gauge | Remark 11.27 |
| Lemma 11.31 | Lemma 11.28 |
| Corollary 11.49 | Corollary 11.46 |
| Definition 11.59 | Definition 11.56 |
| Theorem 11.62 | Theorem 11.59 |
| Definition 11.66 | Definition 11.63 |
| Lemma 11.68 | Lemma 11.65 |
| Corollary 11.69 | Corollary 11.66 |

I use the PDF numbering below.

---

# 1. The gauge-fixed operator of H1

## 1.1. The principal-symbol calculation

**CORRECT.**

H1 Definition 11.25, equation (11.83), puts the boost correction into the Ricci tensor while omitting it from the first argument of the gauge one-form.

The same distinction persists in the later augmented operators. In particular, it is present in (11.228) and (12.16). H1 Remark 13.4(2) explicitly describes the resulting gauge condition.

See [H1, pp. 243–245](https://arxiv.org/pdf/2606.28253v2#page=247) and [H1, pp. 292–295](https://arxiv.org/pdf/2606.28253v2#page=296).

Write
\[
g'=g-h_{\rm tot}.
\]

At a nonzero covector \(\xi\), the principal symbol of the linearization in the metric variable is indeed
\[
\mathsf P(\xi)u
=\frac12|\xi|_g^2u
-\xi\otimes_s\iota_{\xi^{\sharp_g}}G_gu
+\xi\otimes_s\iota_{\xi^{\sharp_{g'}}}G_{g'}u.
\]

The modified symmetric gradient in the gauge term has the same principal symbol as the ordinary symmetric gradient.

Let
\[
V_\xi=\{\xi\otimes_s\omega:\omega\in T^*M\}.
\]
This is four-dimensional. Direct contraction gives
\[
\mathsf P(\xi)|_{V_\xi}
=\frac12|\xi|_{g'}^2\,\mathrm{Id}.
\]
On the six-dimensional quotient by \(V_\xi\), the induced operator is
\[
\frac12|\xi|_g^2\,\mathrm{Id}.
\]

Consequently,
\[
\det\mathsf P(\xi)
=2^{-10}(|\xi|_{g'}^2)^4(|\xi|_g^2)^6.
\]

In general this is a two-cone system.

H2 Definition 5.18(1) requires a scalar principal symbol equal to a dual Lorentzian metric function. It contains no exception for a small nonscalar perturbation supported away from the characteristic boundary.

See [H2, Definition 5.18](https://arxiv.org/pdf/2606.28008v1#page=113).

Thus the inference immediately following H1 (11.85) is invalid as written.

The fact that \(h_{\rm tot}\) is finite-dimensional and supported in a transition region does not resolve this objection. The principal symbol is a pointwise property.

## 1.2. The stronger assertion about weak hyperbolicity

**CORRECT WITH REPAIR.**

The first report and the revision make a stronger assertion concerning a nonzero nilpotent symbol at common null covectors.

There is a straightforward algebraic example.

Take a Lorentzian metric \(g'\) and a small purely spatial perturbation
\[
g-g'=a\otimes_s b
\]
with \(a,b\) independent spatial covectors. Choose a null covector whose spatial direction is orthogonal to both.

Then \(\xi^{\sharp_g}=\xi^{\sharp_{g'}}\), and both quadratic forms vanish at \(\xi\). The symbol reduces to a map with image in the line generated by \(\xi\otimes\xi\), involving the difference of the two traces. It can be nonzero and square to zero.

This demonstrates the additional danger.

A universal statement about every nonzero correction in H1 requires a separate argument concerning the actual correction tensors. The two eigenvalues alone do not establish such a statement.

The simpler principal-symbol objection is sufficient. I would remove the universal weak-hyperbolicity assertion unless it is proved for the particular corrections being used.

## 1.3. The counterterm proposed in Remark 11.27

**CORRECT.**

The suggested correction is genuinely present in H1. It is Remark 11.27, rather than Remark 11.29 in the PDF.

For the first boost modification, H1 proposes using the full metric and adding the linearized gauge counterterm at the reference metric. It explicitly observes that this gives the linearization \(L_{g,g^0}\).

The extension of this prescription to all the components of \(h_{\rm tot}\) is natural.

Define
\[
\kappa(p)=D_1\Upsilon_{(g_{b_0},g_{b_0})}
           (h_{\rm tot}(p)).
\]
Then
\[
P_{\rm new}=\operatorname{Ric}(g)
-\delta^*_{g^0,E^C}
   \big(\Upsilon(g,g^0)-\vartheta_{\rm tot}(p)-\kappa(p)\big)
\]
has
\[
D_hP_{\rm new}=L_{g,g^0}.
\]

This establishes the scalar principal symbol. It also leaves the parameter derivatives at the exact zero perturbation unchanged, provided the initial family is zero there.

The candidate repair is mathematically sound at this level.

## 1.4. What the counterterm changes at timelike infinity

**CORRECT WITH REPAIR.**

The revision correctly identifies the transition-region support of the discrepancy
\[
\mathcal T=\Upsilon(g,g^0)
-\Upsilon(g-h_{\rm tot},g^0)-\kappa.
\]

Each term contains \(h_{\rm tot}\) and at least one further perturbation factor. At the interior of \(\iota^+\), two physical derivatives give two additional orders.

In particular, interaction of two leading \(t_*^{-1}\log t_*\) terms can produce
\[
t_*^{-4}(\log t_*)^2
\]
in the equation.

This does not affect the order-three calculation. It does affect the higher coefficients.

The manuscript is right that the order-three logarithmic cancellation survives. It is also right that the delicate estimate at \(\mathcal K^+\) in H1 Lemma 11.65 is unaffected directly. The added counterterm vanishes in a neighborhood of that face.

There is a bookkeeping qualification. The index set in H1 (11.87) is not automatically closed under every logarithmic product just described. Enlarging an auxiliary index set is permissible at the early stages of the linear analysis. It is necessary to propagate the enlargement through the later constructions and to distinguish the index set of the entire metric from that of the residual metric.

This distinction matters because the residual metric in H1 Section 12 excludes a leading \((1,1)\) term.

## 1.5. Does the repair establish all the conclusions of Lemma 1.3?

**GAP.**

The first insufficient sentence is the observation in the proof of Lemma 1.3 that the new expressions have the same index sets as the Ricci expressions already handled by H1.

The statement requires a proof at the level of the **parameter-dependent maps**. Matching differential order, support and minimum exponent is not enough.

There are three separate issues.

### 1.5.1. The background linear estimate

This part is satisfactorily justified.

H1 Proposition 11.6, Proposition 11.8, Corollary 11.10 and Theorem 11.12 concern \(L_{g,g^0}\). The repaired symbol meets the principal-symbol condition. The extra order-one logarithmic terms in the interior transition region have sufficient decay for H2.

Here I would accept the repair.

### 1.5.2. The successive elimination of metric parameters

The parameter-dependent source maps occur in H1 Lemmas 11.28, 11.41, 11.49, 11.57 and 11.65.

The revision has identified the important leading-order cancellations. It has not stated and proved a replacement for these lemmas in their full source spaces.

In particular, estimates of the form
\[
H_b^{k,(\mathcal E,6+\epsilon_+)}
\quad\hbox{and}\quad
\bigcap_{\epsilon>0}H_b^{k,(\mathcal E,6+\epsilon_+-\epsilon)}
\]
must be distinguished. A logarithm multiplying a remainder of critical Sobolev weight can lose the endpoint.

One can probably avoid the endpoint by choosing a hierarchy of intermediate weights. The proof must then use that hierarchy consistently.

The continuity of the finite-dimensional elimination maps must also hold in the topologies in which their asymptotic coefficients are extracted. The weak estimate of H1 Theorem 11.12 alone does not give this. The extraction estimates in the subsequent proofs do additional work.

### 1.5.3. The nonlinear parametrization

This is the most important missing verification.

H1 Theorem 12.3 constructs a map
\[
\Phi:\mathfrak D^\infty\longrightarrow
\mathcal X^\infty\oplus\mathfrak P\oplus\mathfrak Q^\infty
\]
whose nonlinear error has no inadmissible expansion terms at \(\iota^+\).

The coefficients of the approximate solution are constructed successively. They depend on the nonlinear operator.

Changing that operator changes the map.

The revision's discussion of Lemma 12.2 gives a plausible reason that the recursion can be repeated. It does not prove the new version of Theorem 12.3 or the compatibility assertion in Theorem 12.8.

In particular, one cannot take the original map \(\Phi\) unchanged. At quadratic order the difference in the equation generally contributes at order four, whereas the final source space requires order \(5+\epsilon_+\).

What closes this gap is a modified parametrization theorem. It should explicitly give the new recursion at each exponent up to \(3+\epsilon_+\), establish closure of its index sets, and prove the linearized compatibility argument of Section 12.3 for the resulting map.

The source of the difficulty is visible in [H1, Sections 12.2–12.3](https://arxiv.org/pdf/2606.28253v2#page=308).

I regard the repair as promising. I do not regard Lemma 1.3 in its present form as a proof of every assertion it lists.

---

# 2. The early solution and the modified operator

## 2.1. What H1 uses the early vacuum equation for

**CORRECT WITH REPAIR.**

The manuscript has accurately identified an important feature of H1.

The relevant passages are the discussion of (11.90a–b), the assumption (11.225), Definition 11.63, equations (12.33a–b), Lemma 12.7 and the last section of the stability proof.

See [H1, pp. 245–246](https://arxiv.org/pdf/2606.28253v2#page=249), [pp. 292–293](https://arxiv.org/pdf/2606.28253v2#page=296) and [pp. 311–312](https://arxiv.org/pdf/2606.28253v2#page=315).

The early vacuum equation is used to make the output of the nonlinear map vanish on an initial interval. Its parameter derivative then has the analogous support property.

The late-time calculation of the model operators does not require the early metric to satisfy the vacuum equation. It requires the stationary Kerr model and the specified coefficient classes.

Thus the central observation in Lemma 1.4 is sound.

There remain two independent regularity requirements. The initial family must have the correct expansion at null infinity, and multiplication by the cutoff must preserve that expansion.

The second requirement is overlooked.

## 2.2. The stress subtraction itself

**CORRECT.**

Let \(\phi^e=\chi_-\phi_{-s}\). Assuming for the moment that all cutoffs preserve the required spaces, the definition
\[
P^\sharp=P-2d\phi^e\otimes d\phi^e
\]
is appropriate.

For the full field \(\phi=\phi^e+\widetilde\phi\), the first component of (1.7) is exactly the desired gauge-fixed Einstein–scalar equation.

Its derivative is
\[
DP^\sharp
-4d\phi\otimes_s d\psi
-4d\widetilde\phi\otimes_s d(\phi^e)'.
\]

In particular, the unsupported term involving only the early fields has disappeared from the source that is fed back into the metric inverse.

The two parameter-dependent terms in the scalar equation must be kept together. The revision does this correctly.

The problem identified by the first report in the version 1 source \(G\) has therefore been addressed at the algebraic level.

## 2.3. Double insertion of the early metric

**WRONG.**

The first failing line is the definition of the unknowns immediately preceding (1.7).

The manuscript simultaneously adopts the following conventions.

1. Its operator (1.4) already contains \(\chi_-h_{-s}\) in the metric.
2. Its map \(\Psi\) is the map of H1 Lemma 12.7.
3. It evaluates \(P^\sharp(\Psi(U))\).

H1 uses two related conventions at different stages of its proof.

In H1 (11.228), the operator contains the initial solution. In H1 (12.16), the operator omits it. H1 then adds the initial solution through
\[
\Psi(U)=(\chi_-h_{-S},0,0)+\Phi(U)
\]
in (12.34).

These cannot both be used at once.

Under the literal definitions of the revision, at \(U=0\) the metric is
\[
g_{b_0}+2\chi_-h_0.
\]

On the early interval this is generally not the prescribed solution \(g_{b_0}+h_0\).

Thus the claimed support property, the starting error in Theorem A, and the matching of the final solution to the initial data all fail under the displayed definitions.

This problem can be seen without matter. Take a nontrivial small vacuum solution whose perturbation has nonlinear self-interactions. Doubling its perturbation generally fails to solve the vacuum gauge-fixed equation.

**Repair.** Choose exactly one convention.

The simplest choice is to retain (1.4) with the initial term included, and feed the appropriately reconstructed \(\Phi(U)\) into that operator. Incorporate the boost derivative of the early metric into the parameter derivative of the operator.

Alternatively use the operator without the initial term and insert the initial term through \(\Psi\).

The later inverse argument must use the corresponding convention throughout.

## 2.4. The cutoff at null infinity

**WRONG.**

This is a more substantial issue.

H1 constructs the hyperboloidal time function \(\mathfrak t_*\) using H2 Lemma 5.16 with \(\ell_{\mathcal I}=1/2\). Near null infinity it has the form
\[
\mathfrak t_*
=t_*\left(1-\left(\frac{t_*}{r}\right)^{1/2}\right).
\]

See [H1, equations (11.3–4)](https://arxiv.org/pdf/2606.28253v2#page=224) and [H2, Lemma 5.16](https://arxiv.org/pdf/2606.28008v1#page=111).

It is a suitable time function. It is generally only conormal in the original smooth structure.

The revision explicitly chooses
\[
\chi_-=\chi_-(\mathfrak t_*).
\]

Put \(\rho=t_*/r\). At fixed positive \(t_*\), Taylor expansion gives
\[
\chi_-(\mathfrak t_*)
=\chi_-(t_*)-t_*\chi_-'(t_*)\rho^{1/2}
+O(\rho).
\]

Now take an allowed scalar radiation term
\[
\phi_{-s}=\rho F(t_*,\omega)+\cdots
\]
with \(F\) nonzero in the cutoff transition.

Then
\[
\chi_-(\mathfrak t_*)\phi_{-s}
=\rho\chi_-(t_*)F
-\rho^{3/2}t_*\chi_-'(t_*)F+\cdots.
\]

The exponent \(3/2\) is excluded by the revision's own scalar index set
\[
\mathcal E^\phi=(1,0)\cup\mathcal E^C,
\qquad \min\operatorname{Re}\mathcal E^C>3/2.
\]

This is an explicit counterexample to the claimed cutoff mapping property.

The error propagates to the scalar wave equation. The leading radiation operator does not annihilate a general term of order \(3/2\). It produces a term of order \(5/2\), also excluded by the proposed scalar source space.

The same issue occurs in the metric radiation components.

H2 itself distinguishes the rough hyperboloidal boundary from a smooth boundary when constructing smoothing operators in Section 12.2.

This issue also requires attention in the corresponding application of the cutoff in H1.

**Repair.** Use a cutoff smooth in \(t_*\) near \(\mathcal I^+\). Choose its transition in a strictly smaller interval inside the region where the initial solution exists. Use a partition of unity to join it to a cutoff in the hyperboloidal time away from null infinity.

Since \(\mathfrak t_*/t_*\) tends to one there, this can be done with a fixed support margin.

The supported spaces can still be defined using \(\mathfrak t_*\).

This repair preserves the proposed threshold \(3/2\). Enlarging the scalar index set by \(3/2\) would interfere with the argument for that threshold.

## 2.5. Conclusion on Lemma 1.4

The early stress subtraction is a good solution to the algebraic problem found in version 1.

The claim that the early vacuum equation enters through the initial support argument is substantially correct within the late-time analysis.

The actual nonlinear map remains defective until Sections 2.3 and 2.4 above are repaired.

---

# 3. The two-stage parameter choice and the threshold

## 3.1. The source spaces

**CORRECT.**

H1 Definition 5.3 introduces a component-dependent collection of index sets. In particular, the components \(00,0a\) and the angular trace have the improved index set \(\mathcal E^C\).

The trace-free angular components and the \(11\) component can contain ordinary order-one radiation terms.

For the source H1 Definition 5.13 specifies, in the \(11\) component,
\[
1+\big(
\mathcal E^C\cup(1,0)
\cup(1+(1-e^\Upsilon)\gamma^\Upsilon,0)
\big).
\]
The other components have \(\mathcal E^C+1\).

See [H1, Definition 5.3](https://arxiv.org/pdf/2606.28253v2#page=89) and [Definition 5.13](https://arxiv.org/pdf/2606.28253v2#page=101).

The final metric source space really is
\[
\mathcal F^k
=H_b^{k,((\langle\mathcal E^C+1\rangle',
                   4+\epsilon_{\mathcal I}),
                   5+\epsilon_+,4+\epsilon_{\mathcal K})}.
\]
It has supported character at the initial boundary.

The revision uses the correct late-time orders.

## 3.2. The minimum scalar exponent

**CORRECT WITH REPAIR.**

The proposed choice
\[
z_*=\min(2,\min\operatorname{Re}\mathcal E_0)
\]
is compatible with the construction of the exterior index set.

Choose \(\gamma^\Upsilon\) so small that
\[
1+2\gamma^\Upsilon<z_*.
\]

The operations in H1 Definition 5.3 and (5.70) do not force an exponent below \(z_*\) into \(\mathcal E^C\). In particular, the order-one radiation exponents first enter the improved component class through products of total degree at least two.

One incorrect assertion occurs in Theorem 3.2, step 3, of the revision. It claims
\[
2\mathcal E_0+2\subset\mathcal E_0+3
\]
from the minimum-exponent inequality.

That implication is false for general index sets.

For example, take the additive index set generated by \(1.6\) and by the required integer shifts. Then \(3.2\in2\mathcal E_0\), whereas \(2.2\) need not belong to \(\mathcal E_0\).

The minimum exponent controls the decay of remainders. It does not prove this inclusion of index sets.

The repair is to retain the actual nonlinear exponent sums when extracting the expansion. The assumed additive closure gives \(2\mathcal E_0\subset\mathcal E_0\). At any prescribed finite stage, terms above the target weight can instead be estimated as remainders.

For the application with minimum exponent strictly above \(3/2\), one can also reduce \(\epsilon_0\) for the intermediate construction so that the first quadratic exponent is beyond \(3+\epsilon_0\).

## 3.3. The scalar stress at null infinity

**CORRECT.**

With the cutoff repaired, write
\[
\phi=r^{-1}F(t_*,\omega)+\cdots.
\]

The derivative in the \(1\) direction does not improve the null-infinity weight. The \(0\) derivative and normalized angular derivatives improve it by one order.

Hence
\[
(d\phi\otimes d\psi)_{11}
\]
has exponent set contained in
\[
(2,0)\cup(\mathcal E^C+1).
\]

For the non-\(11\) components, the extra derivative gives the required inclusion in \(\mathcal E^C+1\).

The mixed terms in the scalar wave operator also have the correct structure. The potentially dangerous contributions are
\[
u_{00}\partial_1^2\phi,
\qquad
\partial_1u_{00}\partial_1\phi.
\]
The improved order of \(u_{00}\) is precisely what is needed.

The scalar row has the same structural advantage as the trace-free metric row.

I find no missing order-two source in a forbidden component.

## 3.4. The scalar stress at the two late-time faces

**CORRECT.**

The decomposition
\[
\widetilde\phi=\chi_{\mathcal K}c(t_*)+w
\]
is important.

At \(\iota^+\), one derivative of the scalar improves its order from \(\beta\) to \(\beta+1\).

At \(\mathcal K^+\), the derivative of the constant spatial state has order \(\beta+1\). The derivatives of \(w\) have order at least \(\kappa\). With
\[
\kappa=\beta+1-\eta_0
\]
this gives the following products.

| Expression | \(\iota^+\) order | \(\mathcal K^+\) order |
|---|---:|---:|
| \(d\phi\) | \(\beta+1\) | \(\kappa\) |
| \(d\phi\otimes d\phi\) | \(2\beta+2\) | \(2\kappa\) |
| First estimate of \(d\phi\otimes d\psi\) | \(2\beta+2\) | \(2\kappa-3/2\) |
| Improved estimate of \(d\phi\otimes d\psi\) | \(2\beta+2\) | \(2\kappa\) |

The final metric source requires
\[
2\beta+2>5+\epsilon_+,\qquad
2\kappa>4+\epsilon_{\mathcal K}.
\]

These hold for sufficiently small positive weights whenever \(\beta>3/2\).

The first estimate of the mixed product generally fails the final \(\mathcal K^+\) requirement. It satisfies the weaker requirement used in the first elimination of parameters.

This is the key observation of version 2.

## 3.5. What H1 actually says about the first parameter choice

**CORRECT.**

H1 Proposition 11.34 allows a source \(f_1+f_2\) with
\[
f_1:\quad
(\langle\mathcal E^C+1\rangle',4+\epsilon_{\mathcal I}),
\quad4-\epsilon,\quad\alpha_{\mathcal K},
\]
for every \(\epsilon>0\), where
\[
2<\alpha_{\mathcal K}<2+\epsilon_{\mathcal K}.
\]

The other source summand admits suitable asymptotic terms at \(\iota^+\).

H1 Corollary 11.46 eliminates the boost, the four Kerr parameters, and the stationary and logarithmic center-of-mass motions.

The finite-dimensional space here is
\[
\mathcal S_1\oplus\mathbb R^4
\oplus\mathcal S_1\oplus\mathcal S_1.
\]

The most important reference is Step 1.1 of the proof of H1 Theorem 11.59. It explicitly permits arbitrary choices of the higher parameters before determining the lower ones.

See [H1, Corollary 11.46](https://arxiv.org/pdf/2606.28253v2#page=266) and [Theorem 11.59, Step 1.1](https://arxiv.org/pdf/2606.28253v2#page=285).

Thus the revision is using an actual feature of the proof.

For the first estimate of \(G\),
\[
2\beta+2>5,\qquad
2\kappa-\frac32>\frac52.
\]
Both requirements of the weaker source space hold.

The distinction between the two source spaces is correct.

## 3.6. The first finite-dimensional equation

**CORRECT**, given the repaired metric estimate.

Fix \(e=p'^{>0}\). Write the coupled forward response as
\[
G(a,e)=G_0+G_a a+G_e e.
\]

Let \(A(F,e)\) denote the lower-parameter extraction map for the metric equation.

The required equation is
\[
a=A(f+G(a,e),e).
\]

The coefficient of \(a\) on the right is small in a fixed finite-dimensional norm. The system therefore has a unique solution.

The resulting metric unknown has positive \(\mathcal K^+\) order. This is sufficient to improve the right-hand side of the scalar equation to the strong space \(Z^\infty\).

The improved scalar estimate then gives \(G\in\mathcal F^\infty\).

I see no loss-of-derivatives iteration in this argument. The fixed-point equation really is finite-dimensional.

## 3.7. The second finite-dimensional equation

**CORRECT WITH REPAIR.**

The second equation
\[
e=e_H(f+G_e)
\]
is justified by the same argument.

Its solution gives a metric forward solution with positive \(\mathcal K^+\) order. The uniqueness of the lower parameter elimination, with \(e\) held fixed and \(f+G_e\) held fixed, forces the two lower parameter vectors to agree.

That proves the desired compatibility.

There is, however, an important error in how the manuscript describes uniqueness in H1.

H1 Corollary 11.66 literally states uniqueness of both \(p'\) and \(q'\). H1 Remark 12.9 subsequently acknowledges noninjectivity of the parametrization.

The literal uniqueness statement for \(q'\) is false.

For example, choose a nonzero smooth compactly supported variation of \(b_{\rm rem}\), with all other variations zero, and put
\[
h'=-h_{b,\rm rem}(q').
\]
Then (11.231) gives
\[
DP(h',0,q')=0.
\]
The compact time support makes the residual metric admissible in the stated remainder space.

This contradicts uniqueness of the pair in that unrestricted formulation.

The revision needs the uniqueness of the nondecaying parameter elimination, the uniqueness of the selected finite-dimensional parameter vector in Theorem 11.59, and a tame **choice** of a representation of the remaining solution.

It does not need uniqueness of all the \(q'\) components.

Use H1 Theorem 11.59 for the former assertion and the constructive conclusion explained in Remark 12.9 for the latter.

See [H1, Corollary 11.66](https://arxiv.org/pdf/2606.28253v2#page=298) and [Remark 12.9](https://arxiv.org/pdf/2606.28253v2#page=316).

## 3.8. Conclusion on the threshold

**CORRECT.**

The earlier threshold \(7/4\) arose from imposing the final metric source condition before eliminating the nondecaying modes.

The revision avoids that requirement.

I would accept the following precise conclusion.

> Given the requisite coupled tame forward estimate and the two metric parameter-extraction estimates for the repaired operator, the two-stage construction closes the weight inequalities for every \(3/2<\beta<z_*\).

This does not establish that \(3/2\) is an optimal threshold for the physical problem.

The extension to \(1<\operatorname{Re}z\le3/2\) remains an outline.

---

# 4. The scalar operator and the coupled linear estimates

## 4.1. Linearization at zero scalar field

**CORRECT.**

The linearized system at \(\phi=0\) is
\[
L_b\oplus\tfrac12\Box_{g_b}.
\]

At a nonzero scalar field, the off-diagonal entries are
\[
-4d\phi\otimes_s d\psi
\]
and
\[
\frac12\left(
u^{\mu\nu}\nabla_\mu\partial_\nu\phi+
\left(\nabla^\mu u_{\mu\nu}
-\frac12\partial_\nu\operatorname{tr}_g u\right)
\partial^\nu\phi\right).
\]

They are first order or lower in the unknown.

With the full-metric gauge, the coupled principal symbol is scalar.

The leading coefficients displayed in (1.14) are correct with the normalizations used in the manuscript.

Inserting the scalar component immediately before the \(11\) component preserves lower triangularity. The scalar diagonal entry is zero. The new zeroth-order matrix entries are strictly lower triangular.

These are the structural properties required by H2 Definition 5.18.

## 4.2. Scalar zero energy

**CORRECT WITH REPAIR.**

H2 Theorem 12.2 proves zero-admissibility of the scalar wave operator in the specified range of weights.

Its proof explicitly invokes scalar mode stability, including the zero-frequency result. It also explains the complex-frequency argument.

See [H2, Theorem 12.2](https://arxiv.org/pdf/2606.28008v1#page=237).

The zero-energy indicial roots are
\[
-\ell,\quad \ell+1.
\]
The interval \((0,1)\) is free of roots.

The manuscript should distinguish the indicial solutions \(r^\ell Y_\ell\), \(r^{-\ell-1}Y_\ell\) from global exact solutions of the Kerr zero-energy equation.

For example, the Schwarzschild radial equation for the decaying monopole has a logarithmic solution. The exact function \(r^{-1}\) does not solve that equation.

This terminology is easily repaired.

For weight \(s\in(-1,0)\), crossing the simple indicial root zero adds the constant state. The normal operator argument removes its leading constant coefficient, after which the decaying-kernel result applies.

The cokernel argument is valid once the density shift and the supported/extendible dual spaces of H2 Theorem 9.36 are included.

In particular, for the scalar operator one obtains the exact kernel
\[
\ker\widehat\Box(0)=\mathbb R
\]
in this mildly growing class, with a bounded normalized right inverse.

See [H2, Theorem 9.36 and Remark 9.37](https://arxiv.org/pdf/2606.28008v1#page=197).

The normalization by zero mean on a fixed sphere is legitimate.

## 4.3. The direct-sum admissibility argument

**CORRECT.**

H1 Theorem 10.1 gives two-admissibility with margin one and the stated positive loss.

H2 Theorem 12.2 gives zero-admissibility for the scalar block.

The manuscript's use of margin two for the combined operator is valid. In the incoming radial inequality the change from weight \(-2\) to weight zero is exactly compensated by the margin. The outgoing inequality becomes stronger.

The threshold at the horizon is also sufficient, and the direct-sum fiber inner product preserves the trapping estimate.

The scalar component is symmetric. Its addition causes no new upper bound on the trapped-set skew-adjoint part.

See [H1, Theorem 10.1](https://arxiv.org/pdf/2606.28253v2#page=203) and [H2, Definitions 5.11–5.13 and Remark 5.14](https://arxiv.org/pdf/2606.28008v1#page=108).

The conversion to unweighted b-density is correct. H2 (11.6a) gives the weak orders
\[
1-,\quad \frac12-,\quad-\frac32
\]
when the parameters are chosen as in H1.

## 4.4. Lemma 4.1

**CORRECT WITH REPAIR.**

H2 Remark 13.22 by itself does not imply the full lemma. Its displayed scalar result has the restrictions
\[
1<\beta_{\mathcal K}<\beta_+<\beta_{\mathcal I}<2.
\]

The revision uses the proof of the preceding theorem to go beyond those restrictions.

That extension works in the relevant range.

After removing the formal null-infinity solution, the source has orders
\[
4+\epsilon_{\mathcal I},\quad\beta'+2,\quad\beta_{\mathcal K}.
\]

H2 Proposition 13.9 requires
\[
4+\epsilon_{\mathcal I}
\ge \beta'+2-\min(\beta_{\mathcal K},1-\epsilon).
\]
This is satisfied.

For \(0<\beta_{\mathcal K}<1\), the gap condition for Proposition 13.18 is
\[
0<\beta'-\beta_{\mathcal K}<1.
\]

For \(1<\beta_{\mathcal K}<2\), the zero-frequency coefficient is first solved with weight \(\beta'-1\in(0,1)\). The remainder has the same gap condition.

The inverse transform requires matching the two zero-frequency traces. They agree because the zero-energy inverse and the source trace agree on the two sides.

The high-energy tame estimate also needs strong trapping admissibility. H2 verifies it for the scalar operator. The apparent derivative loss proportional to the regularity order is bounded by choosing the auxiliary loss inversely proportional to that order.

See [H2, Sections 13.2–13.5](https://arxiv.org/pdf/2606.28008v1#page=249), especially Propositions 13.9, 13.11, 13.16, 13.18 and Corollary 13.17.

The formal solution at null infinity is the scalar version of H1 Proposition 11.16. Its only relevant radiation root is one. Since the scalar source begins with \(\mathcal E^C+1\), the possible extra order-one exponent from the tensor \(11\) source is absent.

One should state explicitly that the scalar version of the final null regularity argument uses the two-direction integration in the proof of H1 Proposition 11.14. A single forward integration can lose the timelike weight.

I find the scalar argument convincing after these additions.

## 4.5. Lemma 4.2

**CORRECT.**

This is one of the strongest parts of the paper.

For the localized field \(v=\chi_1\psi\), write
\[
\widehat\Box(0)v=F.
\]

The source terms have the claimed orders
\[
(\beta+2,\kappa),\qquad
(\beta+2,\beta_{\mathcal K}+1),\qquad
(\beta+2,\infty).
\]

The hypothesis \(\beta_{\mathcal K}>\kappa-1\) suffices.

The relation
\[
\rho_+^{\beta+2}\rho_{\mathcal K}^\kappa
=t_*^{-\kappa}\rho^{\beta+2-\kappa}
\]
in the localized region gives the spatial weight
\[
s=\beta-\kappa\in(-1,0).
\]

The normalized zero-energy inverse then yields a function \(w_0\) with the required directional weights.

The difference \(v-w_0\) is spatially constant. Estimating it on a region with \(r\asymp t_*\) gives the claimed order \(\beta\) of that constant.

The proof correctly uses the growing zero-energy space to improve the spatially nonconstant part of the solution.

The scalar norm should be made explicit. One may work with pairs \((c,w)\) and the sum of their norms. The representation need not be unique. The normalized construction gives a tame selection.

## 4.6. Proposition 4.3

**CORRECT**, given Lemma 4.1 with its tame bounds.

The metric difference relative to Kerr has one order less an arbitrarily small loss at \(\iota^+\) and \(2+\epsilon_{\mathcal K}\) orders at \(\mathcal K^+\).

The first improvement yields the admissible pair
\[
\left(\frac54,\frac12+\frac12\epsilon_{\mathcal K}\right).
\]
The second obtains the desired \(\beta\) and \(\kappa-3/2\).

The stronger source permits a further choice
\[
\kappa-1<\beta_{\mathcal K}<\beta,
\]
after which Lemma 4.2 applies.

The strict inequalities and the finite number of iterations are adequate.

In particular, no unproved nonlinear Price law is needed for this part of the argument.

## 4.7. Application of H2 to the coupled system

**CORRECT WITH REPAIR.**

The structure required by H2 is stronger than mere triangularity of a formal boundary matrix. It includes a remainder in a weighted edge-3b differential-operator class.

The new first-order coefficients gain sufficient powers of \(r^{-1}\) except for the displayed radiation terms. The latter have exactly the permitted normal form.

When an angular derivative is written as an edge derivative, one loses half a power of the original null defining function. The spare physical angular derivative supplies a full power. This leaves an admissible positive weight.

At timelike infinity the coefficients have sufficient decay. At the Kerr face the strict inequality
\[
\kappa>2+\epsilon_{\mathcal K}
\]
is decisive.

I would accept this application after an explicit statement of the coefficient remainder bound in the notation of H2 (5.25), and after repairing the early cutoff.

The two new rows do not create a new stationary bound state.

## 4.8. The exterior energy estimate

**GAP.**

The low-order computation is useful. Its main positive bulk terms have the correct signs. The small rescaling of the coefficient of \(\partial_0\) in the multiplier resolves the cross term involving \(A\).

The first unresolved part is the higher-derivative argument immediately following (3.6).

The text asserts that derivatives falling on the coefficients leave fewer derivatives on the solution and can be treated by interpolation.

For a variable-coefficient second-order operator,
\[
[V^k,a^{ij}\partial_i\partial_j]w
\]
contains terms of the form
\[
(Va^{ij})\partial_i\partial_jV^{k-1}w.
\]

These have \(k+1\) derivatives of the solution. They are at the differentiated energy order. Interpolation with lower-order norms alone does not control them by an arbitrarily small constant.

A proof requires a commuted energy argument which separates the small principal perturbation, the known smooth background, and the high-regularity coefficient factor. It must preserve a fixed loss independent of \(k\).

The statement of Proposition 3.1 is also too weak concerning the regularity of \(A,B\) and the class \(\mathcal C\). A bound on one derivative does not by itself imply a tame estimate at every higher order.

The relevant vacuum input in H1 is the full tame estimate (5.52). Its proof refers to the earlier exterior energy theory. See [H1, proof of Theorem 5.17](https://arxiv.org/pdf/2606.28253v2#page=105).

The scalar extension is plausible. The paper should either establish the appropriate general-bundle version of that theorem under the exact structural hypotheses, or provide the missing differentiated estimates.

The elementary current identity is insufficient for this purpose.

## 4.9. Theorem 3.2 and the early slab

**GAP.**

The componentwise null-infinity integration is well motivated. The additional scalar component has precisely the triangular position needed to repeat the argument.

The nonlinear existence and smooth dependence on the boost require the missing tame exterior estimate.

There is also a domain issue. The exterior domain of H1 Lemma 5.16 has a future boundary depending on the large radius \(r_0\). The manuscript passes directly from an estimate on that domain to existence on the entire prescribed early hyperboloidal slab.

Local existence on a compact region does not by itself cover a missing noncompact interval of retarded time near null infinity.

This can be addressed with the appropriate time translation and a finite-time construction of the initial data for that translated exterior problem, or with a direct exterior estimate up to any prescribed finite retarded time.

The transition of the gauge cutoff in the compact part must also be arranged so that the early and late gauge equations agree on their overlap.

These details are needed before the early family can be used as an input to (1.7).

## 4.10. Tame inversion and the Nash–Moser step

**GAP.**

After granting all the required estimates, the finite-dimensional argument of Section 5 gives the appropriate inverse structure.

There are still three functional-analytic points.

1. The parametrization must be the new one constructed for the repaired operator.
2. The supported spaces for \(c,w\) need specified norms and a tame selection of representatives.
3. The smoothing and support conditions must be checked for the actual nonlinear map.

The third point is worth emphasizing.

H2 Theorem 12.4 states a support-preservation condition for the right inverse at each allowed base point. The revision proves a conditional assertion requiring the base perturbation as well as the source to have the improved support.

Those assertions differ. For example, the term
\[
d\widetilde\phi\otimes_s d(\phi^e)'
\]
can be nonzero before the support of a newly prescribed source if the current iterate already has support there.

A simultaneous support induction in the actual smoothing iteration may suffice. The manuscript should state that version of the iteration and verify it. Alternatively it should construct a right inverse with the stronger support property.

See [H2, Theorem 12.4 and Proposition 12.6](https://arxiv.org/pdf/2606.28008v1#page=240).

I therefore cannot accept Theorem 5.3 and the subsequent application of Nash–Moser as completely established from the listed statements.

---

# 5. Constraint propagation and gauge

## 5.1. The Bianchi identity with scalar matter

**CORRECT.**

For the stated conventions,
\[
\delta_gG_g(2d\phi\otimes d\phi)
=2(\Box_g\phi)d\phi.
\]

The cancellation uses symmetry of the Hessian of a scalar.

Consequently the reduced Einstein equation and scalar equation imply
\[
\delta_gG_g\delta^*_{g^0,E^C}\eta=0.
\]

This is a homogeneous linear wave equation for \(\eta\), with principal metric \(g\).

Using the Einstein–scalar constraints gives
\[
(G_g\delta^*_{g^0,E^C}\eta)(\nu,\cdot)=0
\]
on the initial hypersurface.

The condition \(\eta=0\) there makes the tangential derivatives vanish. The remaining equations determine the normal derivative to be zero.

Uniqueness gives \(\eta=0\).

The scalar stress requires no additional gauge-damping term.

## 5.2. Gauge data and the boost

**CORRECT WITH REPAIR.**

H1 Proposition 5.25 is an algebraic construction of Cauchy data satisfying the gauge condition and inducing the prescribed first and second fundamental forms. Its construction does not require the vacuum constraints.

See [H1, Proposition 5.25](https://arxiv.org/pdf/2606.28253v2#page=113).

The scalar Cauchy derivative must of course be converted from the prescribed normal derivative using the chosen lapse and shift.

The pure wave-map gauge near the initial surface is natural when both the dynamical and reference metrics are pulled back. The scalar transforms by composition.

The modified gauge terms vanish near the initial surface as required.

Its application in the present proof still depends on resolving the double insertion and the early/late overlap issue. Those are defects in construction, rather than defects in the constraint-propagation identity.

---

# 6. Completeness of future null infinity

## 6.1. The estimate actually stated in Theorem A

**CORRECT WITH REPAIR.**

For the asymptotics asserted in Theorem A, the estimate
\[
|\Gamma|\lesssim r^{-2}
+r^{-1}(1+t_*)^{-1}
\]
is appropriate in the far exterior.

H1's component index sets exclude an order-one logarithm at null infinity. The order-one logarithm at punctured timelike infinity is confined to the cutoff transition.

The geodesic equation gives the bootstrap estimate
\[
|\dot\gamma(\lambda)-\dot\gamma(0)|
\lesssim
\frac1{r_1}
+\frac{\log(1+r_1)}{r_1}
\]
for \(0\le\lambda\le r_1/8\).

The initial direction should be specified as future ingoing, with the normalization used in the text. The estimates on the radial coordinate and the retarded time then follow by a standard continuation argument.

The constant \(1/8\) has no special significance.

This establishes the particular affine-length assertion in A.4, conditional on the metric asymptotics.

The numerical constants \(1/4\) and \(3/4\) used elsewhere for the timelike transition should either be tied to a chosen family of cutoffs or replaced by fixed suitable constants as in H1 Theorem 13.1.

## 6.2. Comparison with Christodoulou's definition

**GAP.**

The first report equates the estimate above with the usual formulation of completeness in Christodoulou's cosmic-censorship discussion. That identification is too quick.

The definition in [Christodoulou's account](https://www.math.tecnico.ulisboa.pt/~jnatar/nonarxivpapers/Christodoulou.pdf#page=5) involves a fixed outgoing boundary associated with a compact initial domain. One then considers larger initial domains and the ingoing null generators of their domains of dependence.

The normalization is made on the initial boundary. The affine length is measured from the intersection with the fixed outgoing boundary.

The revision proves an estimate from coordinate spheres on a prescribed retarded-time surface.

It has not shown:

- the existence and required completeness of the fixed outgoing null boundary;
- the relation between that boundary and the coordinate surface used in A.4;
- the uniform comparison of the two affine normalizations;
- persistence of the relevant generators on the boundary of the domain of dependence for the necessary length.

These requirements concern null hypersurfaces and their cut points. Existence of individual geodesics is weaker.

A proof should construct the large-radius incoming and outgoing null hypersurfaces, estimate their null second fundamental forms and the normalization of their generators, and show that the required portion remains free of cut points.

The available metric decay appears suitable. The argument has not been supplied.

Accordingly, I would sign A.4 as a specific quantitative statement. I would reserve the stronger assertion concerning complete null infinity in the censorship definition.

## 6.3. Black holes and trapped surfaces

**CORRECT WITH REPAIR.**

The sign of the normal to \(r=m_0\) follows from the strict subextremality condition and H2 Lemma 5.16.

There is a uniform region inside the event horizon of the reference Kerr spacetime where \(r\) decreases along future causal curves.

For general subextremal spin, the assertion about trapped surfaces deserves an explicit argument. One can choose a compact family of spacelike sections strictly inside the nondegenerate Kerr event horizon, with both null expansions strictly negative, and use their stability under \(C^1\) perturbation.

For the application near Schwarzschild this is elementary.

To transfer the conclusion to a maximal development, the inner boundary must be treated as a spacelike outflow boundary and the exterior identified by geometric uniqueness.

An artificial termination of a spacetime at a coordinate boundary would not, by itself, prove the existence of a black-hole region in its extension.

---

# 7. The collapse theorem

## 7.1. The reference collapse solution

**CORRECT WITH REPAIR.**

The literature supports the proposed reference solution more strongly than the manuscript recognizes.

KU1 Theorem 2A treats the Einstein–real-scalar characteristic gluing problem in spherical symmetry. The final sphere in its statement is a Schwarzschild horizon sphere.

Its proof uses the disjoint scalar pulses, Raychaudhuri equation and odd map described in WCC_NEAR.md Lemma 3.1.

More importantly, KU1 Corollary 2 constructs an interior slab by moving the final sphere slightly inside the horizon. The proof explicitly discusses uniformity of the local-existence width as the sphere approaches the horizon. Remark 5.3 records the Schwarzschild analogue.

See [KU1, Theorem 2A](https://arxiv.org/pdf/2211.15742v2#page=25), [proof of Corollary 1](https://arxiv.org/pdf/2211.15742v2#page=38), and [Corollary 2 and Remark 5.3](https://arxiv.org/pdf/2211.15742v2#page=42).

Thus the extension in WCC_NEAR.md Lemma 3.1 agrees with the published construction strategy.

Its additional endpoint condition \(r_v(1)=-\eta\) is compatible with the pulse argument. The positive initial expansion persists uniformly on the compact sphere of pulse coefficients.

One should take the characteristic regularity at least one derivative higher than the desired Cauchy regularity, as KU1 notes concerning the center.

KU2 gives a related vacuum construction. Its Theorem 1 and Corollary 2 concern finite regularity and use characteristic vacuum gluing. They provide a useful geometric comparison. They do not supply the high-regularity scalar reference data required here.

See [KU2, Theorems 1–2 and Corollary 2](https://arxiv.org/pdf/2304.08455#page=3).

I would accept the reference collapse datum with those inputs stated precisely.

## 7.2. The late Schwarzschild surface

**CORRECT.**

The replacement of the late surface in version 1 is an improvement.

In the Schwarzschild region, \(v-T\) is bounded below along the surface \(t_{\rm IVP}=T\).

In the compact radial interval between \(m_0\) and \(2m_0\),
\[
UV=(1-r/(2m_0))e^{r/(2m_0)}
\]
is bounded, while \(V\) tends uniformly to infinity with \(T\).

Hence \(U\) approaches zero uniformly there.

The availability of an exact Schwarzschild strip slightly inside the horizon ensures that the surface eventually fits into that strip.

For larger radii the exterior is already exact.

This establishes Lemma 7.2 given the reference solution.

The fixed time translation in this application does not generate the moving-weight difficulty discussed in Section 8.

## 7.3. Boosted backgrounds

**CORRECT WITH REPAIR.**

H1 does allow the relevant background metrics.

The pertinent sources are Lemmas 3.18–3.19, Remark 5.20, Theorem 5.23, and Section 5.7.1.

See [H1, Lemmas 3.18–3.19](https://arxiv.org/pdf/2606.28253v2#page=82), [Remark 5.20](https://arxiv.org/pdf/2606.28253v2#page=106), and [Section 5.7.1](https://arxiv.org/pdf/2606.28253v2#page=115).

The pullback of the background has a permitted order-one \(11\) component. The other relevant deviations gain a power.

The local solution in the spacelike cone can be constructed relative to this vacuum background, with the scalar added.

There is a coordinate qualification.

H1 distinguishes the coordinate
\[
t=t_*+r
\]
from Boyer–Lindquist time. The difference contains a logarithm.

The prescribed boost is an exact Lorentz boost in the former coordinates in the region where the cutoff is one. It is generally not an exact Lorentz boost in Boyer–Lindquist coordinates.

The manuscript should define the reference end by the actual embedding of the boosted Boyer–Lindquist slice into the H1 coordinate system. The transition between the two time coordinates must be included in the Taylor expansion.

The resulting index enlargement
\[
\mathcal E_0+\mathcal E_{\log},
\qquad
\mathcal E_{\log}
=\{(j,k):0\le k\le j\},
\]
is the correct one.

The inverse boost generally moves an asymptotically spacelike slice partly into the past of the original initial surface. One therefore needs the two-sided spacelike cone solution, which is available.

The boosted-end strategy is viable.

## 7.4. The topology of the data space

**CORRECT WITH REPAIR.**

The proposed topology is sufficient in principle.

The asymptotic index set and differentiability order are fixed before choosing the reference data. The leading reference parameters can vary independently of the faster-decaying remainder.

There are two details to correct.

First, an \(\epsilon\)-ball requires a common asymptotic chart and a common fixed exterior radius. A definition allowing the comparison radius to move arbitrarily with the pair of data is inadequate. It could fail to control a large perturbation in an escaping annulus.

Fix an exterior radius in a neighborhood of the reference datum. Use an ordinary \(H^D\) norm on the complementary compact set and the weighted expansion norm on the fixed exterior.

Second, the number of derivatives \(D\) in this topology should include any finite losses required to pass from the original data to the late surface. Merely reusing the minimum number \(d\) in Theorem A is not justified by the stated estimates.

Both changes are harmless.

There is also a minor error in the momentum discussion. An unboosted \(t_{\rm IVP}\) Kerr slice can have an order-\(r^{-2}\) extrinsic curvature term. H1 Lemma 3.13 explicitly allows it.

The vanishing of ADM momentum follows from the reference geometry and the faster decay of the difference. It does not generally follow from the absence of every \(r^{-2}\) term in \(k\).

The author's conclusion about the restricted character of the topology is correct.

## 7.5. Smooth spherical approximations

**CORRECT WITH REPAIR.**

The spherical constraint equations can be treated as ordinary differential equations using the free functions specified by the manuscript.

The regular-center conditions must be preserved by smoothing. This can be done using the appropriate parity of the free radial functions near the origin.

One should also specify the radial coordinate used for the approximation. In areal coordinates, a static Schwarzschild end should be compared in a common chart.

With these conventions, smoothing the compactly supported free data and solving the constraints produces smooth data close to the finite-regularity reference datum.

The change in the final mass is allowed in the asymptotic topology.

## 7.6. The global constraint deformation in Lemma 7.3, step 3

**GAP.**

The first failing line is the claim that surjectivity of the metric and extrinsic-curvature linearization follows from the vanishing of decaying adjoint solutions.

Triviality of the adjoint kernel establishes surjectivity only after the appropriate range and Fredholm properties have been established.

The manuscript refers to WCC_NEAR.md Lemma 1.2. That lemma is outside the permitted local material for this review. The argument reproduced in the present manuscript does not supply the missing functional analysis.

A satisfactory proof would specify the weighted spaces, the elliptic scalar-vector subsystem, the Fredholm range, the finite-dimensional complement and a bounded right inverse.

It should also distinguish constraint variations with the scalar held fixed from variations in all four data variables.

The proposed argument using variations
\[
\gamma'=v\gamma,\qquad k'=\mathbb LW
\]
and finitely many compactly supported corrections is a reasonable route.

There is an easier way of proving the particular conclusion about absence of symmetry. I give it in Section 7.8 below.

## 7.7. The four-dimensional obstruction on a Schwarzschild annulus

**CORRECT WITH REPAIR.**

The obstruction count is correct.

On an annulus in a positive-mass Schwarzschild slice, the vacuum Killing initial data consist of the static lapse and three rotations.

There are no translational or boost Killing fields. The mass being strictly positive is essential.

The local obstruction space therefore has dimension four. The ten-dimensional obstruction associated with the asymptotically Euclidean gluing construction would be inappropriate here.

The cited CD results appear in the arXiv PDF as **Theorem 5.9, Proposition 5.10 and Corollary 5.11**, not Theorem 6.9 and Corollary 6.11.

The former results provide the exponentially weighted projected solution and smooth extension by zero.

See [CD, pp. 25–27](https://arxiv.org/pdf/gr-qc/0301073v2#page=26).

There is a technical point in interpreting their projection.

Let \(x\) be a defining function of the two boundary components of the annulus. The projection is applied to a weighted constraint residual. After solving the projected equation, the physical residual is consequently an exponentially weighted combination of the four background KIDs.

Pair the physical residual with those KIDs. The resulting Gram matrix is positive definite.

At the Schwarzschild base point, the derivative of the compactly supported correction contributes zero to every such pairing, by integration by parts and the adjoint equation.

The remaining derivative is the outer boundary flux of the linearized Kerr data. On a stationary vacuum annulus that flux can be evaluated at infinity.

The mass variation pairs nontrivially with the static lapse. The rotation variations pair with the angular momentum variations
\[
\delta J_i=m\,\delta a_i.
\]

Thus, up to invertible normalizations, the derivative matrix is
\[
\begin{pmatrix}
c_0&0\\
0&c_1m\,I_3
\end{pmatrix},
\qquad c_0c_1\ne0.
\]

It is invertible.

Smooth parameter dependence follows from the projected implicit-function construction, with the background projection fixed.

This part of the proof should include the weighted pairing and the fixed-annulus choice explicitly. Once it does, the four-dimensional approach is sound.

## 7.8. Existence of data without symmetry

The pointwise symmetry argument in Lemma 7.3 is correct.

A unique nonzero maximum of the absolute scalar value fixes a point. A simple Hessian spectrum reduces the derivative of an isometry at that point to independent sign changes. A second scalar jet with nonzero components along all three eigendirections eliminates those sign changes.

The remaining defect in that construction is the unresolved global constraint deformation of Section 7.6.

There is a simpler repair, which avoids that deformation and CD altogether for the claim actually needed by Theorem B.

### 7.8.1. A direct construction by changing the initial hypersurface

Start with the smooth spherical approximation \(x_s\). Its exterior is exactly static Schwarzschild.

Choose a large annulus in this static region. Replace the initial slice there by a small graph
\[
t_{\rm BL}=f(x),
\]
with \(f\) smooth and compactly supported in the annulus.

The resulting induced data satisfy the constraints automatically. They agree with \(x_s\) on the interior and outside the annulus. The scalar field is unchanged.

Choose the support of \(f\) to be a union of three or more disjoint small coordinate balls. Choose different radial locations or different radii for these balls. Choose their centers so that their position vectors span \(\mathbb R^3\).

The graph can be chosen so that the second fundamental form vanishes on no open subset of any of the balls. For example, use nontrivial bumps analytic in each ball's interior and flat at its boundary. Their amplitudes can be arbitrarily small.

Any data symmetry must preserve the unbounded component of the region where \(k=0\). On its outer end the spatial metric is Schwarzschild. The areal radius there is determined by the curvature invariant
\[
|\operatorname{Ric}_\gamma|_\gamma^2=6m^2r^{-6}.
\]
The isometry therefore restricts to an element of \(O(3)\).

Continue this restriction through the connected static exterior around the balls. It must preserve their boundary configuration. The labels given by their radii and locations force the orthogonal transformation to fix each center.

Three independent fixed vectors force the transformation to be the identity. An isometry equal to the identity on an open set is the identity everywhere.

This argument also excludes symmetries sending \(k\) to \(-k\), since they preserve its zero set.

It produces arbitrarily small nonsymmetric constrained perturbations with an exact Schwarzschild end and nonzero scalar matter in the interior.

This establishes the existence of data without initial-data symmetries in the sense defined by the manuscript.

It does not establish absence of spacetime Killing fields in their developments. A nonsymmetric slice of a symmetric spacetime can give nonsymmetric initial data. The manuscript should distinguish those two assertions.

If it wishes to prove the stronger claim of genuinely nonsymmetric developments, the scalar-jet construction is preferable and its constraint deformation must be completed.

## 7.9. Data with nonzero momentum

**CORRECT WITH REPAIR.**

The boosted asymptotic topology permits nonzero momentum.

Existence can also be established directly by changing the hypersurface in the exactly Schwarzschild exterior.

Join the original slice on a compact set to the desired boosted reference slice outside a large radius. For a sufficiently small boost and a suitably chosen transition, the resulting hypersurface is spacelike. Its induced data satisfy the constraints, have the prescribed boosted end and approach the original datum in the proposed topology.

The leading four-momentum transforms under the asymptotic Lorentz transformation. Its spatial part is nonzero for a nontrivial small boost.

This provides a direct existence argument. Merely allowing \(v\ne0\) in the definition of a data space would not by itself prove that its constrained subset contains such data.

## 7.10. Openness of the collapse conclusion

**CORRECT WITH REPAIR**, conditional on Theorem A.

The finite-time compact part follows from Cauchy stability around the smooth approximation of the collapse datum.

Near infinity the two-sided cone solution and the inverse boost give small data on the prescribed late surface.

These two constructions must agree on a common annulus. They can be arranged to do so using geometric uniqueness and a compatible choice of coordinates.

The order of choices should be:

1. Fix the reference mass, expansion class and desired decay exponent.
2. Determine the required number of derivatives for Theorem A.
3. Increase that number by the finite loss involved in the early construction and restriction to the late surface.
4. Construct a sufficiently regular reference collapse solution.
5. Fix the late time and the common exterior radius.
6. Choose the size of the neighborhood.

This gives a genuine open neighborhood in the repaired topology.

One must also justify the embedding of the constructed future exterior into the maximal development of the original Cauchy data. The appropriate argument uses the domain of dependence of the late exterior surface and its spacelike outflow boundary.

The sentence in step 4 of Theorem B is too brief for this identification, but the underlying argument is standard once a common development and a suitable embedded late surface have been constructed.

## 7.11. Absence of trapped surfaces initially

**CORRECT WITH REPAIR.**

The manuscript appeals to visibility from null infinity and a focusing argument.

That approach depends on the stronger completeness and causal-boundary statement discussed in Section 6. The particular estimate A.4 does not supply all of it.

There is a direct initial-data repair.

The spherical reference surface can be chosen in the region with strictly positive outward and strictly negative inward null expansion. Its coordinate spheres form a foliation by strictly outer untrapped surfaces.

On compact radial intervals these inequalities persist under sufficiently small \(C^2\) perturbations.

Near the regular center the outward expansion is dominated by the Euclidean \(2/r\) term. Near infinity the same leading term dominates the asymptotically flat errors.

Thus the perturbed data retain a foliation by spheres with strictly positive outward null expansion.

Suppose a closed trapped surface existed. At a maximum of the radial foliation function on that surface, it would be internally tangent to a leaf of the foliation.

The mean-curvature comparison principle gives an outward null expansion at least as large as that of the comparison leaf. The extrinsic-curvature trace terms coincide at tangency.

This contradicts strict trapping.

This argument is local to the initial data. It proves the absence of arbitrary closed trapped surfaces, including nonspherical ones.

It is preferable here because it avoids relying on an unproved global causal statement.

## 7.12. Black-hole formation and incompleteness

**CORRECT WITH REPAIR**, conditional on the exterior theorem and its identification with the maximal development.

The strict trapped spheres inside the reference Schwarzschild horizon persist under sufficiently small perturbations on the late surface.

The scalar field satisfies
\[
\operatorname{Ric}(L,L)=2(L\phi)^2\ge0
\]
for every null vector \(L\).

The initial Cauchy surface is noncompact. Penrose's theorem therefore gives future null geodesic incompleteness.

The assertion that the entire initial surface lies in the causal past of null infinity needs a persistence argument. On the compact part one can choose a finite collection of timelike paths to a fixed future exterior region, with positive margins in the reference solution. Cauchy stability preserves those paths. On the asymptotic end one needs the outgoing escape estimates.

This also explains why the reference initial surface must lie strictly before the event horizon first meets the center.

The absence of initially trapped surfaces and the absence of an initial black-hole region are different assertions. The latter requires the visibility argument.

## 7.13. Overall verdict on Theorem B

**GAP.**

Given a suitably strengthened Theorem A, I regard the principal collapse construction as convincing.

The KU gluing input is available. The late surface argument is correct. The fixed-annulus four-dimensional obstruction calculation is sound. The nonsymmetric-data claim has a short independent construction in the precise initial-data sense used in the manuscript.

The remaining conditional requirements concern the topology, the quantitative finite-time passage to the late surface, the embedding into the maximal development, and the precise completeness conclusion.

---

# 8. Interpretation as weak cosmic censorship

## 8.1. What the result would establish

**CORRECT WITH REPAIR.**

If completed, Theorem B would provide an open set of regular Einstein–scalar initial data in a specified restricted asymptotic class for which:

- a black hole forms;
- trapped surfaces occur in the future;
- the exterior exists globally;
- the exterior approaches a nearby Kerr solution;
- future null infinity is complete, provided completeness is proved in the appropriate geometric sense.

This is a substantial collapse-and-exterior-stability theorem.

It would give the conclusion expected from weak cosmic censorship on that open set.

## 8.2. What it would leave open

The discussion in Section 9 is mostly accurate.

The theorem would leave generic weak cosmic censorship unresolved. In particular it gives no density assertion, no genericity theorem in the full asymptotically flat constraint space and no result about threshold or critical collapse data.

The strong asymptotic expansion hypothesis matters. The proposed data space has empty interior in many standard spaces allowing arbitrary slower-decaying remainders.

Allowing boosted Kerr ends removes the zero-momentum restriction. It does not remove the other asymptotic restrictions.

The statement that the set has no infinite codimension within its own topology is mathematically uninformative. I would replace it with an explicit statement of the ambient constraint space and the topology.

## 8.3. Comparison with Luk–Oh

The comparison should distinguish the relevant background solutions.

Luk–Oh Theorem 1.3 gives a stability criterion for dispersive Einstein–scalar backgrounds satisfying quantitative decay and geometric assumptions. Corollary 1.4 yields open sets of large data with future causally geodesically complete developments.

See [Luk–Oh, Theorem 1.3 and Corollary 1.4](https://arxiv.org/pdf/2108.13379#page=2).

Their result concerns backgrounds approaching Minkowski spacetime.

The collapse theorem here would instead concern data with future trapped surfaces and incomplete developments possessing stable exterior regions.

The Luk–Oh theorem supplies neither the black-hole stability input nor the required completion of the causal argument. It is a useful comparison for the meaning of openness and large-data nonlinear stability.

## 8.4. Theorem C

**GAP**, as already acknowledged by the author.

The correction concerning the unshifted late-time weights is valuable. A translated expansion can indeed have coefficients that grow with the translation parameter, even when the original solution is decaying in scale-invariant spacetime coordinates.

This removes one proposed objection to the general strategy.

It does not establish uniform control of the nonlinear inverse, the gauge construction from a hyperboloidal surface, or the higher-order asymptotics of the reference collapse solution.

The cutoff defect in Section 2.4 also applies to Lemma 8.1 when its cutoff depends on the same nonsmooth hyperboloidal time.

I would retain Theorem C only as a research program conditional on the explicitly listed inputs.

---

# 9. Additional defects and qualifications

## 9.1. Pointwise remainders and weighted Sobolev remainders

The abstract description of the data uses an \(O(r^{-3-\epsilon_0})\) remainder.

At the exact endpoint, this is weaker than membership in the corresponding weighted b-Sobolev space.

For example, a function equal to \(r^{-3-\epsilon_0}\) near infinity has a logarithmically divergent squared norm after multiplication by \(r^{3+\epsilon_0}\) against \(dr/r\).

An expansion with a pointwise bound also needs derivative assumptions.

The precise theorem should retain (7.1). A pointwise formulation can be recovered with suitable conormal derivative bounds and a slightly smaller Sobolev weight.

## 9.2. Constants and parameter dependence

The dependence of the early family on the initial data must enter the uniform tame estimates.

In particular, the high-regularity constants in the inverse estimates may depend on high norms of the prescribed initial family. To obtain smallness from a fixed finite initial norm, the proof should identify the finite set of norms entering the convergence threshold.

This is standard Nash–Moser bookkeeping. It should be stated.

## 9.3. The checks

The supplied checks establish the arithmetic feasibility of the weights. They do not test:

- multiplication by the hyperboloidal cutoff;
- the commuted variable-coefficient energy estimates;
- the nonlinear asymptotic recursion;
- the support properties of the right inverse;
- the comparison of affine normalizations;
- the weighted constraint deformation.

The manuscript should describe the checks more narrowly.

## 9.4. Summary of remaining defects

The following are the substantive outstanding items, in order of importance.

1. A complete proof of the repaired H1 metric parametrization and parameter-dependent estimates.
2. The double insertion of the early metric.
3. The generation of forbidden half-integer exponents by the early cutoff.
4. The missing high-order tame exterior energy argument.
5. The passage from the exterior domain to the full prescribed early slab.
6. The precise supported-space Nash–Moser construction.
7. The stronger geometric completeness assertion.
8. The construction and domain-of-dependence identification of the perturbed late surface.
9. The weighted constraint-surjectivity argument, if the author retains the scalar-jet construction.
10. The topology and finite derivative losses in Theorem B.
11. The incorrect claim of unrestricted uniqueness of \(q'\).
12. The erroneous inclusion of index sets in Theorem 3.2.
13. The distinction between pointwise decay and weighted Sobolev membership.
14. The distinction between absence of initial-data symmetries and absence of spacetime symmetries.

Items 2, 3, 10–14 have comparatively short repairs. Items 1, 4 and 6 concern the core analytic proof.

---

# 10. The strongest statements I would sign

## 10.1. The linear and parameter-reduction statement

I would sign the following result.

Let \(g_b\) be any fixed subextremal Kerr metric. Let the exterior index sets satisfy H1 Definition 5.3 with
\[
\min\operatorname{Re}\mathcal E^C>3/2.
\]
Choose
\[
\frac32<\beta<\min(2,\min\operatorname{Re}\mathcal E^C),
\qquad
\kappa=\beta+1-\eta_0
\]
as in the revision.

Assume the metric and scalar coefficients belong to the stated small classes, the early cutoff preserves those classes, and the principal-symbol repair is used.

Then:

1. The stationary direct sum has the relaxed two-admissibility needed for the coupled weak estimate.
2. The coupled triangular structure at null infinity is compatible with the proposed radiation index sets.
3. The scalar zero-energy argument gives the improved spatial derivative weight \(\kappa\).
4. The coupled stress satisfies the two successive source bounds in Sections 3.4–3.7 of this report.
5. Given the weak and strong metric parameter-extraction maps with their stated tame estimates, the two-stage finite-dimensional elimination produces the required coupled inverse with a fixed derivative loss.

The primary inputs are H1 Definitions 5.3 and 5.13, Theorem 10.1, the applicable general linear structure results of Section 11, and H2 Definition 5.18, Theorems 9.36, 11.1 and 12.2, and the Fourier-transform and resolvent estimates of Section 13.

The last assertion additionally assumes the two repaired metric extraction maps.

## 10.2. Conditional Theorem A

I would sign the following implication.

Assume:

1. H1's stationary metric results and H2's linear estimates as stated.
2. The repaired metric analogues of H1 Corollary 11.46, Theorem 11.59, Corollary 11.66 with a selected representation, Theorem 12.3 and Theorem 12.8, for the full-metric gauge and the correctly defined early stress subtraction.
3. A coupled exterior existence and tame regularity theorem supplying the early family in the proposed expansion classes.
4. A supported-space Nash–Moser theorem applicable to the resulting map and its selected right inverse.

Then sufficiently small constrained Einstein–massless-scalar perturbations of every fixed subextremal Kerr exterior, satisfying the precise weighted Sobolev expansion assumptions (7.1) with minimum exponent strictly above \(3/2\), have a global exterior solution.

Its metric converges to a nearby Kerr metric with the corresponding H1 decay rates. Its scalar field has the decay asserted in Theorem A.3. Its ingoing geodesics satisfy the affine-length estimate of Theorem A.4.

For completeness in Christodoulou's formulation, add a geometric null-boundary comparison theorem of the kind described in Section 6.2.

The second and third assumptions contain new mathematical work. They are not all statements of the original preprints.

## 10.3. Conditional Theorem B

I would also sign the following implication.

Assume the preceding conditional exterior theorem near Schwarzschild, including the necessary geometric completeness and visibility estimates. Assume the finite-regularity Schwarzschild-interior collapse construction of KU1, with the regularity chosen sufficiently high.

Fix the expansion class, a common exterior chart, a common exterior radius and a sufficiently high finite differentiability order.

Then a neighborhood of a suitable smooth spherical collapse datum in the resulting constrained data space admits the conclusions of Theorem B, after the finite-time surface construction and domain-of-dependence identification described above.

The neighborhood contains data with nonzero total momentum and data with trivial initial-data symmetry group. These existence assertions can be obtained by the hypersurface constructions in Sections 7.8 and 7.9.

The CD projected gluing theorem is an alternative input for the symmetry-breaking construction. If that construction is retained, it also requires the missing global constraint deformation.

This is a conditional statement about an open family of collapsing data in a restricted asymptotic topology.

---

# 11. Ranking from best supported to least supported

| Rank | Part | Assessment |
|---:|---|---|
| 1 | Bianchi identity and matter constraint propagation | Established |
| 2 | The principal-symbol objection to H1 | Established |
| 3 | Scalar stationary kernel and direct-sum admissibility | Established with minor qualifications |
| 4 | The zero-energy improvement in Lemma 4.2 | Strong |
| 5 | The two-stage parameter argument and the \(3/2\) inequality | Strong, conditional on the metric inputs |
| 6 | KU reference collapse and the late Schwarzschild surface | Strong |
| 7 | The four-dimensional Schwarzschild gluing obstruction | Strong after correcting the citation and projection |
| 8 | Scalar stress orders and triangular coupling | Strong once the cutoff is corrected |
| 9 | Boosted asymptotic data and restricted openness | Convincing with finite-time and topology repairs |
| 10 | The full gauge-counterterm repair of H1 | Plausible, incomplete |
| 11 | Coupled exterior tame estimates and nonlinear iteration | Incomplete |
| 12 | Geometric completeness of null infinity | Incomplete beyond A.4 |
| 13 | Theorem A as a proved implication from the original preprints | Unsupported as presently written |
| 14 | Theorem B as a proved theorem | Unsupported through dependence on A |
| 15 | Extension to exponents above one | Research outline |
| 16 | Theorem C | Conditional research program |

**Final judgment.** Version 2 contains a credible mechanism for extending a Kerr stability argument to the massless scalar system. Its strongest new contribution is the two-stage parameter elimination. The principal-symbol criticism of H1 is justified. The proposed gauge repair deserves further development. The present manuscript nevertheless does not establish Theorems A and B from the cited statements. I would require a further analytic revision before accepting either proof.