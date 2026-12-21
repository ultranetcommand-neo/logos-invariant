import Cases
set_option autoImplicit false
open Crimson

private def code : Verdict → String
  | .pass => "PASS"
  | .fail => "FAIL"
  | .hold => "HOLD"
  | .missing => "MISSING"

def main : IO Unit := do
  for (name, answer) in Examples.tests do
    IO.println s!"{name}\t{code answer}"
