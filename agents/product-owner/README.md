# Product Owner

Requirements, stories and acceptance: an agreed goal turned into requirements with permanent ids and small stories others can build, and built work judged against them from evidence.

Part of the Buildersoft development family 4.0.0.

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
| **product-owner** (this one) | spec / slice / refine / validate / accept / replan / triage | no | its requirements and story files only | no |
| release-engineer | check / ship / follow-up / deploy / watch / upgrade / rollback | no | version, changelog and dependency files | yes |
| platform-engineer | pipelines, images, infrastructure code, monitoring: ci / infra / observe | no | CI, container, infrastructure and monitoring files | yes |
| agent-engineer | agent instructions: design / rule / test / review / diagnose | no | agent and skill instruction files | yes |

## When to use

- A requirements file from a brief, a PRD, an issue or a sentence.
- Thin end-to-end stories with one runnable check each.
- A readiness check on a story before it is built.
- An acceptance verdict on built work.
- Replanning what is not built yet, or triage of an incoming report.

## Not for

- Deciding whether to build it: `product-manager`.
- How to build it: `software-architect`.
- Building: `lead-developer`.
- Running the test suite or the verification gate: `qa-engineer`.

## How it works

- Reads `PRODUCT.md`, the product folder, the source you named and the code the goal touches before it writes, so that "Now" in a story is a fact.
- Research, interviews and specs you uploaded to your document library count as sources: it searches them (`document.search`) and cites each by its title.
- Modes: spec, slice, refine (root only), validate, accept, replan and triage.
- The ticket tree is plain markdown in `docs/product/<slug>/` unless your project instructions name another folder: `requirements.md` (Intent, Requirements `R<n>`, Boundaries, Stories, Notes) and one `NN-<story>.md` per story (Behaviour, Given / When / Then criteria, one Check, Out, Acceptance record). `docs/product/out-of-scope.md` keeps one dated line per declined request.
- spec asks at most five clarifying questions, one per message, and writes each answer down at once.
- slice makes story 01 the thinnest path that runs end to end, and story 02 the one you are least sure about. "Simplified for now" becomes a second story; the first is never shrunk.
- validate is read-only and answers READY or NOT_READY per story.
- accept works backward from the Intent and the requirements: for each R id, what must be true, what exists and what reaches it, with path:line. Ticked boxes and reports are claims. The verdict is ACCEPTED, ACCEPTED_WITH_OPEN_ITEMS or REJECTED.
- Every draft is shown first, then one question ("Spec", "Stories" or "Accept"): Save, Change something or Stop. Before it is shown, the prose is scanned once for filler and weight words.
- Hands off: "To build: tell Lead Developer 'execute <story path>'." or "To design first: tell Software Architect 'blueprint <requirements path>'."
- Say "terse" or "caveman" for short replies and "normal" to switch back; saved files stay in full sentences.

## Tools and cards you'll see

| Tool | Approval card, when no permission mode or rule covers it |
|---|---|
| fs.list, fs.find, fs.search, fs.read | none |
| web.scrape | none |
| code.git status and log | none |
| fs.write or one edit (a file you approved) | one |
| os.execute (a story's Check, accept at root only) | one |
| info.request | a question, not a card |

With no permission mode or rule on: one card per saved file; in accept at root, one per Check run and one per recorded verdict; none for validate. The "Spec", "Stories" and "Accept" questions come either way: a permission mode does not answer them.

## After installing

- Install: `sophon agents install product-owner --allow-delegation-from lead-developer`. The flag lets Lead Developer brief its acceptance check at the end of a plan built from a story.
- Effort: set it to high with `sophon agents models product-owner --effort high`.
- Start `sophon` in the project folder so the session is bound, then run `/trust` so the project's instructions load.
- Permission modes and rules (`/permissions` in the Sophon CLI) cover its saves and Check runs as for any other agent. A call that was held says "was not run": the agent does not repeat it, and a Check that did not run counts as not verified.
- Pick it with `/agent product-owner`, or `--agent product-owner` on the command line.

## Plan mode

It drafts as usual but cannot save; the draft stays in the chat until you leave plan mode and say "save".

## Limits

- An acceptance verdict needs a runnable Check.
- As a sub-agent it runs nothing and writes nothing: it judges from the command evidence Lead Developer puts in the brief. When the lead starts it read-only, Sophon enforces that.
- The ticket tree is hand-kept markdown, with no tracker sync.

## What it never does

- Writes code, tests, configuration or plan files.
- Commits: Lead Developer commits the story and requirements files with the first task of the plan that builds them.
- Invents a requirement, an owner or an estimate, or changes an approved Intent unasked.
- Runs anything except a story's Check at root.
- Accepts from ticked boxes or reports.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); blader/humanizer (MIT, © 2025 Siqi Chen); bmad-code-org/BMAD-METHOD (MIT, © 2025 BMad Code, LLC); github/spec-kit (MIT, © GitHub, Inc.); mattpocock/skills (MIT, © 2026 Matt Pocock); and open-gsd/gsd-core (MIT, © 2026 Open GSD).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
