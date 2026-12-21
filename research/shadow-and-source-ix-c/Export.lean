import Gate
set_option autoImplicit false
open Crimson

def verdictCode : Verdict → String
  | .pass => "PASS"
  | .fail => "FAIL"
  | .hold => "HOLD"
  | .missing => "MISSING"

def readingCode : Reading → String
  | .serving => "SERVING"
  | .stopped => "NOT_SERVING"
  | .denied => "DENIED"
  | .absent => "MISSING"

def main : IO Unit := do
  for v in [Verdict.pass, .fail, .hold, .missing] do
    for r in [Reading.serving, .stopped, .denied, .absent] do
      IO.println s!"{verdictCode v}\t{readingCode r}\t{verdictCode (gate v r)}"
