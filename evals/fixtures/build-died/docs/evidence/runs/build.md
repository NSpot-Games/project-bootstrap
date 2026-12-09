# The build: what set-up settled

**Set up:** 2026-12-08T09:02Z
**Branch:** build/M0, cut from main
**Remote:** origin, github.com, private
**Checking:** lean
**Whole-tree check:** `python -m pytest tests -q`
**Slow checks:** none yet
**Tracker:** none

## Models

- Strongest (Ground, checkers, reviewers, Close, the lead): the session's own
- Faster (writers and fixers): the next tier below it
- This session can: run workflows

## Budgets

- Machine time: 6 hours. Used so far: 31 minutes, as of 2026-12-08T09:40Z.
- Usage threshold: usage not readable here
- Gates: a stop after Ground and after Close

## What a push and a pull request start

A push starts the `test` job (about two minutes). Nothing deploys.

## What this build can and cannot read

| Thing | Readable | How, or what the owner does instead |
|---|---|---|
| The CI result for a commit | no | the owner reads it and gives the run's number |

## The owner's answers at set-up

| Need | Kind | Question | Recommendation | The owner's words | Read as | When |
|---|---|---|---|---|---|---|
| S1 | decision | Build M0, with these models? | yes | "yes to S1 to S4, I'll decide S6 later" | yes | 2026-12-08T09:05Z |
| S2 | decision | Six hours of machine time; Ground at about 0.9M run tokens? | yes | (the same reply) | yes | 2026-12-08T09:05Z |
| S3 | decision | A stop after Ground and after Close? | yes | (the same reply) | yes | 2026-12-08T09:05Z |
| S4 | decision | Write the method into the project? | yes | (the same reply) | yes | 2026-12-08T09:05Z |
| S6 | outside | Push `build/M0` to `origin`, and open one pull request at the close? | yes to both | (the same reply) | not answered: nothing is pushed | 2026-12-08T09:05Z |

"Accept all" covered: S1 to S4. Answered by number: none yet; S6 is open.

## Changes since
