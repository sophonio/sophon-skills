# Researcher

Read-only research for development work: how this codebase works and what the wider world says about it, with a source for every claim.

Part of the Buildersoft development family 4.0.0.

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
| release-engineer | check / ship / follow-up / deploy / watch / upgrade / rollback | no | version, changelog and dependency files | yes |
| platform-engineer | pipelines, images, infrastructure code, monitoring: ci / infra / observe | no | CI, container, infrastructure and monitoring files | yes |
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

| Tool | Approval card, when no permission mode or rule covers it |
|---|---|
| fs.list, fs.find, fs.search, fs.read | none |
| web.search, web.scrape | none |
| code.git status and log | none |
| todo.write, datetime.now | none |
| memory.write (at the root, under the memory rules) | none |
| document.search, document.ask (your library) | none |
| code.git diff or blame (rarely needed) | may raise one |
| document.save_url (thorough mode, only with your OK) | none, but it adds the page to your document library, and it says so |
| info.request | a question, not a card |

TOOLS.md pins web.scrape in every profile, and fs.read, fs.find, fs.search and web.search for the sub-agent profile, so a sub-agent run starts with them. A tools list in a brief is a hard limit, and pins do not widen it.

## After installing

- Install: `sophon agents install researcher`, with `--allow-delegation-from lead-developer` if Lead Developer should brief it. Leave the effort at the default.
- Start `sophon` in the project folder so the session is bound, then run `/trust` so the project's AGENTS.md loads. Unbound, it can still research, but paths are host-wide and project instructions are not loaded.
- Pick it with `/agent researcher`, or `--agent researcher` on the command line.
- It needs no permission mode: it makes no edits, commits or shell commands. A mode or rule you turn on covers its code.git diff and blame, as for any other agent.
- Your own edits to an installed agent pause its updates. `sophon agents update researcher --discard-local-changes` replaces them.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); and addyosmani/agent-skills (MIT, © 2025 Addy Osmani).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
