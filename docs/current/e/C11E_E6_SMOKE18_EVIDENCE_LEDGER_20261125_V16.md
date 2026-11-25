# C11-E E6 Smoke18 Evidence Ledger — V16 — 2026-11-25

## Scope

Exactly 18 top-level audiovisual rows: six Challenge, six Visual Loop and six Visual Drill. The 18 Challenge A/B/B_REPEAT/C_CHANGED_MUSIC_SEED probes are nested within six Challenge rows. Probe count does not increase the Smoke18 denominator.

## Current evidence candidates

| Family | Rows | Reusable / prepared evidence | Remaining distinction |
|---|---:|---|---|
| Challenge | 6 | Static contract 18 envelopes / 117 vectors; CH004 E4A.7 A/V anchor candidate | D9 six-selector orchestrator absent; five fresh A/V groups; CH004 reuse conditional |
| Loop | 6 | LSEQ 6/6 full-timebase PNG sequences; operator visual review 6/6; historical A/V candidates | PNG sequence is not MP4/A/V; LSEQ metadata export pending; source colorimetry UNDECLARED; synthetic resampler gate separate |
| Drill | 6 | Six E4C receipt hashes; Hydration V2 1,680/1,680 nested checks; 91 current unique source pin files to rehash | E6 row predicates and acceptance matrix still require reconciliation; no new E4C media |

## Drill exact receipt lineage

- E6-DR-01 tracking tier 2: `f95e9b4e787f1b4f7db79b92428324f6de662ade55b260c7692d4440e2967ee7`.
- E6-DR-02 pursuit tier 1: `57206b4560b917c7a7fe5e738c5afd5d900d293e01c99fcd554f0926acc6eee7`.
- E6-DR-03 saccade tier 1: `930ba103153fbca0226a0b7abd1226b46dfd3c2e523204e83e6cb39f1282e606`.
- E6-DR-04 peripheral_scan tier 1: `eb290666163df0e89daac9c683a95a39c38d536c5da735def15cd3a19964083b`.
- E6-DR-05 tracking tier 5: `6e55dc3fd4fc13745347cc641d29103fbfb7fa90dee932910f920703690c3c61`.
- E6-DR-06 peripheral_scan tier 5: `5644ffa386c2d1388e7dd657cb566c796a87de93b22c28db84197dbb8ad3a224`.

Hydration V2 report SHA `11f0eeba941f4740759132b3ba984eecf80c68a69aad27fe605a81a4ff8f5a77` has 1,680 Drill nested checks PASS (280 per row), six receipts PASS, and zero other failures. Its two failed checks are explicitly CH004 historical source-pin divergences and are not Drill failures. The new readback audit does not claim to rehash absent large media in the current turn; it links the exact historical nested-media check set and rehashes the six receipt JSONs and 91 source files in the active checkout.

## Acceptance rule

No candidate becomes E6-accepted merely because predecessor evidence is reusable. Acceptance requires the frozen row predicate set, exact input/output/receipt hashes, family profile, timebase, gameplay/music seed relation, FFprobe and A/V QA where applicable, negative controls and operator review tied to the exact output hashes. Until that is done, `E6_ACCEPTED=0`.
