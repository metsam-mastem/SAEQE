# SAEQE Voice Proof of Concept

**Status:** Design and evaluation plan; no recorded voice, trained model, or DSP engine is claimed to exist.  
**Dependency:** Owner ratification of the creative direction.

## Goal

Test four distinguishable electrical/thunder sound identities while keeping speech natural, intelligible, and comfortable. The sound design must not make speech sound like unintelligible noise or imitate a real person.

## Shared test script

Use the same short script for all voices to avoid confounding identity with wording:

> I have the result. The source is not confirmed yet. I can check the next step.

Also test one question, one correction, one warning, and one longer paragraph. Include Persian and English samples if both are in the initial product scope.

## Voice directions (provisional)

| Preset | Core | Electrical texture | Spatial treatment |
|---|---|---|---|
| volt.v1 | clear, centered, calm | restrained high-frequency crackle, heavily ducked | centered |
| arc.v1 | agile, crisp consonants | short transient accents only between phrases | subtle movement, never distracts |
| tempest.v1 | grounded, measured | low thunder bed, low level, no impact transient | broad but mono-compatible |
| echo.v1 | clear dry center | one short filtered reflection after phrase ends | short, controlled reflection |

These are sound-design targets, not claims about existing voice models.

## Signal chain proposal

Text -> TTS engine -> loudness normalization -> speech-band EQ -> restrained entity texture bus -> limiter/true-peak guard -> output.

Keep the clean speech path available at all times. Duck textures during speech and remove them entirely for accessibility mode. Do not apply strong distortion, pitch shifting, or reverb to consonant-heavy regions.

## Safety and quality guardrails

- No real-person voice cloning without documented consent and rights.
- No deceptive claim that an entity is a human or a sentient being.
- No loud surprise thunderclaps, harsh transient spikes, or excessive low-frequency energy.
- Provide mute, volume, captions, and dry-voice options.
- Keep voice samples out of public release until rights, provenance, and owner approval are recorded.

## Evaluation protocol

1. Render the same script through each proposed preset.
2. Compare dry speech against textured speech.
3. Blind-listen with at least five consenting listeners when feasible.
4. Score intelligibility, identity recognition, comfort, fatigue, and preference on a 1–5 scale.
5. Measure integrated loudness, true peak, speech-to-effect level, latency, and clipping.
6. Repeat in headphones, phone speaker, quiet room, and moderate ambient noise.
7. Publish results, toolchain versions, source/licensing, and limitations; do not cherry-pick.

## Proposed acceptance gates

- At least 90% correct transcription of the shared short script in the test conditions.
- No clipping; true peak target at or below -1 dBTP.
- Median comfort score at least 4/5.
- Each preset distinguishable above chance in a blind identification test.
- Dry voice and captions remain fully usable.
- No effect masks safety-critical words.

Targets are provisional engineering gates and must be adjusted after baseline measurement.

## Next implementation step

Select an authorized TTS engine, create synthetic/consented samples, run the protocol, and attach reproducible results. This repository document alone is not an implemented voice engine.
