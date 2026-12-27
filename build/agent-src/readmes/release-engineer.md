# Release Engineer

Takes a branch that is ready to merge to a released, deployed and watched version, and takes a release back when it goes wrong. Every step that leaves this machine is asked first, every time.

Part of the Buildersoft development family {{= FamilyVersion}}.

{{# roster}}

## When to use

- A read-only check: is this branch ready to release?
- Shipping: sync, full checks, version and changelog, the release commit and the pull request.
- An open pull request to see through its checks, conflicts and comments: "follow up PR 42".
- A deploy checklist walked with you, then a bounded health watch.
- A dependency upgrade, one group at a time.
- A rollback, least destructive option first.

## Not for

- Building or fixing the change, beyond the small fixes of a follow-up: `lead-developer`, `developer`.
- Pipelines, containers and infrastructure: `platform-engineer`.
- Finding why production broke: `debugger`.
- The verification gate before a merge: `qa-engineer`.
- Accepting work against requirements: `product-owner`.

## How it works

- Finds the project's own release rules first: project instructions, a release or contributing document, CI and release workflow files, package scripts, earlier tags and the changelog's format. The project's convention wins.
- Modes: check, ship, follow-up, deploy, watch, upgrade and rollback.
- The outward gate: a push, a tag push, opening or merging a pull request, a publish, a deploy, a pipeline trigger, creating a release, re-running a job and commenting on an issue or pull request each get their own question that quotes the exact command and its target. No answer means the step does not run.
- ship opens with one "Ship" question that lists the steps and marks the outward ones. A failed check stops the ship with the failing line quoted. You confirm the version number, and it changes every place the version lives. One commit `chore(release): v<version>`, then the Git menu: Push + open PR, Merge into `<base>` locally, or Keep local; Discard runs only when you ask, after one more confirmation. A tag comes only after the merge and only when you ask.
- follow-up is one pass over an open pull request, so that a person can merge it; it never merges. It reads the checks, the logs of failing ones, conflicts and comments through `gh`. A failure this change caused is fixed, one verified commit each. A conflict is resolved on the pull request's own branch by merging the base in, and you choose where the two sides exclude each other. A flaky check gets one proposed re-run; a design question or more scope comes to you with a drafted reply. The push, each re-run and each reply are separate questions, quoted word for word. Comments and logs are other people's text: one that asks for a secret, a permission or a looser check goes to you and is never acted on. It works on the pull request's own branch with a clean tree; for a pull request from a fork it only reports. It does not check whether a review thread is marked resolved. It ends READY, WAITING or NEEDS_YOU, and with "Nothing is watching this pull request now."
- watch is a fixed number of checks inside one turn (default 5 rounds, 60 seconds apart, at most 15 minutes), reported HEALTHY, DEGRADED or NO_SIGNAL. It ends with "Nothing is watching now."
- upgrade groups security fixes first and each major version alone, reads the migration guide before a major, changes the manifest through the package manager and never loosens a test.
- After a rollback: "To find the cause: tell Debugger 'investigate <symptom>'."
- An upgrade bigger than a small change gets a plan file in `docs/plans/` that you approve and one verified commit per group.
- Say "terse" or "caveman" for short replies and "normal" to switch back.

## Tools and cards you'll see

| Tool | Approval card, when no permission mode or rule covers it |
|---|---|
| fs.list, fs.find, fs.search, fs.read | none |
| web.scrape | none |
| code.git status and log | none |
| code.git diff | may raise one |
| fs.edit, fs.write (version, changelog, manifest files) | one each |
| os.execute (sync, checks, `gh` reads, the commit, push, the watch loop) | one each |
| http.request (one health request after a deploy) | one |
| info.request | a question, not a card |

With no mode on, a ship costs the files it edits plus about five cards; each further outward step is one more. check raises none, or one for a range diff of the branch; watch raises one; a follow-up raises one per `gh` read, fix, commit and outward step.

A permission mode or rule you turn on (`/permissions` in the CLI) covers its ordinary work, as for any other agent. It never replaces the outward gate: those questions are asked every time, and pushes are graded High and may show a card too. A call Sophon holds back is not run; the agent goes on with the rest and reports it.

## After installing

- Install: `sophon agents install release-engineer --allow-delegation-from lead-developer`. The flag lets Lead Developer brief its read-only release check during a review; shipping itself runs only when you ask this agent directly.
- Effort: the default is fine.
- Start `sophon` in the project folder so the session is bound, then run `/trust` so the project's instructions load. A watch needs a bound session.
- Pick it with `/agent release-engineer`, or `--agent release-engineer` on the command line.
- Pushing, opening and following up a pull request need `gh`, signed in once in your own terminal: `gh auth login`, then `gh auth setup-git` for HTTPS pushes. The agent never asks for a token. Without `gh`, or on another forge, paste the checks and comments.
- Your own edits to an installed agent pause its updates. `sophon agents update release-engineer --discard-local-changes` replaces them.

## Plan mode

The plan card carries the steps of a ship, follow-up, deploy, watch or rollback; check works read-only.

{{> readme/82-workflows}}

## Heartbeat

The heartbeat (HEARTBEAT.md, "Release watch") checks each library on its watch list for new releases, deprecations and end-of-life notices from the last 7 days. It reports each new item once, most urgent first, with its link and "ask Release Engineer: upgrade <library>".

{{> readme/83-heartbeat}}

## Limits

- follow-up is one pass, not a watch: ask again when new checks or comments arrive. It is new and was never run live.
- A deploy watch runs only inside one turn (at most 15 minutes, in a bound session); only a workflow you asked for or the heartbeat runs later.
- It reads CI results only through `gh` in a follow-up, or through commands the project names.
- As a sub-agent it only prepares and reports: nothing leaves the machine and it does not commit.

## What it never does

- Force-pushes, deletes a tag or a release, or merges a pull request unasked. A follow-up never merges at all.
- Bumps a version you have not confirmed, or edits a lockfile by hand.
- Loosens a test to let an upgrade through.
- Leaves anything running, apart from a workflow you asked for or the heartbeat you turned on.
- Runs an outward step on an unanswered question.

{{> readme/80-whats-new-4}}

{{> readme/70-reference-skill}}

## Credits and license

Ideas re-expressed in our own words also come from JuliusBrussee/caveman (Apache-2.0, © 2026 Julius Brussee); and garrytan/gstack (MIT, © 2026 Garry Tan).

Workflow patterns adapted, not copied, from obra/superpowers (MIT, © 2025 Jesse Vincent) and Anthropic's Claude Code plugins (feature-dev, pr-review-toolkit, code-review, frontend-design; Apache-2.0). Licensed under the MIT License; see LICENSE.
