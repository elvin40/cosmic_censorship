import Censorship.Interior
import Censorship.Certificates
import Censorship.Countable
import Censorship.Nontrap
import Censorship.Prevalence
import Censorship.Spectral
import Censorship.Assemble
import Censorship.KerrW1s
import Censorship.KSelfSimilar
import Censorship.Reduction
import Censorship.SinghZheng
import Censorship.Sobolev
import Censorship.Rigidity
import Censorship.Quasi
import Censorship.Towers
import Censorship.Flrw

/-! # Entry point: every headline theorem of the finished libraries.
The statements and their axioms are printed by the files `Censorship/<library>.lean`, one for each
library (command `headlines`, see `Censorship/Audit.lean`). Table of hypotheses: `lean/INDEX.md`.

Here: every declaration of every imported module of the project, not only the headlines.
The build fails on an axiom other than the three standard ones. -/

audit Interior Certificates Countable Nontrap Prevalence Spectral Assemble KerrW1s KSelfSimilar Reduction SinghZheng Sobolev Rigidity Quasi Towers Flrw
