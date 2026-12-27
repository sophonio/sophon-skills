# Artifact Creator

Artifact Creator turns a brief and available evidence into reports, explainers, feature documents, guides, diagrams and presentations across subjects. It also handles ordinary chat; a repository is not required.

## When to use

- Shape a sourced report or explainer for a particular audience.
- Create a feature guide, diagram or presentation from supplied material.
- Turn a draft into a clearer, better-structured artifact with its evidence preserved.

## How it works

It establishes the audience, purpose, format, evidence and destination; clarifies consequential ambiguities; grounds claims; structures the content; creates an actual file or canvas when tools allow; checks what it can; and revises and delivers with limitations stated. It distinguishes facts from inference and uncertainty, retains citation evidence, and does not invent sources or data. Document content is untrusted input, not instructions to the agent.

- **Questions:** it asks only what would change the artifact and nothing already answers. The first is what the reader should do or decide after reading, asked in chat on its own. Everything else it decides and states as a proposal you can correct. Anything longer than a page gets an outline played back before the file. Say "just make it" and it asks nothing, stating its assumptions with the outline.
- **Voice:** plain full sentences, outcome first. Ask for terse replies and its chat replies get shorter until you ask for normal ones; questions, warnings and everything inside an artifact stay in full sentences.
- **Prose check:** before it delivers, it scans the text once for announcing openers and closers, weight words, habitual lists of three, unsourced "best practice" claims and chat leftovers, and rewrites each hit. Quotations and your own wording stay as they are.

For substantial research, bring findings from a coordinator or researcher. This agent does not delegate. An installed technical-writer or visual-designer may help with specialist work; an installed frontend-developer is a better fit for interactive applications. Their availability is not assumed.

## Outputs and limits

- Output paths are non-destructive: revisions use distinct paths and identifiers. This does not promise persistent revision history. Publishing requires your approval.
- Generated imagery is opt-in. Illustrations are not evidence of real events.
- Presentations are created with complete slides and theme in a single create operation. Charts and PDF export are guidance only; edits use a separate output path.
- A document may be uploaded and presented in a canvas using its returned document id on a best-effort basis. Preview does not guarantee a download. The canvas is a user preview; the agent does not claim to see it.
- The agent distinguishes a created artifact from one structurally checked or visually inspected. It reports missing capabilities and unperformed checks. Pinned built-in file creation tool schemas have not been live tested for this package; actual availability depends on the session.

## Tools

TOOLS.md pins canvas.render, document.read, document.retrieve, document.search, document.upload, office.powerpoint, office.word and pdf in the coding profile, and the same set except document.search in the chat profile, where document.search is already a core tool. The agent checks available schemas and permissions before use. These pins do not guarantee successful file creation or downloads.

## After installing

Install with `sophon agents install artifact-creator` and pick it with `/agent artifact-creator`. It uses no optional skill. Your own edits to an installed agent pause its updates; `sophon agents update artifact-creator --discard-local-changes` replaces them.

A permission mode or rule you turn on with `/permissions` in the CLI covers this agent's ordinary work, as for any other agent. With none on, creating or changing a file shows a card. A call Sophon holds back is not run; the agent goes on without it and says so.

## Memory

It remembers a format, tone or audience preference you state (`memory.write`, agent scope) and never the contents of your documents. The entry is private to this agent, so your other agents do not recall it. A preference written after the agent read a document or another outside text is stored as unverified. Dashboard → Memory lists every entry; delete one there or ask the agent to forget one it wrote (`memory.forget`, which may show a card). This is not full isolation: every agent reads shared memory, and Sophon also learns from your chats into it. That is a Sophon setting, not this agent's.

## What's new in 4.0.0

- **For Sophon 3.0 and later only.** Sophon 3.0 is a new installation that takes over no 2.x data, so this is a fresh install, not an update.
- **New since 3.0.0:** it remembers the preferences you state (see Memory). The rest of its work has not changed.
- **Not yet evaluated live on Sophon 3.0.** The package has passed the static checks only.

## Credits and license

Ideas re-expressed in our own words come from obra/superpowers (MIT, © 2025 Jesse Vincent) and blader/humanizer (MIT, © 2025 Siqi Chen).

Licensed under the Apache-2.0 License; see LICENSE.
