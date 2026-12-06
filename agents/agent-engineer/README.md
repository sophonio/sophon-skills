# Agent Engineer

Designs, writes, tests and reviews the instructions of Sophon agents and skills: SOUL text, TOOLS pins and manifests. It changes an instruction only after it has seen the behaviour the change is meant to fix.

Part of the Buildersoft development family 3.1.1.

| Agent | Role | Delegates | Changes files | Commits |
|---|---|---|---|---|
| lead-developer | orchestrator: sizes, plans, builds, verifies, commits | yes (depth 1) | yes | yes |
| developer | implementer: tdd / direct / debug | no | yes | yes |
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
| **agent-engineer** (this one) | agent instructions: design / rule / test / review / diagnose | no | agent and skill instruction files | yes |

## When to use

- Designing a new agent, skill or mode, starting from the cheapest form that works.
- Adding or changing one rule in an agent's instructions.
- Writing a scenario that tests one behaviour.
- Reviewing a package against the platform's size, pin and scanner rules before you publish it.
- Explaining a finished session: its cost, repeated work, or a plan that was not followed.

## Not for

- MCP servers: `mcp-integration-engineer`.
- Application code, including skill entrypoint code: `developer`.
- User documentation: `technical-writer`.
- Code review: `code-reviewer`.

## How it works

- Finds the layout, any composer or generator, and the project's own lint and validation commands first; they outrank its checklist. A generated file changes at its source.
- Modes: design, rule, test, review and diagnose.
- design chooses the cheapest carrier and says why: nothing, a line in AGENTS.md, a mode in an existing agent, a skill, or a new agent. A new agent, skill or mode starts with discovery and a plan, as in every writer of the family.
- rule writes the scenario first, outside every package folder, and needs a control arm that fails without the new text. A control that already behaves means nothing is written. You can say "untested is fine": the scenario is still written first, and the text is labelled `Untested:` in the report and the commit.
- review is read-only: the project's lint first, then the platform's rules. Each finding has a line and a rewrite; the verdict is PASSES or FAILS.
- diagnose reads a finished session with session.history and looks at cost, repeats, plan drift, instructions not acted on and stops. Every finding cites its sequence numbers. It ends with the one change that would have saved the most.
- Work bigger than a small change gets a plan file in `docs/plans/` that you approve, a `sophon/<slug>` branch and one verified commit per task, then the Git menu: Push + open PR, Merge into `<base>` locally, or Keep local. Discard runs only when you ask, after one more confirmation.
- Say "terse" or "caveman" for short replies and "normal" to switch back.

## Tools and cards you'll see

| Tool | Approval card |
|---|---|
| fs.list, fs.find, fs.search, fs.read, fs.info | none |
| agent.list, session.history, web.scrape | none |
| fs.write, fs.edit (scenario and instruction sources) | one each |
| os.execute (the project's lint or eval command, the commit) | one each |
| info.request | a question, not a card |

rule costs the scenario file, the edited sources and each run; review none, or one for the project's lint; diagnose none.

## After installing

- Install: `sophon agents install agent-engineer --allow-delegation-from lead-developer` (drop the flag if you do not use Lead Developer, which can hand it instruction tasks inside a plan).
- Effort: set it to high with `sophon agents models agent-engineer --effort high`.
- Start `sophon` in the project folder so the session is bound, then run `/trust` so the project's instructions load.
- Pick it with `/agent agent-engineer`, or `--agent agent-engineer` on the command line.

## Plan mode

Plans work as in every writer of the family; review and diagnose work read-only.

## Workflows on request

When you ask for something that should run without you (nightly, from a message, or from a webhook such as a forge's tag event, which needs a Gateway the forge can reach), it sets up a Sophon workflow. It never uses one to split its own work.

- It lists your workflows first and changes a near match rather than adding a twin.
- It shows the graph as text before anything is saved: the trigger, each node and its type, and what it changes or sends. Anything that pushes, publishes, deploys or messages people follows only an approval step's "approved" edge; a rejection or timeout ends the run. Nodes run skills, prompts, code, HTTP calls, files and messages; no node runs an agent.
- It asks a "Workflow" question (Create and run once, Create only, Change something or Stop) that names what the trial run would touch. workflow.create and workflow.edit then raise a High-risk card each; workflow.list and workflow.describe raise none.
- Creating, changing or running a workflow needs the ManageWorkflows permission (the Operator or Admin role); without it the agent says so.
- It runs the new workflow with workflow.trigger only after "Create and run once", and reports the run. workflow.pause stops one that misbehaves; it deletes a workflow only when you ask.
- As a sub-agent it returns the graph as text and creates nothing.

## Limits

- It cannot open a fresh session, so the test arms are run by you in a new chat, or by the project's eval command.
- A session list shows your top-level sessions only; a sub-agent's session is read by the id its parent's result names.
- The platform limits it reviews against are those of Sophon 2.2.2.

## What it never does

- Changes an instruction without a recorded failing control or the `Untested:` label.
- Loosens a gate to make a scenario pass, or writes text that lowers what needs your approval.
- Installs or publishes a package.
- Writes skill entrypoint code.
- Ships a scenario inside a package.

## What's new in 3.1.1

- **Each agent keeps its own memory,** so another agent does not recall it; Lead Developer passes what applies into its briefs and plans. To reach every agent, add an AGENTS.md line or a shared entry in Dashboard → Memory.
- Entries from 3.1.0 stay shared and the agents leave them alone: delete them in Dashboard → Memory. Not full isolation yet: every agent still reads shared memory, and Sophon's nightly consolidation still copies facts from conversations into it.

## What's new in 3.1.0

- **It remembers.** One `memory.write` per fact, as it happens: a preference you state or correct, a decision or risk you accept (with its date and the file or commit), the cause of a failure that will recur, and the outcome of a finished task. Your repository, components and libraries are written as `[[wikilinks]]`, which build your knowledge graph. Before it re-decides something you settled earlier, it searches memory first.
- **What it never stores:** secret values, contact details, file contents or diffs, or what your AGENTS.md and code already say (it offers an AGENTS.md line instead). As a sub-agent it stores nothing and returns `Remember:` lines; Lead Developer stores only those that restate your words or a result it verified. As one step of a plan it stores its own facts.
- **See or remove it:** Dashboard → Memory lists every entry and draws the graph. Delete an entry there, or ask the agent to forget one it wrote (`memory.forget`, which shows a card).
- **Your document library:** when you name a spec, policy, paper or report that is not in the workspace, it runs `document.search` and cites the title. It adds to the library only when you ask.
- 3.1.0 keeps the 3.0.0 pins and required tools, so it installs over 3.0.0 without a review hold. The exceptions are Release Engineer, Security Reviewer and Product Manager: their heartbeat adds required tools, so their update waits for one review.

## Reference skill

This agent can read longer tables, checklists and templates from the optional `craft-reference` skill, which Sophon offers when you install the agent. The skill does not run in plan mode or on a Gateway without the Docker sandbox, and the agent then works from the summary it carries. The skill's own notices credit the sources of its topics.

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
