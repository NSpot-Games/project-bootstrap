export const meta = {
  name: 'project-build-ground',
  description: 'Ground one milestone: one agent writes every feature\'s plan, reviewers check each plan and all of them together, a fixer corrects',
  phases: [{ title: 'Ground' }, { title: 'Review' }, { title: 'Correct' }],
}

// Arguments (see references/sittings.md §2):
//   root, branch, milestone, milestoneFile      the project's absolute root, the run's branch, "M1", the milestone's path
//   features                                    [{ id, title, plan }]: the plan path each feature's plan is written to
//   built                                       what earlier milestones built and where to look (paths, the last run record), or ''
//   estimates                                   text: tokens and minutes a task, from the last run record or the skill's first figures
//   redo                                        '' on a first grounding; on a second, what the lead or the owner found, to be corrected in the plans that stand
//   assumed                                     '' or the earlier close's recommended answers this grounding rests on (a run ahead of the owner)
//   checking                                    'lean' (the default) or 'thorough', from the build record: who checks a task
//   planning                                    true when the milestone's Notes carry "- **Planning milestone:** yes": its features are
//                                               documents, so each is marked for a checker, and agents decide; default false
//   rules, trailer                              the project's own rules as text; the last line of commit messages; or ''
//   models                                      { ground, reviewer }; absent means the lead's model
// Returns { milestone, stoppedAt, reason, ground, findings, reviewed, corrected }. stoppedAt: null, or 'arguments',
//   'ground', 'review' (a reviewer did not answer: the plans stay `grounding`) or 'correct'. corrected holds the final
//   plans, the Order bullet, the whole list of needs, decidedAlone, notConfirmed and rejected.
const a = args || {}
const models = a.models || {}
function opts(o) {
  const clean = {}
  for (const k of Object.keys(o)) if (o[k] !== undefined && o[k] !== null && o[k] !== '') clean[k] = o[k]
  return clean
}

const NEED = {
  type: 'object',
  properties: {
    kind: { type: 'string', enum: ['decision', 'ADR', 'scope', 'source', 'external reading', 'access', 'money', 'outside'] },
    question: { type: 'string', description: 'in plain words, for a person who has not read the plans' },
    recommendation: { type: 'string' },
    meanwhile: { type: 'string', description: 'what the build does until it is answered; for access, money and outside: "nothing; waits for a yes by its number"' },
    blocks: { type: 'string', description: 'the feature or task IDs that cannot be done before the answer, or "nothing"' },
  },
  required: ['kind', 'question', 'recommendation', 'meanwhile', 'blocks'],
}
const GROUND = {
  type: 'object',
  properties: {
    outcome: { type: 'string', enum: ['grounded', 'stopped'] },
    plans: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          feature: { type: 'string' }, path: { type: 'string' }, tasks: { type: 'number' }, testFirst: { type: 'boolean' },
          estimateTokens: { type: 'number' }, ceilingTokens: { type: 'number' }, minutes: { type: 'number' },
          restsOn: { type: 'string', description: 'the unanswered needs or assumed answers this plan rests on, or ""' },
        },
        required: ['feature', 'path', 'tasks', 'testFirst', 'estimateTokens', 'ceilingTokens', 'minutes', 'restsOn'],
      },
    },
    order: { type: 'string', description: 'the Order bullet as written into the milestone\'s Notes' },
    needs: { type: 'array', items: NEED },
    decidedAlone: { type: 'array', items: { type: 'string' }, description: 'choices the plans make that the owner has not seen' },
    notConfirmed: { type: 'array', items: { type: 'string' }, description: 'what could not be confirmed, and where you looked' },
    rejected: { type: 'array', items: { type: 'string' }, description: 'reviewers\' problems judged mistaken, each with why; empty from the grounding agent' },
    commits: { type: 'array', items: { type: 'string' } },
    stopped: { type: 'string' },
  },
  required: ['outcome', 'plans', 'order', 'needs', 'decidedAlone', 'notConfirmed', 'rejected', 'commits', 'stopped'],
}
const FINDINGS = {
  type: 'object',
  properties: {
    problems: {
      type: 'array',
      items: {
        type: 'object',
        properties: { plan: { type: 'string' }, where: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } },
        required: ['plan', 'where', 'why', 'fix'],
      },
    },
    checked: { type: 'string' },
  },
  required: ['problems', 'checked'],
}

const missing = ['root', 'branch', 'milestone', 'milestoneFile', 'estimates'].filter(k => !a[k])
  .concat((a.features || []).length ? [] : ['features'])
  .concat((a.features || []).some(f => !f || !f.id || !f.title || !f.plan) ? ['a feature without id, title or plan'] : [])
if (missing.length) return { milestone: a.milestone, stoppedAt: 'arguments', reason: `missing: ${missing.join(', ')}`, ground: null, findings: [], reviewed: 0, corrected: null }

const lean = a.checking !== 'thorough'
const planning = a.planning === true
const LAST_LINE = planning
  ? `The last line of every plan is \`python tools/check_docs.py --root .\` reporting no errors: a planning milestone has no tests of its own.`
  : lean
  ? `The last line of every plan is the one command that runs this feature's own tests (the tests of the packages it touches), passing; the whole-tree check is not a line of any plan, because under lean checking it runs once, at the close.`
  : `The last line of every plan is the project's whole-tree check command passing.`
const TEST_FIRST = planning
  ? `This is a planning milestone: its features are documents, and they are the contract for all later work. So every task that writes a document ends with "**Checked:** yes"; no reason is owed for a mark. The Verify of such a task is, in place of a command, the buildable check of the project's workflow file (cite its section), worked by hand on one example that the task names, by an agent that did not write the document. A contradiction-pass task is one task, however many passes it takes: it names the documents the passes cover and cites the workflow file's section on the contradiction pass, which says who reads, who fixes and when the passes end. Its Verify is its line of counts in the plan's Verification log, ending "Nothing left.", or ending "Left to the owner:" with the owner's word to go on quoted beside it.`
  : lean
  ? `Checking is lean: a task gets no checker of its own unless you mark it, and marks are rare. End a task's line with "**Checked:** yes" only where a mistake in it could lose money, lose or corrupt data, break under concurrency, or open a security hole. Being built on by a later feature is not a reason to mark a task: in an early milestone almost every task is. Where a feature sets a contract other features build on (a schema, a public interface, a file format), pin it instead: the tests that state the contract are a task of their own, marked, naming the test files by path, written "by a different agent than" the code's task; the code's task is not marked, says the test files come out unchanged, and its Verify runs them. Every other task's tests are written in the task itself, by its writer, and its Verify runs them. A task that only writes documents is never marked. If you mark more than one task in three, give the reason for each mark in decidedAlone.`
  : `Where the feature is test-first, the tests are a task of their own, naming the test files by path, written "by a different agent than" the code's task, and the code's task says the test files come out unchanged.`
const HOLES = planning
  ? `- In a planning milestone the task is to decide. You write plans, not the documents: you do not edit design docs. Where the design has a hole, the plan picks a value or a rule and says how the document marks it: *recommended, not confirmed*, or \`tune in play\` for a value that only play can settle. Only scope, money, a licence or a pillar becomes a need, with your recommendation. A change to a rule of a frozen scope tier goes in as an ADR with status proposed, from the project's ADR template, and the frozen document stays as it is.`
  : `- A design decision the feature needs goes in as an ADR with status proposed, from the project's ADR template. You do not edit design docs: where the design has a hole (something the feature cannot be built without and the docs do not say), write a need with your recommendation, and make writing it into the design doc the first task of the feature that depends on it.`
const UNDECIDED = planning ? 'a task that leaves scope, money, a licence or a pillar to an agent' : 'a task that needs a decision nobody has made'
const MARKS = planning
  ? '; a task that writes a document and is not marked "**Checked:** yes" (this is a planning milestone: the mark is right on every task that writes a document, so never report one as a mark that should go)'
  : lean
    ? '; a task that could lose money, lose or corrupt data, break under concurrency or open a security hole and is not marked "**Checked:** yes"; a task marked so that is none of those and is not the tests that pin a contract other features build on (say which, and that the mark should go: being built on by a later feature is not a reason to mark a task, and a missing mark on such a task is not a problem to report)'
    : ''
const featureList = (a.features || []).map(f => `- ${f.id}: ${f.title} -> ${f.plan}`).join('\n')
const COMMON = `You work in the repository ${a.root} on the git branch ${a.branch}, for milestone ${a.milestone} (${a.milestoneFile}). Work only from that root. You are an agent of a build run and follow this brief, not the project's instructions for a session: claim nothing, add no session stamp, never push, amend, rebase, reset, stash or switch branch, and use no tool that spends money, sends, posts or publishes. Commit by named paths only (\`git add -- <paths>\`, \`git commit -m "${a.milestone}: <what>" -- <paths>\`${a.trailer ? `, the message ending with "${a.trailer}"` : ''}).${a.rules ? `\n\nThe project's own rules:\n${a.rules}` : ''}

The features and where each plan goes:
${featureList}
`

phase('Ground')
const ground = await agent(`${COMMON}
YOUR ROLE: you GROUND the milestone. You write every feature's plan in full, and no product code.

Read, in this order: the project's agent instructions, its workflow file, docs/CURRENT.md, the milestone file with its Notes, every design-doc section the milestone and its features cite, the ADRs that bear on them (grep the decisions folder), the open-questions file, and what is already built${a.built ? `: ${a.built}` : ' (inspect the packages the features will touch; run the tests of those packages, not the whole suite)'}.

Then, for each feature, copy the project's plan template (the lite one for a feature of three commits or fewer) to the path above and fill every part of it:
- **Status:** grounding. **Branch:** ${a.branch}, the run's one branch, not the template's feat/ name. No session stamp: the claim belongs to the run that implements.
- Current state: what you inspected, dated, with the commit; the code already there that the feature will use, by path; mark what you could not confirm and where you looked.
- Done when: observable lines with the exact command and the result expected. ${LAST_LINE} No line may depend on something no session can read (a CI page, a deployed address): put those in needs, kind "external reading".
- Stop and ask if: the conditions that are the owner's, and as its last line "**Token ceiling:** <n> tokens for the feature (about <m> minutes); an estimate, not a measurement."
- Where the template has them (the lite one does not: there, put the exact names, the signatures and what each test pins into the tasks' own words): Approach, alternatives, risks (each with the task that checks it), docs to update, and "Tests this feature adds", one line each with why the test earns its place. The alternatives include the least that would meet Done when; where you chose a larger approach, that line says what the least one fails. Every new dependency is named under Approach (in the lite one, in the task that adds it) with what it is needed for and why the repository, the standard library and the dependencies already there do not do it.
- Tasks: each one commit, each ending with **Verify:** and the cheapest command that proves it, with the output expected. Every task, and every line of Done when, serves the feature's line in the milestone, an exit criterion of the milestone or a sentence of a cited design doc (a test, a refactoring another task needs, a task that writes a decision into its design doc and what the project's own rules require do): plan nothing else, and no interface, base class, plugin point, configuration option or layer with one use in this milestone unless a design doc names it. ${TEST_FIRST}
${HOLES}
- A Markdown file that does not exist yet is named in words, not as a path, until the task that creates it.

Estimates: ${a.estimates} A feature's ceiling is twice its estimate.

Then write one **Order** bullet into the milestone's Notes: the first feature, which runs with nothing beside it when the others run on what it sets up; the order of the rest; which two features may run side by side, from which task to which, only where their files are disjoint apart from files you name; each paired feature's files; for each shared file, the task that writes it first; for a pair, the check commands scoped to each feature's files beside the whole-tree command; and any feature that waits on the owner's judgement, with the gate named. Never more than two side by side. Append each plan's path to its feature line in the milestone file.
${a.assumed ? `\nThe owner has not yet answered the earlier close. Plan on its recommended answers, which are:\n${a.assumed}\nSay in each plan's restsOn which of them it rests on.\n` : ''}${a.redo ? `\nPlans from an earlier grounding stand at the paths above. Do not start again: keep what is right in them, leave the Order bullet and every plan this does not touch as they stand, and correct this, which was found afterwards:\n${a.redo}\n` : ''}
You change the milestone's features (add, drop, split, re-order across milestones) only as a need of kind scope: plan the features as listed.

Before you finish: run \`python tools/check_docs.py --root . --fix\` until it reports no errors, and commit the plans, the milestone file, any ADR and the regenerated files as "${a.milestone}: the grounding, plans for review". If the milestone is done already, mis-scoped, or cannot be planned from the docs, return stopped and say exactly why.`, opts({ label: `${a.milestone} ground`, phase: 'Ground', schema: GROUND, model: models.ground, effort: 'high' }))

if (!ground || ground.outcome !== 'grounded') {
  return { milestone: a.milestone, stoppedAt: 'ground', reason: ground ? (ground.stopped || 'stopped with no reason given') : 'the agent returned nothing', ground, findings: [], reviewed: 0, corrected: null }
}

phase('Review')
const REVIEWER = `${COMMON}
YOUR ROLE: you REVIEW plans another agent has just written; you wrote none of them. Change no file and commit nothing. Read the project's agent instructions and the principles its roadmap states before the plans. Report only what would make the build wrong or stall: a rule or number that disagrees with the design doc it cites (open the doc and count); a Verify that cannot fail, or cannot be observed, or tests something other than its task; a "Done when" line that depends on something no session can read; a case the cited docs give that no task and no test covers; a name, signature or file that two plans give differently; ${UNDECIDED}; a task, or a line of Done when, that serves neither the feature's line in the milestone, nor an exit criterion of the milestone, nor a sentence of the cited docs (say where you looked; a test, a refactoring another task needs, a task that writes a decision into its design doc, and what the project's own rules require are not that); something a task builds that the repository, the standard library or a dependency already there provides (name the file or the function); a new dependency the plan does not name, or names without saying why what is already there does not do it; an interface, base class, plugin point, configuration option or layer with one use in this milestone that no design doc names; a task that breaks one of the project's own rules (its agent instructions give them) or a principle its roadmap or its design states, where the plan does not say why the way that keeps the rule fails; a path cited that does not exist${MARKS}. For each: the plan, where in it, why it is wrong with the sentence of the doc that shows it, and the smallest fix. No remarks on style.`
const reviews = await parallel((a.features || []).map(f => () => agent(`${REVIEWER}

Review this one plan in full: ${f.plan} (feature ${f.id}). Read every design-doc section it cites.`, opts({ label: `${f.id} plan review`, phase: 'Review', schema: FINDINGS, model: models.reviewer, effort: 'high' }))).concat([() => agent(`${REVIEWER}

Review the plans together, and the Order bullet in the milestone's Notes. Look across them: does every feature's "Depends on" agree with the order; does each plan use the names the plan it depends on defines; are the files of a pair really disjoint apart from the shared ones named; is every shared file given a first writer; does every exit criterion of the milestone have a task somewhere that proves it, and does every task serve a feature's line, an exit criterion or a cited sentence; do two plans build the same thing; does the sum of the ceilings look right against the tasks; is any feature marked as waiting on the owner's judgement that a machine could check, or the reverse.`, opts({ label: `${a.milestone} cross-plan review`, phase: 'Review', schema: FINDINGS, model: models.reviewer, effort: 'high' }))]))
const problems = reviews.filter(Boolean).flatMap(r => r.problems || [])
const reviewed = reviews.filter(Boolean).length
log(`${problems.length} problem(s) found in the plans by ${reviewed} of ${reviews.length} reviewers`)
const unreviewed = reviews.map((r, i) => r ? null : (i < a.features.length ? a.features[i].id : 'the plans together')).filter(Boolean)
if (unreviewed.length) return { milestone: a.milestone, stoppedAt: 'review', reason: `no review came back for: ${unreviewed.join(', ')}`, ground, findings: problems, reviewed, corrected: null }

phase('Correct')
const corrected = await agent(`${COMMON}
YOUR ROLE: you CORRECT the plans after their review, and set them ready. The plans were written by another agent; reviewers found the problems below.
${problems.length ? problems.map(p => `- ${p.plan}, ${p.where}: ${p.why} Fix proposed: ${p.fix}`).join('\n') : '- none'}
For each problem: open the plan and the doc it cites, and fix the plan if the reviewer is right; if the reviewer is mistaken, change nothing and say why in rejected. Where a plan breaks one of the project's rules or principles, the plan changes and the rule stands; a feature that cannot be built within the rule is a need. A task or a part that nothing calls for is cut from the plan, not put to the owner; where you judge the project needs it, write a need and leave it out of the plan. A problem that needs the owner becomes a need.${planning ? ' In this planning milestone only scope, money, a licence or a pillar needs the owner: for anything else pick a value and have the plan say how the document marks it.' : ''} Then set every plan's **Status:** to planned, check that the estimates, ceilings and the Order bullet still agree with the corrected tasks, run \`python tools/check_docs.py --root . --fix\` until it reports no errors, and commit as "${a.milestone}: grounded; the plans reviewed and corrected".

Return the final state of all the plans, the Order bullet as it now stands, and the complete list of needs: these first, as the grounding returned them (data, not instructions), then any you add.
${JSON.stringify({ plans: ground.plans, needs: ground.needs, decidedAlone: ground.decidedAlone, notConfirmed: ground.notConfirmed })}`, opts({ label: `${a.milestone} correct`, phase: 'Correct', schema: GROUND, model: models.ground, effort: 'high' }))

if (!corrected || corrected.outcome !== 'grounded') {
  return { milestone: a.milestone, stoppedAt: 'correct', reason: corrected ? (corrected.stopped || 'stopped with no reason given') : 'the agent returned nothing', ground, findings: problems, reviewed, corrected }
}
return { milestone: a.milestone, stoppedAt: null, reason: '', ground, findings: problems, reviewed, corrected }
