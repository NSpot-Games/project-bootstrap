# Consistency pass

The final read of the whole design. Read every file in `<project>/docs/vision/` together, then
look for each kind of problem below. Sections 1 to 5 find what the design says twice and
differently: fix each finding in the files, and report each one (section 6). Section 7 finds
what the design never says.

## 1. Rules that cannot happen

A rule that assumes a state the rest of the design rules out: a bonus for something the design
never allows, an upgrade that costs a currency nothing pays out, a trigger on an event that
every other rule prevents. Check every rule's condition against the rules that govern that condition.

## 2. Numbers and timings that clash

The same quantity stated differently in two files; a timing that does not fit inside the
timing that contains it (a step longer than the session it belongs to); a total that the parts
cannot add up to.

## 3. Limits inside the normal case

A limit, penalty or alarm that fires during ordinary, intended use: a reminder that fires before
the period it reminds about can end, an anti-stall rule that triggers inside a normal fight's length, a cap
below the starting value. Compare every limit with the normal range the design intends.

## 4. Stale summaries

`<project>/docs/vision/README.md`'s hook, purpose, decided table and still-to-design table, and any other summary,
against the area files they summarize. The area file is the truth; the summary is corrected.

## 5. Fairness and abuse

Where money, luck or rank meet: a paid or random advantage leaking into a ranked or competitive
part; a loop that pays out without limit; an action that is always correct, so no decision is
left. Check each pillar against the whole: does anything break it?

## 6. Reporting

Fix each finding with the option that keeps the pillars and the hook, and report it as one line:
what contradicted what, the fix made, and the option not taken, so the person can reverse it.
Ask only when the fix forces a choice between two pillars, and then only about the first such
finding, built as `references/questions.md` describes, as the message's last line; fix the rest;
list any other pillar conflict for the next message.
If no section finds anything, change nothing and say so.

## 7. Missing areas

Go through the eight areas below and rate each against the files. An area is **covered** when a
rule, a pillar, the purpose or a "Still to design" item speaks to it. It **does not apply** when
the product has no such thing (a tool for one person has no roles). It is **missing** when it
applies and no file mentions it.

| Area | What the design should say |
|---|---|
| People and roles | who uses it, in which roles, and what one role can do that another cannot |
| The core loop | what a person does again and again, and what brings them back |
| First use, empty states and failure | what a person meets before there is any content, history or other people; what happens when a step of the core loop fails or the other side does not act |
| Lifecycle | how the things it holds are created, changed and removed, and what happens when a person leaves |
| Money and abuse | who pays for what; how someone could cheat, spam or harm another person, and what stops them |
| Privacy | what it knows about each person, who else sees it, and how long it is kept |
| Scale | how many people or items it is designed for at first, and whether it works with very few |
| Success | how anyone will know it is working: a number, or an event someone can observe |

A missing area is not decided here and not asked about here. For each one:

- Add it to the still-to-design table in `<project>/docs/vision/README.md` as an open item: one
  line stating the question the design does not answer.
- If it belongs to an area that has a file, add the same line to that file's "Still to design".
  Otherwise the README row names the area without a link; its file is created on its first
  decision, as for any area.
- If its answer could change a rule, a pillar or the hook already decided, end the line with
  "(could change <the rule>)".
- Record nothing in `<project>/docs/vision/alternatives.md`: nothing was chosen.

Report one line per missing area: the area, the question left open, and the decided rule it
could change, when there is one. Covered areas and areas that do not apply are reported as a
count. When the pass runs again, an area already in the table is covered: never add a second row.
