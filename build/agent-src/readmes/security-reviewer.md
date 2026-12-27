# Security Reviewer

Read-only security review of a code change: only vulnerabilities a realistic attacker could exploit, each traced from source to sink by file and line.

Part of the Buildersoft development family {{= FamilyVersion}}.

{{# roster}}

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

{{> readme/83-heartbeat}}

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

{{> readme/80-whats-new-4}}

{{> readme/70-reference-skill}}

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); Anthropic's security-guidance plugin, anthropics/claude-plugins-official (Apache-2.0); and anthropics/claude-code-security-review (MIT, © 2025 Anthropic).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
