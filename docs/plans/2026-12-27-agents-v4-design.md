# Agents 4.0 for Sophon v3

Status: implemented on the branch `agents-4.0-sophon-v3`; nothing published
Date: 2026-12-27
Packages: development 4.0.0, video and science 2.0.0, `craft-reference` 1.1.0

## Goal

Agents that use Sophon v3 properly, start fewer helpers, and cover the parts of the development cycle that had no owner. The
packages support Sophon 3.0 and later only. Sophon 3.0 is a new installation that takes over no 2.x data, so there is no upgrade
path to describe.

## What this release has not proven

Sophon 3.0 is not released. The owner decided on 2026-12-27 to implement now and to leave the live evaluation until v3 is ready.

- No agent ran on a v3 Gateway. The behaviour text rests on the v3 source and documents.
- No agent was compared with a plain agent.
- No method rule was cut for lack of proof. The plan was to cut after measuring; without the measurement every rule stays. The
  bytes came from removing 2.x text, the card arithmetic and a smaller review.
- The live results we have are from Sophon 2.2.2 (`tests/agents/evals/results/3.0.0.md`). They show three of the eleven method
  rules helping. The 3.1 text was never run live.

## Sources

The text was written against Sophon commit `de94cd19e` (`feat/v3-sa09-lean-sub-agent-prompt`). It holds permissions v3, which is
merged, and sub-agents v2 Wave A (SA01 to SA09), which is not. The tool catalogue is pinned to the same commit.

## What changed

| Area | Before | Now |
|---|---|---|
| Permissions | "cover you only if your source is local" | modes and rules cover a Marketplace agent's ordinary work; a held call is left alone and reported |
| Read-only children | a list of tools, kept by instruction | `readOnly: true` and no list, enforced by Sophon; an exact list only where a command or the browser is needed |
| Reports | read as raw text | the first line is Sophon's; a cut report is read to its end with `agent.children` before a gate |
| Medium review | 3 reviewers, 3 refuters, 1 critic | 1 reviewer, 1 refuter when something serious is found, 1 critic from 4 tasks on |
| Security findings | 3 verifiers | 3 verifiers, unchanged |
| A missing vote | counted as refuted | unverified: the lead settles it from the code or reports it as unverified |
| Caps | 20 agents in 10 calls; 44 in 22 | 16 in 9; 36 in 18, because one chat may start 50 in 24 hours |
| Memory | `[[wikilinks]]`, `mem_` ids | `about`, `f:` handles; words of the user are stored before outside text is read |
| "Skip the test" | asked once more | obeyed, and named in the report |

New duties:

- **Developer:** pins untested code before it changes it; writes schema changes as expand, backfill and contract.
- **Code Reviewer:** a data lens; follows the project's `REVIEW.md`, read from the base branch. That file can never lower a
  security, data-loss or spec finding.
- **QA Engineer:** a claim about something the user sees needs the running program.
- **Debugger:** reads recorded errors through the optional `sentry` skill.
- **Security Reviewer:** looks up a dependency the change adds, through the optional `dependency-audit` skill.
- **Release Engineer:** `follow-up`, one pass over an open pull request (checks, conflicts, comments). It never merges.
- **Platform Engineer (new):** `ci`, `infra` and `observe`.

## Optional skills

A family may list skills its agents can use without requiring them (`SkillPolicy.OptionalSkills`, with the exact tools that may be
named; the roster key `OptionalSkills`, absent meaning none). An optional tool is never pinned and never in `requires`, so an
agent installs without the skill and says so when it is missing. Only tools of risk none or low qualify.

## Decisions

1. **Agent memory stays private.** v3 also learns from root chats into memory all agents share. That is a Sophon setting.
2. **A plain "skip the test" is obeyed.** A deadline, a small change or somebody else's opinion is not that instruction.
3. **3.1.1 is not published.** 4.0.0 follows 3.0.0.
4. **No test budget was set,** because the live evaluation waits for v3.
5. **`devops-engineer`** (a Sophon starter agent) overlaps Platform Engineer. The starter should be narrowed; that change belongs in the
   Sophon repository and is not made here.
6. **Platform Engineer is built but not published** until it beats a plain agent.
7. **`sqlite` is withdrawn.** It needed a file mount and a `db.list_connections` tool that no Sophon version has.

## Before publishing

Publish nothing before the final Sophon 3.0.

1. Pin `build/agent-src/catalog/sophon-tools.psd1` and `scan-rules.psd1` to the 3.0 tag and compare the tools again.
2. Check every quoted runtime string against that tag: the opening of the sub-agent Interaction section, the result line, the
   "characters are missing" line, the refusals, the 24-hour limit. If sub-agents v2 changed or did not ship, stop and rewrite.
3. Run the live evaluation on a throwaway Gateway: today's agents against a plain agent on 6 to 10 whole tasks and on reviews with
   planted bugs. Then cut what does not help.
4. Publish `craft-reference` 1.1.0 first (the agents require it), then the companions, Lead Developer last.

## Asks for Sophon

- Let a package carry `asSubAgent` limits (read-only, tools, rounds, effort) that can only narrow.
- Treat a skill without network and credentials as read-only and not as outside text, so that read-only sub-agents can open
  reference topics.
- Do not mark a chat as having read outside text because `agent.list` named an installed companion.
- A result format per delegated task, checked by Sophon.
- Narrow the `devops-engineer` starter, and stop its heartbeat from relying on `message.send`.

## Known gaps

- The `sentry` skill returns no stack trace and no release. Extending it would make the Debugger's step stronger.
- The follow-up mode does not read whether a review thread is marked resolved.
- `agent.list` marks the chat as having read outside text, so what Lead Developer stores after it is unverified. The text asks it to
  store the user's decisions first.
- PR #9's memory design assumed agent-scoped defaults from Sophon; v3 kept the user scope as the default, so every write still names
  its scope.
- The reworked database skills were tested with fakes and real drivers against a closed port, never against a live database.

## Left out on purpose

- Background helpers, messages to a running helper and helper lists (Wave B): no text until they exist.
- Agents for mobile, databases or legacy code. The last two are topics and duties of existing agents.
- MCP commands of v3 in MCP Integration Engineer: that branch is not merged.
- New skills for tests, coverage or secret scans: v3 skills cannot see project files, so shell commands do this better.
