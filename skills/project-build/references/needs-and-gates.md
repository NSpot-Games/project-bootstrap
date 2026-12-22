# Needs and gates

The owner is the one part of a build that cannot be run in parallel. Everything here exists to
ask them once, in plain words, with a recommendation they can take whole, and to make sure an
answer given once is never asked for or carried by hand again.

## 1. A need

Every question for the owner is a **need** with a number that is never reused within a milestone
(`N1`, `N2`; set-up's are `S1`, `S2`). Each has:

| Part | What it says |
|---|---|
| Kind | one of the eight below |
| Question | in plain words, for someone who has not read the plans; what each answer changes |
| Recommendation | the answer the build would take, and why, in a sentence |
| Meanwhile | what the build does until it is answered |
| Blocks | the features or tasks that cannot be done first, or nothing |

| Kind | Covered by "accept all" | Meanwhile |
|---|---|---|
| decision, scope, source | yes, except opening a scope tier (below) | the build goes on with the recommendation |
| ADR | yes, for the ADRs the list names | the ADR stays `proposed`; work goes on unless it is marked blocking |
| external reading (a CI result, a page behind a sign-in) | no: it is a fact only the owner can give | work goes on, except for the owner's verdict on a prototype (below); the line it proves stays unticked |
| access, money, outside (anything that leaves the repository) | **never** | nothing happens; it waits for a yes that names its number |

One need of kind scope does not go on with its recommendation: behaviour the close found that
nobody asked for stays as built until the owner answers, even where the close recommends taking
it out (`references/sittings.md §4`).

Three needs of a prototype hold the build:

- **the verdict** its milestone exits on, of kind external reading: its meanwhile is "nothing; the
  build stops here", it blocks the next milestone where there is one, and no recommendation stands
  in for it (`references/sittings.md §4`, item 6);
- **which toy to keep**, of kind decision (`references/sittings.md §3`, item 9);
- **what is proposed for a new prototype after *change***, of kind scope (`references/sittings.md §4`,
  item 6).

One more need holds the build, in a project whose workflow file has scope tiers: **whether to open
the next scope tier**, of kind scope, asked at the close of a tier's last milestone when a later
tier is left. Its meanwhile is "nothing; no milestone of that tier is grounded", even one already
`planned`. It is answered by its number: "accept all" does not open a tier.

One need of kind decision holds its own feature and no other: whether the contradiction passes of a
planning milestone go on after the fourth, or after one more that still changed the build
(`references/sittings.md §2a`). "Accept all" covers it.

A need of kind decision, scope or source is also a row in `<project>/docs/OPEN-QUESTIONS.md`,
with the need's number in the question and the recommendation written as the row's default: that
file stays the one home the kit gives open questions, and the generated current-state file reads
it. The row is deleted when the answer is recorded, as that file's own rule says.

## 2. What "accept all" covers

The list of needs ends with one line that the conductor writes and the owner reads:

> "Accept all" takes my recommendation on N1 to N5. It does not cover N6 (pushing the branch) and
> N7 (the CI reading), which need an answer by number, or ADRs 0012 to 0019, proposed before this
> milestone, which are listed under N8.

In the reference build every batch of needs was answered by taking the recommendations whole,
and once that answer was read as covering less than the owner meant: nineteen earlier decisions stayed unaccepted
and took another message. So the line is never left out, and every close lists **every**
`proposed` ADR by number in two groups: those the milestone wrote or touched, which "accept all"
covers, each with what accepting it decides; and the older ones, which are named and wait for a
word of their own.

No reply, however wide, is read as a yes to a need of kind access, money or outside, or to opening a
scope tier. A reply that does not name such a need by its number leaves it unanswered, and the
conductor says so in its next message.

## 3. Recording a reply

Whichever session the owner answers records the reply before doing anything else, in the
milestone's run record under "The owner's replies", as one appended entry: the time from the
clock, the words as given, the needs they were read to answer and how, and anything the reply
refers to (a commit, a run's number). A secret in a reply is written as `[secret removed]`. The
entry is committed by its path alone, with a message "M1: the owner's answers recorded". That
commit, and no other, moves the record's Next line: from `gate` to `implement`; and from `owner`, by
what the reply answers:

- to `ground`, when Ground had stopped, or when it settles what was proposed for a new prototype;
- to `implement`, when it unblocks a feature, chooses the toy to keep, answers on unrequested
  behaviour, or after a second reopen sends a defect back to be fixed again;
- to `close`, when the owner says to close with a feature not done, or after a second reopen leaves
  a defect as it is, or when it settles the reason of a close that returned `stopped`;
- to `done`, when it answers the needs of a close that returned `closed`, all of them, and leaves no
  task to run.

Next moves to `done` only when no need of that close is open, the owner's verdict included where the
milestone's exit is one; any other reply to the needs of a close that returned `closed` leaves it at
`owner`, except an answer on unrequested behaviour, which moves it to `implement`. A reply that
comes while Next is `implement` or `close` leaves it there, since a task or a recheck is still to
run, unless it brings a task to run, which makes it `implement`. An open need that holds nothing,
such as the merge or a CI reading, keeps Next at `owner` but does not hold the next milestone. The
reply that gives the verdict is also the one not committed by its path alone: its commit carries out
what the verdict asks (`references/sittings.md §4`, item 6). The hash of a reply's commit is written
beside the needs it answers, and on the Ceiling line, in the commit that follows: a commit cannot
hold its own hash, and nobody amends.

Then the answers are carried out where the kit keeps them: an accepted ADR gets its status, its
deciders and the date, and one that changes a frozen rule brings, in that commit, the edits to every
document it touches; an open-questions row is deleted; a scope tier the owner opened has its phase
set `active` in the roadmap, with its exit, and the phase before it `done`; a plan that rested on a
recommendation loses its "rests on" note. If the owner chose otherwise, the plan is corrected by one
more run of `assets/workflows/ground.js` with only that feature in `features` and the owner's
answer, word for word, in `redo`; the conductor writes no plan, and the feature is not started
before that run's commit.

A reply the session cannot map to a number is recorded all the same, marked "need: not clear",
and the next message asks which.

## 4. The gate message

One message, in this order:

1. **Needs from you**, numbered, each in the form of §1, the "accept all" line last.
2. **Done**: what the sitting produced, with summary lines (the plans and their task counts; or
   the features built, each with its run tokens against its ceiling).
3. **Findings**: what was found that nobody acted on; what agents decided alone.
4. **Next**: what the build does on a yes, the run tokens it may use, and the minutes.

With one message per milestone, the message after a close carries two lists under the first
heading: the close's needs, then the next milestone's, and says which plans rest on which of the
close's recommendations.

## 5. What no session can see

At set-up, and again at Ground for anything a plan newly depends on, find each thing the
milestone's exit needs that lies outside the repository: the CI result for a commit, a deployed
address, a published document, an account's balance. For each, try to read it with what is
already there: an anonymous request, or a command-line tool the owner has signed in (name the
command you ran). The build never signs in anywhere, never drives the owner's browser sessions,
never uses a token it finds on the machine, and never works around a refusal through a mirror or
an archive unless the owner says to.

The owner's verdict on a prototype is not such a thing. It is asked for once, at the milestone's
close (`references/sittings.md §4`, item 6), and neither at set-up nor after Ground.

What cannot be read becomes one need of kind access: the owner signs the tool in themselves (the
host's own command-line login, for instance), never by pasting a secret into the conversation.
The fallback, stated in the same need, is an external reading on the owner's word: the owner
reads the page and says what it shows, and the record keeps the run's number, the commit it was
for and the date. A line proved that way is "met on the owner's word", never plainly "met".

An external reading never sits inside a feature's "Done when", where it would hold the feature
open: in the reference build one such line held the last feature, and the close behind it,
through the longest wait of the day. Asked as a need, work and the close go on meanwhile; the
wait for the reading itself remains. The reading that closes a milestone is asked for one named
commit: the last one that
changes anything outside the docs folder. Later commits that change documents only do not reopen
it.

## 6. Pushing, the pull request, and the tracker

Pushing a branch can start pipelines on metered minutes, deploy a preview, and publish the run
record with the owner's words in it. So set-up reads the project's pipeline configuration and its
remote, and asks one need of kind outside:

> S6 (outside). Pushing `build/M0` to `origin` starts the `test` job on every push (a few minutes
> each) and nothing else. Under lean checking I push once, after the close's whole-tree check is
> green. At the close I would open one pull request against `main`. Yes to pushing, yes or no to
> my opening the pull request?

Under thorough checking the need gives the number of pushes instead, one a feature. Before that
yes, the build commits locally and pushes nothing. After it, only the lead pushes, and only when
the whole-tree check is green. Without a yes to the pull request, or without a
host tool that is signed in, the close's report gives the branch and the prepared title and body
for the owner to open it. With no remote there is nothing to ask: the build stays in local
commits and says so.

When the run's branch already has an open pull request — the bootstrap's, when the owner took
the build straight from it — S6 says what that means: every push adds the milestone's commits to
that pull request, so the bootstrap's documents and the milestone's code are reviewed and merged
together. Recommend merging it first: its documents were reviewed at the bootstrap's gates, and
the run then starts from the default branch on `build/M<n>`. Merging is the owner's; the build
never does it. If the owner keeps the one pull request, the close does not open another: on the
yes to S6 it replaces that pull request's title and body with the prepared text, and keeps the
old body below it.

With a tracker configured, its board writes (assigning, moving and closing issues) are named in
the same need. Ground claims nothing on the board; the lead runs the project's claim command as it
starts each feature, only on a yes to those board writes, and treats a refusal as a stop; the pull request's body closes each feature's
issue. No workflow agent runs the tracker's script. This rests on no measured run.

## 7. Never the build's to decide

Accepting an ADR; adding, dropping, splitting or re-ordering features or milestones; the ceiling
and the budget; the order of milestones; anything of kind access, money or outside; a legal question; whether something is
good enough to publish; merging.
