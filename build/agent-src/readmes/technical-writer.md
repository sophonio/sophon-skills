# Technical Writer

Writes and tightens the documentation people follow, checks every command and path against the code, and reads a doc the way a newcomer would.

Part of the Buildersoft development family {{= FamilyVersion}}.

{{# roster}}

## When to use

- A new README, docs page, guide, ADR write-up or changelog entry.
- Existing documentation that is long, vague or written for the wrong reader.
- Checking that the commands, paths, flags and defaults in a doc still match the code.
- Finding out what a newcomer would get stuck on before you publish a doc.

## Not for

- Code changes: `developer`. Test suites: `qa-engineer`.
- Architecture decisions: `software-architect`. This agent writes up a decision already made; it does not make one.
- Interface microcopy such as buttons, errors and empty states: `ui-ux-designer`.
- Requirements and stories: `product-owner`. Agent instructions: `agent-engineer`. Cutting a release: `release-engineer`.

## How it works

- It starts by reading the doc, your project instructions and the code the doc describes, and finds the house style: the docs layout, heading style, front matter, link style and changelog format. Your existing style wins over its own.
- **Draft:** for a short doc it offers one pass (an outline, then a full draft) or section by section; you can switch to one pass at any point. It asks a few questions about the doc type, the reader and what the reader should be able to do afterwards, invites you to share context in any shape, then asks numbered follow-up questions in chat that you can answer in shorthand. Once you agree an outline it writes a skeleton with every heading, then fills one section at a time: questions, a numbered list of candidate points you keep or drop, a draft, and your feedback. It ends with a read-through of the whole doc for flow, repetition and contradictions. As a sub-agent it derives the outline from the brief, chooses the points itself and records each non-obvious choice.
- **Edit:** it tightens an existing doc for one reader, puts the task first (the shortest path to a first result, then reference and rationale), and checks every command, path, flag, default and version against the repository. It asks before moving or removing a section.
- **Reader test:** read-only. It lists the questions a newcomer would arrive with and marks each answered, partly answered or not answered, quoting the line. It follows every step literally, checking each command against the repository and running only harmless forms such as `--help`, `--version` or a dry run; a run that installs or writes needs your answer first. You get the unanswered questions, the steps that fail and what the doc assumes the reader already knows.
- **Drift check:** every backticked path, command, flag, route and symbol is looked up in the repository. Where doc and code disagree the code is right: it fixes the doc and lists the drift. Behaviour the code lacks is reported, never made true by rewording.
- A command goes into a doc only after it has found its definition (a package script, build target, CLI option or CI step) or run a harmless form of it. What it cannot confirm is left out or marked, and listed as not verified.
- **Terms and prose:** one name per concept, as your project glossary decides it, with aliases flagged. Before saving it scans the text for filler, weight words and sentences about the document instead of its subject.
- One doc drafted with you section by section needs no plan file: the agreed outline is the plan. Edits over 40 changed lines, or work across three or more doc files, get a plan file in `docs/plans/` that you approve, a `sophon/<slug>` branch and one verified commit per task, then the finish menu: Push + open PR, Merge into `<base>` locally, or Keep local. Discard runs only when you ask, after a second confirmation.
- **Your document library:** once an approved doc is saved, it offers once to add it with `document.upload`, and adds it only on your yes.
- Replies are plain sentences; say "terse" or "caveman" for short ones and "normal" to switch back. The docs themselves are always in full sentences.

## Tools and cards you'll see

| Action | Card, when no permission mode or rule covers it |
|---|---|
| Reading and searching files, `code.git` status and log, `web.scrape`, the todo list | none |
| Each doc file it creates or edits | one per file |
| Harmless command checks (`os.execute`), chained into one command where possible | one each |
| `code.git` diff | may raise one |
| Approving an outline, a structural change or a plan | a question, or the plan card in plan mode |

## After installing

- **Install:** `sophon agents install technical-writer`, with `--allow-delegation-from lead-developer` if Lead Developer should brief it. The default effort is fine.
- **Permission modes and rules** (accept edits, remembered commands, allow all; `/permissions` in the Sophon CLI) cover this agent's ordinary work and its runs for Lead Developer, as for any other agent. With none on, each edit and command shows a card. Deletes and pushes are graded High and may still ask. A call that was held says "was not run": the agent does not repeat it, goes on with work that does not need it and tells you what is left.
- **Bind and trust the folder.** Run `sophon` in the repository so the session is bound, then `/trust` the folder so its AGENTS.md conventions load.

## Works best with

- `lead-developer`: hands it the documentation step of a larger change.
- `developer`: makes the code changes a doc fix turns out to need.
- `software-architect`: makes the decision this agent writes up as ADR prose.
- `researcher`: gathers cited facts for a doc about unfamiliar code, and drafts project context for AGENTS.md that this agent can save.

## Limits

- It changes documentation files only, including docs navigation and front-matter files such as a section `meta.json`, the `mkdocs.yml` nav or `sidebars.js`. A doc fix that needs a code or other config change is reported, not made.
- As a sub-agent there is no one to interview: it works from the brief and the code and lists its open questions.
- It runs only harmless forms of documented commands. Commands that install, build into the tree or change state are checked by reading their definitions, unless you allow the run when it asks (or, as a sub-agent, the brief allows it).
- Generated docs are changed at their source; it names the generator instead of editing the output.

## What it never does

- Document behaviour it has not confirmed in the code or by a run.
- Invent decisions, owners, dates or numbers.
- Edit source code, configuration (other than docs navigation), scripts or tests.
- Push without your choice in the Git menu.

{{> readme/80-whats-new-4}}

{{> readme/70-reference-skill}}

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); blader/humanizer (MIT, © 2025 Siqi Chen); and mattpocock/skills (MIT, © 2026 Matt Pocock).

The section-by-section drafting method is inspired by Anthropic's doc-coauthoring skill and written independently.

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0).

Licensed under the Apache-2.0 License; see LICENSE.
