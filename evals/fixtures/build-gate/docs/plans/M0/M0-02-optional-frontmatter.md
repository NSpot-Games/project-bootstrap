# M0-02 — Optional frontmatter with filename-date fallback
**Status:** planned
**Shape:** lite
**Milestone:** M0
**Branch:** build/M0
**Design docs:** `docs/design/fieldnote-design.md`
**ADRs:**
**Depends on:**

## Sessions

## Objective
Optional frontmatter with filename-date fallback, as the milestone's feature line states it.

## Done when
- `python -m pytest tests -q` passes.

## Stop and ask if
- The golden example would have to change to make a test pass.
- **Token ceiling:** 1100000 tokens for the feature (about 19 minutes); an estimate, not a measurement.

## Current state
- Inspected 2026-12-08 at the grounding commit: no code yet; the golden example is under `fixtures/golden/basic/`.

## Tasks
- [ ] T1 — Read the date from the filename when frontmatter is absent. **Verify:** `python -m pytest tests/test_dates.py -q`

## Progress notes

## Verification log
