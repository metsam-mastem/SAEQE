import unittest

from saeqe_memory.audio_adapter import (
    AudioProviderError, SpeechRequest, SpeechResult, synthesize_with,
)


class FakeAudioAdapter:
    def synthesize(self, request):
        self.last_request = request
        return SpeechResult(
            provider="fake", generation_id="gen-1", status="completed",
            audio_url="https://audio.example.invalid/gen-1.wav",
            content_type="audio/wav", duration_ms=1200,
        )


class BadAudioAdapter:
    def synthesize(self, request):
        return {"status": "completed", "audio_url": "javascript:alert(1)"}


class AudioAdapterTests(unittest.TestCase):
    def test_request_validation_and_provider_neutral_contract(self):
        request = SpeechRequest(
            text="سلام SAEQE", language="fa", voice_id="persian-test",
            output_format="wav", sample_rate_hz=24000,
        )
        adapter = FakeAudioAdapter()
        result = synthesize_with(adapter, request)
        self.assertEqual(adapter.last_request.language, "fa")
        self.assertEqual(result.provider, "fake")
        self.assertEqual(result.status, "completed")

    def test_rejects_empty_or_oversized_text(self):
        with self.assertRaises(ValueError):
            SpeechRequest(text=" ", language="fa", voice_id="v")
        with self.assertRaises(ValueError):
            SpeechRequest(text="x" * 10001, language="fa", voice_id="v")

    def test_rejects_invalid_format_and_sample_rate(self):
        with self.assertRaises(ValueError):
            SpeechRequest(text="hello", language="en", voice_id="v", output_format="exe")
        with self.assertRaises(ValueError):
            SpeechRequest(text="hello", language="en", voice_id="v", sample_rate_hz=True)

    def test_completed_result_requires_audio_reference(self):
        with self.assertRaises(ValueError):
            SpeechResult(provider="fake", generation_id="g", status="completed")

    def test_malformed_provider_result_fails_closed(self):
        with self.assertRaises(AudioProviderError):
            synthesize_with(BadAudioAdapter(), SpeechRequest(text="hello", language="en", voice_id="v"))


if __name__ == "__main__":
    unittest.main()
