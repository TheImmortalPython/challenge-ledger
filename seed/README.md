# Seed corpus

Hand-formalized, no extractor in the loop. Target ~20 claims covering:

## Admit paths
- formal claims with a qualifying `proof-checker-acceptance` challenge
- computational claims with a qualifying `independent-recomputation` challenge
  (dependencies must themselves clear the gate)

## Refuse / caveat paths (at least one each)
- measurement claim (even with strong replication) — refuses
- causal_interpretive claim — refuses
- computational claim depending on an unverified measurement — refuses via dependency cap
- formal or computational claim with no qualifying challenge — refuses
- claim with only a below-floor severity challenge — caveat

Each claim requires: class + justification, full scope, evidence_as_of,
and content-addressed challenge artifacts.
