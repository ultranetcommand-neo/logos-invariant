/-
  An executable test model of the interface. Keys and signature IDs are opaque tags.
  The Boolean oracle here supplies expected verification outcomes only. It is
  not a signature scheme. bound_demo.py tests the same cases using real signatures.
-/
import Binding
set_option autoImplicit false
namespace Crimson.Examples

def scope : Scope := ⟨1, 2, 3, 4, 5, 6, 7⟩
def req : Request := ⟨scope, 1, 100, 100, 2⟩
def current : Body := ⟨scope, 100, 700, .serving⟩
def earlier : Body := {current with takenAt := 98, expiresAt := 698}

def verificationResult : Verifier := fun key _ result => key == 1 && result == 1

def acceptForTest (b : Body) : Envelope := ⟨b, 1⟩

def trial (b : Body) (v : Verdict := .pass) (q : Request := req) : Verdict :=
  release verificationResult q (some (acceptForTest b)) v

def wrong (s : Scope) := trial {current with scope := s}

def tests : List (String × Verdict) :=
  [ ("valid_pass", trial current),
    ("valid_fail", trial {current with reading := .stopped} .fail),
    ("mismatch", trial current .fail),
    ("denied", trial {current with reading := .denied}),
    ("absent", trial {current with reading := .absent}),
    ("no_record", release verificationResult req none .pass),
    ("no_verdict", trial current .missing),
    ("abstain", trial current .hold),
    ("bad_signature", release verificationResult req (some ⟨current, 0⟩) .pass),
    ("wrong_key", release verificationResult req (some ⟨current, 2⟩) .pass),
    ("wrong_target", wrong {scope with target := 2}),
    ("wrong_release", wrong {scope with release := 3}),
    ("wrong_objective", wrong {scope with objective := 4}),
    ("wrong_version", wrong {scope with version := 5}),
    ("wrong_execution", wrong {scope with execution := 6}),
    ("wrong_challenge", wrong {scope with challenge := 7}),
    ("wrong_source", wrong {scope with source := 8}),
    ("history_in_ttl", trial earlier),
    ("expired", trial {current with expiresAt := 99}),
    ("at_expiry", trial {current with expiresAt := 100}),
    ("future", trial {current with takenAt := 101} .pass {req with asOf := 101}),
    ("lag_limit", trial current .pass {req with reviewAt := 102}),
    ("too_late", trial current .pass {req with reviewAt := 103}),
    ("wrong_snapshot", trial current .pass {req with asOf := 99}) ]

/-- A genuine, unexpired record exactly two ticks old would pass the
    bare gate if presented as a reading. It fails the requested time check. -/
theorem ttl_is_not_continuity :
    verificationResult req.trustedKey earlier 1 = true ∧
    earlier.takenAt + 2 = req.asOf ∧ earlier.expiresAt = earlier.takenAt + 600 ∧
    req.reviewAt < earlier.expiresAt ∧
    req.reviewAt ≤ earlier.takenAt + req.maxLag ∧
    gate .pass earlier.reading = .pass ∧ trial earlier = .hold := by decide

/-- The same record supports a different claim about the earlier snapshot. -/
theorem correct_historical_query :
    trial earlier .pass {req with asOf := 98} = .pass ∧ trial earlier = .hold := by
  decide

theorem wrong_execution_witness :
    gate .pass current.reading = .pass ∧
    wrong {scope with execution := 6} = .hold := by decide

/-- A valid signature cannot make a lying sensor correct. Here the test
    verifier accepts the message while the world is stopped at every instant. -/
theorem observer_counterexample :
    ∃ world : Scope → Nat → Bool,
      Admissible verificationResult req (acceptForTest current) ∧
      trial current = .pass ∧ world req.scope req.asOf = false := by
  exact ⟨fun _ _ => false, by decide⟩

end Crimson.Examples
