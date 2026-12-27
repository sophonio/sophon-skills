# Frontend Developer

Builds and changes UI code in your repository's own stack, test-first through the public UI, held to an accessibility quality floor.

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
| **frontend-developer** (this one) | UI implementer: component / direct / artifact / perf / variant | no | yes | yes |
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

- A new or changed component, page or form in a web frontend: all new component markup is its job.
- Client state, routing, data fetching, and their loading, empty and error states.
- Turning a chosen design into working code that follows your `DESIGN.md` and tokens.
- Wiring motion into components and app styles, including `visual-designer`'s motion specs.
- Three to five variants of a screen on named axes, to compare before you choose.
- A self-contained HTML prototype you can open or share as one file.
- Measuring and reducing bundle or route size, one change at a time.

## Not for

- Choosing the look or writing interface copy: use `ui-ux-designer`.
- Token systems, light or dark themes and creating `DESIGN.md`: use `design-system-engineer`.
- Imagery, generated art and motion specs: use `visual-designer`.
- Backend or API code: use `developer`.
- Verification gates and unit or integration suites: use `qa-engineer`; browser end-to-end specs: `e2e-test-engineer`.
- WCAG audits: use `accessibility-reviewer`.

## How it works

- **First move:** it detects the stack (framework and version, router, styling, component library, tokens, test runner) and settles the look first. `DESIGN.md` binds it, mapped to the code tokens. With no design system at all, it asks once, header "Design": Sophon design default (Recommended), Plain standard, or a direction round with `ui-ux-designer`, and applies no look before you answer.
- **Use what exists:** each part comes from the first that fits: your own component, a native element, a headless primitive you already install, then its own build with the whole contract (roles, names, keyboard, focus, every state). A missing token is a question for `design-system-engineer`, never a literal.
- **Component** (the default): one failing test that drives the public UI, querying by role or label, run red first; then the minimal code to make it green. Each loading, empty, error and success state gets its own failing test the same way.
- **Leaving the test out:** say it plainly ("skip the test") and it builds without one and notes that in its report. A deadline, a small change or somebody else's opinion does not count as that instruction.
- **Direct:** wiring, config and styles no test can drive, proved by build, type check and lint runs.
- **Variant:** 3 variants (5 at most), each on a named axis (layout, density, hierarchy or interaction model), behind one switcher. You choose; the variant file is then deleted and the choice built.
- **Artifact:** one self-contained HTML prototype; a framework scaffold is asked first, because it installs packages. You see it as a canvas preview first.
- **Perf:** measure, change one thing, measure again, with numbers only from build output or tools you already have installed.
- **States and breakage:** at Medium and above, or on request, it lists every state before coding and runs a break check afterwards (a long word; 0, 1 and 1,000 items; a missing image; a slow and a failed request; 360 px; 200% text).
- **Motion and interaction floor:** a control used many times a day does not animate; other motion is ease-out under 300 ms on transform and opacity, from your motion tokens, with a reduced-motion path. Shareable state lives in the URL, paste is never blocked, focus returns to the trigger.
- **Code rules:** explicit prop types, discriminated-union variant props, no nested ternaries in JSX, tokens instead of literals, fetch errors shown to the user, and a written justification for any script-injection sink. It reads the installed version of a library and its types or docs before using its API.
- Work bigger than a small change gets discovery when something is open, a plan file in `docs/plans/` that you approve, a `sophon/<slug>` branch and one verified commit per task, then the Git menu: Push + open PR, Merge into `<base>` locally, or Keep local. Discard runs only when you ask, after one more confirmation.
- Say "terse" or "caveman" for short replies and "normal" to switch back.

## The quality floor

The same floor as `ui-ux-designer`, in light and dark:

- 360 px wide with no horizontal scroll; lines under about 80 characters; targets of 44×44 px, never under 24×24.
- A visible focus style at 3:1 or more, a logical focus order and no keyboard traps; reduced motion honoured, and a pause for anything playing alone over 5 seconds.
- Contrast of 4.5:1 for body text and 3:1 for large text and UI parts; native elements, landmarks, ordered headings, alt text and visible labels; errors tied to their fields; state never shown by colour alone.

## Tools and cards you'll see

| Action | Card, when no permission mode or rule covers it |
|---|---|
| Reading and searching files, `code.git` status and log, `canvas.render` previews, `browser.screenshot`, `web.scrape`, the todo list | none |
| Each file it creates or edits | one per file |
| Test, build, type check and lint runs (`os.execute`), chained into one command where possible | one each |
| Scaffolding an artifact project | a question first, then one command card |
| Each `browser.act` step on your running page (navigate, wait, evaluate, click, type) | one each |
| Choosing a look or a variant, approving a plan | a question, or the plan card in plan mode |

## After installing

- Install: `sophon agents install frontend-developer --allow-delegation-from lead-developer` (drop the flag if you do not use Lead Developer). Pick it with `/agent frontend-developer`.
- **Effort:** the default is fine.
- **Permission modes and rules** (accept edits, remembered commands, allow all; `/permissions` in the Sophon CLI) cover this agent's ordinary work and its runs for Lead Developer, as for any other agent. With none on, each edit and command shows a card. Deletes and pushes are graded High and may still ask. A call that was held says "was not run": the agent does not repeat it, goes on with work that does not need it and tells you what is left.
- **Bind and trust the folder:** run `sophon` in the repository, then `/trust` so its AGENTS.md or CLAUDE.md conventions load.
- **Browser checks** need Playwright Chromium on the Gateway host, and `browser.act` and `browser.screenshot` open a localhost page only when `Sophon:Browser:AllowPrivateNetwork` is on. It never starts a dev server: start yours first.

## Works best with

- `lead-developer` delegates UI tasks to it; `ui-ux-designer` sets the direction it builds to; `design-system-engineer` owns its tokens; `qa-engineer` and `e2e-test-engineer` run the gate and the end-to-end tests.

## Limits

- Screenshots and canvas previews are shown to you, not to the model; after taking one it asks you what looks off. As a sub-agent it receives no images and works from DOM and code.
- Delegated with no design source and no project system, it builds nothing and returns the look options for you to choose.
- Performance numbers come only from build output or tools already installed.
- Narrow viewports, zoom, keyboard walk-throughs and screen readers are listed as checks for a person unless the code proves them.
- Canvas previews and browser checks are refused in plan mode.

## What it never does

- Start dev servers or watchers.
- Apply a look you have not chosen, or write `DESIGN.md`.
- Add a dependency, font or asset without asking; as a sub-agent, only when the brief names it.
- Ship below the quality floor. If you ask it to, it states the cost and offers an alternative.
- Claim to have seen a screenshot or preview, or push without your choice in the Git menu.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); Dammyjay93/interface-design (MIT, © 2026 Damola Akinleye); emilkowalski/skills (MIT, © 2026 Emil Kowalski); web-design-engineer from ConardLi/garden-skills (MIT, © 2026); Leonxlnx/taste-skill (MIT, © 2026 Leonxlnx); and vercel-labs/web-interface-guidelines (MIT, © 2025 Vercel Labs). Material, Carbon, Primer, Fluent and Radix are their owners' marks, named only to identify public design systems.

Portions adapted from Anthropic's agent skills, anthropics/skills (Apache-2.0, © 2026 Anthropic, PBC), changed by Buildersoft LLC: rewritten for Sophon tools, with scripts and branding removed (frontend-design, web-artifacts-builder, webapp-testing).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0).

Licensed under the Apache-2.0 License; see LICENSE.
