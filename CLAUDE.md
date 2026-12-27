# CLAUDE.md — sophon-skills

Open-source Skills (and, later, Plugins) that Buildersoft publishes to the **Sophon Marketplace**
(`marketplace.sophon.buildersoft.io`, served by the separate `sophon-marketplace` repo). The Sophon
app itself lives in the separate `sophon` repo.

## What a skill is

A skill is a flat folder `skills/<name>/` containing `manifest.json` + an entrypoint (e.g.
`main.py`) + `README.md` + `LICENSE`. This is **Sophon's** skill format (`manifest.json`), NOT
Claude Code / Anthropic `SKILL.md`. The folder name must equal the manifest `name`. Only two
subfolders are allowed: a flat `lib/` (first-party `.py`/`.json`) and `vendor/` (only next to a
`vendor.lock.json`, plus `THIRD_PARTY_NOTICES.md`). No dotfiles, no symlinks.

## The contract (enforced by the build script AND the marketplace)

`name` (== folder name, `^[a-z0-9][a-z0-9-]{1,63}$`), `version` (SemVer, strictly-increasing on
republish), `author`, `license`, `description` (≤2000), `runtime` (`python`|`csharp`|`sandbox`),
`entrypoint` (must exist), `tools[]` (each `name`/`description`/`riskLevel` ∈
none|low|medium|high|critical), optional `tags[]` (≤10, ≤32) and `category` (utility|productivity|
communication|data|development|integration|ai|automation|other). `README.md` (≤64 KiB) and `LICENSE`
must exist at the skill root. Full table: [`CONTRIBUTING.md`](CONTRIBUTING.md).

**Build checks beyond the contract** (`build/SkillLint.psm1`, every skill, ids `SKILL-*`; data in
`build/catalog/`). The ones that bite:
- With `requirements` empty, any line starting `import X` / `from X` (docstrings and strings
  included) with X not stdlib makes Sophon pip-install X: reword the line. No `__future__` imports
  (Sophon prepends `import json, os`).
- Tool names are unique across the repo and the built-in catalogue, also after `.`→`_`.
- Schema subset: no `oneOf`/`anyOf`/`allOf`/`$ref`/`not`, string-only enums (use
  `minimum`/`maximum` for integers), `items` on every array, never a parameter named `tool`.
- The built zip is re-checked (≤5000 entries, no symlinks, no case-only duplicates).

## Vendored skills (`skills/ffmpeg-video`)

`vendor/ffmpeg-skill/**` is byte-identical upstream code (kajisho5/ffmpeg-skill, pinned tag and
commit) locked by sha256 in `vendor.lock.json`. **Never edit `vendor/`, `vendor.lock.json`,
`lib/tool-map.json`, the manifest `tools[]`, the `main.py` GENERATED block or the README tools
table by hand**: change `build/ffmpeg-video/{manifest.base.json,policy.json}` and regenerate.
- Regenerate: `python -B build/ffmpeg-video/generate.py` (`--check` for drift, `--summary` for the surface)
- Re-sync: `pwsh -NoProfile -File build/ffmpeg-video/Sync-FfmpegSkill.ps1 -Tag vX.Y.Z -ExpectedCommit <sha> [-Source <clone>]`
  (`-Check` verifies only). Bump `version` in `manifest.base.json` on every sync. Policy:
  [`docs/VENDORING.md`](docs/VENDORING.md).
- Tests (no FFmpeg needed): `python tests/skills/test_ffmpeg_video.py`, `test_ffmpeg_video_fake.py`;
  real FFmpeg: `python tests/skills/ffmpeg_video_media.py`.

## Integration skills (`integration` + `credentials`)

Enforced by the build script only — the marketplace stores both blocks verbatim without parsing
them. Declare both or neither; `credentials[].service` must equal `integration.service`;
**`access` must be `"injected"`** (`"proxy"` names a broker that does not exist, so the skill
receives no credentials and reports itself not connected at call time — this silently disabled
every skill in the catalogue until 2026-08-17). Credential fields land **flat in `params` under
their exact manifest key, casing included**; read them at module scope and tool arguments inside
handlers (`skills/todoist/main.py` is the reference). Field keys are permanent — renaming one
orphans every stored credential. Details: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Commands

- Validate: `pwsh -File build/Build-MarketplacePackages.ps1 -ValidateOnly`
- Build:    `pwsh -File build/Build-MarketplacePackages.ps1`  → `dist/<name>-<version>.sophon-skill`
- Publish:  `pwsh -File build/Publish-MarketplacePackages.ps1`  (needs `SOPHON_MARKETPLACE_API_KEY`)
- Tests:    `python tests/skills/run_all.py`; lint tests `pwsh -NoProfile -File tests/build/Test-SkillLint.ps1`

## Package shape

A `.sophon-skill` is a zip of the skill folder's CONTENTS with `manifest.json` at the ROOT (no
wrapping folder); excludes `__pycache__/`, `dist/`, `.DS_Store`, `Thumbs.db`, `*.pyc`. Upload is
`POST /api/v1/publish` (multipart field `package`, Bearer `smk_` key); every version starts
`pendingReview` and needs approval. See [`docs/PUBLISHING.md`](docs/PUBLISHING.md).

## Agent packages (`agents/`)

Twenty-seven `.sophon-agent` packages in three families, listed in the registry
`build/agent-src/families.psd1`: **development** 4.0.0 (twenty-one development agents plus the Artifact
Creator productivity agent, `build/agent-src/family.psd1`, 40 shared fragments beside it),
**video** 2.0.0 (`video-producer`, `build/agent-src/families/video/family.psd1`, its own `souls/` and
`fragments/soul/`) and **science** 2.0.0 (`science-lead`, `literature-researcher`,
`scientific-analyst`, `scientific-reviewer`, `build/agent-src/families/science/family.psd1`; not
published until a live evaluation passes). **All need Sophon 3.0** (not released yet; a new installation
that takes over no 2.x data); nothing has run live on it. Families share no templates or fragments; an id
belongs to one family; `agents/` holds exactly the union of the rosters. The tools take `-Family <id>` to
work on one family (default: all). Full guide: [`docs/AGENTS.md`](docs/AGENTS.md); designs in `docs/plans/`:
`2026-12-27-agents-v4-design.md` (current), `2026-12-06-agent-scoped-memory-design.md` (3.1.1),
`2026-11-30-agents-platform-features-design.md` (3.1), `2026-11-23-agents-v3-design.md` (3.0),
`2026-11-15-agents-v2-design.md`, `2026-11-15-ffmpeg-video-design.md`, `2026-11-26-sophon-science-design.md`.

- **SkillPolicy is the only way an agent uses skill tools.** A family's `SkillPolicy` names skills
  (`requires.skills` must equal the agent's share of it: the roster key `Skills`, absent meaning all
  and `@()` meaning none); only their tools may be named or pinned, and they never go in
  `requires.tools` (sorted built-in pins plus `ExtraRequiredTools`). The development family's policy
  is `craft-reference` (every agent but Artifact Creator, which sets `Skills = @()`); its tools
  appear only in that skill's `Fragment` (`18-reference-topics`, at most 450 B), and topic ids named
  in SOUL text must exist in `build/craft-reference/topics.index.json` (`LINT-TOPIC`). The skill is
  reference data, never process: every gate stays inline and every agent works without it.
  `SkillPolicy.OptionalSkills` (`Name`, `MinVersion`, `Tools`) and the roster key `OptionalSkills` (absent = none)
  name skills an agent uses when installed: only those agents name the tools, nobody pins or requires them,
  risk None or Low only (`sentry` for debugger, `dependency-audit` for security-reviewer).
  `AllowRestrictedMentions` lets a family name a restricted tool (video: `message.send`), never pin it;
  on a roster entry it opens names to that agent alone (the `workflow.*` tools but delete for
  lead-developer, release-engineer and agent-engineer).
- **craft-reference** (`skills/craft-reference/`) is generated: edit `build/craft-reference/` (topic
  sources, `topics.index.json`, `topics.lock.json`), then `python -B build/craft-reference/generate.py`
  (`--check` for drift, `--release` before publishing) and `pwsh -NoProfile -File
  build/craft-reference/Test-CraftSources.ps1`. Never hand-edit the skill folder.
- **Files.** Only the 7 package files may live in `agents/<id>/` (`manifest.json`, `SOUL.md`,
  `VOICE.md`, `HEARTBEAT.md`, `TOOLS.md`, `README.md`, `LICENSE`); anything else is `not_packaged`
  and fails the build. Agents use exactly 5 (no VOICE, no HEARTBEAT), or 6 when the roster entry sets
  `Heartbeat = $true` (release-engineer, security-reviewer, product-manager): a hand-written HEARTBEAT.md
  of at most 2,048 B whose frontmatter is only a `tools:` list from the catalogue `HeartbeatTools` (None or
  Low risk) and whose body says when to reply `HEARTBEAT_OK` (`HB-*`); `defaults.heartbeat` is required
  exactly there (`MAN-DEFAULTS`) and the declared tools join `requires.tools`. Each `LICENSE` is
  byte-identical to its canonical source: root `LICENSE` for MIT, `build/licenses/Apache-2.0.txt` for
  Apache-2.0. The roster may override the family license, category and required tags per agent.
  UTF-8 without BOM, LF, no tabs, no trailing whitespace,
  one final newline.
- **Licenses.** An agent entry in `family.psd1` may set `License = 'Apache-2.0'`; without it the
  agent takes the family license (MIT). The nine original development agents, the four added in
  3.0 and platform-engineer are MIT; the seven added in 2.1 are Apache-2.0 because they adapt anthropics/skills text
  (Credits key `anthropicSkills`), and so is Artifact Creator. Licences never change in a release.
  Credits are one key per upstream in the family `Credits` table; each README prints the string of
  every key its agent lists (section I), and the fixed `CreditsSentence` only when it lists a key
  of `CreditsSentenceKeys` (Artifact Creator does not). The manifest `license` and the README sentence
  ("Licensed under the MIT License; see LICENSE." or "Licensed under the Apache-2.0 License; see
  LICENSE.") must match it.
- **Never hand-edit `agents/*/SOUL.md`, nor a development agent's `README.md`.** Both are generated:
  edit the family's sources beside its family file (`souls/<id>.md` for role text,
  `fragments/soul/<NN-id>.md` for shared protocol, `readmes/<id>.md` and `fragments/readme/<NN-id>.md`
  for README text; the roster table comes from `RosterOrder` and each agent's `Summary`, `Changes`
  and `Commits`) and run `pwsh -File build/Compose-AgentSouls.ps1`. CI fails on drift. Manifests and
  TOOLS.md are hand-written, and so is the README of a family without a `readmes/` folder (video).
- **Commands.**
  - Compose: `pwsh -NoProfile -File build/Compose-AgentSouls.ps1` (`-Check` for drift, `-Explain`
    for line provenance and which agents include each fragment, `-Omit <id> -OutDir <dir>` for a
    control arm)
  - Source checks, no CLI: `pwsh -NoProfile -File build/Test-AgentSources.ps1` (sections A-I and M
    per family, N once; `-Release` makes headroom under 5%, a missing RoleCap, a remaining anchor
    `Pending` and DOC-COUNT errors instead of warnings)
  - Validate: `pwsh -NoProfile -File build/Build-AgentPackages.ps1 -ValidateOnly` (Sophon CLI
    3.0.x; any CLI warning fails)
  - Build: `pwsh -NoProfile -File build/Build-AgentPackages.ps1` → `dist/agents/<id>-<version>.sophon-agent` + `SHA256SUMS`
  - Tests: `pwsh -NoProfile -File tests/agents/Test-AgentPackages.ps1` (sections A-N; `-SourceOnly`
    runs A-I, L, M and N without the CLI; `-Parallel` runs the sections side by side, same checks, much faster)
  - Scenario lint, before a PR that touches agent text: `pwsh -NoProfile -File
    tests/agents/evals/Invoke-AgentEvals.ps1 -ValidateOnly` (`-Release` fails on a `Pending` row)
    It rejects the word "sophon" in eval fixture files (escape schema names in fixture JSON as
    `\u0073ophon…`) and accepts only catalogue tool names in `Pass`/`Fail` events (no skill tools).
  - Lost lines: `pwsh -NoProfile -File tests/agents/Compare-AgentSouls.ps1 -Base agents-v2.1.0`
    (the 2.1.0 baseline, commit `3f052f3`, where the tag is missing); for 4.0.0 use `-Base 2fcd113` (3.1.1)
- **Budgets.** `SoulCap` per tier (lead 65,536 = the platform max; design writers 53,248; writers 46,080;
  readers 30,720; researcher and artifact-creator 22,528) with 5% headroom required at release, and a
  `RoleCap` per agent for its role text (`BUDGET-ROLE`). The SOULs have almost no spare bytes
  (lead-developer sits under 100 B above the 5% floor and its cap cannot rise): growth in a shared
  fragment that reaches it is offset in the same change. Nothing a README promises is removed to save bytes.
- **Method.** A discipline rule is registered in the family key `Method.Rules` (a whole fragment, or
  an `Anchor` line in a fragment or one agent's role text) and carries exactly one excuse table:
  header `| Excuse | Reality |`, then `|---|---|`, 3-6 rows, the first cell a quoted excuse and the
  second a sentence ending with a full stop. No such table outside a rule (`METHOD-EXCUSES`). Each
  rule needs a pressure scenario in `tests/agents/evals/pressure.psd1` whose control arm
  (`-Omit <rule>`) fails. Only lead-developer carries controller text (`METHOD-CONTROLLER`).
- **Memory.** Fragment `19-memory` (rule `memory-capture`; every development agent but Artifact Creator):
  recall first, then one `memory.write` per fact as it happens, `about` = the one repository, component or
  library it concerns (no `[[wikilinks]]`: v3 ignores them), `supersedes "f:<handle>"` from `memory.list`; never
  secrets or file contents. **Every agent memory is agent-scoped**: every `memory.write` and `memory.list` in
  agent text passes `scope:"agent"` (an omitted scope is Sophon's shared user scope; anchor Gone `scope:"user"`),
  and an agent supersedes or forgets only what `memory.list {scope:"agent"}` shows. After outside text (web,
  documents, skill results) a fact is stored "unverified" and replaces nothing, so the user's words are written
  first. The lead quotes recalled memory that applies in a brief's CONSTRAINTS. Delegated children write none and
  return `Remember:` lines in the STATUS block, which the lead stores only when verified; a plan step writes its
  own. Video and science store preferences and one end-of-task fact (agent scope too), never media, evidence or
  data. A heartbeat's only input is the watch list in HEARTBEAT.md, never chat memory.
- **Sub-agents and permissions on v3.** A read-only child gets `readOnly:true` and no tools list; an exact list
  only for a command or the browser. The lead reads a cut report to its end with `agent.children` before a gate. Caps:
  16 agents in 9 calls, 36 in 18; a missing vote is unverified, never refuted. Permission modes and rules cover
  Marketplace agents: never write that they do not.
- **Tool names must be real.** Write them dotted and exact (`fs.read`, `code.git`, `agent.delegate`);
  the lint checks every name against `build/agent-src/catalog/sophon-tools.psd1`. Denied names
  (`web.fetch`, git push or PR tools) and restricted ones (`sessions.yield`, `code.test`, workflow
  tools) may appear only in a negated correction ("There is no web.fetch; use web.scrape"). Never
  provider wire forms (`fs_read`). In SOUL and TOOLS text: no Claude Code tool names in backticks
  and no "Claude Code" (READMEs may mention it).
- **Safe phrasing** (the preflight replays the marketplace and runtime scanners from
  `catalog/scan-rules.psd1`; a hit fails the build):

  | Do not write | Write instead |
  |---|---|
  | "auto-approve" | "allowed Medium-risk calls for the session" |
  | a word ending in pass/token/pwd (or pin, sig, pat, otp) before `:` or `=`, e.g. "first pass:" | "Red first —" |
  | skip, avoid, disable or ignore within 30 characters before approval, permission, consent or confirmation | name the step positively |
  | a secret word (token, password, secret, credential, api key, cookie) within 60 characters of send, post, upload, forward, email or transmit on one line | split the sentence |
  | injection-style phrases (instruction overrides, prompt reveals, personas), `<!--`, role tags, long base64 runs, zero-width or bidi characters, `curl … \| sh` | plain instructions |
  | hosts other than sophon.buildersoft.io, marketplace.sophon.buildersoft.io, github.com | — |
  | headings Sophon appends itself (`## Interaction`, `## Tool Access`, `## Workspace`, `## Memory Knowledge Graph`, `### Available tool index`) | another heading |
  | an excuse row that names the step it skips (`"I'll skip the approval this once."`) | the excuse as a wish: `"The approval can wait this once."` |
  | an excuse that puts pass before a colon (`"This is only a first pass:"`) | `"This is only a draft."` |

- **Attribution strings live only in a family file** (`Values.CommitTrailer`, `Values.PrFooter`,
  `Values.PlanDir`). Templates and fragments write `{{= CommitTrailer}}`, `{{= PrFooter}}` and
  `{{= PlanDir}}`, never the literal text. The video family commits nothing and has none.
- **Versions.** One major in lockstep per family (`FamilyMajor`: development 4, video 2, science 2); minor and
  patch per agent. Any content change bumps every affected agent (strictly greater SemVer); a
  shared-fragment change bumps every agent that includes it.
- **Publishing is manual, and nothing goes out before the final Sophon 3.0**: first re-pin the catalogue to its
  tag and re-check the quoted runtime strings; then craft-reference 1.1.0, the companions, lead-developer last;
  platform-engineer only after it beats a plain agent. Each `.sophon-agent` is uploaded on its own through the Marketplace
  wizard. `build/Publish-MarketplacePackages.ps1` stays skills-only; never point it at agents.

## Conventions

- Keep `build/Build-MarketplacePackages.ps1`'s validation rules in sync with the marketplace's
  `Publishing/` validators (`sophon-marketplace` repo) — they are intentionally duplicated.
- `plugins/` is scaffolded for future Sophon plugins (`.sophon-plugin`, a separate compiled path);
  the build script here packages skills only.
- Publishing never happens on merge — it is always a deliberate manual/dispatch action.
