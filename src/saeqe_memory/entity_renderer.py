"""Safe, dependency-free HTML renderer for SAEQE entity presentation envelopes."""
from __future__ import annotations

from html import escape

from .entity_runtime import EntityPresentationRuntime


_ENTITY_ASSETS = {
    "volt": ("assets/brand/icons/volt-icon-draft.svg", "assets/brand/motion/volt-motion-draft.svg"),
    "arc": ("assets/brand/icons/arc-icon-draft.svg", "assets/brand/motion/arc-motion-draft.svg"),
    "tempest": ("assets/brand/icons/tempest-icon-draft.svg", "assets/brand/motion/tempest-motion-draft.svg"),
    "echo": ("assets/brand/icons/echo-icon-draft.svg", "assets/brand/motion/echo-motion-draft.svg"),
    "system": ("assets/brand/saeqe-mark-concept.svg", "assets/brand/saeqe-mark-concept.svg"),
}
_MOTION_STATES = {"listening", "thinking", "speaking", "tool_active"}


def render_entity_html(envelope: dict, *, reduced_motion: bool = False) -> str:
    """Render a validated envelope as an accessible HTML fragment.

    All text is escaped, asset paths come only from a fixed allowlist, and the
    renderer never executes markup supplied by an envelope.
    """
    if not isinstance(reduced_motion, bool):
        raise ValueError("reduced_motion must be boolean")
    normalized = EntityPresentationRuntime().validate(envelope)
    entity_id = normalized["entity_id"]
    state = normalized["state"]
    static_asset, motion_asset = _ENTITY_ASSETS[entity_id]
    asset = motion_asset if not reduced_motion and state in _MOTION_STATES else static_asset
    label = entity_id.upper() if entity_id != "system" else "SAEQE"
    alt = f"{label} electrical entity mark (draft artwork)"
    text = escape(normalized["content"]["text"], quote=False)
    safe_asset = escape(asset, quote=True)
    safe_entity = escape(entity_id, quote=True)
    safe_state = escape(state, quote=True)
    intensity = normalized["intensity"]
    return (
        f'<section class="saeqe-entity" data-entity="{safe_entity}" '
        f'data-state="{safe_state}" data-intensity="{intensity:.3f}" '
        'aria-live="polite" aria-atomic="true">'
        f'<img class="saeqe-entity__mark" src="{safe_asset}" alt="{escape(alt, quote=True)}" '
        'width="160" height="160" loading="lazy">'
        f'<p class="saeqe-entity__text">{text}</p>'
        '</section>'
    )
