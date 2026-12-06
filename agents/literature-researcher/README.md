# Literature Researcher

Searches and screens public scientific literature, returns source identifiers and quotes passages with locators for claim review.

## Install

Install science-evidence, science-literature and science-statistics first, then literature-researcher. This agent requires science-evidence and science-literature.

## Limits

Use public or synthetic data only. This agent gives no clinical, diagnostic, dosing or wet-lab instructions, starts no compute jobs and sends no notifications. Evidence, claims and data are not stored in memory: it remembers only the working preferences you state (in its own agent memory since 1.1.1; Dashboard → Memory shows them, and entries 1.1.0 stored stay shared until you delete them there; Sophon's nightly memory consolidation can still copy facts from conversations into shared memory), and nothing when Science Lead delegates to it. Literature calls are serial and provider limits apply; PubMed provides abstracts, not full text. A paper you supply from your document library is read as a source labelled "user library", with unknown fields left unknown. Citation resolution does not establish claim support. Preprints are labelled and retracted sources do not support claims.

Provenance is tool-reported. Verification checks consistency only; it does not authenticate execution or validate a method. A domain expert must accept method suitability. Agent behaviour has not yet been verified by live evaluation; this package is not published. Live evaluation is required before publishing.

Licensed under the MIT License; see LICENSE.
