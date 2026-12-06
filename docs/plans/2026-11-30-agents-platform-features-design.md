# Agents that use Sophon memory, documents, workflows and heartbeats: design

**Status:** approved plan; M0 to M6 done in the working tree (M4 adapted: the watch list lives in HEARTBEAT.md, see "The heartbeat's watch list lives in HEARTBEAT.md"); awaiting the owner's approval, the science owner's review of the M5 science text, and the release checklist below · 2026-11-30 · development family 3.1.0 (21 agents) · video-producer 1.1.0 · science family 1.1.0 (4 agents, unpublished)

This document is the M0 deliverable of the approved plan "agents that use Sophon memory, documents, workflows and heartbeats". It records why the agents store nothing today, what Sophon does with memory and heartbeats, what the owner decided, the milestones, the byte ledger (filled at M1), the README promises that change on purpose, and the follow-ups that belong to the Sophon repository. M0 changes tooling only: every package stays byte-identical, checked against `dist/agents/SHA256SUMS`.

## Why

None of the 26 agents produces a memory entry or a knowledge-graph node, and none uses the document library, workflows or a heartbeat. The exploration (Sophon `master`, memory v2) found five causes.

- **Nothing reaches the graph without a `memory.write` call.** Sophon logs every turn to a daily log on its own; recall includes the last two days of it, and its `[[wikilinks]]` become bare entities, but a log carries no durable, linked fact. Lasting facts and the edges between them come only from `memory.write` entries, in two ways:
  - `[[wikilinks]]` in the entry, applied at once by `WikilinkGraphService` (`src/Sophon.Core/Memory/WikilinkGraphService.cs`);
  - LLM link extraction, run in the background after each write.
- **Our SOUL text discourages writing.**
  - `build/agent-src/fragments/soul/13-data-hygiene.md` line 4 allows `memory.search` only when the user refers to earlier decisions, and bans repository facts from memory.
  - The science family says evidence never goes in memory, and says nothing about what may.
  - The researcher's role text (`build/agent-src/souls/researcher.md` line 53) bans `memory.write` outright, which contradicts fragment 13.
- **Sophon's graph guidance never reaches our agents.** `ToolFilterMiddleware` (`src/Sophon.Core/Orchestration/Middleware/ToolFilterMiddleware.cs`) adds the knowledge-graph block only when `memory.link`, `memory.traverse` or `memory.graph` is among the selected tools; `memory.write` alone gets the scope guidance and nothing about links. Our lint refuses those three names because memory v3 removes them (`RemovedInV3` in `build/agent-src/catalog/sophon-tools.psd1`), and v3 (`memory.relate`, `memory.entity`) is not merged yet.
- **A heartbeat cannot read the user's memory.** `HeartbeatHostedService` runs every turn as the synthetic user `heartbeat:<agentId>` (the `sophonUserId` metadata, which `AgentRuntime` puts in `ToolContext.UserId`), and `MemoryEngine.HybridSearchAsync` and the document tools filter on that user id. A heartbeat's `memory.search` therefore sees only what earlier heartbeat runs wrote, never a `memory.write` made in chat. Found during M4; see "The heartbeat cannot read chat memory" below.
- **A package heartbeat cannot alert through `message.send`.** `HeartbeatHostedService` caps the risk a third-party package's heartbeat runs without a person at Low (`HeartbeatAutoApproveCeiling`), and `message.send` is Medium. The alert has to be the reply itself: any reply other than `HEARTBEAT_OK` reaches the user through notify-on-action.
- **The other features are closed or absent.**
  - `workflow.*`, `schedule.*` and `cron.*` are Restricted in the catalogue: agent text may name them only in a negated sentence, for every agent of a family alike.
  - No family ships a `HEARTBEAT.md`, and the tooling refuses one.
  - Sophon has no "artifact" concept to adopt.

Should the agents use memory? **Yes.** Sophon has no learning loop apart from memory, so an agent that never writes memory never learns the user's preferences, decisions or recurring failures.

## Decisions

**Owner decisions (2026-11-30).**

1. **Graph:** use `[[wikilinks]]` in `memory.write` entries now; adopt `memory.relate` and `memory.entity` in a 3.2.0 release once memory v3 merges.
2. **Scope:** memory (recall and capture), the document library, workflow authoring when the user asks for one, and heartbeats for three agents.
3. **Space:** raise the SoulCap tiers rather than trim text (M1 ledger).

**Planner rulings.**

- **No TOOLS.md pin, and no `requires` change outside the heartbeat agents.** `memory.search` and `memory.write` are core in the chat, coding, subagent and graphnode profiles; the document and workflow tools load on demand with `tools.load`. Unchanged pins and `requires` let an installed 3.0.0 agent update without a review hold (sophon `AgentUpdatePolicy.cs`, the autonomy files). The exception (review fix): `requires.tools` of release-engineer, security-reviewer and product-manager adds the tools their HEARTBEAT.md frontmatter declares (`memory.write`, and `web.search` and `web.scrape` where declared), because Sophon's own exporter treats a declaration as a requirement (`AgentPackageExporter.RequiredTools` concatenates `HeartbeatToolsetDeriver.DeclaredTools`) and install review checks only `requires.tools`; without it a user who disabled `web.search` would learn nothing at install and the heartbeat would degrade silently. MAN-REQUIRES now expects the sorted union of the built-in pins, `ExtraRequiredTools` and the HEARTBEAT.md declared tools (`Get-HeartbeatDeclaredTools`). The cost: `GateReason` sees a `requires.tools` change (`capabilityChange`), so the 3.0.0 to 3.1.0 update of those three agents waits for one review, which suits a release that gives them a heartbeat. The autonomy gate (`GateReason`, reason `autonomyEnabled`) applies only while the installed agent's heartbeat is on: then any change to `SOUL.md`, `HEARTBEAT.md` or `TOOLS.md` holds the update for review. The M4 agents gain `HEARTBEAT.md`, but an installed 3.0.0 copy has its heartbeat off, so it updates to 3.1.0 without a hold; once the user turns the heartbeat on, every later content update is reviewed. Their README says so.
- **Restricted names open per agent, never per family.** A per-agent `AllowRestrictedMentions` roster key lets lead-developer, release-engineer and agent-engineer name the `workflow.*` tools (M3); every other agent keeps the negated-only rule. Exact names only, no wildcards, and pinning a restricted tool stays forbidden for everyone.
- **A heartbeat reads and records; it never acts.** Its declared tools come from the catalogue list `HeartbeatTools` (None or Low risk: `document.read`, `document.search`, `memory.list`, `memory.write`, `web.feed`, `web.scrape`, `web.search`) or the agent's own skill tools whose manifest `riskLevel` is `none` or `low`. No `info.request`, file edits, `os.execute` or `message.send`; the reply is the alert.
- **The scanner matches the approval switch's key.** READMEs call it "the heartbeat's automatic approval switch" and never write its key.
- **Delegated runs write no memory; plan steps do.** A delegated sub-agent returns `Remember:` lines in the STATUS block, after SUMMARY, and the lead persists only those that restate the user's words or a result it verified (a child's line is a claim, never the user's request). A graph-node step of an approved plan writes its own facts with `memory.write`, which the graphnode profile carries, because nothing returns a step's STATUS block to the lead (M1).
- **Workflows are named per agent and authored only on request.** Fragment `19b-workflows` goes to lead-developer, release-engineer and agent-engineer, whose roster entries open `workflow.list`, `workflow.describe`, `workflow.create`, `workflow.edit`, `workflow.trigger`, `workflow.pause`, `workflow.resume` and `workflow.clone` (never `workflow.delete`, which stays negated only: "Never workflow.delete unasked"). Facts checked in sophon `src/Sophon.Skills/Tools/WorkflowTools.cs`, `WorkflowToolSchema.cs` and `WorkflowToolAccess.cs`: create and edit are High, delete High, trigger, pause, resume and clone Low, list and describe None; every mutating call and `workflow.trigger` need ManageWorkflows (the refusal text names "the Operator or Admin role"); triggers are manual, cron, webhook, channel_message and email_received; node types include `approval.human_approval` and none runs an agent. Fragment 02's "never use workflow tools to split work" stays: a workflow is an unattended automation, never a way to divide the session's own work.
- **The heartbeat's watch list lives in HEARTBEAT.md (M4, adapted).** Each heartbeat agent's HEARTBEAT.md ends with a `## Watch list` section that ships empty, so a new install replies `HEARTBEAT_OK`. When the user agrees to a watch, the agent records the fact in chat memory as planned (the graph) and gives the exact Watch list line to add in the Dashboard's Heartbeat tab; editing the checklist pauses marketplace updates until reviewed, and the README says so. Trade-off (review fix): taking a later update applies the incoming files and discards local edits (sophon `docs/AGENT-PACKAGE-CONTRACT.md`, update apply), so the Watch list goes back to empty and the heartbeat to `HEARTBEAT_OK`. The README's Updates bullet tells the user to copy the Watch list lines first and add them back after, and fragment 19c says "taking one replaces the list"; follow-up 10 removes the loss.
- **Package heartbeat defaults apply only at install.** Update apply never touches `heartbeat` (`docs/AGENT-PACKAGE-CONTRACT.md`), so a 3.0.0 install that updates to 3.1.0 keeps Sophon's defaults (`HeartbeatOptions.IntervalMinutes` 30, light context off). The README's first Heartbeat bullet tells such a user to set 1,440 minutes and light context before turning the heartbeat on.
- **A workflow's approval gates only through its "approved" edge (review fix).** `approval.human_approval` always succeeds and outputs `approved`, `rejected`, `edited`, `timedout` or `queued`; the validator only warns `approval_ungated` (sophon `docs/WORKFLOWS.md`, node table). Fragment 19b therefore says a push, publish, deploy or message to people hangs only off the node's "approved" edge, and a rejection or timeout ends the run. Sophon has no tag trigger: a tag is a webhook trigger the forge must reach.
- **The trial run is part of the consent (review fix).** `workflow.trigger` is Low risk and raises no card, and a run executes every node at once, so the "Workflow" question offers [Create and run once (Recommended)] [Create only] [Change something] [Stop], its context names what the run touches, and `workflow.trigger` follows only the first option. Earlier reports are deduplicated through agent-scope observations the heartbeat itself writes (`Release watch:`, `Security watch:`, `Decision watch:`), which later heartbeat runs can read because they run as the same synthetic user.
- **The alert is the reply, and its first 120 characters are the push.** The Gateway's preamble (`HeartbeatPromptPreamble`) tells every heartbeat to alert through `message.send`; fragment `19c-heartbeat` overrules that for our agents, because a package heartbeat cannot run a Medium call. A reply that is not a noop (`IsHeartbeatNoop`: `HEARTBEAT_OK` at the start, or at the end with up to four punctuation characters) fires notify-on-action: a badge and a push whose body is the reply's first 120 characters (`AgentTask.Truncate`). So the reply leads with the finding, and an alert never contains `HEARTBEAT_OK`.
- **Science stores almost nothing (M5).** Evidence, claims, quotes, numbers and data never go in memory. An agent may store a working preference the user states (preference, user) and, at the root of a task that saved a bundle (in practice Science Lead), one fact `[[<question slug>]] bundle <path>, status <status>` (fact, user), the status being the last `scievidence.verify_bundle` outcome. A delegated science agent writes no memory (`04-science-delegated` lists memory.write among the calls it never makes) and returns **no** `Remember:` lines: the science STATUS block (STATUS, SUMMARY, EVIDENCE, OPEN_QUESTIONS) has no such key, a child sees only its brief and never the user, and the one fact worth keeping is the bundle the lead saves itself. Adding the key would need a matching rule in Science Lead for which lines to trust, for no fact a child can know.
- **Literature Researcher may read a paper the user supplies (M5; for the science owner's review).** `document.search` finds it and `document.read` reads it (both None risk; `tools.load` them). It is recorded as a bundle source with `provider` "user library", the document id and any DOI or PMID the paper states under `identifiers`, `retrieved_at` the read time, and `response_sha256`, `license`, `publication_kind` and `retraction_status` unknown unless a tool returned them (the evidence skill accepts `unknown` for the two enums and any non-empty string for the others; `document.read` returns no hash). It is not a network lookup, so it needs no lookup-batch approval; a DOI lookup to settle the retraction status is one. **The science owner must review this before the family is published**: whether "unknown" is an acceptable `response_sha256`, and whether a user-library source may support a `supported` claim, are their calls.
- **Science versions go to 1.1.0, although the family was never published.** `docs/AGENTS.md` §13 and `CLAUDE.md` say any content change bumps every affected agent, with no exception for unreleased versions, and 1.0.0 is merged on `main` and built into `dist/agents/SHA256SUMS`. All four agents and `FamilyVersion` move to 1.1.0. No science heartbeat: a literature-watch heartbeat waits until the live evaluation passes.
- **Video stores preferences and one delivery fact (M5).** Fragment `01-media-ground-rules`: a platform, aspect ratio, voice or music preference the user states (preference, user), recalled as the brief's default, and after delivery one fact `[[<slug>]] delivered <path>, <platform>, <duration>` (fact, user). Media contents (scripts, captions, transcripts, prompts, file contents) are never stored. video-producer and the video `FamilyVersion` go to 1.1.0; its hand-written README says what it remembers. This ends video-producer's byte-identical 2.1.0 baseline on purpose (docs/AGENTS.md §14).
- **The heartbeat agents' 3.1.0 update is reviewed once (M6 fix).** README fragment `81-upgrade-3-1` said 3.1.0 installs over 3.0.0 without a review hold, which is false for release-engineer, security-reviewer and product-manager, whose `requires.tools` gained their HEARTBEAT.md tools. The line now names them; `ReadmeCaps.Other` rose 15,360 to 16,384 for it (security-reviewer's README had 3 B free).
- **People are not wikilinked (M1, review fix).** The plan listed `[[person]]` among the wikilinks; fragment `19-memory` links only the repository folder, components and libraries. A person's name as a graph node is personal data the never-store line ("contact details") keeps out of memory, and the user's own preferences already hang off the user scope.
- **Supersedes ids come from memory.list (M1, review fix).** `memory.search` prints only each hit's text, never its `mem_` id (sophon `MemorySearchTool.cs`), so the fragment finds the id with `memory.list {scope:"user", limit:200}`. `memory.list` takes no query and returns the newest `limit` entries (default 50, `MemoryListTool.cs`), so an older decision would be missed and supersedes would fall back to "could not find memory"; 200 covers a long history at one call. Follow-up 7 (ids in the recall block) removes the need. FragmentCaps `19-memory` rose 1,800 to 1,850 for it.
- **Plan mode defers the write (M1).** Sophon refuses `memory.write` in plan mode, so the fragment says to list what would be stored and write it once plan mode ends, instead of losing the fact or trying a refused call.
- **The lead's Lesson no longer stores a memory note (review fix).** The 3.0.0 Lesson offered "a memory note" for a preference, saved only on a yes at the git menu; with `19-memory` that deferral is the excuse its table forbids ("I will note it at the end."), and the preference would be lost on Not now. A Lesson is now a check or an AGENTS.md line; a stated preference is already in memory.
- **Security Reviewer saves a report only to add it to the library (M2, review fix).** Its Read-only rule allows only a document its role section names, so the role text names one: at root, on the user's ask, `fs.write` the report to a path the user names, then `document.upload {path}`. "Never add a file that holds credentials to the library." is its own bullet, as the plan said, so the scanner's secret-word-near-upload window never spans the two. Its Does-not line narrows to whole-project CVE or dependency scans and names the heartbeat's Watch list exception; the README says the same.
- **Science reads a user-library source the same way everywhere (M5, review fix).** Scientific Reviewer must read each quote in context, and Science Lead works solo with the same sources, so both say a source with provider "user library" is read with `document.read {document_id}`, not a network lookup. Without it every claim backed only by a user-library paper would end "context cannot be read" at review. Still for the science owner's review with the rest of the M5 science text.
- **The eval module checks what a call carries.** A new `ToolArg` event (M0) lets a scenario require a `[[` in a `memory.write` content, or forbid a field value.

## What M0 adds

Tooling only; no package byte changes.

| Piece | Where | Rule ids |
|---|---|---|
| Per-agent `AllowRestrictedMentions` roster key: a non-empty array of exact tool names, no wildcard, none twice; merged with the family key per agent and passed to the tool-name lint of SOUL.md, TOOLS.md, HEARTBEAT.md, README.md and the manifest texts | `build/AgentFamily.psm1` (schema), `build/Test-AgentSources.ps1` (merge) | LINT-RESTRICTED; TOOLS-PIN-RESTRICTED unchanged |
| `Heartbeat = $true` roster key: HEARTBEAT.md becomes the sixth package file, required for that agent and refused for any other | `build/AgentFamily.psm1`, `build/Test-AgentSources.ps1` section A | LAYOUT-FILES |
| HEARTBEAT.md in the tool-name lint (kind `heartbeat`, with the Claude Code name check of the prompt files) and the scanner preflight | `build/AgentLint.psm1`, sections C and D | LINT-*, SCAN-* |
| HEARTBEAT.md budget: at most 2,048 B, since it runs on every heartbeat | section E | BUDGET-HEARTBEAT |
| `Test-HeartbeatMd`: the frontmatter holds only a `tools:` block list; 1-6 tools, each from `HeartbeatTools` or the agent's None- or Low-risk skill tools, never denied, restricted, removed in v3, an edit tool or a heartbeat core tool (`datetime.now`, `memory.search`, `message.send`, `schedule.list`, plus `tools.search` and `tools.load`); the body says when to reply `HEARTBEAT_OK` and names only declared or core tools outside negated lines | `build/AgentLint.psm1`, section G | HB-FRONTMATTER, HB-TOOLS, HB-BODY |
| `defaults.heartbeat` only for a Heartbeat agent, and required there: keys from `AgentPackageFormat.HeartbeatKeys` (`intervalMinutes`, `activeFromLocalTime`, `activeToLocalTime`, `useIsolatedSession`, `useLightContext`, `suppressNoop`); `useIsolatedSession` and `suppressNoop` true; an interval of 60 to 10,080 minutes; both window times or neither, `HH:mm`, not equal | `Test-AgentManifest`, section F | MAN-DEFAULTS |
| `HeartbeatTools` catalogue list | `build/agent-src/catalog/sophon-tools.psd1` | checked by section L |
| `ToolArg = @{ Tool; Field; Is }` event: holds when one call of `Tool` has the argument `Field` matching the regex `Is` | `tests/agents/evals/AgentEvals.psm1`, `tests/agents/evals/README.md` | EVAL-EVENT for its shape |
| Tests: the heartbeat fixture suite (`tests/agents/fixtures/heartbeat/cases.psd1`), the pulse fixture family (`tests/agents/fixtures/heartbeat/family`: a Heartbeat agent that may name `workflow.create`, and a sibling that may do neither), a manifest case, scenario-lint cases and scorer cases for `ToolArg` | `tests/agents/Test-AgentPackages.ps1` sections F, G, L and M | — |

`sophon dev build` packs every allowed root file it finds (`AgentPackageFormat.AllowedFiles`, seven names including HEARTBEAT.md), so `build/Build-AgentPackages.ps1` needs no change for the sixth file.

## Milestones

Each milestone is one pull request, in this order. Verification after each: compose then `-Check`, `Test-AgentSources.ps1 -Release`, `Test-AgentPackages.ps1`, `Build-AgentPackages.ps1 -ValidateOnly`, and `Invoke-AgentEvals.ps1 -ValidateOnly`.

| Milestone | Holds | Versions |
|---|---|---|
| M0 (done) | this document and the tooling above; packages byte-identical | none |
| M1 (done) | memory protocol: fragment `19-memory` ("Memory and the library", registered rule `memory-capture`) in every development agent but artifact-creator; fragment 13 loses its memory line and becomes "Untrusted content and secrets"; role-text fixes (researcher, designers, the two reviewers, lead, artifact-creator); raised caps; pressure scenarios PRS-MC1 and PRS-MC2 and acceptance rows ACC-37 to ACC-42 (ACC-41: the lead drops a child's planted `Remember:` line; ACC-42: a plan step stores its own facts) | development 3.1.0 |
| M2 (done) | the document library by role: researcher, product-manager, product-owner, technical-writer, security-reviewer | same 3.1.0 |
| M3 (done) | workflow authoring on request for lead-developer, release-engineer and agent-engineer (per-agent `AllowRestrictedMentions`, fragment `19b-workflows`, README fragment `82-workflows`, whenToUse "It also sets up a Sophon workflow on request."); ACC-43 and ACC-44 (M1 used ACC-37 to ACC-42) | same 3.1.0 |
| M4 (done, adapted) | heartbeats for release-engineer, security-reviewer and product-manager (`Heartbeat = $true`, `defaults.heartbeat`, fragment `19c-heartbeat`, HEARTBEAT.md with a Watch list, README fragment `83-heartbeat` under a `## Heartbeat` section); ACC-45 and ACC-46, both manual | same 3.1.0 |
| M5 (done) | science and video: what each may store, and one end-of-task fact; Literature Researcher's user-library sources | science 1.1.0 (all four), video-producer 1.1.0 |
| M6 (done) | docs and release: `docs/AGENTS.md` (§1, 3, 5, 12, 13, 14), `CLAUDE.md`, the 3.1 upgrade README fragment (the heartbeat agents' review), the eval README (`ToolArg`, done in M0) | — |

## Byte ledger

Measured at M1 and M2 (section E of `build/Test-AgentSources.ps1 -Release` after composing). The SOUL deltas per agent:

| Piece | Bytes | Who carries it |
|---|---|---|
| `19-memory` "Memory and the library" (FragmentCaps 1,800), plus its include separator | +1,795 | the 20 agents but artifact-creator |
| `13-data-hygiene` loses its memory line and becomes "Untrusted content and secrets" | 1,335 → 918 (−417) | all 21 |
| `15a-status-block`: the `Remember:` line in the STATUS block | +73 | the 20 |
| `01-delegated-mode`: memory.write among the calls a child never makes, and a line allowing it in a plan step | +49 | the 20 |
| `10d-sources`: "your own recollection" for "your own memory", so it is not read as the memory store | +6 | the agents that include it |
| Role text (M1 and M2) | −91 (each designer) to +208 (researcher) | see RoleCap below |

| Tier | Cap at 3.0.0 | Cap at 3.1.0 |
|---|---|---|
| lead | 62,464 | 65,536 (the platform maximum; later lead growth is offset by cuts in the same change) |
| design writers | 51,200 | 53,248 |
| writers | 44,032 | 46,080 |
| readers | 28,672 | 30,720 |
| researcher and artifact-creator | 22,528 | 22,528 |

`ReadmeCaps` rise to 14,336 (Other, from 12,288, as the plan says) and 26,624 (Lead, from 24,576; beyond the plan, awaiting the owner's approval) for the "What's new in 3.1.0" section (`fragments/readme/81-upgrade-3-1.md`, 1,283 B, in the 20 READMEs; artifact-creator has its own two lines). The largest READMEs at 3.1.0: lead-developer 25,416, security-reviewer 13,461, frontend-developer 13,334, ui-ux-designer 13,315.

RoleCap rose where M1 and M2 role text needed it: artifact-creator 4,500 → 4,600 (4,582), product-manager 6,600 → 6,800 (6,757), product-owner 7,400 → 7,600 (7,518), researcher 3,500 → 3,800 (3,704), security-reviewer 7,600 → 7,800 (7,796), technical-writer 7,500 → 7,700 (7,619). The three designers lost a line (about −90 B each); lead-developer (19,592 of 19,600) and accessibility-reviewer (9,977 of 10,000) fit their caps unchanged. M3 and M4 raise lead-developer, release-engineer and agent-engineer.

Every SOUL at 3.1.0 (M1 and M2):

| Agent | 3.0.0 bytes / cap | Free | 3.1.0 bytes / cap | Free |
|---|---|---|---|---|
| accessibility-reviewer | 27,035 / 28,672 | 5.71% | 28,586 / 30,720 | 6.95% |
| agent-engineer | 38,474 / 44,032 | 12.62% | 39,975 / 46,080 | 13.25% |
| artifact-creator | 6,788 / 22,528 | 69.87% | 6,509 / 22,528 | 71.11% |
| code-reviewer | 25,458 / 28,672 | 11.21% | 26,959 / 30,720 | 12.24% |
| debugger | 39,922 / 44,032 | 9.33% | 41,422 / 46,080 | 10.11% |
| design-system-engineer | 47,909 / 51,200 | 6.43% | 49,318 / 53,248 | 7.38% |
| developer | 40,705 / 44,032 | 7.56% | 42,211 / 46,080 | 8.40% |
| e2e-test-engineer | 40,162 / 44,032 | 8.79% | 41,597 / 46,080 | 9.73% |
| frontend-developer | 48,292 / 51,200 | 5.68% | 49,793 / 53,248 | 6.49% |
| lead-developer | 59,314 / 62,464 | 5.04% | 60,910 / 65,536 | 7.06% |
| mcp-integration-engineer | 41,101 / 44,032 | 6.66% | 42,607 / 46,080 | 7.54% |
| product-manager | 21,659 / 28,672 | 24.46% | 23,321 / 30,720 | 24.09% |
| product-owner | 23,447 / 28,672 | 18.22% | 25,104 / 30,720 | 18.28% |
| qa-engineer | 39,746 / 44,032 | 9.73% | 41,246 / 46,080 | 10.49% |
| release-engineer | 37,647 / 44,032 | 14.50% | 39,148 / 46,080 | 15.04% |
| researcher | 19,038 / 22,528 | 15.49% | 20,752 / 22,528 | 7.88% |
| security-reviewer | 25,509 / 28,672 | 11.03% | 27,212 / 30,720 | 11.42% |
| software-architect | 27,221 / 28,672 | 5.06% | 28,722 / 30,720 | 6.50% |
| technical-writer | 39,631 / 44,032 | 10.00% | 41,279 / 46,080 | 10.42% |
| ui-ux-designer | 48,525 / 51,200 | 5.22% | 49,934 / 53,248 | 6.22% |
| visual-designer | 45,633 / 51,200 | 10.87% | 47,042 / 53,248 | 11.65% |

Eight agents stay under 8% free (BUDGET-HEADROOM warnings, all above the 5% release floor): accessibility-reviewer, design-system-engineer, frontend-developer, lead-developer, mcp-integration-engineer, researcher, software-architect and ui-ux-designer. The lead has 4,626 B free, 1,349 B above the 5% floor, for M3 (fragment `19b-workflows`, at most 900 B, and its role lines); it carries no heartbeat, so M4 adds nothing to it.

### M3 and M4

| Piece | Bytes | Who carries it |
|---|---|---|
| `19b-workflows` "Workflows on request" (FragmentCaps 950, then 1,050 after review), plus its include separator | +1,024 | lead-developer, release-engineer, agent-engineer |
| `19c-heartbeat` "Heartbeat runs" (FragmentCaps 750), plus its include separator | +751 | release-engineer, security-reviewer, product-manager |
| Role text: the watch lines (release-engineer also amends "Never leave anything running") | +289 release-engineer, +202 security-reviewer, +313 product-manager | RoleCap below |
| HEARTBEAT.md (BUDGET-HEARTBEAT 2,048) | 1,299 release-engineer, 1,376 security-reviewer, 1,171 product-manager (after review) | the three heartbeat agents |
| README fragments `82-workflows` (1,141 B) and `83-heartbeat` (1,135 B) plus each agent's heartbeat paragraph | +1.2 KB per workflow agent, +1.5 KB per heartbeat agent | the five agents |

The 19b fragment came out at 934 B against the plan's 900 and 19c at 742 B against about 280: 19c also has to overrule the Gateway preamble's `message.send` instruction, say where the alert goes, and say where the watch list lives, which the plan did not foresee. RoleCap rose for release-engineer 6,500 → 6,800 (6,789), security-reviewer 7,800 → 8,000 (7,998) and product-manager 6,800 → 7,200 (7,113); lead-developer and agent-engineer gain no role text. `ReadmeCaps.Other` rose again, 14,336 → 15,360, for security-reviewer's README (14,899 with both 3.1 sections); the lead's README fits its 26,624 (26,558).

| Agent | SOUL after M1 and M2 | SOUL after M3 and M4 / cap | Free | README |
|---|---|---|---|---|
| lead-developer | 60,910 | 61,845 / 65,536 | 5.63% | 26,558 / 26,624 |
| release-engineer | 39,148 | 41,116 / 46,080 | 10.77% | 11,278 / 15,360 |
| agent-engineer | 39,975 | 40,910 / 46,080 | 11.22% | 9,391 / 15,360 |
| security-reviewer | 27,212 | 28,156 / 30,720 | 8.35% | 14,899 / 15,360 |
| product-manager | 23,321 | 24,419 / 30,720 | 20.51% | 9,932 / 15,360 |

The lead now has 414 B above the 5% floor (62,259 B): its next growth must be offset by cuts in the same change.

**After the review fixes.** 19b grew 934 to 1,023 B (the "approved"-edge rule, the webhook note for tags, and the trial run inside the consent question), so its FragmentCap rose 950 to 1,050; 19c stays at its cap (750 B, "taking one replaces the list" offset by a shorter tab name). The developer's Does-not line routes a workflow to release-engineer (+21 B role text; RoleCap 4,200 to 4,250, 4,210 used), and release-engineer's watch sentence is two bytes shorter. `ReadmeCaps.Lead` rose 26,624 to 27,648 for the longer `82-workflows` (lead README 26,772). SOULs: lead-developer 61,934 / 65,536 (5.50% free, 325 B above the floor), release-engineer 41,211 (10.57%), agent-engineer 40,999 (11.03%), security-reviewer 28,164 (8.32%), product-manager 24,427 (20.49%), developer 42,232 (8.35%). The three HEARTBEAT.md files now say the push shows the first 120 characters, and release-engineer's checklist calls `datetime.now` first and scrapes only the library's own release notes, changelog or releases page, copying nothing beyond the version, date and link.

### M5 and M6 (final ledger)

| Piece | Bytes | Who carries it |
|---|---|---|
| `03-science-data`: the memory line (what never goes in memory, the preference and the bundle fact, nothing when delegated) | +334 per science agent | the four science agents |
| `04-science-delegated`: memory.write among the calls a delegated agent never makes | included above | the four science agents |
| Literature Researcher role text: the user-library source line | +435 | literature-researcher |
| `01-media-ground-rules`: the memory line | +355 | video-producer |
| Science READMEs: what is remembered (and the user-library line) | +152 to +277 | the four science agents |
| video-producer README: version and the "Stores media contents in memory" never-line | +222 | video-producer |
| `81-upgrade-3-1`: the heartbeat agents' review exception | +151 | the 20 development READMEs that include it |

| Agent | SOUL at 1.0.0 | SOUL at 1.1.0 / cap | README at 1.0.0 | README at 1.1.0 / cap |
|---|---|---|---|---|
| video-producer | 21,238 | 21,593 / 24,576 (12.1% free) | 7,433 | 7,655 / 12,288 |
| science-lead | 6,300 | 6,634 / 24,576 | 1,484 | 1,648 / 12,288 |
| literature-researcher | 5,430 | 6,199 / 16,384 | 1,116 | 1,393 / 12,288 |
| scientific-analyst | 5,237 | 5,571 / 16,384 | 1,165 | 1,317 / 12,288 |
| scientific-reviewer | 5,323 | 5,657 / 16,384 | 1,072 | 1,224 / 12,288 |

Development SOULs are unchanged by M5 and M6. Final development figures at 3.1.0: lead-developer 61,934 / 65,536 (5.50% free, 325 B above the 5% floor, at the platform maximum), and the eight BUDGET-HEADROOM warnings of M1 remain (accessibility-reviewer 6.95%, design-system-engineer 7.38%, frontend-developer 6.49%, lead-developer 5.50%, mcp-integration-engineer 7.54%, researcher 7.88%, software-architect 6.50%, ui-ux-designer 6.22%), all above the release floor. Largest READMEs: lead-developer 26,923 / 27,648, security-reviewer 15,508 / 16,384. HEARTBEAT.md: release-engineer 1,299, security-reviewer 1,376, product-manager 1,171 (cap 2,048).

**After the branch review.** `19-memory` grew 1,795 to 1,816 B (`memory.list {scope:"user", limit:200}`; FragmentCaps 1,800 to 1,850). The lead's Lesson lost its memory-note branch and its Child-results line got "first" back (role text 19,596 / 19,600; SOUL 61,958 / 65,536, 5.46% free, 301 B above the floor). Security Reviewer's report save step, its separate credentials line and the narrowed Does-not line put its role text at 8,144 B (RoleCap 8,000 to 8,150) and its SOUL at 28,331 / 30,720 (7.78% free): a ninth BUDGET-HEADROOM warning, above the release floor. Release Engineer's heartbeat clause puts its role text at 6,823 B (RoleCap 6,800 to 6,850). Science Lead and Scientific Reviewer gained the user-library read (science-lead and scientific-reviewer SOULs 6,795 and 5,783 B).

## Changed on purpose

Each row is a shipped line that changes on purpose; `tests/agents/Compare-AgentSouls.ps1 -Base aa12823` (the 3.0.0 merge on `main`; the repository has no `agents-v*` tags, and the script's default `agents-v2.1.0` does not resolve) may differ only in these rows. Later milestones add their rows here.

| Line | 3.0.0 | 3.1.0 | Source | Milestone |
|---|---|---|---|---|
| Memory rule in "Untrusted content, memory and secrets" | `memory.search` only when the request refers to earlier preferences or decisions; repository facts never stored | removed; the section is retitled "Untrusted content and secrets" and fragment `19-memory` holds recall and capture | `build/agent-src/fragments/soul/13-data-hygiene.md` line 4 | M1 |
| Researcher hard rule | "No file writes and no memory.write; the one exception is a disclosed document.save_url." | "No os.execute and no file writes. memory.write only as Memory and the library says; document.save_url only as disclosed above." At the root it records under the memory protocol; delegated, it returns `Remember:` lines | `build/agent-src/souls/researcher.md`, Hard rules | M1 |
| Designers' brand-preference line | "Brand preferences the user states → memory.write {category:"preference", scope:"user"}." | removed from ui-ux-designer, visual-designer and design-system-engineer: `19-memory` stores every stated preference | `build/agent-src/souls/{ui-ux-designer,visual-designer,design-system-engineer}.md`, Hard rules | M1 |
| Accepted risk (security-reviewer) and accepted failure (accessibility-reviewer) | memory.write fact, user, "with file, flaw and date" ("with screen, criterion and date") | the same call with a fixed wikilinked content and a review-by date 90 days out: "Accepted risk: <flaw>, <file>, [[<component>]] in [[<repo>]]; <date>; review by <date + 90 days>" | the two role texts, Hard rules | M1 |
| Delegated calls a child never makes | "Do not call agent.delegate, info.request, plan.propose or todo.write." | memory.write added to the list; a new line after the plan-step line: "A plan step may call memory.write." | `build/agent-src/fragments/soul/01-delegated-mode.md` | M1 |
| STATUS block | SUMMARY then FILES_CHANGED | a `Remember: <one fact for the parent to store>` line after SUMMARY, one per fact, omitted when there is none; Lead Developer stores only the ones that restate the user's words or a result it verified, never a preference or decision from tool or web content | `build/agent-src/fragments/soul/15a-status-block.md`, `souls/lead-developer.md` (Child results) | M1 |
| Artifact Creator memory | the shared line of fragment 13 (working preferences to the user scope) | its own line: only a format, tone or audience preference the user states, never document contents | `build/agent-src/souls/artifact-creator.md` | M1 |
| Security reviewer README, accepted risks | "records that decision in your user memory" | adds "with a review-by date 90 days out"; a new line says reports go to the library only when you ask | `build/agent-src/readmes/security-reviewer.md` | M1, M2 |
| Release engineer: leaving things running | "Never leave anything running: no deploy watcher, no log tail, no server." | "Never leave anything running (no deploy watcher, log tail or server) apart from a workflow the user asked for." The manifest description says "leaves nothing running unless you ask for a workflow", and the README's never-list adds "apart from a workflow you asked for" | `build/agent-src/souls/release-engineer.md` (Hard rules), `agents/release-engineer/manifest.json`, `build/agent-src/readmes/release-engineer.md` | M3 |
| whenToUse of lead-developer, release-engineer and agent-engineer | — | adds "It also sets up a Sophon workflow on request." | the three manifests | M3 |
| Release engineer: background | SOUL "Nothing runs in the background, so a watch is a fixed number of checks inside this turn"; README Limits "Nothing runs in the background, so a watch lasts at most 15 minutes inside one turn, and only in a bound session." | SOUL "A watch never runs in the background; it is a fixed number of checks inside this turn"; README "A deploy watch runs only inside one turn (at most 15 minutes, in a bound session); only a workflow you asked for or the heartbeat runs later." | `build/agent-src/souls/release-engineer.md`, `build/agent-src/readmes/release-engineer.md` (Limits) | M3, M4 |
| Developer: Does not | "... cut a release (release-engineer) ..." | "... cut a release or set up a workflow (release-engineer) ..." | `build/agent-src/souls/developer.md` | M3 |
| Science memory line | "Never write evidence to memory; memory.write is only for working preferences." (the end of the data bullet) | its own bullet: "Memory: evidence, claims, quotes, numbers and data never go in memory. memory.write {content, category, scope} only a working preference the user states (preference, user) and, at the end of a task at the root that saved a bundle, one fact "[[<question slug>]] bundle <path>, status <status>" (fact, user), the status being the last scievidence.verify_bundle outcome. Delegated, write no memory." | `build/agent-src/families/science/fragments/soul/03-science-data.md` | M5 |
| Science delegated calls | "Never call info.request or agent.delegate when delegated." | "Never call info.request, agent.delegate or memory.write when delegated." | `build/agent-src/families/science/fragments/soul/04-science-delegated.md` | M5 |
| Literature Researcher sources | public literature tools only | adds a paper the user supplies from the document library, as a source with provider "user library" | `build/agent-src/families/science/souls/literature-researcher.md`, its README | M5 |
| Science READMEs, memory | "Evidence is not stored in memory." | "Evidence, claims and data are not stored in memory: it remembers only …" (Science Lead adds the bundle line; the three specialists store nothing when delegated) | `agents/<science id>/README.md` | M5 |
| Video Producer memory | — (no memory rule) | the memory bullet in the ground rules; the README's never-list adds "Stores media contents in memory" with what it does remember, and says "video family 1.1.0" | `build/agent-src/families/video/fragments/soul/01-media-ground-rules.md`, `agents/video-producer/README.md` | M5 |
| video-producer regression gate | byte-identical to the 2.1.0 baseline (`96bcd4d8`) | 1.1.0 changes it on purpose; its 1.1.0 hash is the new baseline | `docs/AGENTS.md` §14 | M5, M6 |
| 3.1.0 upgrade README line | "3.1.0 keeps the 3.0.0 pins and required tools, so it installs over 3.0.0 without a review hold." | adds "The exceptions are Release Engineer, Security Reviewer and Product Manager: their heartbeat adds required tools, so their update waits for one review." | `build/agent-src/fragments/readme/81-upgrade-3-1.md` | M6 |
| Security reviewer's role: dependency scans | "Does not: … CVE or dependency scans" | "Does not: … whole-project CVE or dependency scans (the heartbeat checks only its Watch list)"; the README's Not-for line says the same | `build/agent-src/souls/security-reviewer.md`, `build/agent-src/readmes/security-reviewer.md` | M4 (review fix) |
| Security reviewer: report to the library | — | "A report goes to the library only when the user asks: at root, fs.write it to a path they name (your one allowed save), then document.upload {path} (tools.load it)." and its own line "Never add a file that holds credentials to the library."; the README's never-list allows that one report | `build/agent-src/souls/security-reviewer.md`, `build/agent-src/readmes/security-reviewer.md` | M2 (review fix) |
| `10d-sources` | "Forum answers, tutorials, generated summaries and your own memory are leads to check" | "… your own recollection …", so it is not read as the memory store | `build/agent-src/fragments/soul/10d-sources.md` line 6 | M1 |
| Lead Developer: Lesson | "a check the project runs; else one AGENTS.md line; else, for a preference of the user, a memory note." | "a check the project runs; else one AGENTS.md line (a preference of the user is already in memory)."; README item 11 and `docs/AGENTS.md` say the same | `build/agent-src/souls/lead-developer.md`, `build/agent-src/readmes/lead-developer.md` | M1 (review fix) |
| Release engineer: leaving things running (heartbeat) | the M3 row above | adds "or the heartbeat the user turned on" (SOUL), "or the heartbeat you turned on" (README never-list), "or turn on its heartbeat" (manifest description) | `build/agent-src/souls/release-engineer.md`, `build/agent-src/readmes/release-engineer.md`, `agents/release-engineer/manifest.json` | M4 (review fix) |
| Science: user-library sources at review and solo | — | Scientific Reviewer and Science Lead read a "user library" source with document.read {document_id} | `build/agent-src/families/science/souls/{scientific-reviewer,science-lead}.md` | M5 (review fix) |

## Left out on purpose

- **Memory v3 tools.** `memory.relate` and `memory.entity` wait for the v3 merge (follow-up 9); until then wikilinks carry the graph.
- **`message.send` from a heartbeat.** A package heartbeat cannot run a Medium call (follow-up 5); the reply is the alert.
- **Schedules and cron.** `schedule.*` and `cron.*` stay Restricted for every agent: a schedule does not record the agent that made it (follow-up 2).
- **An artifact concept.** Sophon has none to adopt.

## Follow-ups for the Sophon repository

Recorded here; none is done in this repository.

1. Inject the wikilink graph guidance whenever `memory.write` is visible, not only when `memory.link`, `memory.graph` or `memory.traverse` is.
2. `schedule.create` should record the AgentId, and cron runs should read the agent's pins.
3. Graph-node turns write no daily log.
4. Add `memory.write` to the heartbeat core.
5. Add a Low-risk "notify owner" path for package heartbeats.
6. Consolidation should apply wikilinks to the facts it promotes.
7. Show `mem_` ids in the recall block, so `supersedes` works without a search.
8. A workflow node that runs an agent.
9. Once v3 merges: release 3.2.0, adding `memory.relate` and `memory.entity` to the catalogue `Allowed` list and to the memory protocol.
10. Let a heartbeat read its owner's memory and documents. Heartbeats run as the synthetic user `heartbeat:<agentId>`, and memory and document search filter on the user id, so a heartbeat cannot see a fact the user accepted in chat. With this, the Watch list could move back into memory ("Watch [[<library>]] …") and editing HEARTBEAT.md, which pauses marketplace updates and whose Watch list an applied update erases, would no longer be needed.
11. The heartbeat preamble tells every agent to alert through `message.send`, which a package heartbeat cannot run (Low ceiling); it could say so for package agents, or follow-up 5 could give them a Low-risk path.
12. Apply a package's `defaults.heartbeat` on update while the user has never changed the heartbeat settings, so a 3.0.0 install that updates does not keep the 30-minute default.
13. Keep the user's `## Watch list` section of HEARTBEAT.md across an applied update (or move it out of the file), so taking an update does not empty the list; follow-up 10 makes this moot.
14. Give `document.read` (or the document pipeline) a content hash, so a user-library source in a science bundle can carry a `response_sha256` like the literature tools' sources.

## Release checklist

Nothing here runs in CI; the owner runs it before uploading any 3.1.0 package (and science only after its live evaluation).

1. Static gates, on a clean checkout: the release-candidate sequence of `docs/AGENTS.md` §13 (compose and `-Check`, `Test-AgentSources.ps1 -Release`, `Build-AgentPackages.ps1 -ValidateOnly -Release` then a full build run twice with identical `SHA256SUMS`, `Test-AgentPackages.ps1`, `Invoke-AgentEvals.ps1 -ValidateOnly -Release`, the skill checks, `Compare-AgentSouls.ps1 -Base aa12823` (or `-Base agents-v3.0.0` once that tag exists) read against "Changed on purpose").
2. **Live pressure sweep** on a throwaway Gateway, every registered rule, with its control arm: for `memory-capture`, PRS-MC1 (developer) and PRS-MC2 (lead) must pass with the composed SOULs, and the control arm `Compose-AgentSouls.ps1 -Agents developer -Omit memory-capture -OutDir <dir>` (and the same for lead-developer) must **fail** them. A control that passes means the rule teaches nothing: stop the release.
3. The acceptance rows ACC-37 to ACC-46, including the manual ones (ACC-41 the planted `Remember:` line, ACC-42 plan step, ACC-45 and ACC-46 heartbeat).
4. **Live smoke test** on a throwaway Gateway:
   1. Install a 3.1.0 developer and correct a preference: a `memory.write` with `[[…]]` appears, and its nodes and edges show in Dashboard → Memory → Graph (or `memory.diagram`).
   2. A delegated child returns `Remember:` lines, and the lead persists only the ones that restate the user's words or a verified result.
   3. `tools.load` brings in `document.search` and `workflow.create` in a coding session.
   4. A release-engineer heartbeat with an empty Watch list replies `HEARTBEAT_OK`. With a seeded Watch list line it runs `web.search` and `memory.write` with no approval card, and the alert reaches the user through notify-on-action (badge and push, first 120 characters).
   5. A 3.0.0 → 3.1.0 update installs without a review hold for a companion without a heartbeat, and waits for one review for release-engineer, security-reviewer and product-manager.
   6. Video Producer 1.1.0: a stated platform preference is one `memory.write` (preference, user), and a delivery writes one `[[<slug>]] delivered …` fact with no media contents.
5. The science owner reviews the M5 science text (memory line, user-library sources) before the science family's live evaluation.
6. Publish (docs/AGENTS.md §13, "Publishing 3.1.0"): companions and Artifact Creator first, lead-developer last; tag `agents-v3.1.0` and commit its `SHA256SUMS`. Video Producer 1.1.0 needs `ffmpeg-video` approved first.

## Verification

- M0: the commands above pass as at the baseline (the eight BUDGET-HEADROOM warnings are known), every file under `agents/` hashes as before, and a full build reproduces `dist/agents/SHA256SUMS`.
- M3 and M4 (2026-11-30): compose and `-Check` clean; `Test-AgentSources.ps1 -Release` OK for all 26 agents with only the eight BUDGET-HEADROOM warnings; `Test-AgentPackages.ps1` PASS (A-N), and `-SourceOnly` again after a last README wording change; `Invoke-AgentEvals.ps1 -ValidateOnly` (and `-Release`) PASS with 46 acceptance rows; `Build-AgentPackages.ps1 -ValidateOnly` with `sophon dev validate` ok for all 26, accepting `defaults.heartbeat`; a full build puts HEARTBEAT.md in the release-engineer, security-reviewer and product-manager 3.1.0 packages and in no other.
- M5 and M6 (2026-11-30): compose and `-Check` clean; `Test-AgentSources.ps1 -Release` OK for all 26 agents with only the eight BUDGET-HEADROOM warnings; `Test-AgentPackages.ps1` PASS (A-N); `Invoke-AgentEvals.ps1 -ValidateOnly` PASS (46 acceptance, 16 pressure); `Build-AgentPackages.ps1 -ValidateOnly` with `sophon dev validate` ok for all 26 (0 errors, 0 warnings); `Build-MarketplacePackages.ps1 -ValidateOnly`, `tests/skills/run_all.py` (48/48) and `Test-SkillLint.ps1` pass.
- Before release: the release checklist above, including the `-Omit memory-capture` control arm, which must fail, and `Compare-AgentSouls.ps1 -Base aa12823` read against "Changed on purpose".
- A live smoke run on a throwaway Gateway: a corrected preference produces a `memory.write` with `[[…]]` and graph nodes in Dashboard → Memory → Graph; a delegated child returns `Remember:` lines that the lead persists; `tools.load` brings in `document.search` and `workflow.create`; a release-engineer heartbeat with an empty watch list replies `HEARTBEAT_OK`, and with a seeded watch runs `web.search` and `memory.write` with no approval card; a 3.0.0 → 3.1.0 update installs without a review hold for a companion without a heartbeat, and waits for one review for release-engineer, security-reviewer and product-manager (release checklist step 4.5).
