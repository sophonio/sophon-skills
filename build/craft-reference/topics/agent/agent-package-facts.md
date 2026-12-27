---
id: agent-package-facts
summary: Package files, limits, permissions of an installed agent, memory, sub-agents and skills, TOOLS.md grammar, scanners.
reviewed: 2026-12
---
# Sophon package facts: files, limits, scanner families

Figures of Sophon 3.0 (source of 2026-12, before its release), agent package format 1; defaults where a host can change them. A project's own build may set tighter caps.

## Package files {#files}

| File | Reaches the model | Notes |
|---|---|---|
| manifest.json | no; agent lists show its when-to-use text | required |
| SOUL.md | yes, verbatim and first, never cut | required, not empty |
| VOICE.md | on the voice channel only | optional |
| HEARTBEAT.md | as the heartbeat run's text | front matter `tools:` |
| TOOLS.md | front matter pins only | body is for people |
| README.md, LICENSE | never | shown in the store |

Any other root name or any folder is rejected: no code, data or extra docs. The platform appends its own interaction, tool access, workspace and memory blocks after SOUL.md; a SOUL heading with one of those names duplicates them.

## Limits {#limits}

| Item | Limit |
|---|---|
| Entries per package | 16 |
| One file, inflated UTF-8 | 65,536 B |
| All files | 524,288 B |
| Compressed download | 1,048,576 B |
| description / whenToUse / displayName | 2,000 / 1,000 / 64 chars |
| tags | 10, each up to 32 chars |
| requires: skills / tools | 16 / 64 exact names, no wildcard |
| subAgents maxDepth | 0-8 accepted; delegation stops at depth 3 |

The manifest key set is closed: no effort, model pin, autonomy, approval or sub-agent limit keys; the user sets those after the install. Names starting sophon-, buildersoft- or official- belong to the official publisher. Automatic updates are off by default. Even when on, these wait for the user: a major version, a changed pin or requires entry, a scanner hit, a missing skill, a file the user edited, and new SOUL.md, HEARTBEAT.md or TOOLS.md text while the heartbeat is on.

## Permissions {#permissions}

An installed agent's ordinary work (edits, builds, tests, local commands) in the user's own chat runs under the modes and rules that are on, like any other agent's, in its sub-agents too. What stays different:

- Its persona counts as outside text until the user accepts it, so a risky or unclear call is held on a card.
- Creating or changing an agent always shows a card, whatever risk level the session allows; it cannot install one.
- Its heartbeat runs calls up to Low risk alone, and automatic routing never picks it.

## Memory {#memory}

- `memory.write` stores one sentence; `about` names the one person, project or thing it concerns. `memory.relate` records a relation between two names. Double square brackets are plain text.
- Handles look like `[f:xxxxxx]`: recall shows them, `supersedes` takes them. `memory.list` returns 20 by default, 50 at most.
- The default write scope is `user`, shared by all the user's agents; `agent` keeps a fact to one agent. `memory.relate` has no scope field.
- After outside text (web, documents, skill results) a write is stored as unverified: category observation, `supersedes` and `pin` without effect. Sub-agents of an installed agent always write unverified.

## Sub-agents and skills {#sub-agents}

- `agent.delegate` with `tools`: a hard limit, not a hint. Only the listed tools run, plus `datetime.now`, `memory.search` and, in a workspace, `todo.write`. `readOnly: true` refuses every call that may change something.
- A report over 8,000 characters (4,000 per task of a batch) loses its middle; `agent.children` reads the rest. A batch holds 2-5 tasks.
- One conversation starts at most 50 sub-agents in 24 hours, nested ones included.
- A skill gets its arguments and connected credentials, never the project's files or path: pass the text it needs. A read-only sub-agent cannot call skill or MCP tools, and the risk level a user allowed for the session never answers a skill's card.

## TOOLS.md grammar {#tools-md}

```
---
pins:
  - web.scrape
profiles:
  coding:
    pins:
      - fs.info
---
One plain sentence on why these tools are pinned.
```

- Common form: block lists, two-space items under `pins:`, a profile at two spaces, its `pins:` at four, items at six. No tabs.
- Profiles: chat, voice, heartbeat, cron, subagent, graphnode, coding, and coding with a subagent or graphnode suffix.
- Pins do not reach a sub-agent started with a `tools` list.
- Common lint, not platform: at most 8 pins per profile; a core tool pinned only in a child profile; no edit tool; every name real.

## Scanner families {#scanners}

| Family | What trips it | Repair |
|---|---|---|
| Phrase tiers (install, tool results) | fixed phrases that read as replacing earlier text, revealing instruction text, taking on a persona, or chat role markers | state the rule plainly |
| Store heuristics, per line | a verb of switching off close before an approval word; a secret word and a verb that moves data out on one line; role tags; HTML comment openers; long base64 runs; a download piped into a shell | name the step positively; split the sentence |
| Hidden characters | zero-width, bidi, tag, BOM, CR, control | plain ASCII |
| Possible secret | name and value where the name looks secret (ends in token, pass or pwd; pin, pat, otp, sig) | reword the label |
| Hosts | a link outside the allowed list | name the project |
