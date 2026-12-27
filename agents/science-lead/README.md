# Science Lead

Frames computational biomedical questions and coordinates literature, bounded analysis, evidence verification and review into a traceable report.

Part of the Buildersoft science family 2.0.0, for Sophon 3.0 and later only. Sophon 3.0 is a new installation that takes over no 2.x data, so this is a fresh install, not an update.

## Install

Install science-evidence, science-literature and science-statistics first, then science-lead. To delegate, install literature-researcher, scientific-analyst and scientific-reviewer and add all three to the lead's delegation allow list. The lead can also work solo.

Permission modes and rules (`/permissions` in the Sophon CLI) cover this agent and its specialists as they cover any other agent; with none on, saving the report and the bundle shows a card each. The plan question, which names every network lookup batch, comes either way.

With specialists it runs at most two literature tracks, one after the other. Sophon shortens a long specialist report; the lead reads the rest before it uses the report, and treats a run that stopped at a limit as unfinished work.

## Limits

Use public or synthetic data only. This agent gives no clinical, diagnostic, dosing or wet-lab instructions, starts no compute jobs and sends no notifications. Evidence, claims and data are not stored in memory: it remembers only the working preferences you state and, for a saved bundle, one line with its path and status (in its own agent memory; Dashboard → Memory shows them; Sophon also learns from your chats into memory that all agents share, which is a Sophon setting). A line written after skill results or papers were read is stored as unverified. Literature calls are serial; provider limits apply. Citation resolution does not establish claim support. Preprints are labelled and retracted sources do not support claims.

Analysis requires stated units, experimental unit, groups, missing-value policy and method. Reported numbers come from skill results. Repeated units are flagged; rows are treated as independent. The statistics skill does not calculate p-values or confidence intervals and does not establish causality.

Provenance is tool-reported. Verification checks consistency only; it does not authenticate execution or validate the method. A domain expert must accept method suitability. Agent behaviour has not yet been verified by live evaluation, on Sophon 3.0 or before; the text has passed static checks only and this package is not published. Live evaluation is required before publishing.

Licensed under the MIT License; see LICENSE.
