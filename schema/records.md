# Record types

Every record is one JSON object per line, append-only. No field is ever edited
in place; corrections are new records.

Ids are content hashes over canonical serialization (sorted keys, NFC, UTF-8,
no insignificant whitespace, explicit null handling). See `canonical.py` and
`tests/canonical_vector.json`.

## claim
| field | notes |
|---|---|
| id | content hash of the canonical statement + scope |
| class | `formal` \| `computational` \| `measurement` \| `causal_interpretive` |
| class_justification | why this class; reclassification is a new claim record with `supersedes` |
| statement | one atomic assertion |
| scope | units, population, timeframe, conditions |
| evidence_as_of | date of the underlying evidence, distinct from ingestion |
| ingested_at | write time |
| supersedes | prior claim id, or null |

## challenge
| field | notes |
|---|---|
| id | content hash |
| claim_id | |
| type | `proof-checker-acceptance` \| `independent-recomputation` (closed set) |
| severity_prereg | recorded before the outcome |
| independence_cluster | dataset lineage / method / origin |
| outcome | `pass` \| `fail` |
| artifacts | statement+proof hashes / code+dataset hashes, pinned checker or container versions |
| evidence_as_of | |
| ingested_at | |

## edge
| field | notes |
|---|---|
| subtype | `depends-on` \| `adjudication-endorses` \| `supersedes` |
| from | record id |
| to | record id |
| evidence_as_of | |

Dependency graph must be acyclic; cycles rejected at write time.
Every admit path must terminate at a qualifying proof-checker or recomputation result.

## adjudication
| field | notes |
|---|---|
| id | content hash |
| endorses | specific challenge ids whose outcomes it endorses |
| rationale | |
| supersedes | prior adjudication id, or null |
| evidence_as_of | |
| ingested_at | |

## verdict (derived, separate file)
Stored in `verdicts.jsonl`, not mixed with evidence records.
Fields: `policy_version`, `claim_id`, `verdict` (`assert` \| `caveat` \| `refuse`), `reason_codes`.
Policy changes emit new verdicts; old ones are never overwritten.
