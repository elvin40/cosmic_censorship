# 142.0 Curvature at the rough points

**PROVED.** Keep the assumptions of 135 with smooth parameter metric continuation and the chart bounds of 141 in a window of strict positivity in 136. A set of positive base measure there satisfies the following conditions. The graph is differentiable there but has no $C^2$ neighborhood. With $l$ its future null tangent direction, in any null frame $(l,n,e_1,e_2)$ with $g(l,n)=-1$:

1. Every component of $\nabla^m R$ with more $l$ slots than $n$ slots vanishes, for every $m\ge0$. This holds at **all** differentiability points in the smooth continuation region.
2. At the indicated rough differentiability points the equality-weight components of $R$ vanish too. Hence all positive-degree scalar complete contractions of products of the undifferentiated curvature vanish. Also the differentials of all smooth scalar curvature invariants, including those involving derivatives, have screen projections of joint rank at most one.

Thus a smooth parameter continuation where a scalar polynomial of the curvature alone without constant term is nonzero almost everywhere on the graph would rule out the cap. The assertion concerns the boundary values, independent of any uniform rank condition in the interior.

## 142.1 Unbounded boosts and the normal

At a differentiability point use the paired parameters of 141.1. In its notation take the two future null vectors $l_j=e_0+n_j$, $N_j=(e_0-n_j)/2$ on the first side, with screen vectors spatial orthonormal perpendicular to $n_j$. Their images in the other frame have sizes $O(1/\gamma_j), O(\gamma_j), O(1)$ respectively. Indeed the time components of the null images are $\gamma_j(1-\beta_j)$ and $\gamma_j(1+\beta_j)/2$, and the screen images are unit spatial. Pass to a convergent subsequence of the first frames. Section 141.2 identifies the limiting direction of $l_j$ with the tangent generator since the graph is differentiable. The curvature jets agree under the isometry and are bounded on the second sheet. Multilinearity proves part 1. A frame change fixing the null line adds multiples of $l$ to rotated screen representatives and adds screen and $l$ terms to a rescaled opposite null vector. It cannot introduce lower weights. This also proves the corresponding frame assertion for part 2 once established. In particular every smooth scalar invariant formed by contractions of jets has differential annihilating $l$, by the same paired argument applied to the covector.

## 142.2 A direction that can be solved for gives a smooth graph

At a differentiability point the generator directions at all nearby differentiability points converge to the given one as the points approach it. Indeed the past null segments of 141.3 have uniform positive length, and subsequential limits are segments on the graph, whose initial null tangent at the given point is unique. Equivalently one can use the uniform upper supports there.

Suppose two smooth scalar equations in the spacetime point and the two direction parameters hold for the generator at every differentiability point nearby, with invertible directional derivative at the given point. The implicit function theorem now gives one smooth direction field in ambient coordinates agreeing with the generator almost everywhere on the graph in a smaller box. The graph gradients then equal smooth functions of position and height almost everywhere, by solving $g(l,\partial_i+f_i\partial_v)=0$ for each $f_i$ with timelike vertical. Thus they have continuous representatives. Mollification on smaller balls gives convergence of both functions and gradients uniformly, so $f$ is $C^1$. Differentiation of the gradient formula gives smoothness by induction. In particular the two scalar equations $dI(l)=dJ(l)=0$ for any pair of smooth scalar curvature invariants with independent screen differentials would suffice. This proves the rank restriction.

## 142.3 The curvature equations for direction

At a point choose smooth local frames matching the indicated frame. To vary the null direction near $l$ hold $n$ fixed and substitute
\[
             l(v)=l+v^i e_i+|v|^2 n/2,\qquad e_i(v)=e_i+v_i n .
\]
Write $A=R(l,n,l,n)$, $B_{ij}=R(l,n,e_i,e_j)$ and $C_{ij}=R(l,e_i,n,e_j)$. The vacuum contractions and algebraic Bianchi give
\[
 \operatorname{tr}C=-A,\qquad C+C^t=R(e_1,e_2,e_1,e_2)I,\qquad C-C^t=B.
\]
Indeed contract first and third slots in the $(l,n)$ and $(e_i,e_j)$ components, using $-l\otimes n-n\otimes l+\sum e_i\otimes e_i$ and the two-dimensional spatial symmetries, then cycle the last three slots in $R(l,n,e_i,e_j)$. Vacuum holds by smooth limits.

The two equations $R(l(v),n,l(v),e_i(v))=0$ hold for every differentiable generator by part 1. The derivative at zero applied to $v$ is
\[
             -C_{ij}v_j+B_{ji}v_j+A v_i
                           =\tfrac32(A I-B)_{ij}v_j .
\]
Since $B$ is antisymmetric this is invertible unless $A=B=0$. At a point with no smooth graph neighborhood, 142.2 forces $A=B=0$. The identities then give $C=0$ and zero spatial curvature. These exhaust the equality-weight components by pair symmetries. Every complete scalar contraction using the metric or volume tensor requires total weight zero. This proves the scalar assertion. Finally 141.3 gives positive measure of points with no $C^2$ neighborhood. Lipschitz differentiability almost everywhere as in 128.2 gives the desired set.

**HEURISTIC limit.** A vacuum metric with vanishing such scalars need not be flat. The interior generic rank results of 121 and 123 concern dense interior events. They impose no quantitative lower bound on invariant gradients at a missing graph.
