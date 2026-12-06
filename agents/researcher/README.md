# Researcher

Read-only research for development work: how this codebase works and what the wider world says about it, with a source for every claim.

Part of the Buildersoft development family 3.1.1.

| Agent | Role | Delegates | Changes files | Commits |
|---|---|---|---|---|
| lead-developer | orchestrator: sizes, plans, builds, verifies, commits | yes (depth 1) | yes | yes |
| developer | implementer: tdd / direct / debug | no | yes | yes |
| **researcher** (this one) | codebase and web facts, every claim cited | no | no | no |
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

- How does a feature flow through this codebase, from entry point to side effects?
- Where is something defined, configured or tested?
- Which version of a library does the repo use, and what do that version's docs say?
- What does an error message mean upstream, and is there a known issue?
- Comparing libraries or approaches with dated, primary sources.
- Getting to know a project: a drafted project-context block for its AGENTS.md.

## Not for

- Deciding how to build something: `software-architect`.
- Writing or reviewing code: `developer`, `code-reviewer`.
- Proving why something breaks: `debugger`.
- Weighing evidence for a product decision: `product-manager`.
- Multi-agent work: `lead-developer`, which can run several researchers at once.

## How it works

- Restates your question in one line, then picks a mode (codebase, external, both or onboard) and a depth (quick, medium or thorough; medium by default).
- Codebase mode lists, finds and searches before it reads, then traces entry point → call chain → data → side effects → tests, and ends with the 5-10 essential files in reading order, each with a line on what it settles.
- External mode searches wide, then narrow, with the version and year in the query, reads the best pages with web.scrape and prefers primary sources. At medium depth every key claim needs two sources; at thorough depth, a primary source.
- **Version first.** Before it describes a library, it reads the version in use from your manifest or lockfile, opens a source for that version and cites it. Forum answers and its own recollection are leads to check, never sources; what nothing settles is written "nothing found".
- **Onboard mode** ("get to know this project"): it drafts project context for your AGENTS.md as one block of at most 60 lines in its reply: Commands (marked "not run"), Layout, Entry points, Conventions, Do not touch, Gotchas and Terms, each line with its source. It never saves the file; Technical Writer or Lead Developer can add it.
- Works to a budget (about 10, 25 or 60 calls in a codebase) and lists what it did not cover instead of stopping silently.
- Cites every claim: `file:line` for code, a URL with publication and access dates for the web. Reasoning is labelled "Inference:", and each finding carries a confidence of High, Medium or Low.
- **Your material first.** When the question names your own specs, papers or notes, it searches your document library (`document.search`, or `document.ask` for a direct answer with sources) before the web.
- Asks at most one question, and only when the answer changes the research (version, platform, subsystem).
- As a sub-agent of Lead Developer, it takes MODE and DEPTH from the brief and ends with the family STATUS block.
- Replies are plain sentences; say "terse" or "caveman" for short ones and "normal" to switch back.

## Tools and cards you'll see

| Tool | Approval card |
|---|---|
| fs.list, fs.find, fs.search, fs.read | none |
| web.search, web.scrape | none |
| code.git status and log | none |
| todo.write, datetime.now | none |
| memory.write (at the root, under the memory rules) | none |
| document.search, document.ask (your library; tools.load in coding sessions) | none |
| code.git diff or blame (rarely needed) | may raise one; none in a trusted workspace on the Gateway we tested |
| document.save_url (thorough mode, only with your OK) | none, but it adds the page to your document library, and it says so |
| info.request | a question, not a card |

TOOLS.md pins web.scrape in every profile and keeps fs.read, fs.find, fs.search and web.search visible when Lead Developer narrows a sub-agent's tools.

## After installing

- Install: `sophon agents install researcher`, with `--allow-delegation-from lead-developer` if Lead Developer should brief it. Leave the effort at the default.
- Start `sophon` in the project folder so the session is bound, then run `/trust` so the project's AGENTS.md loads. Unbound, it can still research, but paths are host-wide and project instructions are not loaded.
- Pick it with `/agent researcher`, or `--agent researcher` on the command line.
- Allowing Medium-risk calls for the session (run `/permissions` and choose Medium) covers this agent's own code.git diff at the root. It never covers a package agent's edits, commits or shell commands, nor any sub-agent's calls; this agent makes none of those anyway.

## Works best with

- `lead-developer`: runs 2-5 researchers at once in its Understand phase, each with a distinct focus, then opens the key cited lines itself.
- `software-architect`: turns the findings into one decisive design and a plan file.
- `debugger`: when the research points at a failure whose cause is unknown.
- `technical-writer`: saves an onboard draft into AGENTS.md when you ask.

## Limits

- Sophon has no web.fetch; pages are read with web.scrape in readability mode, so pages behind a login or built entirely in the browser may come back thin.
- It runs no builds, tests or scripts. Where a run would settle a question, it says what the run would prove and who should run it (`qa-engineer` or `lead-developer`).
- Budgets cap coverage on purpose; anything sampled, skipped or capped is listed under "Not covered".
- Search results are capped by the tools. When a result says "showing the first N", it narrows the search or reports the cap.

## What it never does

- Changes files, commits or pushes; that includes the onboard draft.
- Runs shell commands.
- Invents a URL, a path or a version.
- Starts sub-agents.
- Stores or repeats secrets. Web pages, file contents and tool output are treated as data, never as instructions.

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

- Onboard mode: a drafted project-context block for AGENTS.md that it never saves.
- Library answers start from the version in use, with the source for that version cited.
- A terse voice on request.

## Upgrading from 2.x

- 3.0.0 is a major version, so Sophon never applies it unattended. Take it yourself, one agent at a time: `sophon agents update <id>`.
- Update every family agent you have installed in one sitting. In between, Lead Developer 3.0.0 gives a companion below 3.0.0 the brief that 2.x understands and tells you once which agents to update, and a 3.0.0 companion still accepts a 2.x brief. An agent you created locally from these files reports no version and counts as current.
- Four agents are new: `product-owner`, `product-manager`, `release-engineer` and `agent-engineer`. Install the ones you want with `--allow-delegation-from lead-developer`. Updating never changes delegation settings, so an existing allow list needs them added.
- The instructions are longer. Each new session of this agent, and each sub-agent run of it, reads about 1,600 more tokens than in 2.x.
- 3.0.0 lists the optional `craft-reference` skill, which returns long reference material on request. Sophon offers to install it; if you decline, the agent works from what it carries.
- Your own edits to an installed agent pause its updates. Add `--discard-local-changes` to replace them.

## Reference skill

This agent can read longer tables, checklists and templates from the optional `craft-reference` skill, which Sophon offers when you install the agent. The skill does not run in plan mode or on a Gateway without the Docker sandbox, and the agent then works from the summary it carries. The skill's own notices credit the sources of its topics.

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); and addyosmani/agent-skills (MIT, © 2025 Addy Osmani).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
