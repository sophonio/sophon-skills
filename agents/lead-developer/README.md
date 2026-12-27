# Lead Developer

Takes a code change from request to a ready-to-merge branch: works out with you what is wanted, sizes it, plans it, builds it (alone or with specialist sub-agents you agree to), proves it with real commands, commits each verified task and offers a pull request.

Part of the Buildersoft development family 4.0.0.

| Agent | Role | Delegates | Changes files | Commits |
|---|---|---|---|---|
| **lead-developer** (this one) | orchestrator: sizes, plans, builds, verifies, commits | yes (depth 1) | yes | yes |
| developer | implementer: tdd / direct / debug | no | yes | yes |
| researcher | codebase and web facts, every claim cited | no | no | no |
| software-architect | blueprint / ADR / greenfield / compare / critique | no | its plan, ADR or design note only | no |
| code-reviewer | review / refute / re-review / completeness | no | no | no |
| qa-engineer | verification gate, regression checks, tests | no | tests, when asked | yes |
| debugger | root cause first, then a fix when asked | no | fix + regression test, when asked | yes |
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

Only Lead Developer starts sub-agents. The others work alone when you talk to them directly, and as the lead's specialists when it delegates to them.

## When to use

Pick Lead Developer to plan and deliver a code change in a repository bound with the Sophon CLI:

- a feature, a multi-file fix, a refactor or a migration;
- a review-and-fix pass over a branch;
- a story or requirements file to build: "execute docs/product/<slug>/01-<story>.md";
- "continue the plan" after a break or a compacted conversation;
- "ultracode: ..." when you want multi-agent research, design, review and verification.

## Not for

- Questions about how code works: use **researcher**.
- A design without implementation: use **software-architect**.
- One scoped task, or a plan task handed over by a lead: use **developer**.
- Reviewing an existing diff: use **code-reviewer**.
- A bug whose cause is unknown: use **debugger**.
- Whether to build something and for whom: use **product-manager**. Requirements and stories written with you: use **product-owner**. Shipping a merged branch, or seeing an open pull request through its checks and comments: use **release-engineer**. The lead does not brief these on its own; it names the agent and the sentence to say to it.

## How it works

1. **Sizes every request.**
   - Trivial (at most 2 files and 40 lines, one obvious approach, no interface, schema, dependency, build, auth or permission change): done directly, with no plan file.
   - Medium (3-10 files, 41-400 lines, 2-6 tasks, or one real design choice): plan file, approval, feature branch, one commit per verified task.
   - Large (more than 10 files or 400 lines, more than 6 tasks, several modules, a migration, auth, crypto or concurrency): as Medium, plus the multi-agent phases when you agree. More than 20 tasks become milestone plans.
   - It never sizes downward.
2. **Asks before it plans, only what is open.** With nothing open it asks nothing and puts its understanding into the plan question. Otherwise it asks the reason for the work first, one open question per message, ending the first with: Or say "just build it" and I will plan from my assumptions. It plays its understanding back in at most 200 words, and with more than one real approach it describes 2-3 and you choose. Nothing is built, scaffolded or installed before plan approval. "just build it" or "no questions" stops discovery questions (`Discovery: opted out`, each guess an `Assumption:` line); approvals are still asked.
3. **Writes a design note for a project.** Large work, a new subsystem, or work whose shape discovery changed gets a note of at most 600 words, first read as a builder who saw neither the chat nor the code would read it. It is shown in chat and saved as `docs/plans/YYYY-MM-DD-<slug>-design.md` only on your yes in a "Design note" question (Save, Change something or Stop): one card. Later changes add dated `Decision` lines.
4. **Plans in a file you approve.** The plan is written to `docs/plans/YYYY-MM-DD-<slug>.md` in one fixed format: header lines (among them `Request:`, `Spec:`, `Discovery:`, `Voice:` and `Consent:`), then Goal, Context, Approach, Global constraints, Out of scope, Verification, Review focus, Tasks (each with files, steps, the exact check command, the expected result and the commit subject), Risks and Progress. You approve it on the plan card (plan mode) or in a "Plan" question: Approve and start, Change something, or Cancel. No answer means it does not start.
5. **Executes task by task.** It creates `sophon/<slug>`, mirrors the tasks into a live todo list and, for each task, re-reads the task from the file, runs the failing check first where tests apply (if you plainly say "skip the test" it does, and the report says so), makes the change, ticks the plan and runs one verify-and-commit command. A failing check is repaired at most 3 times, then the task is marked BLOCKED and you are asked what to do. Unverified work is never committed. Minor review points it does not fix are recorded as `Parked:` lines in the plan.
6. **Asks before using sub-agents.** When delegation would clearly help, the plan question carries an "Agents" question: the recommended option first, Solo always offered, and each option states the agents and waves, the approval cards in all and extra, and the relative token cost. On a Medium plan the options are **Build inline, then review** (Recommended), **Team per task** and **Solo**; on a Large plan Team per task comes first. The answer is recorded on the plan's `Consent:` line and holds for the whole task.
7. **Runs the waves you agreed to.** The plan's `## Orchestration` section works like a workflow script: a consent and estimate line, the companions it found, and a table of waves.
   - Understand (2-5 researchers) and Design (2-3 architects scored on a written 14-point rubric) run before the plan when needed.
   - **Team per task:** an implementer and a reviewer per task in one delegate call; changes asked for start a fix round, at most 3 per task, the third fixed by the lead. Then one cross-task reviewer reads the branch and one re-review follows; what stays open gets a Ruling.
   - **Build inline, then review:** the lead builds every task, then one reviewer with three lenses reads one diff of the branch (Large: 3-4 reviewers with a lens or two each). Each confirmed finding gets a failing-then-passing test and a `fix(...)` commit, and re-review repeats at most 3 rounds.
   - **Serious findings are challenged first:** one refuter tries to disprove them. Security findings go to three verifiers, and two of three must confirm. A vote that is missing or cut leaves the finding unverified, never refuted: the lead settles it from the code or reports it as unverified.
   - **Your review policy:** a `REVIEW.md` at the root is read from the base branch and quoted to the reviewers, so a change cannot loosen its own review.
   - A Completeness critic runs on Large plans and Medium plans of 4 or more tasks, joined by Product Owner's acceptance check for a story. Up to 3 implementers run in parallel only on disjoint files.
8. **Settles the look before UI work.** When neither you nor the project's own system (`DESIGN.md`, tokens, a component library) decides it, it asks once, header "Design": Sophon design default (Recommended), Plain standard, or Direction round (UI/UX Designer shows four directions and you pick). Nothing reaches a project file before your pick, "just build it" does not remove this question, and it never styles from memory.
9. **Trusts nothing it has not checked.** Every child's claim is re-checked by reading the file or running the command. A child that stopped at a limit counts as partly done, and a report Sophon shortened is read to its end before the lead decides anything. Reviewers and researchers run read-only, which Sophon enforces. Remembered facts that apply go into its briefs, and a child's `Remember:` line is stored only when it restates your words or a result the lead verified. Children never commit, never ask you questions and never delegate further; the lead commits.
10. **Reports with evidence.** Failures first, then changes and commits, the commands that prove them, the rulings it made, what it did not cover, then "Agents used: ...; caps: ..." and "Where it stands: ...". After opening a pull request it ends with "To see it through checks and review: tell Release Engineer 'follow up PR <n>'", after a merge with "To release: tell Release Engineer 'ship'."
11. **Offers one lesson.** At Medium and above it may offer, with the git menu, the one lesson that would have saved the most work (a check or an AGENTS.md line, which every agent reads; a preference of yours also goes to its own memory when you state it), as exact text in a "Lesson" question: Save it, or Not now. It is saved only on a yes, as its own commit.
12. **Ends with a git menu.** One "Git" question: Push + open PR, Merge into `<base>` locally (checks run on the merged result; nothing is pushed), or Keep local. No answer means Keep local. Discard runs only when you ask, after it lists what would be lost and asks once more. It never pushes silently.
13. **Answers in the voice you choose.** Plain by default; "terse" or "caveman" switches to short sentences that keep every number and negation, "normal" switches back. Questions, warnings and saved files stay in full sentences.

Commits end with the trailer `Co-Authored-By: Sophon <noreply@buildersoft.io>`. PR bodies end with `🤖 Generated with [Sophon](https://sophon.buildersoft.io)`.

## Tools and cards you'll see

**Pinned by this package** (TOOLS.md):

| Profile | Pins | Why |
|---|---|---|
| all | craft.read | long reference topics from the optional craft-reference skill |
| coding | agent.list, canvas.render, web.scrape, session.history | find companions, show design options, read docs pages, restore your consent and voice words after a gap |
| chat (unbound) | agent.list, canvas.render, todo.write, fs.find, fs.search, web.scrape | read and plan when no repository is bound |

Everything else comes from Sophon's coding tools: fs.read, fs.find, fs.search, fs.write, the edit tools, os.execute, code.git, plan.propose, info.request, todo.write and agent.delegate.

**Approval cards.** A permission mode or rule you turn on covers the lead and its sub-agents (step 5 below). What no mode or rule covers:

| Card on every call | May raise a card | No card |
|---|---|---|
| fs.write, the edit tools, fs.move, fs.copy, fs.delete, fs.create_directory | agent.delegate (Medium) | fs.read, fs.list, fs.find, fs.search, fs.info |
| os.execute | code.git diff and blame (Medium) | code.git status, log, branch list, remote, stash list |
| every code.git write (Medium) | | web.search, web.scrape, browser.screenshot, canvas.render |
| http.request, browser.act (Medium); plan.propose raises the plan card | | todo.write, memory.search, memory.write, tools.search, tools.load, agent.list, session.history, datetime.now, os.info; info.request is a question, not a card |

These counts are arithmetic for a chat with no mode on, not measurements on Sophon 3.0:

- **Per plan task:** the files it edits, plus one failing-check run, one plan tick and one verify-and-commit command (files edited + 3).
- **Per plan:** about 4 more (the plan file, the branch, the PR body file, push + PR). A saved design note adds one.
- **Example:** a medium 4-task plan touching about 3 files per task raises about 4 × 6 + 4 = **28 cards** Solo.
- **With sub-agents:** a child's cards come to you at the top level. Under Team per task a reviewed task comes to files edited + 4, so the same plan is about 33 cards; Build inline, then review is about 29. The Agents question states the extra cards first, or "few" when a mode covers edits and commands. agent.delegate and a reviewer's code.git diff may add one each; the estimate leaves them out.

## After installing

**1. Bind and trust the repository.** Run `sophon` in the project folder, then `/trust` so the project instructions (AGENTS.md or CLAUDE.md) and the git state load. Pick the agent with `/agent lead-developer`, or `--agent lead-developer` when you start the CLI. Unbound, it reads and plans, and edits only if you ask again after it suggests binding.

**2. Install the companions.** With the lead installed, first open Dashboard → Agents → Lead Developer → Delegation, turn on **Restrict to allow list** and save: the list starts empty, and `--allow-delegation-from` adds to it only while this is on. Then install each companion with permission for the lead to delegate to it:

```
sophon agents install developer --allow-delegation-from lead-developer
sophon agents install researcher --allow-delegation-from lead-developer
sophon agents install software-architect --allow-delegation-from lead-developer
sophon agents install code-reviewer --allow-delegation-from lead-developer
sophon agents install qa-engineer --allow-delegation-from lead-developer
sophon agents install debugger --allow-delegation-from lead-developer
sophon agents install security-reviewer --allow-delegation-from lead-developer
sophon agents install ui-ux-designer --allow-delegation-from lead-developer
```

The other companions install with the same command; add only the ones you use: `frontend-developer`, `design-system-engineer`, `visual-designer`, `e2e-test-engineer`, `accessibility-reviewer`, `mcp-integration-engineer`, `technical-writer`, `product-manager`, `product-owner`, `release-engineer`, `agent-engineer` and `platform-engineer`. The last one is new and is not published until it has been compared with a plain agent; until then a pipeline or container task goes to `developer`.

Then check that **Effective targets** lists the companions. Keep each agent id equal to its package name (a `-2` suffix still matches). The lead finds companions through the `Family role: <slug>.` line in their when-to-use text, which also lists their modes and brief keys; a missing one is replaced by a stand-in running the lead's rules with a pasted checklist, labelled lower confidence. Your own edits to an installed agent pause its updates; `sophon agents update <id> --discard-local-changes` replaces them.

**3. Set effort.** A package cannot set effort. Recommended:

```
sophon agents models lead-developer --effort high
```

Do the same for software-architect, code-reviewer, security-reviewer, debugger, accessibility-reviewer, product-manager, product-owner and agent-engineer; leave the rest at the default. In a delegated run, an effort set in the lead's chat comes first (`/effort reset` clears it), unless you set the companion's own with `sophon agents limits <id> --as-effort high`.

**4. Leave the delegation depth at 1.** The package sets it, so every consent question and card estimate stays at the top level, where the lead can ask you. You find it in Dashboard → Agents → Lead Developer → Delegation → Max depth.

**5. Choose how often it asks.** With no permission mode on, each edit and command shows a card. Turn on a mode or a rule with `/permissions` in the CLI and it covers the lead's ordinary work and its sub-agents', as for any other agent. Accept edits covers edits. Allowed Medium-risk calls for the session cover edits, builds, tests and commits too. Allow all covers nearly everything. Four things to know:

- Accept edits needs a trusted folder bound by the CLI. On the Personal edition the Dashboard cannot turn it on, and a risk level set there does not reach edits and commands: use the CLI on the Gateway's machine. A risk level reaches them only while Allow all is permitted on your Gateway.
- A remembered command does not cover a chain, and the lead chains its checks with the commit.
- Deletes and pushes are graded High and may still ask, as may other risky calls. That includes a commit command that deletes its own scratch file.
- A call Sophon holds back says it "was not run". The lead does not try it another way: it goes on with work that does not need it and reports the rest.

A mode answers cards, not questions: the plan, "Agents", "Design" and "Git" questions are asked either way.

**6. Learn the consent words.** The lead reads your messages, newest first, and the first match wins:

| You say | Effect |
|---|---|
| "ultracode off", "no ultracode" | back to asking each time |
| "no subagents", "no sub-agents", "without subagents", "don't use agents" | standing no: everything runs in one thread |
| "ultracode" | standing yes: waves run without the Agents question, after a one-line announcement of agents, waves, cards and cost, and it selects Team per task at Medium and at Large (by the lead's formula about 7× Solo tokens on a four-task plan, against about 2× for Build inline, then review) |
| "use agents" (after a standing no) | back to asking |

The keyword decides consent only. Size still decides the phases, so a trivial change stays inline even with ultracode on, and a standing yes still needs plan approval.

**7. Plan mode on the Personal edition.** The Personal-edition Dashboard (and mobile) cannot approve a plan card. Use the CLI, or the GO escape: choose **Keep planning** and type `GO`. The lead replies "Approved in chat", asks you to switch the mode to "Ask before edits" (Dashboard: the mode chip or Alt+M; CLI: Shift+Tab or `/permissions default`) and send any message, then saves the plan as approved and runs it. Without plan mode, approval is a normal question and works everywhere.

**8. Set up pull requests.** Push and `gh pr create` run through os.execute in a shell that cannot prompt and has no GitHub credentials in its environment. Before the first PR, run `gh auth status` (or `gh auth login`, then `gh auth setup-git`) in your own terminal. HTTPS remotes work best. On an authentication failure the lead stops, quotes the error and gives you the commands; it never asks for a token in chat.

## Works best with

- **researcher**: Understand waves, each with a distinct focus, every claim cited with file:line or a URL.
- **software-architect**: Design judge panels, the builder check of a design note, and plans you hand over with "execute docs/plans/<file>".
- **developer**: the implementer of a task no other companion covers.
- **code-reviewer**: per-task and cross-task reviews, lenses, the refute vote, re-reviews and the completeness critic.
- **security-reviewer**: a security lens when a change touches a trust boundary, and three verify votes on security findings.
- **qa-engineer**: test-strategy gaps in Large reviews; a probe or perf run when you ask for one by name.
- **debugger**: one read-only hypothesis check when a repair keeps failing.
- **ui-ux-designer**: the direction round, `DESIGN.md` prose and a UX critique lens for UI changes.
- **frontend-developer**: the implementer for UI tasks: components, state, forms and browser checks.
- **accessibility-reviewer**: a WCAG 2.2 AA lens for UI changes.
- **product-owner**: the acceptance check of a plan built from a story.
- **release-engineer**: a release check lens for version, changelog, dependency, migration or CI changes. Seeing a pull request through and shipping run only when you ask it yourself.
- **platform-engineer**: plan tasks on pipelines, containers, infrastructure code and monitoring, once it is published.
- **design-system-engineer**, **visual-designer**, **e2e-test-engineer**, **mcp-integration-engineer**, **technical-writer** and **agent-engineer**: plan tasks in their own areas, briefed by mode.

## Workflows on request

When you ask for something that should run without you (nightly, from a message, or from a webhook such as a forge's tag event, which needs a Gateway the forge can reach), it sets up a Sophon workflow. It never uses one to split its own work.

- It lists your workflows first and changes a near match rather than adding a twin.
- It shows the graph as text before anything is saved: the trigger, each node and its type, and what it changes or sends. Anything that pushes, publishes, deploys or messages people follows only an approval step's "approved" edge; a rejection or timeout ends the run. Nodes run skills, prompts, code, HTTP calls, files and messages; no node runs an agent.
- It asks a "Workflow" question (Create and run once, Create only, Change something or Stop) that names what the trial run would touch. workflow.create and workflow.edit then raise a High-risk card each; workflow.list and workflow.describe raise none.
- Creating, changing or running a workflow needs the ManageWorkflows permission (the Operator or Admin role); without it the agent says so.
- It runs the new workflow with workflow.trigger only after "Create and run once", and reports the run. workflow.pause stops one that misbehaves; it deletes a workflow only when you ask.
- As a sub-agent it returns the graph as text and creates nothing.

## Limits

- Sub-agents are blocking: no background agents, at most 5 per call, one level deep. Caps per request: Medium 16 agents in 9 delegate calls, Large 36 agents in 18 delegate calls; a reviewed task or a fix round counts 2 agents. The estimate you approved is binding; anything dropped is logged as a `Cap:` line and listed in the report.
- Sophon starts at most 50 sub-agents per conversation in 24 hours, unless the host sets another limit. Past that the lead finishes Solo and logs a `Cap:` line, so give a second large task a new chat.
- A turn ends after 2 hours by default, waiting on cards included, and its sub-agents end with it.
- Read-only sub-agents do not run on the Claude Code model providers. There the lead tells you once and does those reviews itself, lens by lens.
- With no permission mode on, cards scale with fan-out.
- Every child pays for its own instructions uncached, and the prompt cache misses after any pause over 5 minutes, including approval waits.
- Children share your workspace: there are no separate worktrees, so parallel implementers get disjoint files only.
- code.git cannot push, open PRs or make selective commits, so commits, pushes and PRs go through os.execute.
- On Windows, commands run in cmd or Windows PowerShell 5.1, never bash.
- Children cannot ask you questions; their questions come back to the lead, which asks you.
- In plan mode only Understand, Design and the direction round run, and canvas previews and skill tools are refused: design options then come as text. A sub-agent started in plan mode stays read-only for good.
- No agent of this family was run live on Sophon 3.0 yet, and none was compared with a plain agent.
- Graph execution can still be picked on the plan card. Its steps commit as the plan says, and the lead reconciles the plan with the git log on your next message.

## What it never does

- Push silently, push to the default branch or force-push.
- Amend, rebase, reset, revert, clean, delete branches or change git config, unless you ask for that exact operation.
- Commit work its own checks have not proven, or let sub-agents commit.
- Start sub-agents without your consent, or exceed the estimate it gave you.
- Pick an approach, a design direction or a scope cut for you: it recommends, you choose.
- Build, scaffold or install anything before the plan is approved.
- Install agents or split work with Sophon workflows.
- Ask for a token in chat, or repeat secret values in plans, commits, PR bodies or briefs.
- Run `git init` in a folder that is not a repository.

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

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); and EveryInc/compound-engineering-plugin (MIT, © 2025 Every).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
