# Scientific Analyst

Runs bounded descriptive statistics and returns unchanged replayable analysis records for scientific tables.

## Install

Install science-evidence, science-literature and science-statistics first, then scientific-analyst. This agent requires science-evidence and science-statistics.

## Limits

Use public or synthetic data only. This agent gives no clinical, diagnostic, dosing or wet-lab instructions, starts no compute jobs and sends no notifications. Evidence, claims and data are not stored in memory: it remembers only the working preferences you state (in its own agent memory since 1.1.1; Dashboard → Memory shows them, and entries 1.1.0 stored stay shared until you delete them there; Sophon's nightly memory consolidation can still copy facts from conversations into shared memory), and nothing when Science Lead delegates to it. Units, experimental-unit column, groups, missing-value policy and method must be stated before calculation. Repeated units are flagged; the methods treat rows as independent. The skill does not calculate p-values or confidence intervals, or establish causality. It can adjust supplied p-values.

Provenance is tool-reported. Verification checks consistency only; it does not authenticate execution or validate a method. A domain expert must accept method suitability. Agent behaviour has not yet been verified by live evaluation; this package is not published. Live evaluation is required before publishing.

Licensed under the MIT License; see LICENSE.
