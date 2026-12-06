# Agent-scoped memory: development 3.1.1, video and science 1.1.1

Status: implemented on branch `agents-3.1.1-agent-scoped-memory`; not published. Base: `69d410e` (3.1.0).

## Why

3.1.0 taught the agents to use Sophon memory. Most facts were written with `scope:"user"`: Sophon's shared
memory (`AgentId == null`), which every agent of the user recalls. In 3.1.1 each agent uses its own
agent-scoped memory instead (`AgentId ==` the installed agent id).

## What Sophon does today (v3.0, `../sophon`, `feat/permissions-v3` = `v3.0/release`)

- `memory.write` takes `scope: user|agent`, and an omitted scope means `user`
  (`src/Sophon.Skills/Tools/MemoryWriteTool.cs:83`). The tool description (`:17`, `:39`) and the per-turn hint
  (`src/Sophon.Core/Orchestration/Middleware/ToolFilterMiddleware.cs:268-270`) both tell the model to use
  `user` for preferences. The SOUL text therefore names `scope:"agent"` on every write and answers the hint
  in an excuse row.
- The agent id is `ToolContext.AgentId`, which is the installed id (slug, `slug-2` or a chosen id). Agent
  memory reattaches when an id is reused and is lost when the agent is reinstalled under a new id.
- `memory.list {scope:"agent"}` is agent-only (`MemoryListTool.cs:64`). `memory.search` with scope `agent`
  still returns shared entries (`MemorySearchTool.cs:54-59`; `MemoryEngine.cs:621-623`). Per-turn recall
  always injects `## Shared Memory (User)` beside `## Agent Memory` (`MemoryEngine.cs:41-49`).
- `supersedes` and `memory.forget` check only the user id (`EfMemoryStore.cs:184-195`, `:213-235`).
- Nightly consolidation, on by default, promotes every agent's daily logs into shared memory and dedupes only
  against shared entries (`MemoryConsolidator.cs:59-60`, `:167-168`).
- A delegated child with `agentId` runs as that agent. A stand-in with no `agentId` runs as the parent
  (`SubAgentOrchestrator.cs:70`). A plan step runs as `node.AgentId ?? run.AgentId`. A heartbeat runs with the
  real agent id under the user `heartbeat:<agentId>` (`HeartbeatHostedService.cs:286`). The three HEARTBEAT.md
  files already wrote `scope:"agent"`.
- No package manifest key sets a memory scope. `defaults` is a closed set (`heartbeat`, `subAgents`,
  `modelRouting`).

## Decisions (owner, 2026-12-06)

1. Change the packages now. Sophon platform fixes are follow-ups (below).
2. Continuity: Lead Developer quotes the recalled preferences and decisions that apply in each brief's
   CONSTRAINTS. Children still write no memory and return `Remember:` lines, which the lead stores in its own
   scope.
3. A patch release: development 3.1.1 (all 21), video and science 1.1.1. 3.2.0 stays reserved for memory v3.
4. Entries 3.1.0 wrote stay shared. Agents supersede or forget only ids from `memory.list {scope:"agent"}`.
   The READMEs tell users to delete old entries in Dashboard → Memory.

## Changes

- `fragments/soul/19-memory.md` (20 agents): the record line names `scope:"agent"`, "always "agent", the
  user's preferences too". The per-bullet scopes are gone. The supersede lookup uses `scope:"agent"`, and a
  new sentence limits supersede and `memory.forget` to the ids it lists. In the excuse table, the row "The
  turn is logged anyway." is replaced by the tool-hint row. FragmentCaps `19-memory`: 1850 → 2000.
- `souls/lead-developer.md`:
  - CONSTRAINTS now takes "verbatim lines that apply from the user, AGENTS.md, the plan or recalled memory".
  - Six cuts keep the lead SOUL from growing (below).
- `fragments/soul/08a-plan-format.md` (14 agents): Global constraints take "recalled memory" as a source,
  so a plan step that runs as another agent still gets the preferences that apply.
- Role texts: `scope:"user"` → `scope:"agent"` in accessibility-reviewer, security-reviewer, product-manager
  and release-engineer. Artifact Creator's line names `scope:"agent"` (not "user") and limits
  `memory.forget` to its own entries (RoleCap 4600 → 4700).
- Science `03-science-data` and video `01-media-ground-rules`: `scope:"agent"`, "Always scope "agent"",
  and `memory.forget` only for entries the agent wrote.
- READMEs:
  - a "What's new in 3.1.1" section (fragment `81-upgrade-3-1`, Artifact Creator's own section);
  - the rewordings below;
  - one 1.1.1 sentence in the hand-written video and science READMEs.
- Versions, `docs/AGENTS.md`, `CLAUDE.md`.
- Tests:
  - PRS-MC1 and PRS-MC2 also pass only on `scope` `^agent$`;
  - new PRS-MC3, where the user asks for the fact to be stored for every assistant;
  - anchors for `scope:"agent"` and the new CONSTRAINTS wording;
  - Gone `scope:"user"`, `(preference, user)`, `your user memory` and ``(`memory.write`, user scope)``.

## Byte ledger

| Item | Before | After |
|---|---|---|
| 19-memory | 1,816 / 1,850 | 1,960 / 2,000 |
| lead-developer role text | 19,596 / 19,600 | 19,421 / 19,600 |
| lead-developer SOUL | 61,958 | 61,944 (−14, with 08a +16 and 19-memory +144; 315 B under the 5%-headroom limit of 62,259) |
| artifact-creator role text | 4,582 / 4,600 | 4,634 / 4,700 |
| security-reviewer README | 15,724 | 16,286 / 16,384 |
| lead-developer README | 26,969 | 27,510 / 27,648 |
| video-producer SOUL | 21,593 | 21,736 / 24,576 |

## Changed on purpose

| Agent(s) | 3.1.0 text | 3.1.1 | Why |
|---|---|---|---|
| 20 (19-memory) | `one fact per memory.write {content, category, scope}` and `→ preference, user;` / `→ fact, user,` / `→ observation, agent;` / `→ fact, user:` | `{content, category, scope:"agent"}, always "agent", the user's preferences too`; bullets without a scope | Every fact goes to the agent's own memory |
| 20 (19-memory) | `memory.list {scope:"user", limit:200}` | `memory.list {scope:"agent", limit:200}`, plus "Supersede or memory.forget only ids it lists; others: Dashboard → Memory." | The agent's own ids only; never hide a shared or another agent's entry |
| 20 (19-memory) | `(in plan mode: list what you would store; write it once plan mode ends)` | `(in plan mode: list the facts; write them once it ends)` | Bytes; same rule |
| 20 (19-memory) | Excuse row "The turn is logged anyway." | Excuse row "The tool hint says facts about the user go in user scope." | The old reality ("only memory.write entries last") is false: consolidation promotes logs. The new row answers Sophon's injected hint |
| lead-developer | `CONSTRAINTS: "<verbatim lines from the user, AGENTS.md or the plan>"` | `…lines that apply from the user, AGENTS.md, the plan or recalled memory>` | Decision 2: companions do not recall the lead's memory |
| lead-developer | `else one AGENTS.md line (a preference of the user is already in memory).` | `else one AGENTS.md line.` | The preference is now only in the lead's memory; an AGENTS.md line is what every agent reads |
| lead-developer | `never pass model (a model pinned on the chat wins anyway).` | `never pass model.` | Bytes; the rule stays |
| lead-developer | `agentId from the Companions line, omitted only for a stand-in.` | `agentId from the Companions line.` | Bytes; "A missing role gets a stand-in: omit agentId" stays |
| lead-developer | `A card may also appear for agent.delegate and for a reviewer's code.git diff; the estimate does not count them.` | `The estimate leaves out cards for agent.delegate or a reviewer's code.git diff.` | Bytes; same meaning |
| lead-developer | `At root, all of this applies. As a delegated stand-in,` | `As a delegated stand-in,` | Bytes; implied |
| lead-developer | `result, childSessionId, childRunId}]` | `result, …}]` | Bytes; the lead reads only `success` and `result` |
| 14 (08a-plan-format) | `<exact values every task keeps: from the spec, the user, project rules>` | `…project rules, recalled memory>` | A plan step runs as its own agent and gets no brief: Global constraints carry the lead's recalled memory |
| 4 role texts | `scope:"user"` | `scope:"agent"` | Decision 1 |
| artifact-creator | `scope:"user"} only a format…` | `scope:"agent"} (not "user") only a format… memory.forget only entries you wrote.` | It does not include 19-memory |
| science, video | `(preference, user)`, `(fact, user)`, `scope}` | `(preference)`, `(fact)`, `scope:"agent"}`, "Always scope "agent"…" | Decision 1 |
| READMEs | Security Reviewer "in your user memory"; Artifact Creator "user scope"; Lead "a preference of yours is stored in memory"; "ask the agent to forget it" | "in its own memory"; "agent scope since 3.1.1"; "an AGENTS.md line, which every agent reads; …its own memory"; "forget one it wrote" | The promises match agent scope |

## Known limits (stated in the READMEs and docs/AGENTS.md section 12)

- Every agent still reads shared memory: recall, and `memory.search` with scope agent.
- Nightly consolidation copies conversation facts into shared memory.
- The supersede and forget limit is only behavioural.
- A risk accepted at Security Reviewer, or a decision Product Manager stored, is not seen by other agents.
  The lead forwards only its own recalled memory.
- A plan step gets no brief. A named step agent sees the lead's preferences only through the plan's Global
  constraints, which now name recalled memory as a source (08a).

## Verification

- Composer, `Test-AgentSources.ps1 -Release`, `Test-AgentPackages.ps1`, `Invoke-AgentEvals.ps1
  -ValidateOnly`, `Build-AgentPackages.ps1 -ValidateOnly`, `Compare-AgentSouls.ps1 -Base 69d410e`.
- Before publishing, on a live Gateway:
  - Run PRS-MC1, PRS-MC2 and PRS-MC3 with the `-Omit memory-capture` control arm. The treatment must pass
    the `scope` `^agent$` check, which shows the SOUL beats Sophon's injected hint.
  - Smoke test: tell developer a preference, check Dashboard → Memory lists it under the agent, and check
    that code-reviewer does not recall it.

## Sophon follow-ups (separate change in the sophon repo)

In order of impact:

1. **F1, consolidation keeps the agent.**
   - Code: `MemoryConsolidator.cs:59-60`, `:167-168`, `:189`.
   - Change: for an agent with a private write scope, write with that `agentId`. Until F4 exists, that means
     a third-party package agent (`AgentMarketplaceOrigin.cs:107`). Dedupe against
     `MemoryFilter(AgentId: agentId, IncludeShared: false)` and supersede only within it.
   - Memory v3 already plans this (contract CO-D4, CO-V2).
   - Tests: `co-04-agent-scope-kept`, `co-v2-no-cross-agent-supersede`.
2. **F4, per-agent write scope.**
   - v3.0.x: an omitted scope from a third-party agent stores agent scope (`MemoryWriteTool.cs:83`). An
     explicit `"user"` stays allowed. The descriptions follow.
   - Memory v3: §5.2 resolves a missing policy to `writeScope: agent` for package agents
     (`AgentMemoryPolicy.cs`, `MemoryWriteV3Tool.cs:76-77`). This settles the conflict between the memv2
     default (private) and the v3 default (user).
   - No manifest `defaults.memory`: the key set is closed (`AgentPackageFormat.cs:102`) and the marketplace
     validators would have to change too.
   - The packages keep the explicit `scope:"agent"`, because minVersion 2.2.0 installs on older builds.
3. **F3, scope checks on supersede and forget.**
   - Code: `EfMemoryStore.cs:184-195`, `:213-235`.
   - Change: pass `callerAgentId`. Another agent's entry answers not found, and a shared entry needs a
     user-scope caller.
4. **F5, policy-aware guidance.**
   - Code: `ToolFilterMiddleware.cs:266-270` and the memory tool descriptions.
   - Change: follow the effective write scope. 3.2.0 can then shorten the scope text and give the bytes back
     to the lead.
5. **F2, agent-only search.**
   - Code: `MemorySearchTool.cs:54-58`, `MemoryEngine.cs:41-42`, `:621-623`.
   - Change: make `scope:"agent"` agent-only. Memory v3 `MemorySearchV3Tool` already does.
   - Note: v3 `memory.list` caps `limit` at 50, so `limit:200` becomes 50 in 3.2.0.
6. **F6, entity cards include the caller's own entries.**
   - Code: `EntityCardBuilder.cs:38-39`.
   - Change: read the caller's own entries too, and add a server-side graph agent filter.
