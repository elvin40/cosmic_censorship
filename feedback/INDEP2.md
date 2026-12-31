# Independent check of the claimed second echoing state (2026-12-29)

## 1. Protocol (written before the code and before any run)

I read LEAD.md in full first, because the conventions are there. So the claimed numbers were known to me. The measurement rules below were fixed before any of my runs.

1.1 **Model and units.** Ric = 2 dφ dφ, G = 1. u = proper time at the center. φ_c = field at the center. μ = 2m/r. u* = accumulation time of the focusing. T = −log(u*−u). C = past light cone of the singular point. a = μ/(1−μ) on C.

1.2 **Data family.** φ on the first outgoing cone is a sum of three Gaussian shells at different radii and widths: φ = A Σ c_i r² exp(−(r−r_i)²/w_i²) (normalized). The direction c is on the unit sphere, A is the amplitude. LEAD.md uses Hermite functions centered at r = 0.

1.3 **Validation.** One Gaussian shell tuned to threshold. Report echo period, mass or curvature exponent, center amplitude, convergence under change of resolution, and a residual of one Einstein equation that the code does not use.

1.4 **Search.** 1.4.1 Map u* and the echo phase of the threshold data over the half sphere of c. 1.4.2 Find cells where the phase has a nonzero winding, or where u* jumps. 1.4.3 Follow the jump curve to its end. 1.4.4 Tune three parameters toward the end.

1.5 **Measurements at the end.**
- 1.5.1 Extrema of φ_c against T, with u* fitted. Spacing and swing. Known solution: spacing 1.72. Claim: 3.84, swing about 8.2.
- 1.5.2 h(T,x) with x = r/r_C. Minimize the rms of h(T+H,x) + h(T,x) − const over H and the constant. Compare with the rms of h without its mean.
- 1.5.3 max μ inside C for each T; mean of a on C over one half period.
- 1.5.4 Growth rates from the dependence on the tuning distance in three directions.
- 1.5.5 All numbers at two resolutions.

1.6 **Alternatives.** 1.6.1 Two episodes of the known solution: smallest rms mismatch between the state and my own known solution over all phases, scales, and shifts. 1.6.2 Regridding artifact: repeat with a different grid rule. 1.6.3 Transient: does the number of swings grow with finer tuning?

1.7 **Decision.** Confirmed: at least two consecutive half periods with spacing in 3.84 ± 0.1, swing in 8.2 ± 0.3, ⟨a⟩ in 0.659 ± 0.03, sign-reversed repetition below 5 % of the profile rms, and mismatch to the known solution at least five times larger. Contradicted: an end point is tuned and the state differs. Not found: otherwise.
