# CHANGELOG

## [v0.1.0-dev] - 2026-04-17

### Added

- Built a DRM false-memory task with six canonical list themes, visual study-word presentation, and immediate confidence-based recognition testing.
- Added deterministic study-list, critical-lure, and foil sampling logic plus recognition scoring for studied items, lures, and foils.
- Added QA and simulation configs, a task-specific sampler responder, and config-driven text/trigger metadata.

### Changed

- Replaced the inherited template flow with a DRM-specific study-to-recognition runtime.
- Moved participant-facing wording into config-backed text stimuli for auditability and localization portability.

### Fixed

- Aligned the list bank, recognition scoring, and summary metrics with the false-memory paradigm instead of a generic memory scaffold.


### 2026-12-12 recognition audit

Numbered list labels hide critical lures. No item-level feedback or accuracy breakdown is shown before the end. A lure is objectively new. Endorsing it as old (3 or 4) is a false alarm. Timeouts have no rating, old/new judgment or correctness and are excluded from rates. mean_confidence retains its historical name for the mean raw rating, not certainty strength. Each row covers a list, with recognition_0 through recognition_9 fields for decisions. Use these item fields for analysis. Top-level responded means at least one valid rating.

The 24 foils are shuffled once using 55055 and allocated in disjoint sets of four. Each block seed shuffles the five studied probes, one lure and four foils. Schedules differ from legacy data. Short QA and simulation profiles use two lists, 120 ms words, 50 ms gaps and a 500 ms rating window.
