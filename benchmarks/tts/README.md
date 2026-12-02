# SAEQE Persian TTS Benchmark Fixture

**Status:** evaluation fixture only; no model has been run.

## Dataset

- File: `fa_core_30.json`
- Dataset ID: `SAEQE-TTS-FA-CORE-30`
- Language: `fa-IR`
- License: CC0-1.0 (synthetic text only)
- Size: 30 fixed utterances across dialogue, phonemes, ezafe/diacritics, numbers, dates, technical vocabulary, code-switching, punctuation, long-form speech and entity voice lines.

The text is deliberately fixed so candidate models can be compared on identical inputs. Do not edit the corpus between candidate runs; introduce a new dataset version if changes are needed.

## Required run metadata

Record at least:

- model repository and immutable revision/commit;
- exact model artifact filenames, SHA-256 checksums and byte sizes;
- G2P/text-normalizer repository, revision and license;
- inference runtime/version and execution provider;
- device model, OS, CPU architecture and thread count;
- cold-start time, first-audio latency, total synthesis time, output duration, real-time factor (RTF), peak resident memory and CPU utilization;
- voice ID and all synthesis settings;
- per-item output file checksum and reviewer scores.

RTF is `synthesis_wall_time_seconds / generated_audio_duration_seconds`; lower is faster. Measure cold start separately from warmed repeated inference. Do not compare results produced with different text normalization or G2P revisions as if they were equivalent.

## Human review rubric

Score each audio sample from 1 (unusable) to 5 (excellent) for:

1. intelligibility;
2. pronunciation (especially ژ, ezafe, names, numerals and acronyms);
3. naturalness and prosody;
4. voice consistency;
5. listening fatigue.

Reviewers should record critical pronunciation errors separately. A high aggregate score must not hide a wrong name, number or safety-critical instruction.

## Acceptance gates (provisional)

These are screening gates, not final product requirements:

- all 30 cases produce a valid, non-empty audio artifact;
- no crash or unbounded memory growth during the run;
- no critical error on numbers, negation, names or operational instructions;
- median human scores at least 4/5 for intelligibility and pronunciation;
- measured mobile RTF below 1.0 on the target device for interactive use;
- measured peak memory and package footprint fit the host's explicit resource budget;
- license and attribution obligations are recorded and distributable.

A candidate failing a gate remains a research candidate; do not silently waive the gate.

## Current execution status

- Corpus authored: PASS.
- Model download: NOT RUN.
- ONNX/G2P integration: NOT RUN.
- Target-device benchmark: NOT RUN.
- Human listening review: NOT RUN.
- Production selection: NOT APPROVED.

No model weights are bundled in this repository. Do not download or install them on the user's phone without an explicit resource and storage check.
