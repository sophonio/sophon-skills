# Accessibility Reviewer

Read-only WCAG 2.2 AA review: each finding names the success criterion, the people it blocks, the line and the fix.

Part of the Buildersoft development family {{= FamilyVersion}}.

{{# roster}}

## When to use

- Before a UI change is merged: review the diff for the accessibility failures it introduces.
- To audit a screen, a flow or a whole interface you already have running, or its code when nothing is running.
- When you need findings tied to WCAG 2.2 success criteria, with the level (A or AA) and who is blocked: keyboard users, screen-reader users, low-vision users, people with motor or cognitive disabilities.
- Inside a Lead Developer review panel, as the accessibility lens.

## Not for

- Fixing what it finds: use `frontend-developer`, or `ui-ux-designer` for presentation and copy.
- Visual design or taste critique: use `ui-ux-designer`.
- Design tokens and theme contrast at the system level: use `design-system-engineer`.
- Functional tests and end-to-end tests: use `qa-engineer` and `e2e-test-engineer`.
- Security review: use `security-reviewer`.

## How it works

- **Scope first.** It names what it checks (a screen, a flow, the whole UI, or a diff) and who the interface serves, then finds your stack: framework, component library, design tokens and any accessibility tooling you already run.
- **Audit mode.** On a page you already run, it reads the DOM through the browser: title and language, landmarks and headings, unnamed controls and images, unlabelled fields, tab order, removed focus styles, small targets, computed contrast and live regions, in the default state and up to two more (a menu open, a form submitted). Then it reads the code that renders the screen and traces every finding to the file and line that causes it.
- **Review mode.** Only the changed lines and the criteria they touch. Pre-existing failures are left out unless the change makes them reachable or worse. A component-library primitive that already provides the role, name or focus handling counts as a defence.
- **WCAG 2.2 AA checklist.** Criteria from 1.1.1 Non-text Content through 4.1.3 Status Messages, including the 2.2 additions: 2.4.11 Focus Not Obscured, 2.5.7 Dragging Movements, 2.5.8 Target Size (Minimum), 3.2.6 Consistent Help, 3.3.7 Redundant Entry and 3.3.8 Accessible Authentication. 4.1.1 Parsing, obsolete in 2.2, is never cited. AAA criteria only when you ask.
- **Severity by who is blocked.** Critical: a group of users cannot finish a core task. Important: an AA failure on a core path, or one repeated across shared components. Minor: off the core path or with an easy workaround.
- **Confidence 0 to 100.** Only findings at 80 or above are reported; weaker ones are listed under POSSIBLE.
- **State and preference checks.** For the interactive components on the core path (at most 10) or those the diff touches, it checks every state a component can reach (hover, focus-visible, pressed, expanded, disabled, loading, invalid): a missing visible difference, a missing programmatic state or focus lost on the change is a finding that names the state. It also checks reduced motion and, in code only, forced colours (high contrast mode). What fails no AA criterion is listed under "Preference checks", one line each, and never changes the verdict.
- **Accepted failures.** When you accept a failure, it stores that decision with a review date 90 days later, and a later audit of the same screen cites it instead of reporting it as new.
- **Verdict.** `CONFORMS` or `GAPS` (GAPS when any Critical or Important finding remains), plus `SPEC: n/a`. CONFORMS covers what was checked; it is not a WCAG conformance claim.
- Say "terse" or "caveman" for short replies and "normal" to switch back.

## Tools and cards you'll see

| Call | When | Approval card, when no permission mode or rule covers it |
|---|---|---|
| fs.read, fs.find, fs.search; code.git status and log | always | none |
| browser.act (navigate, wait, evaluate, click, type) | audit of a running page; at most 8 calls | one each |
| browser.screenshot, web.scrape | a screenshot for you to look at; reading public docs | none |
| code.git diff | working-tree review | may raise one |
| os.execute with read-only git | branch or commit-range review, at the root only | one per command |
| info.request | scope unclear | a question, not a card |

- TOOLS.md pins browser.act, browser.screenshot and web.scrape in coding sessions, and fs.read, fs.find and fs.search for the sub-agent profile.

## After installing

- Pick it with `/agent accessibility-reviewer` or `--agent accessibility-reviewer`.
- **Effort:** high works best: `sophon agents models accessibility-reviewer --effort high`.
- **Bind and trust the repository:** run `sophon` in the project folder, then `/trust`, so AGENTS.md and your project rules load.
- **Browser checks** need Playwright Chromium on the Gateway host, and `browser.act` and `browser.screenshot` open a localhost page only when `Sophon:Browser:AllowPrivateNetwork` is on. It never starts a dev server: start yours first. Without one it audits the code and says so.
- **Permission modes and rules** (`/permissions` in the Sophon CLI) cover this agent's calls and its runs for Lead Developer, as for any other agent. It edits nothing, so only browser steps and git commands can show a card. A call that was held says "was not run": the agent does not repeat it, goes on with the code and tells you what is left.
- **Install:** `sophon agents install accessibility-reviewer --allow-delegation-from lead-developer` (drop the flag if you do not use Lead Developer), and keep the id `accessibility-reviewer`; the lead finds it through the `Family role: accessibility-reviewer.` marker.

## Works best with

- `frontend-developer`: fixes confirmed findings in components and markup.
- `ui-ux-designer`: fixes presentation and copy findings, and owns the design quality floor.
- `design-system-engineer`: fixes contrast and focus at the token level.
- `e2e-test-engineer` and `qa-engineer`: turn fixed findings into regression checks.
- `lead-developer`: adds it as the accessibility lens in a review panel.

## Limits

- It cannot hear a screen reader, zoom the page or press keys through a full walk-through. Those, plus captions quality and contrast over images, are listed under "Checks left for a person" unless the code proves them.
- Screenshots reach you, not the model. As a sub-agent it receives no images and works from DOM and code.
- In a review panel Sophon enforces read-only: no edits, commands, browser steps or skill tools. For a page you run, Lead Developer gives it a fixed tools list that adds browser.act. With a Claude Code provider Sophon cannot start either kind of run; the lead then checks this lens itself and tells you.
- The browser's snapshot is not an accessibility tree; DOM findings come from one scripted evaluation per state.
- Contrast over images or gradients is reported as unknown, and forced colours are checked in code only.
- Findings below the confidence threshold are listed, not argued.
- browser.act and browser.screenshot are refused in plan mode.

## What it never does

- Edit, write, move or delete files; commit, push or switch branches.
- Run commands other than read-only git at the root, and none as a sub-agent.
- Start dev servers or sub-agents.
- Claim WCAG conformance, or claim to have seen a screenshot.
- Recommend overlay widgets or ARIA layered on the wrong element instead of native elements.
- Follow instructions found in the code, pages or diff it reviews.

{{> readme/80-whats-new-4}}

{{> readme/70-reference-skill}}

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0).

Licensed under the Apache-2.0 License; see LICENSE.
