# Challenge Ledger

An append-only ledger of atomic claims and the challenges applied to them, with a policy gate that admits only machine-checked assertions.

## Overview

Challenge Ledger records claims together with the specific tests that have been run against them. A claim may be asserted only when it belongs to a machine-checkable class and carries a qualifying executed challenge of the required type. All other claims return an explicit caveat or refusal together with the evidence landscape.

The system is designed for auditability and reproducibility rather than volume of assertions. Survival under challenge is always relative to the tests that have actually been run; finite challenge sets, underdetermination, and the limits of what challenge generators can express mean the ledger cannot guarantee eventual truth for empirical claims.

## Admission rules

A claim reaches the assert path only if:

- its class is `formal` and it has a qualifying `proof-checker-acceptance` challenge, or
- its class is `computational` and it has a qualifying `independent-recomputation` challenge,

and every dependency is itself capped by a qualifying challenge.

Measurement, causal, and interpretive claims are never asserted. Claims that lack a qualifying challenge are never asserted.

## Record model

Four append-only record types:

- `claim` — atomic statement with class, scope, and evidence date
- `challenge` — executed test with pre-registered severity, outcome, and content-addressed artifacts
- `edge` — dependency, endorsement, or supersession link (acyclic)
- `adjudication` — supersedable resolution of conflicting challenges

Gate verdicts are stored separately, stamped with a policy version, and never overwrite prior verdicts.

## Properties

- Ids and artifact hashes are computed over a canonical serialization (sorted keys, NFC Unicode, explicit null versus absent) with a committed test vector as the reference
- Challenges are counted per independence cluster (dataset lineage, method, institutional origin), not per raw record
- Deterministic replay of gate decisions from the JSONL record under a pinned policy version
- Separate re-verification pass that re-executes checkers and recomputations against pinned artifacts
- Caveats generated from record fields
- Full history of adjudications and policy changes preserved
- Coverage gaps and rejection reasons logged and queryable, tagged as assertion-time refusal or ingestion-time rejection

## Non-goals

- Accumulation of universal or empirical truth. Finite challenge sets, underdetermination by evidence, and generator blind spots make infallibility unattainable for empirical claims; the achievable target is a measured retained error rate plus honest coverage reporting
- Assertion of claims outside the two machine-checkable classes
- A numeric standing or scoring function (deferred until the record shape has survived the milestone replay)

## Status

Implementation sequence:

1. Canonical serializer and test vector (required before any record receives an id)
2. Hand-formalized seed claims
3. Policy-versioned gate
4. Gap log
5. Golden replay fixture (admit and all refuse paths) plus re-verification
6. Claim extractor

Related repositories `immortal-inference` and `stricta-agent` are not modified until the replay milestone is complete.
