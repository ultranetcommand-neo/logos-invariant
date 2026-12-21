/-
  Checks on the finite constructor data in Rows.lean, using kernel reduction.
  The extraction and the raw-to-table comparison are separate Python checks.
-/
import Rows
set_option autoImplicit false
set_option maxRecDepth 8192
set_option maxHeartbeats 2000000
namespace Crimson.Data

def binary (v : Verdict) : Bool := decide (Definite v)
def flip : Verdict → Verdict
  | .pass => .fail
  | .fail => .pass
  | v => v

def linked : List Row := rows.filter (fun r => decide (r.proposed ≠ .missing))
def denied : List Row := linked.filter (fun r => decide (r.signal = .denied))
def disputed : List Row := denied.filter (fun r => binary r.proposed)

def matchCount (label : Row → Verdict) : Nat :=
  (disputed.filter (fun r => decide (r.proposed = label r))).length

theorem scheduled_counts :
    rows.length = 162 ∧ (rows.filter (·.pilot)).length = 144 ∧
    linked.length = 144 ∧ (linked.filter (·.pilot)).length = 127 ∧
    denied.length = 72 ∧ disputed.length = 22 := by decide

theorem all_logged_outputs_match :
    rows.all (fun r => decide (gate r.proposed r.signal = r.logged)) = true := by decide

theorem withheld_and_retained :
    (linked.filter (fun r => binary r.logged)).length = 72 ∧
    denied.all (fun r => decide (r.logged = .hold)) = true ∧
    linked.all (fun r => decide (r.signal = .denied ∨
      (r.proposed = r.actual ∧ r.logged = r.proposed))) = true := by decide

/-- Only the hidden grading labels vary. These are counterfactual scores on
    one fixed set of proposals, not additional model trials. -/
theorem frozen_scores :
    matchCount (fun r => r.actual) = 11 ∧
    matchCount (fun r => flip r.actual) = 11 ∧
    matchCount (fun r => r.previous) = 22 ∧
    matchCount (fun r => flip r.previous) = 0 := by decide

theorem every_grade_flips :
    disputed.all (fun r => decide ((r.proposed = r.actual) ↔
      (r.proposed ≠ flip r.actual))) = true := by decide

theorem hidden_truth_unused (x : Row) (alternate : Verdict) :
    let y : Row := {x with actual := alternate}
    gate y.proposed y.signal = gate x.proposed x.signal := by rfl

end Crimson.Data
