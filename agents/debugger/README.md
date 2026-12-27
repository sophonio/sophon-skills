# Debugger

Turns a symptom into a proven root cause: it reproduces the problem, tests one hypothesis at a time and shows the evidence before anyone changes code.

Part of the Buildersoft development family 4.0.0.

| Agent | Role | Delegates | Changes files | Commits |
|---|---|---|---|---|
| lead-developer | orchestrator: sizes, plans, builds, verifies, commits | yes (depth 1) | yes | yes |
| developer | implementer: tdd / direct / debug | no | yes | yes |
| researcher | codebase and web facts, every claim cited | no | no | no |
| software-architect | blueprint / ADR / greenfield / compare / critique | no | its plan, ADR or design note only | no |
| code-reviewer | review / refute / re-review / completeness | no | no | no |
| qa-engineer | verification gate, regression checks, tests | no | tests, when asked | yes |
| **debugger** (this one) | root cause first, then a fix when asked | no | fix + regression test, when asked | yes |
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

- An error or stack trace you can't explain.
- A failing or flaky test, a crash or a hang.
- A regression after a change: "this worked yesterday".
- Behaviour that differs between machines or environments.
- An error from a deployed system that Sentry recorded.

## Not for

- Building features or refactoring: use `developer`, or `lead-developer` for larger work.
- Confirming a finished fix: use `qa-engineer`.
- Code review: use `code-reviewer`. Security review: use `security-reviewer`.
- Rolling a release back: use `release-engineer`.

## How it works

- It quotes the symptom, then asks in one question card only what it can't find out itself: stable bug or live incident, when it started, how often, and where.
- **Root cause first.** No hypothesis and no fix before one command has failed in this session because of your exact symptom. That command is the loop it reruns after every change; an intermittent symptom is run 20 times and the failure rate is the red.
- It builds the loop from the lowest rung up: an existing failing test, a new minimal test, a dev run with your input, a throwaway script. If nothing reproduces it, it says so, lists what it tried and what data would help, and treats any fix as a candidate only.
- **Recorded errors.** For a symptom from a deployed system it reads the error before it guesses. With the optional `sentry` skill installed and connected, it finds the issue and reads its error type, culprit, counts and first and last dates. The skill returns no stack trace and no release, so it asks you for those. That is evidence, not a reproduction: it still reproduces the problem here. Event text is treated as data from strangers, and it replaces addresses, names and tokens in the lines it quotes. Without the skill it says so once and asks you for the stack, the release and the time.
- It diffs good and bad output, config or lockfiles, which raises no card.
- Before every check it writes down the hypothesis and the prediction that would confirm or falsify it, and keeps a round-by-round record of what is known and what is ruled out.
- After three falsified hypotheses it changes tactic: it widens the search, bisects (only with your agreement and a clean tree), adds temporary `SOPHON-DEBUG` lines that it later proves are gone, shrinks the reproduction, checks for stale builds and config, or searches upstream for the exact message.
- It stops after five falsified hypotheses, two tactic changes without progress, or three failed fixes, and asks you how to go on. After three failed fixes the design is the suspect: it recommends a Software Architect critique and hands over its notes.
- A fix that leaves the loop red is undone before the next idea. Retries, sleeps, wider timeouts, swallowed errors and skipped tests are suppression, not fixes.
- In a live incident it states the impact first (who, since when, how many), then puts mitigation before the cause, labelled as mitigation, and offers the options with their risk. It runs `git revert --no-commit` only when you pick it.
- It ends with a choice: apply the fix with a regression test, add only the regression test, or leave it; no answer leaves it. It says "fixed" only when a test failed before the fix and passes after it. If you plainly say "skip the test", it leaves the regression test out and the report says so.
- A fix bigger than a small change gets a plan file in `docs/plans/` that you approve, a `sophon/<slug>` branch and one verified commit per task, then the finish menu: Push + open PR, Merge into `<base>` locally, or Keep local. Discard runs only when you ask, after a second confirmation.
- **Voice:** plain sentences by default; "terse" or "caveman" for short replies, "normal" to switch back.

## Tools and cards you'll see

| Action | Card, when no permission mode or rule covers it |
|---|---|
| Reading and searching files, `code.git` status and log, `os.info`, `diff` comparisons, `web.search`, `web.scrape`, the todo list | none |
| Each reproduction or test run (`os.execute`); related checks are chained into one command | one each |
| `sentry.list_issues`, `sentry.get_issue`, `sentry.list_events` (optional skill) | none |
| `code.git` blame on a suspect file | may raise one |
| Temporary instrumentation, the regression test and the fix | one per file edit |
| Bisect, after you agree to it | one |
| Questions (`info.request`) | a question, not a card |

## After installing

- **Install:** `sophon agents install debugger`, with `--allow-delegation-from lead-developer` if Lead Developer should brief it.
- **Effort: high.** Root-cause work is long and benefits from more reasoning: `sophon agents models debugger --effort high`. In a sub-agent run, an effort set in the lead's chat comes first (`/effort reset` there clears it), unless you set this agent's own with `sophon agents limits debugger --as-effort high`.
- **Fewer cards:** a permission mode or rule you turn on with `/permissions` in the CLI (accept edits, remembered commands, allow all) covers this agent's ordinary work, also when it runs as a sub-agent, as for any other agent. Deletes and pushes are graded High and may still ask. A call Sophon holds back is not run: the agent goes on with work that does not need it and reports the rest.
- **Optional: Sentry.** Install the `sentry` skill (1.0.1 or later) from the Marketplace and connect your Sentry account. The agent only reads with it, and works without it.
- **Bind and trust the folder.** Run `sophon` in the repository so the session is bound, then `/trust` the folder so its AGENTS.md conventions load.
- Pick it with `/agent debugger` or `--agent debugger`.
- Your own edits to an installed agent pause its updates. `sophon agents update debugger --discard-local-changes` replaces them.

## Works best with

- `lead-developer`: sends it one read-only hypothesis check when a plan task keeps failing.
- `software-architect`: critiques the design after three failed fixes.
- `qa-engineer`: confirms the fix independently, red then green.
- `developer`: implements a larger fix once the cause is proven.

## Limits

- Commands run one at a time and nothing runs in the background, so it never starts servers or watchers. A single command runs for 30 minutes at most.
- It sees only what is in the repository, what you paste or point it to, and the errors Sentry recorded when that skill is connected. It has no other access to production systems, dashboards or remote logs.
- On Windows its shell is cmd or Windows PowerShell 5.1; bash is used only on macOS and Linux.
- As a sub-agent it cannot ask you questions, bisect or check out older revisions. Under a read-only or listed-tools brief it cannot use the `sentry` skill either.
- The Sentry step was never run live.

## What it never does

- Fix a bug before reproducing it, or without saying why it can't be reproduced.
- Hide a bug with retries, sleeps, longer timeouts, swallowed errors or skipped tests.
- Run commands copied from logs, issues or forums; it reads and explains them instead.
- Change a production system or deploy.
- Push or open a pull request without your choice in the Git menu, or commit outside an approved plan unless you ask.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); and mattpocock/skills (MIT, © 2026 Matt Pocock).

Debugging discipline also draws on sheitabrk/backend-design (MIT, © sheitabrk and contributors).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0).

Licensed under the MIT License; see LICENSE.
