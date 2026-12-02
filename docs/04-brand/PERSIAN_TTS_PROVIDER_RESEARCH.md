# Persian TTS Provider Research

**Status:** CANDIDATE SCREENING — no provider selected or deployed  
**Updated:** 2026-12-02  
**Decision scope:** Persian speech synthesis for SAEQE electrical entities, including future low-resource Android operation.

## Executive recommendation

Run a controlled feasibility benchmark of **tiny-ava** first. Its published model card describes an 8.2M-parameter, 34.4 MB ONNX model, Persian/English output and offline browser/Android operation, with CC-BY-4.0 licensing. This is the closest fit to the low-resource/mobile target. Treat the reported speed as a publisher claim until reproduced on target hardware.

Keep **alifthi/persian-TTS** as the second candidate: its model card describes a Persian VITS model with ONNX, TFLite and TensorFlow exports, seven speakers, 22.05 kHz output and CC-BY-4.0. It may offer more voice choice, but package size, Android latency and audio quality need direct measurement.

Do not adopt a voice-cloning model merely because it supports cloning. SAEQE needs original, consistent synthetic character voices; any reference recording must be owned/consented and cloning must be separately authorized.

## Candidate comparison

| Candidate | Published characteristics | License signal | Main concern | Disposition |
|---|---|---|---|---|
| [tiny-ava](https://huggingface.co/mehdi-hf/tiny-ava) | 8.2M parameters; 34.4 MB ONNX; Persian + English; offline browser/Android | CC-BY-4.0 model card | Verify naturalness, pronunciation, speaker variety, latency and license notices | FIRST BENCHMARK |
| [alifthi/persian-TTS](https://huggingface.co/alifthi/persian-TTS) | Persian VITS; ONNX/TFLite/SavedModel; 7 speakers; 22.05 kHz | CC-BY-4.0 model card | Verify actual artifact size, inference dependencies and pronunciation | SECOND BENCHMARK |
| [ParsVoice XTTS](https://huggingface.co/MohammadJRanjbar/ParsVoice-XTTS) | Persian XTTS-v2 fine-tune; multi-speaker/voice-cloning workflow | MIT label shown on model page; gated access/conditions need review | Base-model terms, gated conditions, compute cost and cloning consent | HOLD FOR LEGAL/TECHNICAL REVIEW |
| [Pocket TTS Farsi v2](https://huggingface.co/mehdi-hf/pocket-tts-farsi-v2) | 109.5M parameters; CPU inference; phoneme-input requirement | CC-BY-NC-4.0 | Non-commercial restriction; Persian G2P pipeline required | REJECT FOR COMMERCIAL PRODUCT unless separately licensed |
| [Aava TTS Persian 3B](https://huggingface.co/KEYHAN-A/aava-tts-persian-3b) | 3B model; 24 kHz; Persian only | Apache-2.0 label | Large footprint; no published v1 MOS/latency/speaker-similarity benchmarks | NOT MOBILE-FIRST |

## Benchmark plan

Run on the actual target device and a desktop reference:

1. Fix a 30-sentence Persian evaluation set: everyday dialogue, names, technical vocabulary, numerals, abbreviations, punctuation and code-switching.
2. Keep the text identical across models; include diacritics variants where supported.
3. Measure cold-start time, first-audio latency, real-time factor, peak RAM, package size, CPU load and output duration.
4. Evaluate intelligibility, naturalness, pronunciation, voice consistency, fatigue and distinguishability across VOLT/ARC/TEMPEST/ECHO on a 1–5 scale.
5. Check model, code, dataset and dependency licenses separately. CC-BY attribution obligations must be preserved; CC-BY-NC models are not eligible for a commercial SAEQE release without a separate written license.
6. Only after passing the benchmark, implement a concrete adapter and package the model. Do not bundle weights into the main runtime before footprint and rights are accepted.

## Integration architecture

- Keep the provider-neutral `AudioAdapter` contract as the stable SAEQE boundary.
- Add a dedicated Persian provider implementation only after candidate selection.
- Keep text normalization/G2P as a separately versioned preprocessing stage.
- Keep synthesis separate from playback; require an explicit host/user action to play generated audio.
- Store model identifier, exact revision, license snapshot, checksums, attribution, runtime version and benchmark evidence for every release.
- Support an explicit text-only fallback when speech is unavailable.

## Decision status

**No model is approved for release.** tiny-ava is the first evaluation target, not a production dependency. The benchmark has not yet been run on the user's Redmi Note 13 Pro or any other target device.
