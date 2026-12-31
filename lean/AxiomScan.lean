module
import Lean.Util.CollectAxioms
import Lean.Util.FoldConsts
import Lean.Util.Path

/-! # Axiom scan in a separate native process

Program behind the commands of `Censorship/Audit.lean`. It loads modules without their extension data
and follows every constant used by the given declarations down to the axioms, through Mathlib and core.
In the process that compiles an index file the same walk adds the pages of all visited proofs to the
pages of the import (up to 6.7 GB resident); here the import part is smaller.

Arguments: `names R M1,M2,… A B …`: import the modules `Mi`, print one line `A [axioms]` per name.
`roots R M1,M2,…`: all declarations of the modules with root `R`; one line `count [axioms]`. -/

open Lean

/-- Constants reachable from `todo` that are axioms. -/
partial def walk (env : Environment) (todo : Array Name) (seen : NameHashSet := {}) (axs : Array Name := #[]) :
    Array Name := Id.run do
  let mut todo := todo
  let mut seen := seen
  let mut axs := axs
  while !todo.isEmpty do
    let c := todo.back!
    todo := todo.pop
    if seen.contains c then continue
    seen := seen.insert c
    if let some ci := env.find? c then
      if let .axiomInfo _ := ci then axs := axs.push c
      todo := todo ++ ci.getUsedConstantsAsSet.toArray
  return axs

public unsafe def main (args : List String) : IO Unit := do
  let mode :: root :: mods :: names := args | throw <| .userError "usage"
  initSearchPath (← findSysroot)
  let env ← importModules ((mods.splitOn ",").map fun m => { module := m.toName }).toArray {} (leakEnv := true)
  if mode == "names" then
    for c in names do
      unless env.contains c.toName do throw <| .userError s!"unknown constant {c}"
      IO.println s!"{c} {(walk env #[c.toName]).toList}"
  else
    let mut consts : Array Name := #[]
    for m in env.header.moduleNames, d in env.header.moduleData do
      if m.getRoot == root.toName.getRoot then consts := consts ++ d.constNames
    IO.println s!"{consts.size} {(walk env consts).toList}"
