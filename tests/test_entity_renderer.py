import unittest

from saeqe_memory.entity_renderer import render_entity_html
from saeqe_memory.entity_runtime import EntityPresentationRuntime


class EntityHtmlRendererTests(unittest.TestCase):
    def setUp(self):
        self.envelope = EntityPresentationRuntime().build(
            entity_id="volt", turn_id="turn-1", state="speaking",
            intensity=0.4, text="Ready <script>alert(1)</script>",
            modality=["text", "visual"], visual_state_id="volt.speaking",
        )

    def test_renders_allowlisted_entity_visual_and_escaped_text(self):
        rendered = render_entity_html(self.envelope)
        self.assertIn("assets/brand/motion/volt-motion-draft.svg", rendered)
        self.assertIn("Ready &lt;script&gt;alert(1)&lt;/script&gt;", rendered)
        self.assertNotIn("<script>alert(1)</script>", rendered)
        self.assertIn('aria-live="polite"', rendered)

    def test_reduced_motion_uses_static_icon_asset(self):
        rendered = render_entity_html(self.envelope, reduced_motion=True)
        self.assertIn("assets/brand/icons/volt-icon-draft.svg", rendered)
        self.assertNotIn("assets/brand/motion/volt-motion-draft.svg", rendered)

    def test_unknown_entity_is_normalized_to_neutral_system_before_rendering(self):
        normalized = EntityPresentationRuntime().build(
            entity_id="untrusted", turn_id="turn-2", state="speaking",
            intensity=0.4, text="Neutral fallback.", modality=["text", "visual"],
            visual_state_id="system.speaking",
        )
        rendered = render_entity_html(normalized)
        self.assertIn("assets/brand/saeqe-mark-concept.svg", rendered)
        self.assertIn('data-entity="system"', rendered)

    def test_untrusted_entity_shape_is_rejected_without_type_error(self):
        malformed = dict(self.envelope, entity_id=["volt"])
        with self.assertRaises(ValueError):
            render_entity_html(malformed)

    def test_untrusted_state_shape_is_rejected_without_type_error(self):
        malformed = dict(self.envelope, state=["speaking"])
        with self.assertRaises(ValueError):
            render_entity_html(malformed)


if __name__ == "__main__":
    unittest.main()
