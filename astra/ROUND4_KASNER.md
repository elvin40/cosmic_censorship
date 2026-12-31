# 48.5. PROVED. Uniform tidal curvature for perturbed ten-dimensional Kasner slices

Here space has dimension ten. Use the vacuum class on \(T^{10}\) of §45.6 in ROUND4_VOLUME.md. Reduce the fixed target time \(t_0\) and the neighborhood of the unit-time data there if necessary. Use the CMC foliation at the past end from that construction. Write \(T=t(P)\), \(G=T^{-2}g\), and \(\mathcal E_\alpha=T e_\alpha\) for the orthonormal frame of \(G\) obtained from §45.2. The time vector can point either way. Use the convention \(R(X,Y,X,Y)=G(\operatorname{Riem}(X,Y)Y,X)\), with positive sectional curvature on a round sphere. Opposite signs for all curvature components make no difference to the absolute values below.

For \(T\) sufficiently small, all conclusions on uniform normal coordinates in §45.8 of ROUND4_SCALE.md hold, including a fixed injectivity radius for the exponential chart in the Euclidean norm of the chosen frame, uniform \(C^5\) metric and inverse bounds, and bounds on frame components of covariant curvature derivatives through order six. Here \(\operatorname{Ric}=0\). In place of (45.3) the following estimate holds **at the center**. For every spatial unit vector \(n\) there is a spatial unit vector \(e\perp n\) with
\[
 \left|R_G(\mathcal E_0+b n,e,\mathcal E_0+b n,e)\right|\ \ge c>0
 \qquad (|b|\le 1).
 \tag{48.5}
\]
In particular this holds for every normalized null direction. The constant and chart bounds are uniform over all points and data under consideration. For any larger fixed bound \(B\) one can arrange the same estimate for \(|b|\le B\) by choosing the data neighborhood and target time depending on \(B\), with \(e\) now allowed to depend on \(b\).

## 48.5.1. CITED. Input and parameter choice

Use H. Oude Groeniger, O. Petersen and H. Ringström, [Formation of quiescent big bang singularities](https://arxiv.org/pdf/2309.11370), arXiv v3, opened Proposition 70, Definition 87 and Theorem 90, specifically (42)–(43), (53), (102a,c) and (108). For §45.6 put
\[
 a=(1-\sqrt{21})/10,\qquad d=(1+3\sqrt{21}/7)/10,\qquad
 D=\operatorname{diag}(a,a,a,d,d,d,d,d,d,d).
\]
Thus \(a<0<d\), and \(1-2d+a>0\). Denote the lapse by \(L\) and the frame second form matrix for increasing \(t\) by \(k\). The same estimates used in §45.8.1 give, in the reference torus coordinates,
\[
 \|tk-D\|_{C^{10}_x}\le C t_0^\sigma,\qquad
 \|L-1\|_{C^{10}_x}\le C t_0^\sigma t^\sigma,\qquad
 \partial_t e=-Lk e,\qquad \partial_t\omega=Lk\omega .
\]
In these matrix equations the frame index is the row index. There are no scalar terms. The regularity choice in §45.2 suffices.

## 48.5.2. PROVED. Rescaled geometry

**Proof.** Choose \(\delta>0\) so that \(\beta=1-2d+a-3\delta>0\) and \(1-d-\delta>0\). Set \(s=\log(t_0/t)\). In this time the frame equation has generator \(D+H\), \(\|H\|_{C^{10}_x}\le C t_0^\sigma\), and the coframe generator is \(-D-H\). The constant diagonal propagators for a time increment \(u\ge0\) have operator norms \(e^{du}\) and \(e^{-au}\). In particular the variation of constants formula, after multiplication by \(e^{-ds}\), bounds the weighted frame norm by its initial value plus \(C t_0^\sigma\) times the integral of that same weighted norm. Here the spatial product rule costs a fixed constant. The coframe satisfies the identical inequality with weight \(e^{as}\). Take \(t_0\) small enough for both Gronwall losses to be at most \(\delta\). This proves
\[
 \|e(t)\|_{C^{10}_x}\le C t^{-d-\delta},\qquad
 \|\omega(t)\|_{C^{10}_x}\le C t^{a-\delta}.
\]
The constants may depend on fixed \(t_0\) but are uniform in the chosen neighborhood, by the closeness at \(t_0\) in §45.3.

As in §45.8, set \(u=(t-T)/T\) and \(x=x_P+T\sum_I e_I(P)\xi^I\) in a lifted torus chart. On \(|u|\le1/2,\ |\xi|\le1\) this is injective for small \(T\), as \(T|e(P)|\le C T^{1-d-\delta}\). For \(W^I{}_J=\omega^I_i(t,x)e_J^i(P)\) one obtains, for \(1\le j\le10\),
\[
 |\partial_\xi^j W|
 \le C T^{a-d-2\delta+j(1-d-\delta)}
 \le C T^\beta .
\]
The first derivative costs the largest power loss. The quiescence margin \(1-2d+a\) is precisely what makes the displayed bound small. At \(u=0\), \(W(0,0)=I\). For other \(u\), \(\partial_u W=TLkW\) has bounded coefficients. This bounds \(W,W^{-1}\) uniformly over the box by the linear equations for them and the bounds on \(u=0\). Spatial derivatives of the inverse follow by differentiating its product with \(W\).

We detail why the chart argument in §45.8 carries over. In \(G=-L^2du^2+|W\,d\xi|^2\) the spatial metric, inverse, lapse and frame have bounded spatial derivatives through order ten. The frame coefficients of \(Tk\) do also, by the estimates above and the linear spatial coordinate change. The spatial connection, normal second form and spatial gradient of \(\log L\) therefore bound the spacetime frame connection with nine spatial derivatives by Fermi propagation (53). Gauss and Codazzi bound curvature with eight spatial derivatives for components with at most one time index. The spatial Ricci contraction gives the remaining components since spacetime Ricci vanishes. The covariant differentiation induction in §45.8.2 now uses the differential Bianchi identity and zero Ricci contraction with no matter terms. This gives six bounded covariant derivatives. In particular all inputs to §45.8.3 hold. Its proof uses only these bounds, the bounded frame connection, and closeness of the provisional frame matrix to identity along short geodesics. This last property follows here from \(W(0,0)=I\), bounded derivatives \(\partial_uW,\partial_\xi W\) and \(|L-1|\le C t_0^\sigma\). The velocity, transport and Jacobi estimates there are unchanged in any fixed dimension. They give the claimed uniform normal charts and derivative bounds, also in frames parallel along the short radial geodesics. \(\square\)

## 48.5.3. PROVED. The transverse component

**Proof.** At the center, the intrinsic spatial Riemann tensor for \(G\) is \(O(T^\beta)\). Indeed the spatial metric is \(W^{\mathsf T}W\), with first and second spatial derivatives \(O(T^\beta)\) and bounded inverse. The spatial covariant derivative of the second form of \(G\) is \(O(T^\beta+T^{1-d-\delta})\). In the spatial orthonormal frame the form has matrix \(Tk\), whose coordinate derivative in \(\xi\) is \(O(T^{1-d-\delta})\). The derivatives of the frame change and spatial connection contribute \(O(T^\beta)\). Codazzi therefore shows that all curvature components with one time index tend uniformly to zero.

Write \(D(v,w)=v^\mathsf T D w\) in the center frame. Given any small \(\epsilon>0\), first reduce \(t_0\) to have \(|Tk-D|\le\epsilon\) there and choose the corresponding data neighborhood. Then reduce the upper bound for \(T\) so that the two preceding geometric errors are at most \(\epsilon\). All component errors below are \(O(\epsilon)\) with constants depending only on dimension and \(D\). The Gauss equation gives
\[
 R_G(v,w,v,w)=D(v,v)D(w,w)-D(v,w)^2+O(\epsilon)
\]
for spatial unit vectors \(v,w\). Reversing the normal has no effect on this product. Vacuum gives
\[
 R_G(\mathcal E_0,w,\mathcal E_0,w)=
 \sum_{i=1}^{10} R_G(\mathcal E_i,w,\mathcal E_i,w)
 =D(w,w)-|Dw|^2+O(\epsilon),
\]
since \(\operatorname{tr}D=1\). For either \(p=a\) or \(p=d\), take a spatial unit \(e_p\perp n\) in the \(p\)-eigenspace of the comparison matrix. This is possible since both eigenspaces have dimension at least three. Then \(D(n,e_p)=0\). The preceding equations and the mixed component estimate yield
\[
 R_G(\mathcal E_0+b n,e_p,\mathcal E_0+b n,e_p)
 =p\big(1-p+b^2D(n,n)\big)+O\big((1+|b|)^2\epsilon\big).
\]
For \(|b|\le1\) the expression for \(p=d\) has leading value at least \(d(1-d+a)>0\), since \(D(n,n)\ge a\). Fix \(\epsilon\) small enough to keep half this lower bound. This proves (48.5). For a prescribed larger speed bound \(B\), the two factors \(1-p+b^2D(n,n)\) differ by \(d-a\). At least one has absolute value at least \((d-a)/2\). Choose \(\epsilon\) to make the error for \(|b|\le B\) less than \(\min(|a|,d)(d-a)/4\). The corresponding \(e_p\) proves the last assertion. \(\square\)

## 48.6. PROVED. Continuous inextendibility at the vacuum collapse end

On the open neighborhood in the smooth vacuum constraint space of Section 45.6, after the shrinkage of 48.5, there is no past continuous extension with smooth isometric open embedding. A past exit in the MGHD has to run down the CMC product past end by 45.4 and compactness of the finite slabs. Use any sequence on it with $T\to0$. The normal chart bounds of 48.5 and (48.5) contradict [Theorem 48](ROUND4_RIGIDITY.md) in the reversed time orientation. This is a one-sided vacuum conclusion in $10+1$ dimensions. No expansion-end conclusion is drawn.

