"""Provider-neutral speech synthesis contracts for SAEQE entities.

This module deliberately performs no network access or audio playback. Concrete
providers must implement AudioAdapter behind this validated boundary.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class AudioProviderError(Exception):
    """A speech provider failed or returned an invalid result."""


@dataclass(frozen=True)
class SpeechRequest:
    text: str
    language: str
    voice_id: str
    output_format: str = "wav"
    sample_rate_hz: int = 24000

    def __post_init__(self) -> None:
        if not isinstance(self.text, str) or not self.text.strip() or len(self.text) > 10000:
            raise ValueError("text must contain 1..10000 characters")
        if not isinstance(self.language, str) or len(self.language) not in {2, 5}:
            raise ValueError("language must be a short BCP-47 language tag")
        if not isinstance(self.voice_id, str) or not self.voice_id.strip() or len(self.voice_id) > 128:
            raise ValueError("voice_id is required and must be at most 128 characters")
        if self.output_format not in {"wav", "mp3", "ogg", "flac"}:
            raise ValueError("unsupported output format")
        if isinstance(self.sample_rate_hz, bool) or not isinstance(self.sample_rate_hz, int) or not 8000 <= self.sample_rate_hz <= 96000:
            raise ValueError("sample_rate_hz must be between 8000 and 96000")


@dataclass(frozen=True)
class SpeechResult:
    provider: str
    generation_id: str
    status: str
    audio_url: str | None = None
    content_type: str | None = None
    duration_ms: int | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.provider, str) or not self.provider.strip():
            raise ValueError("provider is required")
        if not isinstance(self.generation_id, str) or not self.generation_id.strip():
            raise ValueError("generation_id is required")
        if self.status not in {"queued", "generating", "completed", "failed"}:
            raise ValueError("invalid speech generation status")
        if self.status == "completed" and not self.audio_url:
            raise ValueError("completed speech must provide an audio URL or artifact reference")
        if self.duration_ms is not None and (isinstance(self.duration_ms, bool) or not isinstance(self.duration_ms, int) or self.duration_ms < 0):
            raise ValueError("duration_ms must be a non-negative integer")


class AudioAdapter(Protocol):
    """Concrete providers implement synthesis; callers own playback and consent."""

    def synthesize(self, request: SpeechRequest) -> SpeechResult: ...


def synthesize_with(adapter: AudioAdapter, request: SpeechRequest) -> SpeechResult:
    """Validate adapter conformance and fail closed on malformed results."""
    if not isinstance(request, SpeechRequest):
        raise TypeError("request must be a SpeechRequest")
    result = adapter.synthesize(request)
    if not isinstance(result, SpeechResult):
        raise AudioProviderError("audio adapter returned an invalid result type")
    return result
