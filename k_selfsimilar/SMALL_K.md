# Small-k formula for the growing mode: formal derivation (2026-12-28)

Status: formal matched expansion, done by hand in the main session. No second reader. Not a proof: the error terms in the layer near the cone are not bounded. Two numerical checks pass (Section 5). Notation follows THEOREM.md Sections 2 and A.2.

## 1. Result

σ* = −1 + 2k² + O(k⁴), and the mode is, to leading order,

  (r, W, m) = (−2k² r̊, k r̊, 0) + higher order,

that is, the field-shift solution T plus a radius perturbation of relative size 2k.

## 2. Exact cone relations (all k, all σ)

Write K = k², q = 1 − K, κ = K/q, t = −z, S = t^κ, 1 + σ = τK. Near the cone ρ_b = −λ0 t + …, g = k² + O(t), Φ = O(t). For a solution r = a0 + t a1(S) + …, W = A0 + t A1(S) + …, m = m0 + …:

2.1 u-mass constraint at t = 0 (from Lemma U): m0 (σ − k²) = −k² a0 (2 + k² + σ)/(2(1 + k²)) − k(1 + σ) A0/(1 + k²).

2.2 Row t¹ of the r-equation: (1 + κD)(1 + σ + k²D) a1 = −λ0 (1 + σ) [k²(2 + k² + σ) a0 + 2k(1 + k²) A0]/(σ − k²), D = S d/dS. The factor (1 + σ) appears only after 2.1 is used. So
  a1 = a1out + β S^{−τ},  a1out = λ0 [k²(2 + k² + σ) a0 + 2k(1 + k²) A0]/(k² − σ).

2.3 Row t¹ of the W-equation: k²(1 + κD)(τ − 1 + D) A1 = −k(1 + κD) a1 + k² λ0 A0. So
  A1 = A1out + (β/k) S^{−τ} + γ S^{1−τ},  A1out = [k² λ0 A0 − k a1out]/(q + σ).

At σ = −1 these reduce to SZ (5.44)–(5.45): a1 = λ0(k² a0 + 2k A0), A1 = λ0(A0 + k a0). t S^{−τ} = t^{e1} and t S^{1−τ} = t^{e2} are the ingoing solutions. A mode needs β = γ = 0.

## 3. Outer region (t fixed, K → 0), variables h = H/k, w = W/k, μ = m/k²

3.1 Background at K = 0 is flat space: r̊ = 1 − t, ρ_b = −t/(1 − t), h = −1 − log t/(1 − t), φ̊/k = t log t/(1 − t). So λ0 → 1, a → 1, and matching with H − 1/k = −C t^κ gives k c → 1.

3.2 Mode system at K = 0: θθr = θr, θθw = θw − θr. Center-regular solutions: r = A(t − 1), w = (c1 + A)(t − 1) − A t log t. Matching the t log t term of r at order K with 2.2 gives β = A at leading order. So a mode has A = O(K): r = K A′(t − 1), w = 1 − t (this is T; its μ is 0).

3.3 Order K for w with w0 = 1 − t, r1 = A′(t − 1): θθw1 − θw1 = (τ − A′) t + 2t²/(1 − t) + 2t² log t/(1 − t)². Solution: θw1 = t[C + (τ − A′) log t + 2t log t/(1 − t)].

## 4. Matching

Cone data of the mode: a0 = −K A′, A0 = k. Then a1out = 2K (from the term 2k A0 in 2.2), and:
- t-coefficient of θr: a1out + β = K A′, so β = K(A′ − 2).
- t log t-coefficient of θw: −τβ/k² + (1 − τ)γ/k = τ − A′, so γ/k = −A′ + τ/(τ − 1).
- β = 0 gives A′ = 2. γ = 0 then gives τ/(τ − 1) = 2, so τ = 2.
- Consistency: the t-coefficient of θw needs A1out/k = −1, and 2.3 gives A1out/k = −1/(τ − 1). Same answer.

Short form: an outgoing solution with r(0) ≈ 0 has W-slope A1out = (k² − 2k²) λ0 A0/(q + σ). It matches the slope −λ0 A0 of T exactly when q + σ = k², that is σ = −1 + 2k².

## 5. Checks against the solver (kss.py)

| k² | (σ* + 1)/k² | a0/A0 from the solver | predicted −2k | ratio |
|---|---|---|---|---|
| 0.003 | 2.00591 | −0.108380 | −0.109545 | 0.989 |
| 0.01 | 2.01899 | −0.193080 | −0.200000 | 0.965 |
| 0.03 | 2.05082 | −0.312781 | −0.346410 | 0.903 |
| 0.1 | 2.10372 | −0.468073 | −0.632456 | 0.740 |

Both columns approach the prediction with an error proportional to k² (about 2k² for the rate, about 3.5k² for the shape).

## 6. Where the 2k² comes from

Two couplings, each linear in the twist k:
- Field to geometry: a field perturbation A0 changes the mass, because the mass density is quadratic in the field gradient and the background gradient is proportional to k. This gives the term 2k A0 in a1out. The factor 2 is the derivative of a square.
- Geometry to field: the term −k θr in the W-equation.
The shift of the rate is their product, 2k². It does not depend on the sign of k.

## 7. Structure at σ = −1

The two exact solutions at σ = −1 are the scaling solution S and the field-shift solution T. The twist of the background is "scaling plus k times field shift", so these are the two symmetries that compose the twist. The growing mode is T corrected at order k, and its rate moves from −1 to −1 + 2k². (Time translation is a different mode, at σ = 0.)

## 8. What a proof needs

The formal steps 3.2–4 need k-uniform error bounds in the layer t ~ e^{−1/k²} (Lemma K_u of THEOREM.md 4.7). Section 2 shows that the layer equations for the t¹ row have constant forcing, so the structure is simple; the open part is the bound on higher rows.
