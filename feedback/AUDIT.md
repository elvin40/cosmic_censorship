# Independent audit of the program (31 December 2026)

Read: README, ESTABLISHED (the ledger), TOP_DOWN_4 (TD4), REVIEW_ENCLOSED, REVIEW_ASTRA_GOWDY, REVIEW_BIFURCATION, REVIEW_CLAIMED, CORE. One AI auditor; no long proof re-derived. Literature comparisons are from memory. Judgments on unread reports rest on the first three files.

## 1. The plot

1. Completeness of null infinity (Christodoulou's definition) is a countable intersection of open conditions, so only density must be proved.
2. If density fails, an open set of data loses null infinity within bounded affine time.
3. One must show that such a loss produces a singular end not enclosed by trapped surfaces. **Open.**
4. One must show that, generically, rescaling at such an end gives a bounded sequence of vacuum solutions. **Open.**
5. If a rescaled limit is flat, the end is regular. If a limit contains a trapped surface, the end is hidden.
6. The remaining limits have moderate curvature at every scale.
7. One must show that no such limit is stable under smooth perturbation. **Open.**
8. For strong censorship, a rough extension would keep tidal integrals bounded on an open set of data.
9. One must then exclude singular boundaries enclosed by trapped surfaces and other exceptional boundary pieces, prove settling to Kerr, and exclude extremal limits. **Open.**
10. Near subextremal rotating Kerr, a pulse makes the tidal integral large. This part has a written argument.

## 2. Is the strategy sound?

**The logic is sound, but it is a decomposition, not a reduction.** TD4 4.3 says so: steps 4 and 7 together are equivalent to "generic ends are enclosed", and, given that, step 3 is equivalent to weak censorship. The three assumptions together therefore imply more than weak censorship. "Three assumptions remain" does not measure distance to a proof.

| topic | the field | the program | judgment |
|---|---|---|---|
| Scalar field | Christodoulou has a sharp extension criterion, then an instability from rough (BV) exterior perturbations | requires smooth genericity | Insight: the rough mechanism does not transfer to smooth data. Strategic error: vacuum without symmetry is attacked while the smooth spherical case is open (README 2.2) |
| Extension criterion | no scale-critical criterion is known in vacuum; bounded L² curvature is above scaling | assumes a bound at least one derivative above L² curvature along rescalings | Not a technical lemma: its difficulty is comparable to that of the conjecture |
| Trapped surfaces | short-pulse and later results use large, specially arranged incoming energy | seeks trapping or instability at moderate strength | Correct gap; CORE usefully rejects accumulation over scales |
| Kerr | results are perturbative; large data need the final state conjecture | settling assumed | Agrees with the field |
| Rodnianski–Shlapentokh-Rothman | naked, with limited regularity at the past cone | excluded by smoothness | Correct. They do not decide the smooth conjecture |
| Critical collapse | vacuum simulations have not established one universal, exactly self-similar threshold solution | its instability theorem treats one self-similar or one periodic limit | Weakness: the numerics do not show that this case is the relevant one |

## 3. Effort

**Well spent**
- Continuous inextendibility for generic T³ Gowdy data, and for an open set of Einstein–scalar data on S³. These meet the project standard within a restricted class.
- The black-hole interior near Kerr in the L²-connection class.
- Controls that prevent false proofs: the sigma model with stable naked solutions, the smooth/rough distinction, and the failure of "one trapped surface implies complete null infinity".
- Refereeing, which found real defects.

**Poorly spent**
- The spherical positivity, convexity, and ordering work. The small-data theorems do not reach singularity formation, and the general statements were refuted.
- Four versions of the top-down proof. TD4 states that the count "did not fall in content". Weak censorship does not need the enclosure repair.
- Repeated searches for a monotone quantity, a sign, or a threshold on one cone.
- Isolated idea sessions; they supplied no missing idea (ledger 7.2).
- The latest extremal theorem. Its class may contain no smooth radiating member.
- Repeated estimates near exact vertices that are already hidden.

**The concern is justified** for the vacuum weak-censorship branch. It has produced reports and reformulations, not cases.

## 4. Consistency

1. **Contradiction.** Ledger 3.5 says that every known self-similar solution on the vacuum side, including zero target curvature, has a growing mode and none is stable. Ledger 3.10 lists a stable scalar-field Kasner solution and a vacuum Kasner solution in dimension 50 without growing modes. TD4 also lists a stable scalar FLRW end. Entry 3.5 must be restricted to solutions that are not hidden, and then checked again.
2. **Outdated inference.** Ledger 3.9 and TD4 use the dimension-50 example to conclude that a proof needs dimension four or smoothness of the cone. CORE shows that this example is hidden. It shows only that a proof of growth may need "not hidden" as a hypothesis.
3. **Outdated numbers.** Ledger 5.7 gives rates 0.63–0.77 for the exact vacuum family. TD4 corrects 0.774 (a short-window value) to 0.6800, and its formula gives mean rates from 2/3 towards 1. REVIEW_CLAIMED confirms this.
4. **The ledger breaks its own rule.** It requires runs that did not read each other, or an external source. Entries 3.10, 5.9, 5.10, 6.5, and 6.8 rest mainly on a report and its referee, who read it. In 5.10, the lemma that small enclosures avoid compact sets was proved by the referee and has no second reader. Several repairs in REVIEW_CLAIMED also have none.
5. **"No proof can use …"** (3.2, 3.9) is too strong. Examples refute particular implications, not all proofs.
6. **Near Kerr, "none" assumed** (TD4 4.1) needs its qualification beside it always: an unrefereed preprint, a rerun of that preprint's proof, and an unwritten change of slice.
7. **Weak side of TD4.** Its referee recommends the older, weaker notion of enclosure for weak censorship. TD4 therefore assumes more than necessary.
8. **Scope.** The weak theorem uses data exactly Kerr outside a ball. This space is meagre in the space used for strong censorship. "Both conjectures" therefore concern different notions of generic.
9. **Lean** checks the implication between abstract hypotheses, not the Einstein equations.
10. **README is out of date.** It shows the version 2 assumptions and calls the near-Kerr Cauchy result and the new enclosure definition unreviewed.

I found no circular proof. The risk is mistaking an equivalent restatement for progress.

## 5. The central question

**It is not the right central question as posed.**
- Existence is not the obstruction. Censorship permits many unenclosed limits if each is unstable.
- "What are they?" asks for a classification. Ledger 1.3 correctly says that a list of types cannot be shown complete.
- "Beyond threshold solutions" already refers to stability, which is the real issue.
- It assumes that bounded rescaled limits exist (step 4).

The central question is: **can an unenclosed limit of smooth vacuum collapse be stable under smooth perturbations?** No method is known. Its spherical scalar-field version is also open and is the appropriate test problem.

Existence has secondary value: one smooth unenclosed vacuum example would test hypotheses that currently have none.

## 6. One more week

1. **Finish the Gowdy and S³ theorems.** Write self-contained manuscripts with the missing citations. Have two assistants reconstruct each proof from the statement and cited theorems only. Formalize the local rigidity argument with its geometric hypotheses where feasible.
2. **Do the same for the Kerr interior.** Start with data given inside the hole, which needs no 2026 preprint. Write the change of slice and the high-derivative argument afterwards. If a step fails, publish the smaller theorem.
3. **Apply the Kasner inextendibility criterion where Kasner asymptotics are already proved for open sets**, first polarized U(1)-symmetric vacuum data. Search prior work first; recent papers may contain this. Stop after two days if the published asymptotics do not satisfy the hypotheses.

**Stop:** new versions of the top-down proof; searches for functionals or vertices; idea sessions; extremal refinements; estimates near hidden vertices; and the vacuum moderate-strength case, until someone states a mechanism that the sigma model does not refute. A week is unlikely to change the status of either conjecture.

## 7. What could be published

All items need a human expert first.

| item | level of claim |
|---|---|
| Gowdy, continuous inextendibility | Theorem within the symmetry class, conditional on cited theorems. Credit Li and Chruściel–Klinger; the new part is mainly true spikes and the global assembly. No priority claim |
| Einstein–scalar data on S³ | Theorem for one open set, with matter. I did not read its proof |
| Kerr interior, data inside the hole | Candidate theorem: extendible data are meagre in the stated class |
| Near-Kerr Cauchy data | Conditional theorem only |
| Hölder-class spherical result | Candidate theorem; not smooth genericity |
| Volume criterion for trapped regions (CORE, Theorem 1) | Short note after a literature search and review; the proof looks correct to me |
| Conditional proofs and refuted routes | Expository preprint, titled as a decomposition with obstructions |

Not publishable as claims: "censorship reduced to three lemmas", "machine-checked censorship", or any new generic vacuum case of weak censorship without symmetry.
