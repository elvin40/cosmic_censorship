# Lean: entry point extended with Sobolev, Rigidity, Quasi, and the cut files (2026-12-31)

## 1. Added

- 1.1 `lean/Censorship/Index.lean` now imports `Sobolev`, `Rigidity`, `Quasi`, `Certificates.CutOuter`, `Certificates.CutCone`. 79 new headline theorems: cuts 5, Sobolev 23, Rigidity 41, Quasi 10. The declaration walk covers the new libraries.
- 1.2 New root `lean/Quasi.lean`.
- 1.3 `lean/INDEX.md` has a new Section 5.

## 2. Build result

`LEAN_NUM_THREADS=2 lake build Censorship` succeeds. Final lines:

```
info: Censorship/Index.lean:368:0: 5852 project declarations; axioms used: [propext, Quot.sound, Classical.choice]
Build completed successfully (18763 jobs).
```

| count | before | now |
|---|---|---|
| jobs | 18,700 | 18,763 |
| declarations | 4,659 | 5,852 |
| headline theorems | 71 | 150 |

Implication: more of the Lean code is checked by one command. No new mathematics is proved. Verdict: good.

## 3. Repairs

- 3.1 `Quasi/Basic.lean` and `Wave.lean` build without changes.
- 3.2 `Quasi/Metric.lean` failed on first compile. Two edits repaired it, with no statement changed: `ContinuousLinearMap.single` now gets its type family explicitly, and one invalid `omit` line before `evM_apply` is removed.
- 3.3 In the entry file, `Certificates.small_data_positivity` did not exist. The theorem in `Certificates/Main.lean` is `Certificates.positivity`. The entry file uses that name. The old name stays in `INDEX.md` 2.4, with a note in 5.0.

## 4. Line counts (`wc -l`, all `.lean` files of the library plus root)

| library | files | lines |
|---|---|---|
| Interior | 17 | 3960 |
| Certificates | 30 | 12603 |
| Countable | 4 | 1231 |
| Nontrap | 5 | 1716 |
| Prevalence | 6 | 1156 |
| Spectral | 12 | 2545 |
| Assemble | 6 | 1055 |
| KerrW1s | 17 | 3756 |
| KSelfSimilar | 2 | 97 |
| Reduction | 3 | 282 |
| SinghZheng | 6 | 902 |
| Sobolev | 13 | 3221 |
| Rigidity | 11 | 1964 |
| Quasi | 4 | 585 |
| Censorship | 1 | 389 |

## 5. Not built or not covered

- 5.1 Every imported module builds.
- 5.2 `Certificates/drafts/Interior.lean.txt` is still not compiled and not part of any library.
- 5.3 No file instantiates `Quasi.Wave` with the Einstein–scalar system.
