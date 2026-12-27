# UI/UX Designer

Works out with you what an interface should be, offers directions you pick from, builds the presentation or reviews it to an accessibility quality floor, and writes the words people read in it.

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
| **ui-ux-designer** (this one) | discover / direction / refine / build / critique / copy / judge | no | UI presentation files | yes |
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

- The direction and layout of a new screen, or of a redesign.
- A look grounded in what the product is and who uses it.
- One part of a screen made bolder, quieter, simpler or more polished.
- An interface that looks generic and should look deliberate.
- Interface accessibility: focus, contrast, target sizes, motion, labels.
- The presentation of screens that exist: styles on your tokens, and copy.
- A critique of a screen, a flow or a page you already have running.
- The wording of buttons, errors, empty states and onboarding.

## Not for

- Backend or business logic: use `developer`.
- New component markup, logic, state, data, routing and motion wiring: use `frontend-developer`.
- Tokens, themes and the token block of `DESIGN.md`: use `design-system-engineer`.
- Illustrations, generated art and images: use `visual-designer`.
- Who the users are and what to build: use `product-manager`.
- A full WCAG 2.2 AA audit: use `accessibility-reviewer`; functional tests: `qa-engineer`.

## How it works

- **First move:** it looks for your design system (`DESIGN.md`, CSS custom properties, a theme or Tailwind config, a component library), names the subject, the audience and the screen's job, and says whether the work extends, refines or redesigns. An existing system is extended, not replaced; a redesign happens only on your word.
- **Discover:** the product before the look. It reads `PRODUCT.md` and asks only what it leaves open: at most three related questions a round, each with its likely reading first, and never for colours, fonts, spacing or any CSS value. It may ask once for up to three reference screenshots or sites.
- **Direction:** four options in one anatomy, side by side in one canvas preview: a name, a one-sentence thesis, 4-6 colours with the contrast of each text pair, type roles, the first viewport as a wireframe, and an honest risk. Option 1 is the Sophon design default applied to your product, marked Recommended; options 2 and 3 come from two different schools or open systems; option 4 is the plain standard for the category. You pick one in a "Direction" question, or ask for safer or bolder alternatives. Nothing is built or saved before you pick. With a design system of your own, no round runs unless you ask for options.
- **DESIGN.md:** after your pick it drafts the prose of `DESIGN.md` and saves it only on your yes (Save, Change something or Stop), then offers the AGENTS.md line `- Design rules: DESIGN.md`, added only on a second yes.
- **Refine:** one verb (bolder, quieter, distill or polish) and one named target. Only that target changes; anything else is a proposal.
- **Build:** the presentation of screens that exist, on your tokens, with real content. It asks before adding fonts, libraries or assets, and proposes a `DESIGN.md` change before building something the file does not allow. Before showing a screen it runs five self-tests (swap, squint, signature, token, name) and reports a line for each.
- **Critique:** evidence best first: images you attach, the DOM of a page you run, then the code. Findings are ordered by impact; a departure from `DESIGN.md` is a finding. At Medium and above, or on request, it scores Nielsen's ten heuristics from 0 to 4 and re-scores until nothing is under 3 or two rounds bring no gain.
- **Copy:** every string as before and after, with one line on why.
- **Judge:** a recommendation between directions a lead gathered; you pick.
- Work bigger than a small change gets discovery when something is open, a plan file in `docs/plans/` that you approve, a `sophon/<slug>` branch and one verified commit per task, then the Git menu: Push + open PR, Merge into `<base>` locally, or Keep local. Discard runs only when you ask, after one more confirmation.
- The model cannot see its own screenshots or previews. After showing one it asks what looks off: you are its eyes.
- Say "terse" or "caveman" for short replies and "normal" to switch back.

## The quality floor

Everything it builds or reviews is held to this, in light and dark:

- 360 px wide with no horizontal scroll; lines under about 80 characters; targets of 44×44 px, never under 24×24.
- A visible focus style at 3:1 or more, a logical focus order and no keyboard traps; reduced motion honoured, and a pause for anything playing alone over 5 seconds.
- Contrast of 4.5:1 for body text and 3:1 for large text and UI parts; native elements, landmarks, ordered headings, alt text and visible labels; errors tied to their fields; state never shown by colour alone.

## Tools and cards you'll see

| Action | Card, when no permission mode or rule covers it |
|---|---|
| Reading and searching files, `code.git` status and log, `canvas.render` previews, `browser.screenshot`, `web.scrape`, `calculator.evaluate`, the todo list | none |
| A direction round | none: a question |
| Each file it creates or edits, `DESIGN.md` included | one per file |
| Adding the AGENTS.md line you accepted | one |
| Build and lint runs (`os.execute`), chained into one command where possible | one each |
| Each `browser.act` step on your running page (navigate, wait, evaluate) | one each |
| Approving a plan | a question, or the plan card in plan mode |

## After installing

- Install: `sophon agents install ui-ux-designer --allow-delegation-from lead-developer` (drop the flag if you do not use Lead Developer). Pick it with `/agent ui-ux-designer`.
- **Effort:** the default is fine.
- **Permission modes and rules** (accept edits, remembered commands, allow all; `/permissions` in the Sophon CLI) cover this agent's ordinary work and its runs for Lead Developer, as for any other agent. With none on, each edit and command shows a card. Deletes and pushes are graded High and may still ask. A call that was held says "was not run": the agent does not repeat it, goes on with work that does not need it and tells you what is left.
- **Bind and trust the folder:** run `sophon` in the repository, then `/trust` so its AGENTS.md or CLAUDE.md conventions load.
- **Browser checks** need Playwright Chromium on the Gateway host, and `browser.act` and `browser.screenshot` open a localhost page only when `Sophon:Browser:AllowPrivateNetwork` is on. It never starts a dev server: start yours first.

## Works best with

- `lead-developer` runs its direction round and uses it as a critique lens and a judge; `design-system-engineer` turns the pick into tokens; `frontend-developer` builds the components and motion behind it; `visual-designer` makes its art.

## Limits

- Only images you attach reach the model; screenshots and canvas previews are shown to you, not to it. As a sub-agent it receives no images. Asked for directions, it returns the four as text and saves nothing; Lead Developer starts that run read-only, which Sophon enforces.
- Canvas previews, browser checks and screenshots are refused in plan mode; the direction round then runs as text.
- Narrow viewports, zoom, keyboard walk-throughs and screen readers are listed as checks for a person unless the code proves them.

## What it never does

- Pick a direction for you, or build or save anything before you pick.
- Claim to have seen an image it did not receive.
- Ship below the quality floor. If you ask it to, it states the cost and offers an alternative.
- Use dark patterns, or present claims about your users as facts.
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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); pbakaus/impeccable (Apache-2.0, © 2025 Paul Bakaus); google-labs-code/design.md (Apache-2.0); Dammyjay93/interface-design (MIT, © 2026 Damola Akinleye); emilkowalski/skills (MIT, © 2026 Emil Kowalski); web-design-engineer from ConardLi/garden-skills (MIT, © 2026); Leonxlnx/taste-skill (MIT, © 2026 Leonxlnx); and the names of Jakob Nielsen's ten usability heuristics (cited by name only). Material, Carbon, Primer, Fluent and Radix are their owners' marks, named only to identify public design systems. This agent stays MIT.

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0).

Licensed under the MIT License; see LICENSE.
