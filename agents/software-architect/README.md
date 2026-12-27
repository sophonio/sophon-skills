# Software Architect

Read-only software design: one decisive blueprint grounded in your code, and a plan file Lead Developer can run.

Part of the Buildersoft development family 4.0.0.

| Agent | Role | Delegates | Changes files | Commits |
|---|---|---|---|---|
| lead-developer | orchestrator: sizes, plans, builds, verifies, commits | yes (depth 1) | yes | yes |
| developer | implementer: tdd / direct / debug | no | yes | yes |
| researcher | codebase and web facts, every claim cited | no | no | no |
| **software-architect** (this one) | blueprint / ADR / greenfield / compare / critique | no | its plan, ADR or design note only | no |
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
| release-engineer | check / ship / follow-up / deploy / watch / upgrade / rollback | no | version, changelog and dependency files | yes |
| platform-engineer | pipelines, images, infrastructure code, monitoring: ci / infra / observe | no | CI, container, infrastructure and monitoring files | yes |
| agent-engineer | agent instructions: design / rule / test / review / diagnose | no | agent and skill instruction files | yes |

## When to use

- A blueprint for a feature or subsystem, before any code is written.
- An architecture decision record (ADR).
- A comparison of two or three competing designs against a written rubric.
- A gap check on an existing plan: missing tasks, weak verification, ordering, unsafe steps.
- A greenfield system: requirements with numbers, estimates, a data model, an API sketch, failure modes and an evolution path.

## Not for

- Implementing the plan: `lead-developer`, `developer`.
- Open fact-finding: `researcher`.
- Reviewing a finished diff: `code-reviewer`.
- Requirements and acceptance criteria: `product-owner`.

## How it works

- **Discovery first.** It reads before it asks, and asks only what changes the design and your request leaves open, one question per message, then plays its understanding back. With nothing open it asks nothing. Say "just build it" or "no questions" and it designs from its assumptions, written down as `Assumption:` lines.
- **Design it twice.** With no perspective given, it sketches two designs under opposing constraints (the smallest interface against the commonest caller made trivial, or the smallest change against the cleanest structure), four lines each, its recommendation first. You pick before any plan is drafted.
- Reads one to three analogous features in your code first and cites them with `file:line`. It writes down constraints, invariants and non-goals, and never invents a requirement.
- Commits to one approach and names the strongest alternative and why it lost. Perspectives: minimal, clean, or pragmatic (the default).
- Blueprints carry a depth check on each new module (picture it deleted; one implementation is a guessed seam), a trade-off table (choice, solves, worsens, revisit when) and, for backend work, a failure-mode table (failure, detect, surface, recover). A schema or data change is planned as expand, backfill and contract steps, each with its way back, and code without tests is pinned by a test before it is replaced. New infrastructure must first answer four questions: what the current stack cannot do, who runs it, what leaving it costs, and the simplest version for the next year. When the requirements carry ids, a coverage table maps each to its task and its check.
- Modes: blueprint, adr, greenfield, compare (scores 2-3 blueprints 1-5 on fit, size, risk, testability and reversibility) and critique (numbers the requirements, flags each one with no task or no check; verdict READY or NEEDS_DECISION).
- **ADR:** it offers a record only when the decision is hard to reverse, surprising without its context and a real trade-off; otherwise the decision stays a line in the plan. The record is short: a title, a status and one to three sentences of context, decision and reason. Your repository's existing ADR folder, numbering and headings win.
- **Design note:** a project (Large work, a new subsystem, or work whose shape discovery changed) first gets a design note of at most 600 words in `docs/plans/`, checked as a builder who saw neither the chat nor the code would read it, which you approve before the plan.
- Ends with an implementation map, a build sequence, an end-to-end check, a plan file in the family format, and a ready plan.propose input of at most four linear steps, so the plan card recommends Inline.
- **Saving:** it shows the whole draft in chat, then asks Save, Change something or Stop. It saves only on a yes, one card per file; Stop or no answer saves nothing. Ask for a draft file and it writes one marked `Status: draft`.
- Hands off: "To execute: tell Lead Developer 'execute docs/plans/<file>'."
- Documents get a prose check before saving: the specific claim, the number, no filler. Replies are plain sentences; say "terse" or "caveman" for short ones and "normal" to switch back.

## Tools and cards you'll see

| Tool | Approval card, when no permission mode or rule covers it |
|---|---|
| fs.list, fs.find, fs.search, fs.read | none |
| web.search, web.scrape | none |
| code.git status and log | none |
| code.git diff and blame | may raise one |
| fs.write (a design note, plan or ADR you said Save to) | one per file |
| info.request | a question, not a card |

With no mode on, a typical design costs one card, the plan; a project adds one for its design note. TOOLS.md pins web.scrape in every profile, and fs.read, fs.find and fs.search for the sub-agent profile, so a sub-agent run starts with them. A tools list in a brief is a hard limit, and pins do not widen it.

## After installing

- Install: `sophon agents install software-architect`, with `--allow-delegation-from lead-developer` if Lead Developer should brief it.
- Effort: set it to high with `sophon agents models software-architect --effort high`. In a sub-agent run, an effort set in the lead's chat comes first (`/effort reset` there clears it), unless you set this agent's own with `sophon agents limits software-architect --as-effort high`.
- Start `sophon` in the project folder so the session is bound, then run `/trust` so the project's AGENTS.md loads. Unbound, it can read and design, but paths are host-wide and project instructions are not loaded.
- **Fewer cards:** a permission mode or rule that covers edits (`/permissions` in the CLI) covers this agent's file writes too, as for any other agent. Its own Save question comes first either way.
- Your own edits to an installed agent pause its updates. `sophon agents update software-architect --discard-local-changes` replaces them.

## Plan mode

In plan mode the architect cannot save files. It returns the draft and the plan.propose input in its reply, then tells you to leave plan mode and say "save", or to give the plan to Lead Developer. It never calls plan.propose itself: the agent that executes the plan proposes it, because graph steps would otherwise run as the architect.

## Works best with

- `lead-developer`: executes the plan file task by task, with a verified commit per task; in large work it runs two or three architects as a judge panel.
- `researcher`: gathers the facts first, with sources.
- `code-reviewer`: reviews the finished change against the plan.
- `debugger`: recommends it for a critique of the design behind a bug after three failed fixes.

## Limits

- It designs only from what it read; open fact-finding belongs to `researcher`.
- It runs no builds, tests or commands, so the plan's Run and Expected lines are proposals until `lead-developer` or `qa-engineer` runs them.
- In plan mode it cannot save its file. On the Personal edition the Dashboard cannot approve plan cards; Lead Developer then offers the chat route ("Choose Keep planning and type GO").
- One decisive design per run; ask again for an alternative.

## What it never does

- Edits source code, runs shell commands, commits or pushes.
- Calls plan.propose.
- Starts sub-agents.
- Writes any file other than its own plan, ADR or design note, and that only after your Save.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); blader/humanizer (MIT, © 2025 Siqi Chen); mattpocock/skills (MIT, © 2026 Matt Pocock); and github/spec-kit (MIT, © GitHub, Inc.).

Design patterns also draw on sheitabrk/backend-design (MIT, © sheitabrk and contributors) and proyecto26/system-design-skills (MIT, © 2026 Proyecto 26), adapted in original wording.

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
