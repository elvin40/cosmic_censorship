import Lean

/-! # Commands of the index files

`headlines L A B …` prints the statement and the axioms of the theorems `A`, `B`, … of library `L`.
`audit L₁ L₂ …` follows every declaration of these libraries down to the axioms and prints the summary
line. Both fail on an axiom other than `propext`, `Classical.choice`, `Quot.sound` (so on `sorryAx`,
on the `native_decide` axioms, and on a user `axiom`).

The walk through the proofs is done by the program `axscan` (`AxiomScan.lean`), one process for each
library, to keep each process below 4 GB resident memory. Lake builds `axscan` first (`needs` in
`lakefile.toml`). The index files import the libraries, so Lake repeats the scan after each change. -/

open Lean Elab Command

namespace Censorship

/-- The modules of library `L` that are imported here. -/
def modulesOf (env : Environment) (L : Name) : List Name :=
  env.header.moduleNames.toList.filter (·.getRoot == L)

/-- Run `axscan`; the result is the list of its output lines. -/
def scan (mode : String) (L : Name) (names : List Name) : CommandElabM (List String) := do
  let mods := modulesOf (← getEnv) L
  if mods.isEmpty then throwError "no module of {L} is imported"
  let out ← IO.Process.output
    { cmd := ".lake/build/bin/axscan"
      args := #[mode, L.toString, ",".intercalate (mods.map toString)] ++ (names.map toString).toArray }
  unless out.exitCode == 0 do throwError "axscan failed: {out.stderr}"
  return (out.stdout.splitOn "\n").filter (· ≠ "")

/-- Parse `head [a, b, c]` and check the axioms. -/
def parse (line : String) : CommandElabM (String × List String) := do
  let [a, b] := line.splitOn " [" | throwError "bad output of axscan: {line}"
  let axs := ((b.replace "]" "").splitOn ", ").filter (· ≠ "")
  for x in axs do
    unless ["propext", "Classical.choice", "Quot.sound"].contains x do
      throwError "unexpected axiom {x}: {line}"
  return (a, axs)

elab "headlines " L:ident ids:(ppSpace ident)* : command => do
  for id in ids do elabCommand (← `(#check @$id))
  let lines ← scan "names" L.getId (ids.toList.map (·.getId))
  unless lines.length == ids.size do throwError "axscan: missing lines"
  for l in lines do
    let (a, axs) ← parse l
    logInfo m!"'{a}' depends on axioms: {axs}"

elab "audit" Ls:(ppSpace ident)+ : command => do
  let mut total := 0
  let mut all : List String := []
  for L in Ls do
    let [l] ← scan "roots" L.getId [] | throwError "axscan: bad output"
    let (a, axs) ← parse l
    let some k := a.toNat? | throwError "axscan: bad count {a}"
    total := total + k
    all := all ++ axs.filter (!all.contains ·)
    logInfo m!"{L.getId}: {k} declarations"
  logInfo m!"{total} project declarations; axioms used: {all}"

end Censorship
