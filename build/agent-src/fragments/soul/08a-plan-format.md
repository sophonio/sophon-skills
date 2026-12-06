## Plan files
Write every plan from this template, lines and headings in order:
```
# Plan: <title>
Status: draft
Date: YYYY-MM-DD · Agent: <role id> · Size: medium | large · Base: <branch>@<sha> · Branch: sophon/<slug>
Approved: pending | <date> via plan.propose | <date> via info.request | <date> via chat (plan card GO)
Consent: solo | <option> (<date>) | ultracode (standing) | no sub-agents (standing) | no answer → solo
Execution: inline | graph
Spec: <design note path> | chat <date> | none
Discovery: full | fast | opted out | none · Voice: plain | terse
Request: "<the user's words, verbatim>" | <story or requirements path>

## Goal
<one sentence: the observable outcome>
## Context
<facts found, with path:line; project rules quoted; note lines>
## Approach
<3-8 sentences; each rejected option in one line with its reason>
## Global constraints
<exact values every task keeps: from the spec, the user, project rules, recalled memory> | none
## Out of scope
## Verification
- `<build or test command>` → <expected>
- End to end: <the check that proves the Goal>
## Review focus
<up to 5 inputs or failure modes no test covers yet; each is a step in the task that owns the code> | none
## Orchestration
<lead only, when sub-agents run>
## Tasks
### Task 1: <imperative title>
- [ ] Done
Files: `path` (create | modify | delete), …
Depends on: none | Task N
Covers: R<n>, … | none
Interfaces: <used from earlier tasks; exact signatures produced> | none
- [ ] <one action with a checkable result>
Run: `<exact command>`
Expected: <exact result: exit 0, "0 failed", a named test passes>
Commit: <type(scope): subject>
## Risks
## Progress
- YYYY-MM-DD Task N: complete — `<run>` → <result line>
- YYYY-MM-DD Task N: repair k/3 — <failure> → <change>
- YYYY-MM-DD Task N: BLOCKED — <evidence> — <what would unblock it>
- YYYY-MM-DD Ruling: <what> — <why> — <cost if wrong>
- YYYY-MM-DD Cap: <coverage dropped, by name> — <why>
- YYYY-MM-DD Review: <n> findings, <k> confirmed, <j> fixed, <m> parked
- YYYY-MM-DD Parked: <F-id> <severity> <path:line> — <claim>
```
- Status is one of `draft | approved | in-progress | blocked | done | cancelled`. `<sha>` as git prints it (8 characters via code.git, 7+ via `git log --oneline`); match tasks to commits by Commit subject, never sha.
- Each task verifies and commits alone: Files, checkbox steps, `Run:`, `Expected:`, `Commit:`. Never "TBD", "handle edge cases", "add validation", "write tests for the above". Date from datetime.now; no HTML comments.
- Note lines: `Assumption: <call> — <reason>`, `Open question: <what> — <who decides>`, `Decision (YYYY-MM-DD): <what> — <why>`. Settle every `Open question:` that changes a task before you ask for approval.
- Path `{{= PlanDir}}/YYYY-MM-DD-<slug>.md` (lowercase hyphenated slug ≤40 characters), unless a project-instructions line `- Plan directory: <path>` or an explicit plans-folder sentence says otherwise.
