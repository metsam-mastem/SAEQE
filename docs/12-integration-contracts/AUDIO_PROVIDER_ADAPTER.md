# SAEQE Audio Provider Adapter Contract

**Status:** IMPLEMENTED INTERFACE / PROVIDER INTEGRATION PENDING  
**Version:** 0.1.0

## Purpose

Define a provider-neutral boundary for text-to-speech synthesis so SAEQE entity identity and mission logic do not depend on VoiceLabs or a single model vendor.

## Contract

- `SpeechRequest` carries text, BCP-47 language tag, provider voice ID, output format and sample rate.
- `SpeechResult` carries provider, generation ID, lifecycle status and optional artifact metadata.
- `AudioAdapter.synthesize(request)` is the provider implementation boundary.
- `synthesize_with` validates request/result types and fails closed on malformed provider responses.

## Safety and operational boundaries

- This module performs no network access, playback, recording or autoplay.
- Callers own consent, user interaction, playback policy, retention and deletion.
- Provider adapters must keep credentials outside source control and must not log raw speech text by default.
- A completed result must identify an audio artifact; callers must separately validate trusted origin, content type, size and expiry before fetching it.
- Unknown providers and malformed results must not be silently accepted.
- The current implementation is a contract plus tests, not a VoiceLabs or Persian TTS network integration.

## Persian support

The request contract accepts `fa` as a language tag, but this does not assert that any selected provider can synthesize Persian. Provider capability discovery and pronunciation evaluation are separate acceptance gates.

## Verification

Run the repository unit suite. Fake adapters test the boundary without external network access, credentials, audio generation or account usage.
