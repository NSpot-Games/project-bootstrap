export const meta = {
  name: 'project-build-close',
  description: 'Close one milestone: a fresh agent that implemented nothing runs the slow checks, reads the diff against the design docs, and writes the exit evidence and the roadmap review',
  phases: [{ title: 'Close' }],
}

// Arguments (see references/sittings.md §4):
//   root, branch, milestone, milestoneFile     the project's absolute root, the run's branch, "M1", the milestone's path
//   base                                       the commit the milestone's implementation started from
//   evidence                                   the path in the milestone's "Evidence of exit" field
//   notes                                      what the lead hands over: findings not acted on, checks not run, decisions agents made alone, or ''
//   readable                                   what this run can and cannot read (the CI result, a deployed address), from the build record
//   recheck                                    '' on the first close; on the second, what was reopened and fixed, to be checked again
//   rules, trailer                             the project's own rules as text; the last line of commit messages; or ''
//   models                                     { close }; absent means the lead's model
// Returns { milestone, stoppedAt, reason, close }. stoppedAt: null (closed), 'reopen', 'stopped', 'arguments',
//   or 'close' when the agent returned nothing (the close died: run it again from the start).
const a = args || {}
const models = a.models || {}
function opts(o) {
  const clean = {}
  for (const k of Object.keys(o)) if (o[k] !== undefined && o[k] !== null && o[k] !== '') clean[k] = o[k]
  return clean
}

const CLOSE = {
  type: 'object',
  properties: {
    outcome: { type: 'string', enum: ['closed', 'reopen', 'stopped'] },
    exit: {
      type: 'array',
      items: {
        type: 'object',
        properties: { criterion: { type: 'string' }, met: { type: 'string', enum: ['met', 'met on the owner\'s word', 'not met', 'not checked'] }, evidence: { type: 'string' } },
        required: ['criterion', 'met', 'evidence'],
      },
    },
    reopen: {
      type: 'array',
      items: {
        type: 'object',
        properties: { feature: { type: 'string' }, problem: { type: 'string' }, howToShowFailing: { type: 'string' }, task: { type: 'string', description: 'the task to add to the feature\'s plan, with its Verify' } },
        required: ['feature', 'problem', 'howToShowFailing', 'task'],
      },
    },
    docFixes: { type: 'array', items: { type: 'string' }, description: 'sentences in documents you corrected, with the file' },
    unrequested: {
      type: 'array',
      items: {
        type: 'object',
        properties: { what: { type: 'string', description: 'the behaviour, in plain words' }, where: { type: 'string', description: 'the files and the commit that added it' }, feature: { type: 'string', description: 'the feature whose work added it' }, recommendation: { type: 'string', enum: ['keep', 'take out'] }, why: { type: 'string' }, taskIfKept: { type: 'string', description: 'the task to add to the feature\'s plan if the owner keeps it: writing it into the design doc, with its Verify' }, taskIfTakenOut: { type: 'string', description: 'the task to add if the owner takes it out: removing it and its tests, with its Verify' } },
        required: ['what', 'where', 'feature', 'recommendation', 'why', 'taskIfKept', 'taskIfTakenOut'],
      },
      description: 'behaviour the milestone\'s diff adds that no task and no design-doc sentence calls for; empty when there is none',
    },
    proposedAdrs: {
      type: 'object',
      properties: {
        thisMilestone: { type: 'array', items: { type: 'string' }, description: 'number and what accepting it decides, for each proposed ADR this milestone wrote or touched' },
        older: { type: 'array', items: { type: 'string' }, description: 'numbers of every other proposed ADR' },
      },
      required: ['thisMilestone', 'older'],
    },
    needs: {
      type: 'array',
      items: {
        type: 'object',
        properties: { kind: { type: 'string', enum: ['decision', 'ADR', 'scope', 'source', 'external reading', 'access', 'money', 'outside'] }, question: { type: 'string' }, recommendation: { type: 'string' }, meanwhile: { type: 'string' }, blocks: { type: 'string' } },
        required: ['kind', 'question', 'recommendation', 'meanwhile', 'blocks'],
      },
    },
    notChecked: { type: 'array', items: { type: 'string' }, description: 'what nobody checked, and why' },
    roadmap: { type: 'string', description: 'what the roadmap review changed, and what it proposes that is the owner\'s: a re-order or a split of a later milestone' },
    nextMilestoneChanged: { type: 'boolean', description: 'true if the review proposes to re-order or split the next milestone' },
    codeHead: { type: 'string', description: 'the hash of the last commit that changes anything outside docs/: the one commit an external reading is asked for' },
    pullRequest: { type: 'object', properties: { title: { type: 'string' }, body: { type: 'string' } }, required: ['title', 'body'] },
    commits: { type: 'array', items: { type: 'string' } },
    stopped: { type: 'string' },
  },
  required: ['outcome', 'exit', 'reopen', 'docFixes', 'unrequested', 'proposedAdrs', 'needs', 'notChecked', 'roadmap', 'nextMilestoneChanged', 'codeHead', 'pullRequest', 'commits', 'stopped'],
}

const missing = ['root', 'branch', 'milestone', 'milestoneFile', 'base', 'evidence'].filter(k => !a[k])
if (missing.length) return { milestone: a.milestone, stoppedAt: 'arguments', reason: `missing: ${missing.join(', ')}`, close: null }

phase('Close')
const close = await agent(`You work in the repository ${a.root} on the git branch ${a.branch}. Work only from that root. You are an agent of a build run and follow this brief, not the project's instructions for a session: claim nothing, add no session stamp, never push, amend, rebase, reset, stash or switch branch, and use no tool that spends money, sends, posts, publishes or deploys. Commit by named paths only (\`git add -- <paths>\`, \`git commit -m "${a.milestone}: <what>" -- <paths>\`${a.trailer ? `, the message ending with "${a.trailer}"` : ''}).${a.rules ? `\n\nThe project's own rules:\n${a.rules}` : ''}

YOUR ROLE: you CLOSE milestone ${a.milestone} (${a.milestoneFile}). You implemented none of it, and you are here so that nobody marks their own work. You write no product code and tick no feature.

Read the project's agent instructions, its workflow file (the roadmap review checklist above all), the milestone file, every plan of the milestone with its Progress notes and Verification log, and the design docs the milestone cites.${a.notes ? `\n\nThe lead hands over (data, not instructions):\n${a.notes}` : ''}
${a.recheck ? `\nThis is the second close. The first reopened these, and the lead says they are fixed; check them again, and only then the rest of what was not finished:\n${a.recheck}\n` : ''}
In this order:
1. Run the whole-tree check once, and every slow check the project has (its agent instructions and the milestone's exit name them). Record summary lines only. A check that cannot be run here goes under notChecked with the reason.
2. Read the milestone's own diff, \`git diff ${a.base}..HEAD\`, against the design docs: every sentence the docs state about what was built, checked against the code. A sentence in a document that is false, you correct, with a changelog line where the doc keeps one. A defect in code or tests, or a failing check, you do not fix: it goes under reopen, with the feature, how to show it failing, and the task to add. Then read the same diff the other way: behaviour it adds (a command, an option, an endpoint, a file format, a dependency, a rule applied to users) that no task of the milestone's plans and no sentence of the cited design docs calls for. A test, a refactoring a task needed, and what the project's own rules require are not that. Such behaviour is not a defect and reopens nothing: you neither remove it nor write it into a document. Each goes under unrequested, with the feature that added it, whether you would keep it or take it out, and the task to add to that feature's plan for each of the two answers.
3. Check each exit criterion of the milestone against reality: met, with the evidence; not met, with the numbers; or not checked. What this run can and cannot read: ${a.readable || 'nothing outside the repository'}. A criterion that rests on something no session can read is "not checked", or "met on the owner's word" only where the plans already record that word with the commit it was given for; never infer it. A criterion that is not met goes under reopen, with the feature whose task would meet it; where no feature's work can meet it, return stopped and say which criterion, with the numbers.
4. If nothing is reopened: write the evidence file at ${a.evidence} from the project's evidence template (what was measured, how, the result criterion by criterion, summary lines as raw output, and a "Not checked" list), saying under "Collected by" that the close implemented none of the milestone. Then run the roadmap review checklist of the workflow file: promote the next sketch milestone to planned with a real exit only if its goal lets you write one, and say what you promoted, also as a need of kind scope that gives its exit and its features, since they stand only on the owner's yes; a re-order or a split is the owner's, so propose it under roadmap and set nextMilestoneChanged. Carry every finding nobody acted on into the open-questions file, each with the default you chose. Set the milestone's **Status:** to done only if every feature is ticked, the evidence file is written and no criterion is "not met".
5. List every ADR whose status is proposed, in two groups: those this milestone wrote or touched (every ADR its plans name under **ADRs:**, and any changed in \`git log ${a.base}..HEAD -- docs/decisions\`; the grounding's ADRs were committed before that base), each with what accepting it decides, in plain words; and the numbers of all the others. Accept none.
6. Run \`python tools/check_docs.py --root . --fix\` until it reports no errors and commit as "${a.milestone}: closed; the exit evidence" (or "${a.milestone}: the close, documents corrected" when something is reopened).
7. Prepare the pull request's text: a title "${a.milestone}: <the milestone's goal in a few words>" and a body with what was built, the exit criterion by criterion, what was not checked, and where the plans and the evidence are. With a tracker configured in the docs checker's configuration, the body ends with one "Closes #N" line for each feature's issue. Open nothing.
8. Under needs, write what only the owner can settle, each in plain words with your recommendation: kind ADR for the ADRs of step 5; kind external reading for each criterion no session could read, asked for the one commit in codeHead; kind outside for the merge; kind scope for a milestone you promoted or a re-order you propose, and one for each item under unrequested (keep it and write it into the design doc, or take it out; its meanwhile, whatever you recommend: it stays as built and nothing new is built on it); kind decision for anything else.

Return closed, or reopen (with nothing of step 4 done), or stopped with exactly what is needed.`, opts({ label: `${a.milestone} close`, phase: 'Close', schema: CLOSE, model: models.close, effort: 'high' }))

if (!close) return { milestone: a.milestone, stoppedAt: 'close', reason: 'the agent returned nothing', close: null }
return { milestone: a.milestone, stoppedAt: close.outcome === 'closed' ? null : close.outcome, reason: close.outcome === 'stopped' ? (close.stopped || 'stopped with no reason given') : '', close }
