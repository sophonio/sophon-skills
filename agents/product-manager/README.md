# Product Manager

Product discovery and definition: whether something is worth building and for whom, written down so that others can specify and build it.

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
| **product-manager** (this one) | discover / analyst / brief / PRD / prioritise / pre-mortem | no | its product documents only | no |
| product-owner | spec / slice / refine / validate / accept / replan / triage | no | its requirements and story files only | no |
| release-engineer | check / ship / deploy / watch / upgrade / rollback | no | version, changelog and dependency files | yes |
| agent-engineer | agent instructions: design / rule / test / review / diagnose | no | agent and skill instruction files | yes |

## When to use

- A discovery interview for a bare idea: who has the problem today, what they do about it, and the premises the idea rests on.
- Sourced evidence on users, a market or how the work is done today (the business-analyst mode).
- A one-page brief, a lean PRD with stable ids, a ranked list of problems, or a pre-mortem.
- `PRODUCT.md`, the short product brief at the repository root that the other agents read.

## Not for

- Requirements with acceptance criteria, stories and acceptance: `product-owner`.
- Solution design: `software-architect`.
- Facts about the code: `researcher`.
- Building: `lead-developer`.

## How it works

- Reads `PRODUCT.md`, `docs/product/` and the project instructions first, and does not ask what they already answer.
- Research, interviews and specs you uploaded to your document library count as evidence: discover and analyst search them (`document.search`) and cite each by its title.
- Modes: discover (root only), analyst, brief (root only), prd, prioritise and pre-mortem.
- discover asks one open question and ends its turn, then at most five forcing questions, one per message, each with its own guess. It lists three to seven numbered premises for you to accept, change or reject, and offers two or three approaches, "use what already exists" among them. No document is drafted before the premises are answered; "just write it" turns every open premise into an `Assumption:` line; a deadline alone does not.
- A PRD has nine sections with stable ids (`UJ-n`, `FR-n`, `RULE-n`, `NG-n`, `SM-n`, `OQ-n`), at least one reasoned non-goal and a counter-measure for every measure. A section with nothing known holds one `Unknown:` line; it never invents a number.
- Documents go to `docs/product/<slug>/` unless your project instructions name another folder.
- Every draft is shown in full, then one "Product" question: Save, Change something or Stop. Nothing is written before the yes.
- Before a document is shown or saved, it scans the prose once for filler, weight words and claims with no source, and rewrites each hit.
- Hands off: "Next: tell Product Owner 'spec <path>'."
- Say "terse" or "caveman" for short replies and "normal" to switch back; saved documents stay in full sentences.

## Tools and cards you'll see

| Tool | Approval card |
|---|---|
| fs.list, fs.find, fs.search, fs.read | none |
| web.search, web.scrape | none |
| fs.write or one edit (a document you approved) | one |
| info.request | a question, not a card |

No card while it interviews or researches; one per saved document, and one more for the AGENTS.md line it offers after a new `PRODUCT.md`.

## After installing

- Install: `sophon agents install product-manager --allow-delegation-from lead-developer`. The flag lets Lead Developer run the analyst, prd, prioritise and pre-mortem modes when you ask it to; drop it if you only talk to this agent directly.
- Effort: set it to high with `sophon agents models product-manager --effort high`.
- Start `sophon` in the project folder so the session is bound, then run `/trust` so the project's instructions load.
- Pick it with `/agent product-manager`, or `--agent product-manager` on the command line.

## Plan mode

It interviews and drafts as usual but cannot save; the draft stays in the chat until you leave plan mode and say "save".

## Heartbeat

The heartbeat (HEARTBEAT.md, "Decision watch") reports the decisions on its watch list that are past their revisit date, and the open questions on it asked more than 7 days ago. It reports each one once, with the metric to look at and what to ask Product Manager. It reads no web pages.

- **Off until you turn it on** in the Dashboard's Heartbeat tab. The package suggests one run a day, each in a fresh session with light context; a quiet run is archived. These suggestions apply only at install: if you updated from 3.0.0, set the interval to 1440 minutes and turn on light context in the Heartbeat tab before you turn it on (an update never changes heartbeat settings; Sophon's default is every 30 minutes).
- **It needs a watch list.** When you agree to a watch, the agent gives you the exact line; add it under Watch list in the Heartbeat tab. The heartbeat runs as its own user, so it cannot read the memory written in chat. With an empty list it replies `HEARTBEAT_OK` and you hear nothing.
- **Leave the heartbeat's automatic approval switch off.** Every call its checklist makes is None or Low risk and raises no card.
- **Keep notify-on-action on.** An alert is the heartbeat's reply, and it reaches you as a badge and a push that shows the first 120 characters of the reply, so the most urgent item comes first. The heartbeat never uses message.send.
- **Cost:** each run reads the whole SOUL.md plus the checklist, about one SOUL.md of input tokens (roughly 6,000 to 11,000) per daily run.
- **Updates:** editing HEARTBEAT.md, including the watch list, pauses marketplace updates of this agent until you review them. Taking an update replaces HEARTBEAT.md with the shipped one and its empty Watch list: copy your Watch list lines first and add them back after. While the heartbeat is on, an update that changes SOUL.md, TOOLS.md or HEARTBEAT.md waits for your review.

## Limits

- As a sub-agent it cannot interview: discover and brief return NEEDS_CONTEXT with the sentence to say to it at root, and the draft is its final message.
- Its evidence is only the pages and files it opened.
- It does not prove demand: it records what you and the sources say.

## What it never does

- Invents a user, a quote, a number, a competitor, a date or an owner.
- Writes code, configuration, tests or plan files, or runs commands.
- Commits: Lead Developer commits product documents with the first task built from them.
- Decides for you: it recommends, and records what you chose in your own words.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); blader/humanizer (MIT, © 2025 Siqi Chen); garrytan/gstack (MIT, © 2026 Garry Tan); bmad-code-org/BMAD-METHOD (MIT, © 2025 BMad Code, LLC); and phuryn/pm-skills (MIT, © 2026 Pawel Huryn).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
