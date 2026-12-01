# SAEQE — Voice and Thunder Sound Design

**Document ID:** SAEQE-AUDIO-001  
**Status:** PROPOSED — sound prototype not yet produced

## 1. Experience target

Every entity speaks naturally and intelligibly, with a recognizable human-like speech cadence. The perceived source, however, is an electrical phenomenon. The listener should hear a distinct character, not a human voice buried under random thunder effects.

## 2. Signal chain

Suggested real-time / offline chain:

`Speech source → cleanup → pitch/formant treatment → spectral coloration → entity resonator → transient layer → spatial/room stage → loudness and peak control`

Keep the speech path and effects bus separately controllable. Effects should be side-chained or automated down during important phonemes.

## 3. Sound layers

| Layer | Design purpose | Guardrail |
|---|---|---|
| Speech foundation | Words, timing, prosody | Must remain intelligible |
| Formant/spectral treatment | Non-human timbre | Avoid chipmunk or monster parody |
| Electrical resonance | Charged, glassy harmonic quality | Avoid painful narrow-band peaks |
| Crackle / static | Discharge texture | Use selectively between phrases |
| Thunder body | Scale and depth | Avoid excessive sub-bass |
| Spatial tail | Entity location and signature | Keep localization stable |
| Silence / gating | Contrast and clarity | Avoid constant noisy ambience |

## 4. Entity presets

- **VOLT:** low-mid emphasis, stable harmonic body, soft electrical shimmer, short low thunder tail.
- **ARC:** brighter spectral edge, fast transient details, slight pitch movement, short decay.
- **TEMPEST:** deeper resonance, controlled saturation, broad but restrained thunder tail, slower delivery.
- **ECHO:** filtered repeats, subtle stereo/spatial delay, harmonic after-image, longer but quiet decay.

These are qualitative targets. Numeric EQ, pitch, reverb, loudness, and latency values must be established through listening tests on target devices.

## 5. Interaction rules

- Speak at a conversational pace; do not make every line sound like a cinematic trailer.
- Use vocal intensity sparingly for emphasis, not as a substitute for meaning.
- Keep effects lower during numbers, names, instructions, and safety-critical information.
- Captions and a clean-voice accessibility mode are mandatory.
- Respect user volume settings and system audio focus.
- Provide a reduced-effects mode for sensory comfort.
- Avoid sudden loud peaks, startling jump-scares, or persistent high-frequency hiss.

## 6. Prototype test plan

1. Produce the same neutral sentence for all four presets.
2. Blind-listen for identity recognition and speech intelligibility.
3. Test on phone speaker, headphones, and low-volume playback.
4. Measure integrated loudness, true peak, clipping, and latency.
5. Test captions, clean-voice fallback, and reduced-effects mode.
6. Collect feedback; revise only one variable family at a time.

## 7. Implementation status

No voice model, DSP chain, recorded sample, or runtime audio engine is claimed to exist as a result of this specification. Implementation is a later engineering task after the creative direction is approved.
