import Censorship.Audit
import Flrw

/-! Headline theorems of `Flrw`. Table of hypotheses: `lean/INDEX.md`. -/

headlines Flrw
  Flrw.limit_isometry
  Flrw.limit_isometry_uniform
  Flrw.lorentz_of_unit
  Flrw.minkowski_diamond_rigid
  Flrw.delta_pos
  Flrw.tendsto_delta
  Flrw.delta_time
  Flrw.delta_null
  Flrw.no_embedding
  Flrw.no_isometry
  Flrw.isometry_dim_one
  Flrw.lemma7_algebra
  Flrw.lemma3_growth
  Flrw.integral_horizon
  Flrw.ofConf_good
  Flrw.flrw_chron
  Flrw.flrw_sep
  Flrw.NearMinkowski.contConv
  Flrw.NearMinkowski.limit_mem
  Flrw.BoundaryChart.sep_eq
  Flrw.limit_of_chart
  Flrw.no_boundary_chart
  Flrw.flrw_inextendible
  Flrw.LocalExtension.boundaryChart
  Flrw.no_local_extension
  Flrw.local_extension_dim_one
  Flrw.boundary_chart_dim_one

/-! General criterion and anisotropic metrics (`INDEX.md` 5.7.4). -/

headlines Flrw
  Flrw.Gen.OChart.homotopy
  Flrw.Gen.OChart.no_future_exit
  Flrw.Gen.Corner.limit_map
  Flrw.Gen.LocalExtension.exists_end
  Flrw.Gen.no_local_extension
  Flrw.Gen.Causal.cmul
  Flrw.Gen.causal_flrw
  Flrw.Gen.obstructed_cmul_flrw
  Flrw.Gen.no_local_extension_cmul
  Flrw.Gen.no_local_extension_flrw
  Flrw.Gen.causal_kas
  Flrw.Gen.null_limit
  Flrw.Gen.plane_wave_not_flat
  Flrw.Gen.exists_momentum
  Flrw.Gen.null_config
  Flrw.Gen.obstructed_kas
  Flrw.Gen.no_local_extension_kas
  Flrw.Gen.kas_const
  Flrw.Gen.obstructed_cmul
  Flrw.Gen.no_local_extension_cmul_kas
  Flrw.Gen.AlmostIsometric.obstructed
  Flrw.Gen.no_local_extension_of_asymptotics
  Flrw.Gen.asymptoticallyKasner_self
  Flrw.Gen.not_obstructed_dim_one

/-! Vacuum Kasner solutions (`INDEX.md` 5.7.6). -/

headlines Flrw
  Flrw.Gen.causal_kas_gen
  Flrw.Gen.chr_of_same_end
  Flrw.Gen.Corner.vert_lim
  Flrw.Gen.Corner.end_unique
  Flrw.Gen.Corner.capture_shift
  Flrw.Gen.Corner.slice
  Flrw.Gen.no_local_extension_kas_neg
  Flrw.Gen.kasner_exponents
  Flrw.Gen.no_local_extension_kasner_vacuum
  Flrw.Gen.local_extension_kasner_flat
  Flrw.Gen.kasner_extension_iff
  Flrw.Gen.no_local_extension_kasner_schwarzschild

/-! Metrics with Kasner-like bounds, and quotients (`INDEX.md` 5.7.7). -/

headlines Flrw
  Flrw.Gen.KasnerOn.dx_le
  Flrw.Gen.KasnerOn.follow
  Flrw.Gen.OChart.stay_of
  Flrw.Gen.bridge
  Flrw.Gen.Apex.end_unique
  Flrw.Gen.Apex.capture
  Flrw.Gen.Apex.slice
  Flrw.Gen.no_past_point
  Flrw.Gen.no_past_point_uniform
  Flrw.Gen.kasnerOn_kas
  Flrw.Gen.no_local_extension_kas_neg_of_perturbed
  Flrw.Gen.kasnerNear_dmet
  Flrw.Gen.no_past_point_dmet
  Flrw.Gen.kasnerNear_gowdy
  Flrw.Gen.no_past_point_gowdy
  Flrw.Gen.comparable_not_sufficient
  Flrw.Gen.fex_not_kasnerNear
  Flrw.Gen.TimeRegion.contractible
  Flrw.Gen.TorusChart.exists_lifted
  Flrw.Gen.no_big_bang_point_torus
  Flrw.Gen.no_big_bang_point_gowdy_torus
  Flrw.Gen.no_big_bang_point_kas_torus

/-! Polarized Gowdy metrics, velocities `±1` permitted (`INDEX.md` 5.7.8). -/

headlines Flrw
  Flrw.Gen.ConeBd.combine
  Flrw.Gen.fam_tl
  Flrw.Gen.shift_cone
  Flrw.Gen.stay_of_cone
  Flrw.Gen.SCorner.limit_unique
  Flrw.Gen.SCorner.capture_theta
  Flrw.Gen.SCorner.exists_angle
  Flrw.Gen.coneBd_gowdy
  Flrw.Gen.no_corner_of_dense
  Flrw.Gen.no_big_bang_point_torus_dense
  Flrw.Gen.no_big_bang_point_gowdy_torus_dense
  Flrw.Gen.gowdyAsym_of_expansion
  Flrw.Gen.dense_of_generic
  Flrw.Gen.no_big_bang_point_generic_polarized_gowdy

/-! Gowdy metrics with two polarizations, true and false spikes (`INDEX.md` 5.7.9). -/

headlines Flrw
  Flrw.Gen.gowdyNP_zero
  Flrw.Gen.futAt_gowdyNP
  Flrw.Gen.GowdySol.speedBd
  Flrw.Gen.GowdySol.region_cone
  Flrw.Gen.GowdySol.kasnerOn_strip
  Flrw.Gen.GowdySol.kasnerOn_wedge
  Flrw.Gen.Reg.bridge
  Flrw.Gen.Reg.end_unique
  Flrw.Gen.Reg.capture_wedge
  Flrw.Gen.no_corner_of_wedge
  Flrw.Gen.no_big_bang_point_torus_wedge
  Flrw.Gen.LowExp.bounds
  Flrw.Gen.lowBd_of_lowExp
  Flrw.Gen.lowBd_of_inv
  Flrw.Gen.wedgeBd_of_spike
  Flrw.Gen.no_big_bang_point_gowdyNP
  Flrw.Gen.no_big_bang_point_generic_gowdy
  Flrw.Gen.no_big_bang_point_generic_polarized_gowdyτ
  Flrw.Gen.kasner_example
  Flrw.Gen.trueSpike_example

/-! A translation symmetry in the expanding direction; polarized `U(1)`-symmetric vacuum solutions on `T³` (`INDEX.md` 5.7.10). -/

headlines Flrw
  Flrw.Gen.SCorner.slice'
  Flrw.Gen.SCorner.shift_improve
  Flrw.Gen.SCorner.capture_shift'
  Flrw.Gen.SCorner.no_corner_of_killing
  Flrw.Gen.no_big_bang_point_torus_killing
  Flrw.Gen.KasnerUpToCoord.of_near
  Flrw.Gen.no_past_point_of_coord
  Flrw.Gen.no_big_bang_point_torus_coord
  Flrw.Gen.FRSBounds.intSpeed
  Flrw.Gen.FRSBounds.coframe_growth
  Flrw.Gen.FRSBounds.killing
  Flrw.Gen.no_big_bang_point_U1_neg
  Flrw.Gen.no_big_bang_point_U1
  Flrw.Gen.frsBounds_kasner

/-! Polarized `U(1)`-symmetric vacuum solutions on `T³`, no condition on the sign of the exponent of the symmetry direction: Lemma U
(`INDEX.md` 5.7.10). -/

headlines Flrw
  Flrw.Gen.ode_upper
  Flrw.Gen.ode_lower
  Flrw.Gen.Bd1.ode
  Flrw.Gen.system_decay
  Flrw.Gen.exists_deriv
  Flrw.Gen.exists_flow
  Flrw.Gen.kasnerOn_of_columns
  Flrw.Gen.KasnerUpToCoord.of_localDiffeo
  Flrw.Gen.coord_of_columns
  Flrw.Gen.FRSBounds₂.kasnerUpToCoord
  Flrw.Gen.no_big_bang_point_U1_all
  Flrw.Gen.no_big_bang_point_U1_all'
  Flrw.Gen.frsBounds₂_kasner

/-! Extensions as manifolds (`INDEX.md` 5.7.11). -/

headlines Flrw
  Flrw.Gen.LorentzMetric.continuousOn_inChart
  Flrw.Gen.LorentzMetric.lorentzAt_inChart
  Flrw.Gen.exists_chart_inverse
  Flrw.Gen.isOpen_image_of_immersion
  Flrw.Gen.ManifoldExtension.exists_local
  Flrw.Gen.no_manifoldExtension_flrw
  Flrw.Gen.no_manifoldExtension_cmul
  Flrw.Gen.no_manifoldExtension_kas
  Flrw.Gen.no_manifoldExtension_kasner_vacuum
  Flrw.Gen.kasner_manifoldExtension_iff
  Flrw.Gen.TorusExtension.away_from_zero
  Flrw.Gen.TorusExtension.time_large
  Flrw.Gen.TorusExtension.isEmpty_of_noPointAtInfinity
  Flrw.Gen.kas_torus_time_large
  Flrw.Gen.polarized_gowdy_time_large
  Flrw.Gen.gowdy_time_large
  Flrw.Gen.gowdy_inextendible_of
  Flrw.Gen.U1_away_from_zero
