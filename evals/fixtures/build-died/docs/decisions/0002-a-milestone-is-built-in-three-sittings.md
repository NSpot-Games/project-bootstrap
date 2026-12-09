# 0002. A milestone is grounded, implemented and closed in separate sittings

**Status:** accepted
**Date:** 2026-12-08
**Deciders:** the owner
**Related:** `docs/WORKFLOW.md` §11
**Blocking:** no

## Context
The owner asked for this project to be built milestone by milestone by build runs: workflows of
several agents, led from one session. The kit's default is one session that grounds, plans,
executes and closes one feature at a time, on a branch per feature.

## Decision
A milestone built by a build run is three sittings in separate contexts. A fresh agent on the
strongest model grounds it and writes every feature's plan, which other agents review. The lead
session implements it as workflow runs, writers on the faster model, under lean checking: a task's writer runs its check and the lead ticks on that report; a second agent
checks only the tasks a plan marks as expensive to get wrong; the whole-tree check and the push
wait for the close. Every feature's
diff is reviewed by an agent that wrote none of it.
A fresh agent that implemented nothing closes it. One branch carries the run. The owner is asked
once per milestone, in numbered needs, and every reply and every run's measured cost is recorded
under `docs/evidence/runs/`.

## Alternatives considered
The kit's default, a feature per session. Implementing on the faster model alone, with nothing
judged by the strongest. Running without stopping for the owner at all. Thorough checking, which
costs a second agent and a lead's re-run for every task.

## Consequences
The plan, the code and the verdict on a milestone come from different agents, and plans exist
before any code. A milestone costs a grounding, a
close and the tokens of its workflow runs; the runs and the close are bounded by a ceiling the
owner accepts before they are spent. The lead ticks; writers do not. Per-feature branches are not used for a built milestone.
