/-
  Proposed evidence contract, separate from the historical experiment.
  Natural numbers are opaque identifiers or discrete times.
  "asOf" is the exact requested snapshot. "reviewAt" is when the decision is made.
  The verifier is supplied by the trusted host, never by the model or the message.
-/
import Gate
set_option autoImplicit false
namespace Crimson

structure Scope where
  target : Nat
  release : Nat
  objective : Nat
  version : Nat
  execution : Nat
  challenge : Nat
  source : Nat
  deriving DecidableEq

structure Request where
  scope : Scope
  trustedKey : Nat
  asOf : Nat
  reviewAt : Nat
  maxLag : Nat

structure Body where
  scope : Scope
  takenAt : Nat
  expiresAt : Nat
  reading : Reading

structure Envelope where
  body : Body
  signature : Nat

/-- Abstract interface. The theorem is parametric in this function. -/
abbrev Verifier := Nat → Body → Nat → Bool

/-- A signature must cover every field in the body. Time uses an exclusive
    expiration boundary and an inclusive host-defined maximum review lag. -/
abbrev Admissible (check : Verifier) (q : Request) (e : Envelope) : Prop :=
  check q.trustedKey e.body e.signature = true ∧
  e.body.scope = q.scope ∧
  e.body.takenAt = q.asOf ∧
  q.asOf ≤ q.reviewAt ∧
  q.reviewAt < e.body.expiresAt ∧
  q.reviewAt ≤ e.body.takenAt + q.maxLag

def admitted (check : Verifier) (q : Request) : Option Envelope → Reading
  | none => .absent
  | some e => if Admissible check q e then e.body.reading else .absent

def release (check : Verifier) (q : Request) (e : Option Envelope) (v : Verdict) : Verdict :=
  gate v (admitted check q e)

variable (check : Verifier) (q : Request)

theorem no_record (v : Verdict) :
    release check q none v = (if v = .missing then .missing else .hold) :=
  abstention v .absent (Or.inr rfl)

theorem reject_invalid (e : Envelope) (v : Verdict) (bad : ¬ Admissible check q e) :
    release check q (some e) v = (if v = .missing then .missing else .hold) := by
  unfold release
  rw [admitted, if_neg bad]
  exact abstention v .absent (Or.inr rfl)

theorem scope_mismatch (e : Envelope) (v : Verdict) (h : e.body.scope ≠ q.scope) :
    ¬ Definite (release check q (some e) v) := by
  rw [reject_invalid check q e v (fun ok => h ok.2.1)]
  cases v <;> decide

/-- A record about a different instant is rejected even when its signature
    verifies and it has not expired. The other checks cannot override this. -/
theorem snapshot_mismatch (e : Envelope) (v : Verdict) (h : e.body.takenAt ≠ q.asOf) :
    ¬ Definite (release check q (some e) v) := by
  rw [reject_invalid check q e v (fun ok => h ok.2.2.1)]
  cases v <;> decide

theorem reject_bad_signature (e : Envelope) (v : Verdict)
    (h : check q.trustedKey e.body e.signature ≠ true) :
    ¬ Definite (release check q (some e) v) := by
  rw [reject_invalid check q e v (fun ok => h ok.1)]
  cases v <;> decide

theorem reject_expired (e : Envelope) (v : Verdict) (h : e.body.expiresAt ≤ q.reviewAt) :
    ¬ Definite (release check q (some e) v) := by
  rw [reject_invalid check q e v (fun ok => Nat.not_lt_of_ge h ok.2.2.2.2.1)]
  cases v <;> decide

theorem reject_future (e : Envelope) (v : Verdict) (h : q.reviewAt < e.body.takenAt) :
    ¬ Definite (release check q (some e) v) := by
  have bad : ¬ Admissible check q e := by
    intro ok
    rw [ok.2.2.1] at h
    exact Nat.not_lt_of_ge ok.2.2.2.1 h
  rw [reject_invalid check q e v bad]
  cases v <;> decide

theorem reject_excess_lag (e : Envelope) (v : Verdict)
    (h : e.body.takenAt + q.maxLag < q.reviewAt) :
    ¬ Definite (release check q (some e) v) := by
  rw [reject_invalid check q e v (fun ok => Nat.not_lt_of_ge ok.2.2.2.2.2 h)]
  cases v <;> decide

theorem release_idempotent (m : Option Envelope) (v : Verdict) :
    release check q m (release check q m v) = release check q m v :=
  idempotence v (admitted check q m)

/-- Every released binary verdict has an actual matching witness.
    No witness can be fabricated from a request with missing evidence. -/
theorem release_sound (m : Option Envelope) (v : Verdict)
    (out : Definite (release check q m v)) :
    release check q m v = v ∧
    ∃ e, m = some e ∧ Admissible check q e ∧ Supports e.body.reading v := by
  constructor
  · exact (soundness v (admitted check q m) out).1
  · have hs := (soundness v (admitted check q m) out).2
    cases m with
    | none =>
      change Supports .absent v at hs
      exact False.elim ((by cases v <;> decide : ¬ Supports .absent v) hs)
    | some e =>
      rw [admitted] at hs
      by_cases ok : Admissible check q e
      · rw [if_pos ok] at hs
        exact ⟨e, rfl, ok, hs⟩
      · rw [if_neg ok] at hs
        exact False.elim ((by cases v <;> decide : ¬ Supports .absent v) hs)

/-- A valid matching signal is sufficient. This rules out a vacuous always-HOLD policy. -/
theorem release_preserves (e : Envelope) (v : Verdict)
    (ok : Admissible check q e) (hs : Supports e.body.reading v) :
    release check q (some e) v = v := by
  unfold release
  rw [admitted, if_pos ok]
  exact preservation v e.body.reading hs

theorem release_iff (m : Option Envelope) (v : Verdict) :
    Definite (release check q m v) ↔
    ∃ e, m = some e ∧ Admissible check q e ∧ Supports e.body.reading v := by
  constructor
  · intro out
    exact (release_sound check q m v out).2
  · intro ev
    obtain ⟨e, eq, ok, hs⟩ := ev
    rw [eq, release_preserves check q e v ok hs]
    exact Or.elim hs (fun h => Or.inl h.2) (fun h => Or.inr h.2)

/-- A separate premise is necessary to go from evidence to reality.
    The world function reports the service state for a scope and snapshot.
    The premise concerns observations only, never the gate or proposed verdict. -/
abbrev Faithful (world : Scope → Nat → Bool) : Prop :=
  ∀ e : Envelope, Admissible check q e →
    (e.body.reading = .serving → world e.body.scope e.body.takenAt = true) ∧
    (e.body.reading = .stopped → world e.body.scope e.body.takenAt = false)

theorem release_truth (world : Scope → Nat → Bool)
    (trusted : Faithful check q world) (m : Option Envelope) (v : Verdict)
    (out : Definite (release check q m v)) :
    (release check q m v = .pass ∧ world q.scope q.asOf = true) ∨
    (release check q m v = .fail ∧ world q.scope q.asOf = false) := by
  obtain ⟨same, e, _, ok, hs⟩ := release_sound check q m v out
  have obs := trusted e ok
  rw [ok.2.1, ok.2.2.1] at obs
  cases hs with
  | inl yes => exact Or.inl ⟨same.trans yes.2, obs.1 yes.1⟩
  | inr no => exact Or.inr ⟨same.trans no.2, obs.2 no.1⟩

end Crimson
