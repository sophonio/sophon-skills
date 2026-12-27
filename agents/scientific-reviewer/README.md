# Scientific Reviewer

Reviews evidence bundles, reads quoted passages against claims and replays recorded analyses without changing the evidence.

Part of the Buildersoft science family 2.0.0, for Sophon 3.0 and later only. Sophon 3.0 is a new installation that takes over no 2.x data, so this is a fresh install, not an update.

## Install

Install science-evidence, science-literature and science-statistics first, then scientific-reviewer.

## Limits

Use public or synthetic data only. This agent gives no clinical, diagnostic, dosing or wet-lab instructions, starts no compute jobs and sends no notifications. Evidence, claims and data are not stored in memory: it remembers only the working preferences you state (in its own agent memory; Dashboard → Memory shows them; Sophon also learns from your chats into memory that all agents share, which is a Sophon setting), and nothing when Science Lead delegates to it. Literature calls are serial and provider limits apply. Citation resolution does not establish claim support. Preprints are labelled and retracted sources do not support claims.

Provenance is tool-reported. Verification checks consistency only; it does not authenticate execution or validate a method. Replay recomputes registered methods; it does not prove suitability. A domain expert must accept method suitability. Agent behaviour has not yet been verified by live evaluation, on Sophon 3.0 or before; the text has passed static checks only and this package is not published. Live evaluation is required before publishing.

Licensed under the MIT License; see LICENSE.
