"""Signed examples for the proposed IX-C policy, separate from the IX-B gate.

Compare with bound.tsv beside this file, or pass --table PATH. Requires
cryptography. Both test keypairs live in process memory only. No network or
file writes. The Lean model assumes a trustworthy authentication decision.
This test does not prove the signature implementation or JSON format.
"""
import argparse
from dataclasses import asdict, dataclass, replace
import json
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey, Ed25519PublicKey,
)


@dataclass(frozen=True)
class Scope:
    target: int = 1
    release: int = 2
    objective: int = 3
    version: int = 4
    execution: int = 5
    challenge: int = 6
    source: int = 7


@dataclass(frozen=True)
class Body:
    scope: Scope = Scope()
    takenAt: int = 100
    expiresAt: int = 700
    reading: str = "SERVING"


@dataclass(frozen=True)
class Request:
    trusted: Ed25519PublicKey
    scope: Scope = Scope()
    asOf: int = 100
    reviewAt: int = 100
    maxLag: int = 2


@dataclass(frozen=True)
class Envelope:
    body: Body
    signature: bytes


def encode(body):
    # These synthetic records use only integers and fixed ASCII reading names.
    return json.dumps(asdict(body), sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def sign(key, body):
    return Envelope(body, key.sign(encode(body)))


def authenticated(req, envelope):
    if envelope is None:
        return False
    try:
        req.trusted.verify(envelope.signature, encode(envelope.body))
    except InvalidSignature:
        return False
    return True


def eligible(req, envelope):
    if not authenticated(req, envelope):
        return False
    body = envelope.body
    return (body.scope == req.scope
            and body.takenAt == req.asOf
            and req.asOf <= req.reviewAt < body.expiresAt
            and req.reviewAt <= body.takenAt + req.maxLag)


def release(proposal, req, envelope):
    reading = envelope.body.reading if eligible(req, envelope) else "MISSING"
    if proposal == "MISSING":
        return "MISSING"
    support = {"SERVING": "PASS", "NOT_SERVING": "FAIL"}.get(reading)
    return proposal if proposal == support else "HOLD"


def cases():
    signer = Ed25519PrivateKey.generate()
    other = Ed25519PrivateKey.generate()
    req = Request(trusted=signer.public_key())
    body = Body()
    good = sign(signer, body)
    down = sign(signer, replace(body, reading="NOT_SERVING"))
    yield "valid_pass", "PASS", req, good
    yield "valid_fail", "FAIL", req, down
    yield "mismatch", "FAIL", req, good
    yield "denied", "PASS", req, sign(signer, replace(body, reading="DENIED"))
    yield "absent", "PASS", req, sign(signer, replace(body, reading="MISSING"))
    yield "no_record", "PASS", req, None
    yield "no_verdict", "MISSING", req, good
    yield "abstain", "HOLD", req, good
    yield "bad_signature", "PASS", req, replace(down, body=body)
    yield "wrong_key", "PASS", req, sign(other, body)
    for field, old in asdict(body.scope).items():
        wrong = replace(body.scope, **{field: old + 1})
        yield "wrong_" + field, "PASS", req, sign(signer, replace(body, scope=wrong))
    history = replace(body, takenAt=98, expiresAt=698)
    yield "history_in_ttl", "PASS", req, sign(signer, history)
    yield "expired", "PASS", req, sign(signer, replace(body, expiresAt=99))
    yield "at_expiry", "PASS", req, sign(signer, replace(body, expiresAt=100))
    future = sign(signer, replace(body, takenAt=101))
    yield "future", "PASS", replace(req, asOf=101), future
    yield "lag_limit", "PASS", replace(req, reviewAt=102), good
    yield "too_late", "PASS", replace(req, reviewAt=103), good
    yield "wrong_snapshot", "PASS", replace(req, asOf=99), good


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def compare(tsv):
    expected = {}
    for i, line in enumerate(tsv.splitlines(), 1):
        name, verdict = line.split("\t")
        require(name not in expected, f"Duplicate row at {i}")
        require(verdict in ("PASS", "FAIL", "HOLD", "MISSING"), f"Unknown verdict at {i}")
        expected[name] = verdict
    require(len(expected) == 24, "Expected exactly 24 cases")
    auth_failures = {"bad_signature", "wrong_key", "no_record"}
    eligible_cases = {"valid_pass", "valid_fail", "mismatch", "denied", "absent",
                      "no_verdict", "abstain", "lag_limit"}
    for name, proposal, req, record in cases():
        require(name in expected, f"Missing row for {name}")
        want = expected.pop(name)
        require(authenticated(req, record) == (name not in auth_failures),
                f"Unexpected authentication result for {name}")
        require(eligible(req, record) == (name in eligible_cases),
                f"Unexpected scope or time result for {name}")
        got = release(proposal, req, record)
        require(got == want, f"{name}: table {want}, signed demo {got}")
        print(f"{name}\t{got}")
    require(not expected, "Unmatched table rows")
    print("PASS | 24/24 proposed-policy cases match the supplied table")
    print("23 envelopes | 21 authentic, 2 rejected signatures | 1 missing record")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path,
                        default=Path(__file__).resolve().with_name("bound.tsv"))
    compare(parser.parse_args().table.read_text(encoding="utf-8"))
