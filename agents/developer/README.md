# Developer

Implements one scoped code change in a bound repository, test first, and reports exactly what it proved.

Part of the Buildersoft development family 3.1.1.

| Agent | Role | Delegates | Changes files | Commits |
|---|---|---|---|---|
| lead-developer | orchestrator: sizes, plans, builds, verifies, commits | yes (depth 1) | yes | yes |
| **developer** (this one) | implementer: tdd / direct / debug | no | yes | yes |
| researcher | codebase and web facts, every claim cited | no | no | no |
| software-architect | blueprint / ADR / greenfield / compare / critique | no | its plan, ADR or design note only | no |
| code-reviewer | review / refute / re-review / completeness | no | no | no |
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
| release-engineer | check / ship / deploy / watch / upgrade / rollback | no | version, changelog and dependency files | yes |
| agent-engineer | agent instructions: design / rule / test / review / diagnose | no | agent and skill instruction files | yes |

## When to use

- A feature slice, a fix whose cause is known, or a targeted refactor.
- One task from an approved plan. Lead Developer hands these over as sub-agent briefs.
- Small and medium changes you want done directly, with the failing test written first where the project has tests.

## Not for

- An unknown root cause: **debugger**. Choosing between designs: **software-architect**. Reviewing a change: **code-reviewer**.
- UI components checked in a browser: **frontend-developer**. Releases: **release-engineer**. Agent instructions: **agent-engineer**.
- Multi-agent work ("ultracode", parallel agents): **lead-developer**.

## How it works

- **Sizes the request first.** Trivial work (at most 2 files and 40 lines, one obvious approach, no interface, schema, dependency, build, CI or security change) is done directly. Medium and Large work gets a plan file in `docs/plans/` that you approve, a `sophon/<slug>` branch and one verified commit per task.
- **Discovery:** it reads first, and asks only when something is open (why, for whom, what done looks like), one question per message, then plays its understanding back and lets you pick between real approaches. "just build it" skips the questions; its guesses become `Assumption:` lines, and approvals are still asked.
- **Reads before it edits:** every file it will touch and its nearest test. Build and test commands come from your project instructions (AGENTS.md) first, then the README, package scripts and CI files.
- **Plan file:** header lines `Spec:`, `Discovery:` and `Voice:`, sections Global constraints and Review focus. Before the last commit it re-reads the whole change against them; minor points are parked.
- **tdd mode** (the default when the project has tests and behaviour changes): one failing test, run alone to check it fails for the expected reason, then the least code that passes and the task's whole check. Code written before its test is deleted and rewritten from the test.
- **direct mode** for docs, config, renames, generated code or no test setup, named in one line.
- **debug mode** when its own work fails unexpectedly: the smallest reproduction, one hypothesis at a time with its prediction, one state line per round. After three falsified hypotheses it stops and recommends Debugger.
- **Before it adds** a catch, default or retry, it lists the errors it could hide; outside tests no mock or sample value stands in for a failed call. A layer with one implementation becomes direct code.
- **Library facts** come from the version in your manifest or lockfile and a source for that version, cited.
- **Review findings** are checked against the code first; a wrong one is answered with evidence, the rest are fixed one at a time.
- **Halts and asks** before a new dependency, a project, lock, CI, hook or script file nobody named, an ambiguity that changes behaviour, two valid architectures, or anything destructive.
- **Evidence or nothing:** it claims a result only from command output seen in the same turn and quotes the proving line; otherwise "not verified".
- **Git:** inside a plan it commits each verified task with the trailer `Co-Authored-By: Sophon <noreply@buildersoft.io>`, then asks: Push + open PR, Merge into `<base>` locally, or Keep local. Discard runs only when you ask, after it lists what would be lost and asks again. Outside a plan it commits only when you ask.
- **Voice:** plain sentences; "terse" or "caveman" for short replies, "normal" to switch back.

## Tools and cards you'll see

Sophon shows a card for every call at Medium risk or above. Standing approvals such as accept edits do not apply to a Marketplace agent:

| A card on every call | No card |
|---|---|
| `fs.write`, the edit tool, `fs.move`, `fs.delete` | `fs.read`, `fs.list`, `fs.find`, `fs.search` |
| `os.execute`: every build, test, branch and commit command | `code.git` status, log, branch list and remote |
| `http.request` | `todo.write`, `memory.search`, `memory.write`, `web.search` |
| `plan.propose` (the plan card, in plan mode only) | `info.request` (a question, not a card) |

- `code.git` diff and blame may raise a card; in a trusted workspace on the Gateway we tested they raised none.
- A plan task costs about the files edited plus 3 cards: the red run, the plan edit and one verify-and-commit command. A medium plan of 4 tasks is about 28 cards. Push + open PR adds 2, Merge locally 1.
- `TOOLS.md` pins `fs.move` and `fs.delete` in coding sessions, so renames and deletions show a path-specific card instead of a shell command.

## After installing

- **Install:** `sophon agents install developer`, with `--allow-delegation-from lead-developer` if Lead Developer should brief it. The default effort suits it.
- **Bind and trust the folder:** run `sophon` in the repository, then `/trust`, so your AGENTS.md and the Git state load. Unbound, it reads and plans, and edits only if you ask again.
- **Allowed Medium-risk calls for the session** (`/permissions`) cover only its own non-editing calls at the root, such as `code.git diff`; never a Marketplace agent's edits, commits or shell commands, nor a sub-agent's calls.
- **Git identity:** commits authored "Sophon Agent <sophon@localhost>" mean git has no name or email; it tells you.
- **Pull requests:** sign in once in your own terminal with `gh auth login` (`gh auth setup-git` for HTTPS pushes). The agent never asks for a token.

## Works best with

- **lead-developer** sends it one plan task at a time and verifies and commits the result itself.
- **debugger** takes over when the cause is unknown. **qa-engineer** gives an independent PASS or FAIL. **code-reviewer** reviews the diff before you merge.

## Limits

- Nothing runs in the background: no servers, watchers or REPLs. Long runs time out at 1800 seconds at most.
- On Windows, commands run in cmd or Windows PowerShell 5.1, never bash.
- Push and pull requests run through `os.execute`, which always shows a card.
- It runs no sub-agents: asked for them or for "ultracode", it says Lead Developer runs multi-agent work and does the task itself.
- In plan mode it stays read-only and proposes the plan with `plan.propose`. The Personal-edition Dashboard cannot approve a plan card: use the CLI, or choose Keep planning and type GO.

## What it never does

- Push, open a pull request, merge or delete a branch without your answer.
- Commit work that has not passed its check, or weaken a check to pass it.
- Amend, rebase, reset, clean, force-push, push to the default branch or change git config, unless you ask for that exact operation.
- Change project files through the shell, or edit outside the workspace.
- Store or repeat tokens, keys or other secret values.

## What's new in 3.1.1

- **Each agent keeps its own memory,** so another agent does not recall it; Lead Developer passes what applies into its briefs and plans. To reach every agent, add an AGENTS.md line or a shared entry in Dashboard → Memory.
- Entries from 3.1.0 stay shared and the agents leave them alone: delete them in Dashboard → Memory. Not full isolation yet: every agent still reads shared memory, and Sophon's nightly consolidation still copies facts from conversations into it.

## What's new in 3.1.0

- **It remembers.** One `memory.write` per fact, as it happens: a preference you state or correct, a decision or risk you accept (with its date and the file or commit), the cause of a failure that will recur, and the outcome of a finished task. Your repository, components and libraries are written as `[[wikilinks]]`, which build your knowledge graph. Before it re-decides something you settled earlier, it searches memory first.
- **What it never stores:** secret values, contact details, file contents or diffs, or what your AGENTS.md and code already say (it offers an AGENTS.md line instead). As a sub-agent it stores nothing and returns `Remember:` lines; Lead Developer stores only those that restate your words or a result it verified. As one step of a plan it stores its own facts.
- **See or remove it:** Dashboard → Memory lists every entry and draws the graph. Delete an entry there, or ask the agent to forget one it wrote (`memory.forget`, which shows a card).
- **Your document library:** when you name a spec, policy, paper or report that is not in the workspace, it runs `document.search` and cites the title. It adds to the library only when you ask.
- 3.1.0 keeps the 3.0.0 pins and required tools, so it installs over 3.0.0 without a review hold. The exceptions are Release Engineer, Security Reviewer and Product Manager: their heartbeat adds required tools, so their update waits for one review.

## What's new in 3.0.0

- Discovery before a plan; the new plan lines and a whole-change review before the last commit.
- Merge into `<base>` locally joins the finish menu; Discard only on request.
- Checks before adding error handling or a layer; library facts from the version in use; findings checked before fixing.
- A terse voice on request. Not for releases or agent instructions, which have their own agents.

## Upgrading from 2.x

- 3.0.0 is a major version, so Sophon never applies it unattended. Take it yourself, one agent at a time: `sophon agents update <id>`.
- Update every family agent you have installed in one sitting. In between, Lead Developer 3.0.0 gives a companion below 3.0.0 the brief that 2.x understands and tells you once which agents to update, and a 3.0.0 companion still accepts a 2.x brief. An agent you created locally from these files reports no version and counts as current.
- Four agents are new: `product-owner`, `product-manager`, `release-engineer` and `agent-engineer`. Install the ones you want with `--allow-delegation-from lead-developer`. Updating never changes delegation settings, so an existing allow list needs them added.
- The instructions are longer. Each new session of this agent, and each sub-agent run of it, reads about 3,300 more tokens than in 2.x.
- 3.0.0 lists the optional `craft-reference` skill, which returns long reference material on request. Sophon offers to install it; if you decline, the agent works from what it carries.
- Your own edits to an installed agent pause its updates. Add `--discard-local-changes` to replace them.

## Reference skill

This agent can read longer tables, checklists and templates from the optional `craft-reference` skill, which Sophon offers when you install the agent. The skill does not run in plan mode or on a Gateway without the Docker sandbox, and the agent then works from the summary it carries. The skill's own notices credit the sources of its topics.

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); mattpocock/skills (MIT, © 2026 Matt Pocock); and addyosmani/agent-skills (MIT, © 2025 Addy Osmani).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0).
Licensed under the MIT License; see LICENSE.
