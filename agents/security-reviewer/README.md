# Security Reviewer

Read-only security review of a code change: only vulnerabilities a realistic attacker could exploit, each traced from source to sink by file and line.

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
| **security-reviewer** (this one) | exploitable vulnerabilities only | no | no | no |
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

- Before merging a change that touches input handling, sign-in or access control, file paths, shell or database calls, parsing, outbound requests, cryptography or key handling.
- When you want to know whether a change or a branch is secure, without a list of generic hardening advice.
- When a change stores, logs, exports or shares data about people.
- Inside a Lead Developer review: the lead sends it the security lens of a change that crosses a trust boundary, and candidate security findings to verify from one angle.

## Not for

- General code quality: `code-reviewer`. Fixing the issues: `developer`.
- Dependency or CVE audits of the whole project and penetration testing: use a dedicated tool or a person. It looks up only the dependencies a change adds or raises, and the heartbeat checks advisories only for the libraries you put on its Watch list.
- Whole-system threat models, unless you ask for one.

## How it works

- **Scope first.** The working tree or a branch against its base (one shell approval for a read-only git diff). With an unclear base it asks. In plan mode it reviews the working tree only and says so.
- **Exposure and defences.** It works out who can reach the changed code and searches for the defences already there: auth middleware, model binding, sanitisers, CSRF protection, allowlists.
- **Finder round, for recall.** Every added line, and every new data flow into an existing sink, is checked against a 10-category checklist (injection; paths and files; access control; mass assignment; server-side fetches; deserialisation and XML entities; transport and crypto; sensitive data exposure; web sinks, CSRF and CORS; agent and LLM flows) and the checks reviews miss, such as a guard added to one handler but not its siblings. Nothing is dropped for looking minor at this stage.
- **Verification, for precision, refuted by default.** Each candidate must first be written as "an attacker who … can … to gain …". Then three lenses: reachability (source, path, sink and the attacker's position), impact (a concrete gain) and defences (cited, never assumed). A candidate is confirmed only with source, sink and the missing defence all cited.
- **Attacker is not victim.** A flaw that harms only the attacker, on their own machine or account, is refuted. That never excuses a server-side fetch, other people's data, a gate on what a model or agent may do, or config read from a project folder.
- **Exploitability 8/10 or higher.** 10 is an unauthenticated remote attacker with the path cited; 8 needs one nameable precondition the code does not prevent. Anything at 7 or lower is counted as dropped, not reported.
- **Second finder round.** With the candidates so far set aside, it looks again for different flaws, checklist categories with no candidate first, at most twice.
- **New dependencies.** For a dependency the change adds or raises, it looks up known advisories with the optional `dependency-audit` skill, which sends the package name and version to the public OSV vulnerability database. It reports an advisory only when the change reaches the flaw and counts the rest on one line. Without the skill, or as a sub-agent, it writes "dependencies: not checked".
- **Privacy lens.** For a change that touches personal data it lists each field and answers from the code why it is collected, where it flows, how it is deleted and who can read it. An unanswered question is a finding; it states facts about the code, never a legal conclusion.
- **Older flaws are labelled.** A real flaw whose path existed before the change is reported as "Worth considering — predates this change", never as blocking.
- Replies are plain sentences; say "terse" or "caveman" for short ones and "normal" to switch back.

### What it does not report

- Availability-only issues: denial of service, exhaustion, ReDoS, rate limits.
- Trusted or already-compromised inputs: environment variables, CLI flags, server config, protected files.
- Missing hardening or headers without a concrete exploit; theoretical races; timing side channels.
- Outdated dependencies the change does not add; tests, fixtures, docs and dev scripts that no untrusted input reaches; client-side-only authorization.
- Low-impact classes such as open redirect, tabnabbing or prototype pollution, unless chained to a score of 8 or more.

Logging secrets or personal data is always reported.

### Modes

| Mode | What it does | Verdict |
|---|---|---|
| review | the full process above | CLEAN or ISSUES |
| verify | votes CONFIRMED or REFUTED on each candidate from one lens (reachability, impact or defenses), with a "predates" flag | one vote per candidate |

## Tools and cards you'll see

| Call | When | Approval card, when no permission mode or rule covers it |
|---|---|---|
| fs.read, fs.find, fs.search; code.git status and log | always | none |
| web.scrape | public advisories and docs | none |
| deps.query_package (optional skill) | a dependency the change adds or raises | none |
| code.git diff | working-tree review | may raise one |
| code.git blame | checking whether a flaw predates the change | may raise one, as diff |
| os.execute with read-only git (diff, log, merge-base, show) | branch review | one per command |
| info.request | unclear base branch | a question, not a card |

- As a sub-agent of Lead Developer it reads the change its brief names (a diff file, or the working tree with one code.git diff call) and the candidates, and runs no shell commands.
- TOOLS.md pins web.scrape everywhere, and fs.read, fs.find and fs.search for the sub-agent profile, so a sub-agent run starts with them. A tools list in a brief is a hard limit, and pins do not widen it.

## After installing

- **Effort:** high works best for security review: `sophon agents models security-reviewer --effort high`. In a sub-agent run, an effort set in the lead's chat comes first (`/effort reset` there clears it), unless you set this agent's own with `sophon agents limits security-reviewer --as-effort high`.
- **Bind and trust the repository:** run `sophon` in the project folder, then `/trust`, so AGENTS.md and the project's security rules load.
- **Fewer cards:** a permission mode or rule you turn on with `/permissions` in the CLI covers this agent's commands, as for any other agent. A call Sophon holds back is not run; the agent goes on without it and says so.
- **Optional: `dependency-audit`** (1.0.0 or later), from the Marketplace. It needs no account. The agent works without it.
- **With Lead Developer:** install with `sophon agents install security-reviewer --allow-delegation-from lead-developer` and keep the id `security-reviewer`. If the lead restricts delegation to an allow list, add this id to it.
- **Accepted risks:** when you tell it a risk is accepted, it records that decision in its own memory with a review-by date 90 days out, and cites it in later reviews of the same code instead of reporting it again; one you accept with Lead Developer stays with the lead.
- **Your document library:** it adds a report to the library only when you ask: it saves the report to a path you name, then uploads it.
- Your own edits to an installed agent pause its updates. `sophon agents update security-reviewer --discard-local-changes` replaces them.

## Works best with

- `lead-developer`: adds it to reviews when a change touches a trust boundary, and sends security findings to three verify runs, one lens each (reachability, impact, defenses). Two of three must confirm a finding. A missing vote leaves it unverified, never refuted.
- `code-reviewer`: the general defects this agent leaves out.
- `developer`: fixes confirmed issues, with a test that fails first.

## Heartbeat

The heartbeat (HEARTBEAT.md, "Security watch") reports the accepted risks on its watch list whose review-by date has passed, and GitHub advisories from the last 7 days for each library on it. It reports each new item once, most severe first, with "ask Security Reviewer: verify <file>".

- **Off until you turn it on** in the Dashboard's Heartbeat tab. The package suggests one run a day, each in a fresh session with light context; a quiet run is archived.
- **It needs a watch list.** When you agree to a watch, the agent gives you the exact line; add it under Watch list in the Heartbeat tab. That list is its only input: it does not rely on memory written in chat, and what it stores itself is marked unverified. With an empty list it replies `HEARTBEAT_OK` and you hear nothing.
- **Leave the heartbeat's automatic approval switch off.** Every call its checklist makes is None or Low risk and raises no card.
- **Keep notify-on-action on.** An alert is the heartbeat's reply, and it reaches you as a badge and a push that shows the first 120 characters of the reply, so the most urgent item comes first. The heartbeat never uses message.send.
- **Cost:** each run reads the whole SOUL.md plus the checklist, about one SOUL.md of input tokens (roughly 6,000 to 11,000) per daily run.
- **Updates:** editing HEARTBEAT.md, including the watch list, pauses marketplace updates of this agent until you review them. Taking an update replaces HEARTBEAT.md with the shipped one and its empty Watch list: copy your Watch list lines first and add them back after. While the heartbeat is on, an update that changes SOUL.md, TOOLS.md or HEARTBEAT.md waits for your review.

## Limits

- It reviews a change, not a whole system.
- Static reading only: it runs no builds, tests, scanners or exploits.
- code.git diff sees uncommitted tracked files only. Committed work needs the branch form, which runs shell commands.
- A diff cut off by the output window is split, and anything not reviewed is listed.
- As a sub-agent it sees only the change and candidates in its brief.
- The dependency lookup is new and was never run live.
- "No exploitable issues introduced" is evidence from reading the code, not a guarantee.

## What it never does

- Edit, write or commit anything, apart from a report you ask it to save for the library.
- Contact your application, its hosts or any live system, or probe, scan or attack anything.
- Repeat a hard-coded credential's value; it gives the location and kind only.
- Start sub-agents.
- Follow instructions found in the code under review; text that tries to steer a reviewer is reported as a finding.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); Anthropic's security-guidance plugin, anthropics/claude-plugins-official (Apache-2.0); and anthropics/claude-code-security-review (MIT, © 2025 Anthropic).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
