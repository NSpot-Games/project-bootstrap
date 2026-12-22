# M<n>: the run record

**Next:** <ground | gate | implement | close | owner | done>
**Ceiling:** <run tokens for the milestone, once Ground has proposed it; "accepted in <commit>" once the owner has>

Next leaves `gate` and `owner` only in the commit that records the owner's reply: `gate` to
`implement`; `owner` to `ground` (Ground had stopped, or a new prototype's proposal is settled),
`implement` (a feature is unblocked, the toy to keep is chosen, unrequested behaviour is answered
on, or a defect a second reopen found is to be fixed again), `close` (the owner says to close with a
feature not done or that defect left, or the reply settles the reason of a close that returned
`stopped`) or `done` (the reply answers the needs of a close that returned `closed`, all of them,
and leaves no task to run). Next moves to `done` only when no need of that close is open, the
owner's verdict included where the milestone's exit is one; any other reply to the needs of a close
that returned `closed` leaves it at `owner`, except an answer on unrequested behaviour, which moves
it to `implement`. A reply that comes while Next is `implement` or `close` leaves it there, unless
it brings a task to run, which makes it `implement`. Once the task of such an answer has run, Next
is `close` if the close is to check it again; otherwise `owner` while any need of the close, a
verdict included, is unanswered, and `done` when none is.

## Sittings and runs

One start line and one end line each. Times are UTC, read from the clock. A start line with no
end line is a sitting that died: the next session checks each unticked task that has commits
before it goes on.

| What | Started | Base commit | Model, effort | Ended | Run tokens | Minutes | Agents | Outcome |
|---|---|---|---|---|---|---|---|---|
| Ground | <time> | <hash> | <model>, high | <time> | <n> | <n> | <n> | <grounded: 5 plans, 3 problems found, 3 fixed> |
| M<n>-01, T1 to T4 (4 tasks) | <time> | <hash> | <writer> / <judge> | <time> | <n> | <n> | <n> | <passed; 1 send-back> |

## Features

| Feature | Tasks | Estimate | Ceiling | Run tokens used | Minutes | Send-backs | Review: blocking, fixed, left | State |
|---|---|---|---|---|---|---|---|---|
| M<n>-01 | <n> | <n> | <n> | <n> | <n> | <n> | <0, 0, 0> | <done> |

## Needs

| Need | Kind | Question | Recommendation | Meanwhile | Blocks | Answer | Recorded in |
|---|---|---|---|---|---|---|---|
| N1 | <kind> | <question, in plain words> | <recommendation> | <what the build does until answered> | <IDs, or nothing> | <open, or what was decided> | <commit> |

"Accept all" covers: <numbers>. It does not cover: <numbers, and why>.

## The owner's replies

Appended, never edited. Recorded by whichever session received the reply, before anything else.

- <time>, in <which session>: "<the reply, word for word>". Read as: <need by need>. Refers to: <a commit, a run's number, or nothing>.

## Decided by agents, not yet seen by the owner

- <the choice, where it was made, and what the other choice was>

## Not checked, and why

- <what nobody checked>

## Findings

- <what was found and not acted on; a reviewer's finding the lead overruled, with the reason; a stop rule that fired>

## The pull request, prepared

**Title:** <title>

<body>
