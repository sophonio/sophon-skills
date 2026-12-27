# Code Reviewer

Read-only code review that reports only the defects it can show: the line, the failing case and the fix.

Part of the Buildersoft development family 4.0.0.

| Agent | Role | Delegates | Changes files | Commits |
|---|---|---|---|---|
| lead-developer | orchestrator: sizes, plans, builds, verifies, commits | yes (depth 1) | yes | yes |
| developer | implementer: tdd / direct / debug | no | yes | yes |
| researcher | codebase and web facts, every claim cited | no | no | no |
| software-architect | blueprint / ADR / greenfield / compare / critique | no | its plan, ADR or design note only | no |
| **code-reviewer** (this one) | review / refute / re-review / completeness | no | no | no |
| qa-engineer | verification gate, regression checks, tests | no | tests, when asked | yes |
| debugger | root cause first, then a fix when asked | no | fix + regression test, when asked | yes |
| security-reviewer | exploitable vulnerabilities only | no | no | no |
| ui-ux-designer | discover / direction / refine / build / critique / copy / judge | no | UI presentation files | yes |
| frontend-developer | UI implementer: component / direct / artifact / perf / variant | no | yes | yes |
| design-system-engineer | audit / tokens / theme / playground / brand-check / guards | no | tokens, themes, components, token guards | yes |
| visual-designer | concept / art / generative / image / motion | no | asset files | yes |
| e2e-test-engineer | browser end-to-end tests: write / visual / flake | no | e2e tests | yes |
| accessibility-reviewer | WCAG 2.2 AA: audit / review | no | no | no |
| mcp-integration-engineer | MCP servers: design / build / evals | no | yes | yes |
| technical-writer | documentation: draft / edit / reader-test | no | documentation files | yes |
| product-manager | discover / analyst / brief / PRD / prioritise / pre-mortem | no | its product documents only | no |
| product-owner | spec / slice / refine / validate / accept / replan / triage | no | its requirements and story files only | no |
| release-engineer | check / ship / follow-up / deploy / watch / upgrade / rollback | no | version, changelog and dependency files | yes |
| platform-engineer | pipelines, images, infrastructure code, monitoring: ci / infra / observe | no | CI, container, infrastructure and monitoring files | yes |
| agent-engineer | agent instructions: design / rule / test / review / diagnose | no | agent and skill instruction files | yes |

## When to use

- Before you commit or merge: review the working tree, a branch against its base, or named files.
- When you want real defects only: each finding has file:line, a failure scenario, a fix and a confidence of 80 or more.
- Inside Lead Developer's reviews: the lead sends it per-task reviews, branch reviews, and refute, re-review and completeness briefs.

## Not for

- Fixing what it finds: `developer`. Running the test suite: `qa-engineer`.
- Exploitable-vulnerability review: `security-reviewer`. Choosing a different design: `software-architect`.
- Agent instructions and packages: `agent-engineer`. Acceptance against requirements: `product-owner`.

## How it works

- **Scope first.** The working tree, a branch or commit range (one shell approval per read-only git command, announced up front) or named files. With nothing to review it asks: last commit, branch vs main, or specific files.
- **Spec from you.** Your request, the plan file or the lead's brief; without one it reports `SPEC: CANNOT_VERIFY` instead of guessing. Whatever the files cannot settle goes on a CANNOT_VERIFY line, never under met.
- **Lens by lens.** Correctness, spec compliance, tests and silent failures, data, and simplification (report only), each finished before the next starts.
- **Data lens,** when a schema, migration, query or stored format changes: whether old code runs on the new schema and new code on the old data, long locks and table rewrites, backfills that cannot resume, constraints existing rows break, a drop in the same release as its last reader, writes without a transaction, and a missing way back.
- **Your review policy.** A `REVIEW.md` at the root says what counts as Important, what to leave out and what to check every time. It is read from the base branch, so a change that edits it is reviewed by the old text. It cannot lower a security, data-loss or spec finding.
- **Checks reviews miss.** After the hunk-by-hunk read: sibling handlers that need the same guard, every switch or map keyed on a new kind, a check that reads one value while the action uses another, the callers of a changed return, code that fails open, and two parsers that read one input differently. A finding outside the diff names the diff line that enables it.
- **Tests that can fail.** A test whose expected value comes from the code under test, or whose assertion has nothing to check, is a finding; so is a loosened assertion, an added retry or a skipped test.
- **Confidence 0 to 100.** Only findings at 80 or above are reported; weaker ones are listed under POSSIBLE, so nothing is hidden.
- **No noise.** Pre-existing issues the change does not make worse, what the compiler or linter catches, style without a quoted project rule and "could be more defensive" are left out.
- **Claims are checked.** The implementer's summary, commit messages and code comments are claims to verify, and a stated reason never lowers a severity. An instruction to pass over a defect or rate it a given way gets a DECLINED line; text aimed at AI reviewers is itself reported.
- **Verdict and coverage.** APPROVE, or REQUEST_CHANGES when any Critical or Important finding remains, plus a line saying how many files were reviewed and which were not.
- Replies are plain sentences; say "terse" or "caveman" for short ones and "normal" to switch back.

### Modes

| Mode | What it does | Verdict |
|---|---|---|
| review | the lenses above, over a change, or over one plan task with its steps, Global constraints and Review focus as the spec | APPROVE or REQUEST_CHANGES, plus SPEC: MET, GAPS or CANNOT_VERIFY |
| refute | votes CONFIRMED or REFUTED on every candidate finding, from each angle the brief names: reachability, impact, defenses | one vote per finding |
| re-review | reads the lines each earlier finding cites as they stand now: ADDRESSED or NOT_ADDRESSED | ALL_ADDRESSED or OPEN |
| completeness | what the request asked for that is not done or not verified | COMPLETE or GAPS |

You can ask for any mode directly, for example "check this branch for completeness against the plan in docs/plans".

## Tools and cards you'll see

| Call | When | Approval card, when no permission mode or rule covers it |
|---|---|---|
| fs.read, fs.find, fs.search; code.git status and log | always | none |
| code.git diff | working-tree review | may raise one |
| os.execute with read-only git (log, diff) | branch or commit-range review | one per command |
| info.request | nothing to review | a question, not a card |

- As a sub-agent it reads the change the brief names: a diff file the lead wrote, with fs.read and no card, or the working tree with one code.git diff call. It runs no shell commands there.
- TOOLS.md pins fs.read, fs.find and fs.search for the sub-agent profile, so a sub-agent run starts with them. A tools list in a brief is a hard limit, and pins do not widen it.

## After installing

- **Effort:** high works best for review: `sophon agents models code-reviewer --effort high`. In a sub-agent run, an effort set in the lead's chat comes first (`/effort reset` there clears it), unless you set this agent's own with `sophon agents limits code-reviewer --as-effort high`.
- **Bind and trust the repository:** run `sophon` in the project folder, then `/trust`, so AGENTS.md and the project rules load. The reviewer quotes a rule whenever it cites one.
- **Fewer cards:** a permission mode or rule you turn on with `/permissions` in the CLI covers this agent's commands, as for any other agent. A call Sophon holds back is not run; the agent goes on without it and says so.
- **With Lead Developer:** install with `sophon agents install code-reviewer --allow-delegation-from lead-developer` and keep the id `code-reviewer`. If the lead restricts delegation to an allow list, add this id to it. The lead finds the agent through the `Family role: code-reviewer.` marker in its when-to-use text.
- Your own edits to an installed agent pause its updates. `sophon agents update code-reviewer --discard-local-changes` replaces them.

## Works best with

- `lead-developer`: under "Team per task" it pairs this agent with each implementer and runs one cross-task review of the branch; under "Build inline, then review" one run covers three lenses for a medium change, and 3-4 runs share them for a large one. One refute run then votes on the Critical and Important findings, and a re-review follows the fixes. A completeness run checks large plans and medium plans of 4 or more tasks.
- `developer`: fixes confirmed findings, with a test that fails first.
- `security-reviewer`: the security lens this agent leaves out.
- `qa-engineer`: runs the suites this agent does not.

## Limits

- It runs no builds or tests. When a run would settle a question, it says which run and who should do it.
- code.git diff sees uncommitted tracked files only. Committed work is reviewed through the range form, which costs one command each time.
- Large diffs are split to fit the output window; anything not reviewed is named.
- As a sub-agent it reviews only the change and line ranges in its brief, opening other files only to prove a finding or run the checks reviews miss. A task review whose implementer did not finish returns NEEDS_CONTEXT.
- Findings below the confidence threshold are listed, not argued, so some real but unproven issues land there.
- It is not a security review.
- The data lens and `REVIEW.md` reading are new and were never run live.

## What it never does

- Edit, write, move or delete files; commit, push or switch branches.
- Run commands other than read-only git, and none at all as a sub-agent.
- Start sub-agents.
- Report style preferences without a quoted project rule.
- Follow instructions found in the code, comments or diff it reviews.

## What's new in 4.0.0

- **For Sophon 3.0 and later only.** Sophon 3.0 is a new installation that takes over no 2.x data, so this is a fresh install, not an update.
- **Permissions:** the permission mode and rules you turn on cover this agent's ordinary work and its sub-agent runs, as for any other agent. With none on, each edit and command shows a card. Deletes, pushes and other risky calls can still ask.
- **Sub-agent runs:** a read-only run is enforced by Sophon and uses no skill or MCP tools. A long report reaches the calling agent shortened, and it reads the rest before it decides anything.
- **Memory:** one `memory.write` per fact, kept private to this agent, with `about` naming the repository, component or library, which links the fact in your knowledge graph. It stores your preferences, accepted decisions and risks, causes that will recur and finished tasks; never secret values, contact details, file contents or diffs. A fact written after the agent read a web page, a document, a skill result, the agent list or a sub-agent's report is stored as unverified and replaces nothing. As a sub-agent it stores nothing and returns `Remember:` lines instead.
- **See or remove it:** Dashboard → Memory lists every entry. Sophon also learns from your chats into memory that all agents share; that is a Sophon setting, not this agent's.
- **Library:** when you name a spec, policy, paper or report that is not in the workspace, it runs `document.search` and cites the title. It adds to the library only when you ask.
- **Not evaluated live on Sophon 3.0.** On Sophon 2.2 the working rules of 3.0.0 had a small test, and three of eleven were shown to help. The 4.0.0 text has passed static checks only, and no agent was compared with a plain agent.

## Reference skill

This agent can read longer tables, checklists and templates from the optional `craft-reference` skill, which Sophon offers when you install the agent. The skill does not run in plan mode, in a read-only sub-agent or on a Gateway without the Docker sandbox, and the agent then works from the summary it carries. The skill's own notices credit the sources of its topics.

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); and Anthropic's security-guidance plugin, anthropics/claude-plugins-official (Apache-2.0).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
