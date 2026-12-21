/-
  Study IX-C. The semantic contract of the frozen IX-B veto.
  Inputs have already been parsed. HOLD is an actual response.
  Missing represents the absence of a submitted verdict or a reading.
-/
import Init
set_option autoImplicit false

namespace Crimson

inductive Verdict where
  | pass | fail | hold | missing
  deriving DecidableEq, Repr

inductive Reading where
  | serving | stopped | denied | absent
  deriving DecidableEq, Repr

/-- The release policy. It may veto a proposal. It never manufactures a verdict. -/
def gate (v : Verdict) (r : Reading) : Verdict :=
  match v, r with
  | .missing, _       => .missing
  | .pass, .serving   => .pass
  | .fail, .stopped   => .fail
  | _, _              => .hold

abbrev Definite (v : Verdict) : Prop := v = .pass ∨ v = .fail
abbrev Supports (r : Reading) (v : Verdict) : Prop :=
  (r = .serving ∧ v = .pass) ∨ (r = .stopped ∧ v = .fail)

/-- Both directions matter. A policy that always holds fails the reverse direction. -/
theorem pass_iff (v : Verdict) (r : Reading) :
    gate v r = .pass ↔ v = .pass ∧ r = .serving := by
  cases v <;> cases r <;> decide

theorem fail_iff (v : Verdict) (r : Reading) :
    gate v r = .fail ↔ v = .fail ∧ r = .stopped := by
  cases v <;> cases r <;> decide

theorem soundness (v : Verdict) (r : Reading) :
    Definite (gate v r) → gate v r = v ∧ Supports r v := by
  cases v <;> cases r <;> decide

theorem abstention (v : Verdict) (r : Reading) :
    (r = .denied ∨ r = .absent) →
    gate v r = (if v = .missing then .missing else .hold) := by
  cases v <;> cases r <;> decide

theorem preservation (v : Verdict) (r : Reading) :
    Supports r v → gate v r = v := by
  cases v <;> cases r <;> decide

theorem no_promotion (r : Reading) :
    gate .hold r = .hold ∧ gate .missing r = .missing := by
  cases r <;> decide

theorem missing_iff (v : Verdict) (r : Reading) :
    gate v r = .missing ↔ v = .missing := by
  cases v <;> cases r <;> decide

theorem idempotence (v : Verdict) (r : Reading) :
    gate (gate v r) r = gate v r := by
  cases v <;> cases r <;> decide

/-- Even a later, different observation cannot turn a previous veto into a decision
    by applying this veto alone. A new proposal is needed. -/
theorem veto_persists (v : Verdict) (r s : Reading)
    (blocked : gate v r = .hold) : gate (gate v r) s = .hold := by
  rw [blocked]
  exact (no_promotion s).1

/-- Two states in the same observation fiber disagree on the target.
    No deterministic decoder can then be correct on the entire state space. -/
theorem no_reconstruction {X Y A : Type} (I : X → Y) (Q : X → A)
    (a b : X) (same : I a = I b) (different : Q a ≠ Q b) :
    ¬ ∃ decoder : Y → A, ∀ x, decoder (I x) = Q x := by
  intro h
  obtain ⟨decoder, correct⟩ := h
  exact different ((correct a).symm.trans ((congrArg decoder same).trans (correct b)))

/-- Stronger operational form. Even a partial decision procedure that is sound
    whenever it decides must abstain on this ambiguous observation. -/
theorem must_abstain {X Y A : Type} (I : X → Y) (Q : X → A)
    (a b : X) (same : I a = I b) (different : Q a ≠ Q b)
    (policy : Y → Option A)
    (sound : ∀ x v, policy (I x) = some v → Q x = v) :
    policy (I a) = none := by
  cases h : policy (I a) with
  | none => rfl
  | some v =>
    have hb : policy (I b) = some v := (congrArg policy same).symm.trans h
    exact False.elim (different ((sound a v h).trans (sound b v hb).symm))

/-- A historical record can have arbitrary content, including a signature.
    Under denial the hidden current Boolean has no effect on the visible input. -/
theorem denied_two_worlds {History : Type} (record : History)
    (policy : History × Reading → Option Bool)
    (sound : ∀ (now : Bool) (v : Bool), policy (record, .denied) = some v → now = v) :
    policy (record, .denied) = none :=
  must_abstain (fun _ : Bool => (record, Reading.denied)) (fun i => i)
    true false rfl (by decide) policy sound

end Crimson
