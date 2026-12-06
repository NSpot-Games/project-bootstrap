# Document quality

The self-check a design doc or a roadmap gets from its writer before a human is asked to review
it. It tests the writing, not the product: whether each statement is clear enough to build from
and to check. The sixth check is the one exception. It does not replace the review gate; it makes the human's review about direction
instead of about holes.

## 1. Six checks

Read the finished doc once more, against these, before posting the gate:

1. **Complete.** Every section the profile's outline lists is filled or removed. Each rule says
   who or what it applies to, and what happens.
2. **Clear.** No statement rests on a vague word (`§2`). A reader who was not in the brainstorm
   would build the same thing from it.
3. **Consistent.** No two statements disagree, inside the doc or with a doc already reviewed. A
   term has one name; the glossary's, where one exists.
4. **Checkable.** Each success criterion, exit and limit can be decided by a command, a count, a
   measurement or a named person's yes (`§3`).
5. **Covered.** For each primary journey or rule, the doc says what happens besides the normal
   case: the first use with nothing there yet, an input that is wrong, a step that fails halfway,
   and how it recovers. "Out of scope" is an answer; silence is not.
6. **Needed.** In a doc that names parts to build or run (architecture, runtime, deployment):
   every component, service, store, queue and dependency names the journey, the rule or the
   success criterion that needs it in this phase. One that serves none is a finding (`§4`):
   where the owner chose it, it stays and the doc says what it is for; otherwise it is left out,
   and leaving it out is a decision marked *recommended, not confirmed* that says what would
   bring it back. A part nobody can name a use for is cheapest to remove before anything is
   built on it.

## 2. Vague words

A statement that leans on one of these says nothing a session can build or check: *fast, quick,
slow, scalable, robust, reliable, secure, simple, easy, intuitive, user-friendly, seamless,
flexible, efficient, modern, appropriate, reasonable, as needed, etc.* Each one is replaced by
the number, the limit or the named check behind it, or the statement is cut.

| Vague | Stated |
|---|---|
| "Search is fast" | "A search over 10,000 records answers in under one second on the reference machine" |
| "The import is robust" | "A row that fails validation is skipped and listed in the report; the rest are imported" |
| "Secure sign-in" | "Sign-in by emailed link; a link works once and expires after fifteen minutes" |
| "Scales to large teams" | "Sized for 200 members per team; beyond that is out of scope for phase 1" |

## 3. Exits and success criteria that can be checked

A phase's or milestone's exit, and a design doc's success criteria, are written so that someone
who did not build the work can decide them in one session:

- **A number or an observable event**, with its unit and the conditions it holds under.
- **About the outcome**, not the mechanism: what a user or an operator can now do, not which
  component exists.
- **Decidable from what a session can read or run**; where only a person can judge it, the
  person is named.

| Does not decide | Decides |
|---|---|
| "The importer works" | "`import sample/` exits 0 and the report lists 120 rows imported, 0 skipped" |
| "Good performance" | "The first screen is usable within two seconds on a cold start, measured five times" |
| "Users like the editor" | "Three of five test users finish the first task without help" |
| "The API is done" | "Every endpoint the design doc lists answers its documented example request" |
| "Cache hit rate above 80%" | "A repeated search returns in under 200 ms" (the outcome the cache is for) |

The linter warns (`W010`) when the exit of a planned or in-progress milestone uses one of the
words in §2 and gives neither a number nor a command in backticks. It is a warning, and a crude
one: an exit can pass it and still decide nothing, so the table above remains the test.

## 4. What to do with a finding

- **The answer is already known** (the brainstorm, a setup answer, an earlier doc settles it):
  fix the doc.
- **The answer is a detail with a conventional default**: write the default, and list it in the
  doc's Decisions section as *recommended, not confirmed*.
- **The answer is the owner's and expensive to change later**: a row in
  `<project>/docs/OPEN-QUESTIONS.md`, and the doc states the assumption it is written on.

Never leave the vague sentence in place with a note beside it, and never ask the owner a string
of questions here: the gate is the one stop.

## 5. Reporting it

The gate message carries the result in one line, before the review line: how many findings were
fixed, how many became recommendations, how many became open questions; or that the check found
nothing. Example: "Self-check: 3 fixed, 1 recommended (§7.2), 1 open question." The line is a
count with section numbers, not a list of what was reworded.
