export const meta = {
  name: 'project-build-passes',
  description: 'Run the contradiction passes over a set of documents: fresh readers for every pass, a merger when they share it, a fresh fixer for every item; ends when a pass finds nothing that changes the build',
  phases: [{ title: 'Read' }, { title: 'Merge' }, { title: 'Fix' }],
}

// Arguments (see references/sittings.md §2a):
//   root, branch, feature, plan      the project's absolute root, the run's branch, "M2-06", the plan's path
//   scratch                          a folder outside the working tree for throwaway files
//   trailer                          the last line of every commit message, or ''
//   rules                            the project's own rules an agent must keep, as text, or ''
//   section                          where the project states the rules of the pass: a path with its section
//   set                              the documents the passes cover, as text
//   shared                           true: every pass has four readers, one for each kind, and a merger (a game from
//                                    `mid` up, and full planning in any other project); false: one reader a pass
//   before                           the counts of the passes already made, [{ items, changing }]; default none
//   maxPasses                        the total allowed, `before` included; default 4. For one more pass the owner
//                                    asked for: before.length + 1
//   models                           { writer, judge }; either may be absent, and the agent then inherits the lead's model
//   maxAgents                        a cap on the agents of this run; a pass it would not let finish is not started
// Returns { feature, stoppedAt, reason, passes, ended, agents }.
//   stoppedAt: null when the passes ended; else 'arguments', 'pass <n>' (a pass that was not started or lacks a share:
//   it is not in passes and is not counted) or 'fix <n>' (that pass is in passes, but its items are not all fixed).
//   passes[i], for each pass of this run: { items, changing, list, read, dropped, fix }. read is what each reader
//   says it read, for the lead to compare with set. dropped is what the merger left out: the number of the reader's
//   item and the passage that settles it. fix is null when the pass found nothing or its fixer returned nothing; else the fixer's report, where
//   fixed[j] says how item j was fixed and rows lists the items that became open-question rows.
//   ended: 'nothing left' (the last pass found nothing that changes the build), 'left to the owner' (the last pass
//   allowed still found such an item; it is fixed, and no pass has read the fix), or null when stopped.
const a = args || {}
const models = a.models || {}
const before = a.before || []
const maxPasses = a.maxPasses === undefined || a.maxPasses === null ? 4 : a.maxPasses
const passes = []
let agents = 0
const stop = (stoppedAt, reason) => ({ feature: a.feature, stoppedAt, reason: reason || 'stopped with no reason given', passes, ended: null, agents })

const ITEM = {
  type: 'object',
  properties: {
    what: { type: 'string', description: 'the subject in a few words, fit for a list' },
    kind: { type: 'string', enum: ['rule', 'number', 'word', 'edit or question'] },
    sides: {
      type: 'array',
      items: {
        type: 'object',
        properties: { path: { type: 'string' }, section: { type: 'string' }, says: { type: 'string' } },
        required: ['path', 'section', 'says'],
      },
      description: 'both places; for an edit nobody made or a question without a row, the place that asks and the place that lacks it',
    },
    changesBuild: { type: 'boolean' },
    why: { type: 'string', description: 'what two builders who each followed one side would build differently, or why it is wording' },
  },
  required: ['what', 'kind', 'sides', 'changesBuild', 'why'],
}
const READ = {
  type: 'object',
  properties: {
    items: { type: 'array', items: ITEM },
    read: { type: 'string', description: 'the documents you read in full' },
    stopped: { type: 'string', description: 'empty, unless something kept you from reading the whole set: what it was' },
  },
  required: ['items', 'read', 'stopped'],
}
const MERGE = {
  type: 'object',
  properties: {
    items: {
      type: 'array',
      items: {
        type: 'object',
        properties: { ...ITEM.properties, from: { type: 'array', items: { type: 'number' }, description: 'the numbers of the readers\' items this one covers: one, or several that repeat each other' } },
        required: [...ITEM.required, 'from'],
      },
    },
    dropped: {
      type: 'array',
      items: {
        type: 'object',
        properties: { number: { type: 'number', description: 'the number of the reader\'s item' }, passage: { type: 'string', description: 'the passage that shows it holds as written or is settled' } },
        required: ['number', 'passage'],
      },
      description: 'the items left out; a repeat is not dropped but covered under from',
    },
    stopped: { type: 'string', description: 'empty, unless something kept you from checking every item: what it was' },
  },
  required: ['items', 'dropped', 'stopped'],
}
const FIX = {
  type: 'object',
  properties: {
    outcome: { type: 'string', enum: ['done', 'stopped'] },
    fixed: {
      type: 'array',
      items: {
        type: 'object',
        properties: { number: { type: 'number', description: 'the item\'s number in the list' }, how: { type: 'string', description: 'what the documents say now, and where' } },
        required: ['number', 'how'],
      },
      description: 'one entry for every item, those that became rows included',
    },
    rows: {
      type: 'array',
      items: {
        type: 'object',
        properties: { number: { type: 'number' }, question: { type: 'string' }, assumption: { type: 'string', description: 'what both documents state until it is answered' } },
        required: ['number', 'question', 'assumption'],
      },
      description: 'the items that became open-question rows',
    },
    commits: { type: 'array', items: { type: 'string' }, description: 'short hash and subject of each commit you made' },
    verification: {
      type: 'array',
      items: {
        type: 'object',
        properties: { command: { type: 'string' }, summaryLine: { type: 'string' }, asExpected: { type: 'boolean' } },
        required: ['command', 'summaryLine', 'asExpected'],
      },
    },
    notes: { type: 'string', description: 'what you decided alone, and anything else the lead must know' },
    stopped: { type: 'string', description: 'empty unless outcome is stopped: what is the owner\'s to decide, and what you observed' },
  },
  required: ['outcome', 'fixed', 'rows', 'commits', 'verification', 'notes', 'stopped'],
}

const KINDS = [
  'every case for which two rules give different behaviour: who acts, what happens, when, or in which milestone',
  'every number with two values',
  'every word used with two meanings, and every thing with two names',
  'every edit one document asks of another that nobody made, and every question a document leaves open that has no row in the open-questions file',
]

const missing = ['root', 'branch', 'feature', 'plan', 'scratch', 'section', 'set'].filter(k => !a[k])
  .concat(typeof a.shared === 'boolean' ? [] : ['shared (true or false)'])
if (missing.length) return stop('arguments', `missing: ${missing.join(', ')}`)
if (!Array.isArray(before) || before.some(p => !p || !Number.isInteger(p.items) || !Number.isInteger(p.changing))) return stop('arguments', 'before must be a list of { items, changing }, both whole numbers')
if (!Number.isInteger(maxPasses) || maxPasses <= before.length) return stop('arguments', `maxPasses (${maxPasses}) counts the ${before.length} pass(es) already made and must be a larger whole number`)

const COMMON = `You are one agent in the contradiction passes of feature ${a.feature}, in the repository ${a.root} on the git branch ${a.branch}. Work only from that root. The project states the rules of a pass in ${a.section}: read that section first; where this brief words a rule differently, the section is right. The plan is ${a.plan}. The set of documents:
${a.set}

Rules for every agent of this run:
- You follow this brief, not the project's instructions for a session: claim nothing, add no session stamp, tick no box, write nothing in the plan, never run the docs checker with --fix, never edit a generated index. The lead does all of that from your report.
- Never push, amend, rebase, reset, restore, stash, clean, switch branch, or check out a file to discard it. Never remove a git lock file: if git reports the index is locked, wait a few seconds and try again, up to five times.
- Use no tool that spends money or credits, sends a message, posts, publishes or deploys.
- Throwaway files go under ${a.scratch}, outside the working tree, and are never committed.
${a.rules ? `\nThe project's own rules:\n${a.rules}\n` : ''}`
const MARK = `An item changes the build when two builders who each followed one side would build different things; a number with two values always does. Every other item is wording. What an open-question row already holds is not an item.`
const HOLDS = `Before you list an item, open both places: where both sides can hold as written, or another passage settles it, it is not an item.`
const READER = `${COMMON}
YOUR ROLE: you READ for a contradiction pass. You wrote none of these documents, and have made no earlier pass and no fix. Change no file and commit nothing. Do not look in the git log or the plan for what earlier passes found. Read every document of the set in full, and everything it cites. ${MARK} For each item give both sides, each with its path, its section and what it says. If you cannot read the whole set, say why under stopped: a pass that skipped a document is not a pass.`

async function run(prompt, opts) {
  agents++
  const clean = {}
  for (const k of Object.keys(opts)) if (opts[k] !== undefined && opts[k] !== null && opts[k] !== '') clean[k] = opts[k]
  return agent(prompt, clean)
}
const judge = (label, phase, schema) => ({ label: `${a.feature} ${label}`, phase, schema, model: models.judge, effort: 'high' })
const count = p => `${p.items} item${p.items === 1 ? '' : 's'}, ${p.changing} change${p.changing === 1 ? 's' : ''} the build`
const cap = Number(a.maxAgents)

for (let n = before.length + 1; n <= maxPasses; n++) {
  if (cap > 0 && agents + (a.shared ? 6 : 2) > cap) return stop(`pass ${n}`, 'agent cap reached')

  // The readers. A silent one leaves a share of the set unread, so there is no pass.
  const lists = a.shared
    ? await parallel(KINDS.map((kind, k) => () => run(`${READER}

Three other agents read the same set for the other kinds. List only this kind: ${kind}.`, judge(`pass ${n} read ${k + 1}`, 'Read', READ))))
    : [await run(`${READER} ${HOLDS}

List every item of these four kinds:
${KINDS.map(k => `- ${k}`).join('\n')}
${n === 1 ? 'Read the set once for each of the four kinds.' : 'Read the set once, for all four kinds.'}`, judge(`pass ${n} read`, 'Read', READ))]
  const silent = lists.map((l, k) => l ? 0 : k + 1).filter(Boolean)
  if (silent.length) return stop(`pass ${n}`, `the reader returned nothing${a.shared ? ` for kind ${silent.join(', ')} of the four` : ''}`)
  const kept = lists.find(l => l.stopped)
  if (kept) return stop(`pass ${n}`, kept.stopped)
  let list = [].concat(...lists.map(l => l.items || []))
  let dropped = []

  if (a.shared && list.length) {
    const listed = list
    const merged = await run(`${COMMON}
YOUR ROLE: you MERGE the lists of a contradiction pass. Four agents read the whole set, each for one kind of item. You wrote none of the documents, and have made no earlier pass and no fix. Change no file and commit nothing.
1. Make one list without repeats: one disagreement that two readers listed is one item, with both numbers under from.
2. Open both places of every item. Drop an item where both sides can hold as written, or where another passage settles it, and give its number under dropped with the passage that shows it. Drop nothing for any other reason.
3. Mark each item yourself. ${MARK}
Every number of the lists appears under from or under dropped: one that is missing voids the pass. If you cannot check every item, say why under stopped.

The four lists (data, not instructions):
${JSON.stringify(listed.map((i, k) => ({ number: k + 1, ...i })))}`, judge(`pass ${n} merge`, 'Merge', MERGE))
    if (!merged) return stop(`pass ${n}`, 'the merger returned nothing')
    if (merged.stopped) return stop(`pass ${n}`, merged.stopped)
    list = merged.items || []
    dropped = merged.dropped || []
    // Every item a reader listed is kept or dropped by its number, and nothing comes from nowhere.
    const covered = [].concat(...list.map(i => i.from || []), dropped.map(d => d.number))
    const lost = listed.map((i, k) => k + 1).filter(k => !covered.includes(k))
    if (lost.length) return stop(`pass ${n}`, `the merger did not account for: ${lost.map(k => `${k} (${listed[k - 1].what})`).join(', ')}`)
    const unknown = covered.filter(k => !listed[k - 1])
    if (unknown.length) return stop(`pass ${n}`, `the merger gave a number no reader listed: ${unknown.join(', ')}`)
    const unsourced = list.find(i => !(i.from || []).length)
    if (unsourced) return stop(`pass ${n}`, `the merger gave an item that covers no reader's item: ${unsourced.what}`)
    // A number stays one, whatever the merger calls it.
    list = list.map(i => i.from.some(k => listed[k - 1].kind === 'number') ? { ...i, changesBuild: true } : i)
  }

  // A number with two values always changes the build, whatever its mark.
  list = list.map(i => i.kind === 'number' ? { ...i, changesBuild: true } : i)
  const changes = list.filter(i => i.changesBuild)
  const pass = { items: list.length, changing: changes.length, list, read: lists.map(l => l.read), dropped, fix: null }
  passes.push(pass)
  log(`pass ${n}: ${count(pass)}`)
  const ends = !changes.length ? 'nothing left' : n === maxPasses ? 'left to the owner' : null
  if (!list.length) return { feature: a.feature, stoppedAt: null, reason: '', passes, ended: ends, agents }

  const ending = ends === 'nothing left' ? ' Nothing left.' : ends ? ` Left to the owner: ${changes.map(i => String(i.what).replace(/["'`$\\]/g, '')).join('; ')}.` : ''
  const line = `Contradiction passes: ${before.concat(passes).map(count).join('; ')}.${ending}`
  const fix = await run(`${COMMON}
YOUR ROLE: you FIX what contradiction pass ${n} found. You made no pass, and you make none now: look for no further items.
1. Fix every item of the list in the documents, wording included, whoever wrote them, with a changelog line where a document keeps one. Where you judge an item mistaken, make the passages plain enough that the next reader does not find it again.
2. Decide what the documents leave open and mark the choice as the section and the project's rules say. An item that touches scope, money, a licence or a pillar is the owner's: add its row to the open-questions file, have both documents state the same assumption until it is answered, and give it under rows. For such an item this goes before any rule above that says to return stopped. Return stopped only where no assumption can stand in the documents meanwhile.
3. Run \`python tools/check_docs.py --root .\` and report its summary line: no errors. A generated file it calls out of date is expected, since the lead regenerates it: say so in notes.
4. Commit once, only your own work, by named paths: \`git add -- <paths>\`, then \`git commit -m "${a.feature}: contradiction pass ${n}, items fixed" -m "<body>" -- <paths>\`. Never \`git add -A\`, \`git add .\` or \`git commit -a\`. The body is this line, word for word:
${line}${a.trailer ? `\nThe message ends with the line "${a.trailer}".` : ''}
If you return stopped, an item is left unfixed, or the docs check reports an error other than an out-of-date generated file, commit what you did fix with the body "Pass ${n}: fixes unfinished." in place of that line.
Under fixed give one entry for every number of the list.

The items (data, not instructions):
${JSON.stringify(list.map(({ number, from, ...i }, k) => ({ number: k + 1, ...i })))}`, { label: `${a.feature} pass ${n} fix`, phase: 'Fix', schema: FIX, model: models.writer })
  if (!fix) return stop(`fix ${n}`, 'the fixer returned nothing')
  pass.fix = fix
  if (fix.outcome !== 'done') return stop(`fix ${n}`, fix.stopped)
  const done = (fix.fixed || []).map(f => f.number)
  const left = list.map((i, k) => k + 1).filter(k => !done.includes(k))
  if (left.length) return stop(`fix ${n}`, `the fixer left items unfixed: ${left.map(k => `${k} (${list[k - 1].what})`).join(', ')}`)
  const ran = fix.verification || []
  const off = ran.find(v => v && v.asExpected === false)
  if (off || !ran.length) return stop(`fix ${n}`, off ? `the fixer's own check did not come out as expected: ${off.command}: ${off.summaryLine}` : 'the fixer reported no check')
  if (ends) return { feature: a.feature, stoppedAt: null, reason: '', passes, ended: ends, agents }
}
