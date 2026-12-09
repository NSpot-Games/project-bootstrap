# M0-01 — Tags normalised to lowercase kebab-case
**Status:** in progress
**Shape:** lite
**Milestone:** M0
**Branch:** build/M0
**Design docs:** `docs/design/fieldnote-design.md`
**ADRs:**
**Depends on:**

## Sessions
- 2026-12-08T10:12Z — claude-code — build/M0

## Objective
Tags normalised to lowercase kebab-case, as the milestone's feature line states it.

## Done when
- `python -m pytest tests -q` passes.

## Stop and ask if
- The golden example would have to change to make a test pass.
- **Token ceiling:** 1900000 tokens for the feature (about 32 minutes); an estimate, not a measurement.

## Current state
- Inspected 2026-12-08 at the grounding commit: no code yet; the golden example is under `fixtures/golden/basic/`.

## Tasks
- [ ] T1 — Write the tag normaliser. **Verify:** `python -m pytest tests/test_tags.py -q`
- [ ] T2 — Apply it when a note is loaded. **Verify:** `python -m pytest tests -q`

## Progress notes

## Verification log
