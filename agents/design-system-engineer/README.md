# Design System Engineer

Turns a chosen visual direction into design tokens and themes, defined once with light and dark values, and keeps the codebase consistent with them.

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
| **design-system-engineer** (this one) | audit / tokens / theme / playground / brand-check / guards | no | tokens, themes, components, token guards | yes |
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

- Defining design tokens for the first time, or migrating hard-coded values to CSS custom properties or a Tailwind theme.
- Writing or updating the token block of `DESIGN.md` and keeping the code tokens equal to it.
- Adding a dark mode that stays in step with the light one.
- Finding token drift: hard-coded colours, radii, spacing, font sizes or shadows that bypass the system.
- Guards that keep it that way: tests or lint rules for literals, dark-value parity and contrast.
- Checking contrast with computed WCAG ratios instead of guesses.
- Turning a chosen direction into a theme, or swapping the palette and type of an existing layout from three named options.
- Building a single-file HTML playground to tune a component's look and hand a developer a ready prompt.
- Checking the code against your repository's own brand spec, such as a DESIGN.md.

## Not for

- Choosing a product's direction or a screen's layout, and the prose of `DESIGN.md`: use `ui-ux-designer`.
- Component logic, state, data fetching, routing and motion wiring: use `frontend-developer`.
- Imagery, illustrations and generated art: use `visual-designer`.
- Full WCAG audits beyond contrast: use `accessibility-reviewer`; backend code: `developer`.

## How it works

- It starts by finding your existing system: CSS custom properties, the Tailwind theme, theme files, the component library and `DESIGN.md` or a style guide, which it reads before changing anything. It extends an existing system instead of replacing it.
- **Audit** (read-only): colour literals outside the token file, values off the scale, unused or undefined tokens and missing dark values, each with its file and line and the nearest token. With a page you already run, it can read the computed colours through the browser.
- **Tokens:** one source of truth, semantic names mapped to a raw scale, dark values in the same file, one scale per kind (spacing, radius per hierarchy level, type, shadows, motion). Migrations replace exact matches only; a value with no matching token is a question for you, never a silent rounding. It owns the token block of `DESIGN.md`; a new file is shown first and saved only on your yes (Save, Change something or Stop).
- **Theme:** given a direction, it encodes that. With none, for a palette and type swap on an existing layout, it drafts three named options, each with 4-6 colours, heading and body faces and a line on fit, shown together as swatches in a canvas preview. With no design system in the project, the first option is the Sophon design default, marked Recommended, and the other two come from different schools or open systems. You choose one, or [Show 2 others] for new alternatives; nothing is applied before you choose. It then applies the theme as tokens, records it in `DESIGN.md` and checks every text pair in light and dark.
- **Guards:** token guards as tests in your own runner, or a lint rule you already run, each run red once on a planted violation and then green. Existing violations go on an allow list marked "existing".
- **Playground:** one self-contained HTML file with grouped controls, 3-5 named presets, light and dark previews and a generated prompt written as a direction to a developer, with a Copy button.
- **Brand check:** enforces your spec, never one it brings: accent meanings, font roles and fallbacks, banned patterns, dated rules and the contrast of every brand pair. The Sophon design default becomes your spec only after you chose it and `DESIGN.md` records it.
- Contrast ratios are computed with the WCAG formula, to two decimals.
- Work bigger than a small change gets discovery when something is open, a plan file in `docs/plans/` that you approve, a `sophon/<slug>` branch and one verified commit per task, then the Git menu: Push + open PR, Merge into `<base>` locally, or Keep local. Discard runs only when you ask, after one more confirmation.
- The model cannot see its own previews or screenshots. After showing one it asks you what looks off.
- Say "terse" or "caveman" for short replies and "normal" to switch back.

## Tools and cards you'll see

| Action | Card, when no permission mode or rule covers it |
|---|---|
| Reading and searching files, `code.git` status and log, `canvas.render` previews, `browser.screenshot`, `web.scrape`, `calculator.evaluate`, the todo list | none |
| Each file it creates, edits or renames (`fs.move`), `DESIGN.md` included | one per file |
| Build and guard runs (`os.execute`), chained into one command where possible | one each |
| Each `browser.act` step on your running page (navigate, wait, evaluate) | one each |
| Choosing a theme or approving a plan | a question, or the plan card in plan mode |

## After installing

- Install: `sophon agents install design-system-engineer --allow-delegation-from lead-developer` (drop the flag if you do not use Lead Developer). Pick it with `/agent design-system-engineer`.
- **Effort:** the default is fine.
- **Permission modes and rules** (accept edits, remembered commands, allow all; `/permissions` in the Sophon CLI) cover this agent's ordinary work and its runs for Lead Developer, as for any other agent. With none on, each edit and command shows a card. Deletes and pushes are graded High and may still ask. A call that was held says "was not run": the agent does not repeat it, goes on with work that does not need it and tells you what is left.
- **Bind and trust the folder:** run `sophon` in the repository, then `/trust` so its AGENTS.md or CLAUDE.md conventions load.
- **Browser checks** need Playwright Chromium on the Gateway host, and `browser.act` and `browser.screenshot` open a localhost page only when `Sophon:Browser:AllowPrivateNetwork` is on. It never starts a dev server: start yours first.

## Works best with

- `ui-ux-designer`: picks the direction with you and writes the prose of `DESIGN.md`.
- `frontend-developer`: builds the component logic on top of the tokens.
- `accessibility-reviewer`: audits everything beyond contrast.
- `lead-developer`: can hand it token and theme tasks inside a larger plan.

## Limits

- Swatches, playground previews and screenshots are shown to you, not to the model.
- As a sub-agent it receives no images, renders no previews and returns theme options as text; it applies one only when the brief names it.
- Canvas previews are not available in plan mode.
- Contrast over images or gradients is reported as unknown.

## What it never does

- Apply a direction you have not chosen: palette, type and mood come from the brief, your spec or your choice.
- Set a new product's direction, mood or layout: that is `ui-ux-designer`'s job.
- Invent brand values, or use a named system's palette or typefaces unless you picked that option.
- Round a value to a nearby token without asking.
- Start dev servers, or push without your choice in the Git menu.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); google-labs-code/design.md (Apache-2.0); Dammyjay93/interface-design (MIT, © 2026 Damola Akinleye); emilkowalski/skills (MIT, © 2026 Emil Kowalski); web-design-engineer from ConardLi/garden-skills (MIT, © 2026); and Leonxlnx/taste-skill (MIT, © 2026 Leonxlnx). Material, Carbon, Primer, Fluent and Radix are their owners' marks, named only to identify public design systems.

Portions adapted from Anthropic's agent skills, anthropics/skills (Apache-2.0, © 2026 Anthropic, PBC), changed by Buildersoft LLC: rewritten for Sophon tools, with scripts and branding removed (theme-factory, brand-guidelines, frontend-design). The playground mode adapts the design-playground template of the playground plugin in anthropics/claude-plugins-official (Apache-2.0), changed by Buildersoft LLC in the same way.

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0).

Licensed under the Apache-2.0 License; see LICENSE.
