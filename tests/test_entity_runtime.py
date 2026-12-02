import json
import unittest
from pathlib import Path

from jsonschema import validate

from saeqe_memory.entity_runtime import EntityEnvelopeError, EntityPresentationRuntime


class EntityPresentationRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.runtime = EntityPresentationRuntime()
        self.schema = json.loads(Path("docs/03-architecture/schemas/entity-envelope-1.0.schema.json").read_text())

    def build(self, **overrides):
        values = {
            "entity_id": "volt", "turn_id": "turn-1", "state": "speaking",
            "intensity": 0.4, "text": "The result is ready.",
            "modality": ["text", "audio", "visual"],
            "audio_preset_id": "volt.v1", "visual_state_id": "volt.speaking",
            "source_ids": ["SRC-1"], "tool_action_ids": ["ACT-1"],
            "audio_generated": True, "tool_result_confirmed": True,
        }
        values.update(overrides)
        return self.runtime.build(**values)

    def test_build_produces_schema_valid_envelope(self):
        envelope = self.build()
        validate(envelope, self.schema)
        self.assertEqual(envelope["entity_id"], "volt")
        self.assertTrue(envelope["disclosure"]["tool_result_confirmed"])

    def test_intensity_is_clamped_to_normalized_range(self):
        self.assertEqual(self.build(intensity=-5)["intensity"], 0.0)
        self.assertEqual(self.build(intensity=9)["intensity"], 1.0)

    def test_unknown_entity_and_state_use_neutral_fallback(self):
        envelope = self.build(entity_id="unregistered", state="teleport")
        self.assertEqual(envelope["entity_id"], "system")
        self.assertEqual(envelope["state"], "idle")
        validate(envelope, self.schema)

    def test_text_fallback_is_mandatory_even_when_other_modalities_requested(self):
        envelope = self.build(modality=["audio", "visual"])
        self.assertIn("text", envelope["modality"])
        self.assertEqual(envelope["content"]["text"], "The result is ready.")

    def test_audio_and_visual_failure_degrade_without_losing_text(self):
        envelope = self.build()
        degraded = self.runtime.degrade(envelope, audio_available=False, visual_available=False)
        self.assertEqual(degraded["modality"], ["text"])
        self.assertIsNone(degraded["content"]["audio_preset_id"])
        self.assertIsNone(degraded["content"]["visual_state_id"])
        self.assertFalse(degraded["disclosure"]["audio_generated"])
        validate(degraded, self.schema)

    def test_reduced_motion_uses_static_visual_state(self):
        envelope = self.build()
        reduced = self.runtime.degrade(envelope, reduced_motion=True)
        self.assertEqual(reduced["content"]["visual_state_id"], "volt.static.speaking")
        validate(reduced, self.schema)

    def test_tool_result_requires_action_provenance(self):
        envelope = self.build(tool_action_ids=[], tool_result_confirmed=True)
        self.assertFalse(envelope["disclosure"]["tool_result_confirmed"])
        envelope["disclosure"]["tool_result_confirmed"] = True
        with self.assertRaises(EntityEnvelopeError):
            self.runtime.validate(envelope)

    def test_invalid_intensity_and_missing_text_are_rejected(self):
        with self.assertRaises(EntityEnvelopeError):
            self.build(intensity=float("nan"))
        with self.assertRaises(EntityEnvelopeError):
            self.build(text=None)

    def test_state_transitions_are_host_owned_and_do_not_confirm_tools(self):
        envelope = self.build(state="thinking", tool_action_ids=[], tool_result_confirmed=False)
        active = self.runtime.transition(envelope, "tool_active")
        self.assertEqual(active["state"], "tool_active")
        self.assertFalse(active["disclosure"]["tool_result_confirmed"])
        with self.assertRaises(EntityEnvelopeError):
            self.runtime.transition(active, "listening")

    def test_invalid_modality_shape_is_rejected(self):
        with self.assertRaises(EntityEnvelopeError):
            self.build(modality="audio")

    def test_invalid_envelope_shape_is_rejected(self):
        envelope = self.build()
        envelope["extra"] = "not allowed"
        with self.assertRaises(EntityEnvelopeError):
            self.runtime.validate(envelope)


if __name__ == "__main__":
    unittest.main()
