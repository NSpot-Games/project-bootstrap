// Runs one of project-build's workflow scripts against stub agents and prints what it returns.
// Usage: node workflow_mock.js <script.js> <scenario>   (the arguments object is read from stdin)
// The Workflow tool runs a script as the body of an async function with these globals; so does this.
const fs = require('fs')
const [, , scriptPath, scenario] = process.argv
const args = JSON.parse(fs.readFileSync(0, 'utf8') || 'null')
const body = fs.readFileSync(scriptPath, 'utf8').replace('export const meta', 'const meta')
const calls = []
const prompts = []
const work = { outcome: 'done', commits: ['abc1234 a commit'], verification: [], notes: 'a note', stopped: '' }
const grounded = { outcome: 'grounded', plans: [], order: '- **Order:** one', needs: [], decidedAlone: [], notConfirmed: [], rejected: [], commits: [], stopped: '' }
let checks = 0

async function agent(prompt, opts) {
  const label = (opts && opts.label) || ''
  calls.push(label)
  prompts.push(prompt)
  if (/ review( 2)?$/.test(label) && !/plan review/.test(label)) {
    if (scenario === 'silent-review') return null
    if (scenario === 'blocking-review' && !/ 2$/.test(label)) return { blocking: [{ file: 'a.py', why: 'wrong', howToShowFailing: 'run it' }], nonBlocking: [], checked: '', stopped: '' }
    return { blocking: [], nonBlocking: [], checked: 'all', stopped: '' }
  }
  if (/plan review$/.test(label)) {
    if (scenario === 'silent-plan-reviewer' && calls.filter(c => /plan review$/.test(c)).length === 1) return null
    return { problems: [{ plan: 'p', where: 'T1', why: 'w', fix: 'f' }], checked: '' }
  }
  if (/ check( \d)?$/.test(label)) {
    checks++
    if (scenario === 'two-send-backs' && checks <= 2) return { outcome: 'send_back', problems: [{ file: 'a.py', why: 'wrong', howToShowFailing: 'run it' }], verification: [], notes: '', stopped: '' }
    if (scenario === 'never-passes') return { outcome: 'send_back', problems: [{ file: 'a.py', why: 'wrong', howToShowFailing: 'run it' }], verification: [], notes: '', stopped: '' }
    return { outcome: 'pass', problems: [], verification: [], notes: '', stopped: '' }
  }
  if (/ (ground|correct)$/.test(label)) return grounded
  if (/ close$/.test(label)) return { outcome: 'closed', unrequested: [], stopped: '' }
  if (scenario === 'lean') return { ...work, verification: [{ command: 'pytest', summaryLine: '3 passed', asExpected: true }] }
  if (scenario === 'lean-red') return { ...work, verification: [{ command: 'pytest', summaryLine: '1 failed', asExpected: false }] }
  return work
}
const parallel = thunks => Promise.all(thunks.map(t => t().catch(() => null)))
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
new AsyncFunction('args', 'agent', 'parallel', 'pipeline', 'phase', 'log', 'budget', body)(args, agent, parallel, null, () => {}, () => {}, { total: null })
  .then(result => process.stdout.write(JSON.stringify({ result, calls, prompts })))
  .catch(e => { process.stderr.write(String(e && e.stack || e)); process.exit(1) })
