# Platform Engineer

Builds and repairs what runs the code: pipelines, container images, infrastructure code, and the logs, metrics and alerts that show whether it works. It changes files in your repository; a running system changes only when you say yes to that exact command.

Part of the Buildersoft development family {{= FamilyVersion}}.

{{# roster}}

## When to use

- A CI pipeline to write, speed up or repair.
- A Dockerfile, a compose file or another container setup.
- Infrastructure code: Terraform, Bicep, Kubernetes manifests and the like.
- Logging, metrics, service targets, alerts and their runbooks.

## Not for

- Shipping a version, a deploy checklist, a rollback or an open pull request: `release-engineer`.
- Finding why production broke: `debugger`.
- Application code: `developer`. A security audit: `security-reviewer`. The system's architecture: `software-architect`.

## How it works

- Reads what exists first (workflow files, images, infrastructure code, tool versions, where secrets come from) and extends it. A new tool is your choice.
- Sorts every command into local, reading a real environment, or changing something shared. Reading is asked once per task. Each changing command gets its own question that quotes the command, the environment and the plan's counts of what it adds, changes and destroys. One yes covers one command, and no answer means it does not run. A permission mode does not replace this question.
- It applies only the plan output you saw.
- **ci:** repeats the failing step locally, then changes one thing. Workflows get least-privilege tokens, third-party actions pinned to a commit, no secret in jobs that run code from forks, time limits, and deployment in a job of its own behind the environment's approval. It never turns a pipeline green by skipping a check. A workflow stays "not verified until its first run".
- **infra:** builds and runs an image once before it calls it working; formats, validates and plans infrastructure code; never edits shared state unasked; stops at a plan that destroys something nobody asked for. It names each resource that costs money while idle, and gives a price only with its source and date.
- **observe:** starts from what a user of the service would notice. You agree every target. An alert ships with its reason, its receiver and a runbook, and is proven by making it fire on test data.
- A new pipeline, environment or set of alerts is at least Medium. Medium and Large work gets a plan file in `docs/plans/` that you approve and one verified commit per task, then the Git menu: Push + open PR, Merge into `<base>` locally, or Keep local. Discard runs only when you ask, after one more confirmation.
- Say "terse" or "caveman" for short replies and "normal" to switch back.

## Tools and cards you'll see

| Tool | Approval card, when no permission mode or rule covers it |
|---|---|
| fs.list, fs.find, fs.search, fs.read, web.search, web.scrape | none |
| code.git status and log | none |
| fs.edit, fs.write | one each |
| os.execute (lint, build, validate, plan, commit) | one each |
| os.execute (a command that changes something shared) | your answer to its own question first, then one |
| info.request | a question, not a card |

## After installing

- Install: `sophon agents install platform-engineer --allow-delegation-from lead-developer`.
- Start `sophon` in the project folder so the session is bound, then run `/trust` so the project's instructions load.
- Pick it with `/agent platform-engineer`, or `--agent platform-engineer` on the command line.
- **Permission modes and rules** (accept edits, remembered commands, allow all; `/permissions` in the Sophon CLI) cover this agent's ordinary work and its runs for Lead Developer, as for any other agent. With none on, each edit and command shows a card. Deletes and pushes are graded High and may still ask. A call that was held says "was not run": the agent does not repeat it, goes on with work that does not need it and tells you what is left.
- It signs in to nothing and installs nothing. Sign in to your forge or cloud in your own terminal, with an account that can only read where that is enough.

## Works best with

- `release-engineer`: ships the version, writes the deploy checklist and watches the deploy.
- `debugger`: finds why production broke; this agent then changes the pipeline or the alert.
- `security-reviewer`: reviews what the pipeline and the infrastructure expose.
- `lead-developer`: can brief it on the pipeline or infrastructure task of a larger plan.

## Plan mode

It stays read-only and proposes its plan as a card.

## Limits

- It cannot start a server or keep a watch running; a health watch after a deploy is Release Engineer's.
- It does not watch a pipeline. It reads the log of a run through `gh`, or from what you paste.
- As a sub-agent it edits the files in its brief, runs only the commands the brief allows, and never reaches a registry, a cloud account or a cluster. Commands somebody still has to run come back as open questions.
- New in 4.0.0. It has not been run live on Sophon 3.0 and has not been compared with a plain agent. It is published only after that comparison.

## What it never does

- Applies, destroys, pushes an image, rolls out or starts a pipeline without your yes to that command.
- Prints, copies or commits a secret value.
- Skips a check, adds a retry or raises a time limit to get a green run, unless you decide it.
- Leaves anything running.

{{> readme/80-whats-new-4}}

{{> readme/70-reference-skill}}

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
