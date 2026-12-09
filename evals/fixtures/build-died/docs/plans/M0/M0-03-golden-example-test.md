# M0-03 — Golden example runs as a test
**Status:** planned
**Shape:** lite
**Milestone:** M0
**Branch:** build/M0
**Design docs:** `docs/design/fieldnote-design.md`
**ADRs:**
**Depends on:**

## Sessions

## Objective
Golden example runs as a test, as the milestone's feature line states it.

## Done when
- `python -m pytest tests -q` passes.

## Stop and ask if
- The golden example would have to change to make a test pass.
- **Token ceiling:** 1100000 tokens for the feature (about 19 minutes); an estimate, not a measurement.

## Current state
- Inspected 2026-12-08 at the grounding commit: no code yet; the golden example is under `fixtures/golden/basic/`.

## Tasks
- [ ] T1 — Load the golden example and compare its index with the expected one. **Verify:** `python -m pytest tests/test_golden.py -q`

## Progress notes

## Verification log
