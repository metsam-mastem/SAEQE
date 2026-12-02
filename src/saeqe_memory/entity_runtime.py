"""Validated, degradable presentation runtime for SAEQE electrical entities."""
from __future__ import annotations

import math
from typing import Any


ENTITY_IDS = {"volt", "arc", "tempest", "echo", "system"}
ENTITY_STATES = {
    "idle", "listening", "thinking", "speaking", "tool_active",
    "success", "warning", "error", "paused", "offline",
}
MODALITIES = {"text", "audio", "visual"}


class EntityEnvelopeError(ValueError):
    """Entity envelope cannot be normalized safely."""


class EntityPresentationRuntime:
    """Build and degrade schema-v1 envelopes without granting tool permissions."""

    schema_version = "1.0"

    @staticmethod
    def _string_list(values: Any, field: str) -> list[str]:
        if not isinstance(values, list) or any(not isinstance(item, str) or not item for item in values):
            raise EntityEnvelopeError(f"{field} must be an array of non-empty strings")
        return list(dict.fromkeys(values))

    def build(
        self, *, entity_id: str, turn_id: str, state: str, intensity: float,
        text: str, modality: list[str] | None = None,
        audio_preset_id: str | None = None, visual_state_id: str | None = None,
        source_ids: list[str] | None = None, tool_action_ids: list[str] | None = None,
        audio_generated: bool = False, tool_result_confirmed: bool = False,
    ) -> dict[str, Any]:
        if not isinstance(turn_id, str) or not turn_id.strip() or len(turn_id) > 256:
            raise EntityEnvelopeError("turn_id must be 1..256 characters")
        if not isinstance(text, str):
            raise EntityEnvelopeError("text fallback is required")
        if not isinstance(audio_generated, bool) or not isinstance(tool_result_confirmed, bool):
            raise EntityEnvelopeError("disclosure inputs must be booleans")
        if isinstance(intensity, bool) or not isinstance(intensity, (int, float)) or not math.isfinite(intensity):
            raise EntityEnvelopeError("intensity must be a finite number")
        if modality is not None and (not isinstance(modality, list) or any(not isinstance(item, str) for item in modality)):
            raise EntityEnvelopeError("modality must be an array of strings")
        normalized_modalities = ["text"]
        for item in modality or []:
            if item in MODALITIES and item not in normalized_modalities:
                normalized_modalities.append(item)
        sources = self._string_list(source_ids or [], "source_ids")
        actions = self._string_list(tool_action_ids or [], "tool_action_ids")
        safe_entity = entity_id if isinstance(entity_id, str) and entity_id in ENTITY_IDS else "system"
        safe_state = state if isinstance(state, str) and state in ENTITY_STATES else "idle"
        audio_enabled = "audio" in normalized_modalities
        visual_enabled = "visual" in normalized_modalities
        envelope = {
            "schema_version": self.schema_version,
            "entity_id": safe_entity,
            "turn_id": turn_id,
            "state": safe_state,
            "intensity": min(1.0, max(0.0, float(intensity))),
            "modality": normalized_modalities,
            "content": {
                "text": text,
                "audio_preset_id": audio_preset_id if audio_enabled else None,
                "visual_state_id": visual_state_id if visual_enabled else None,
            },
            "provenance": {"source_ids": sources, "tool_action_ids": actions},
            "disclosure": {
                "audio_generated": bool(audio_generated and audio_enabled),
                "tool_result_confirmed": bool(tool_result_confirmed and actions),
            },
        }
        return self.validate(envelope)

    def degrade(
        self, envelope: dict[str, Any], *, audio_available: bool = True,
        visual_available: bool = True, reduced_motion: bool = False,
    ) -> dict[str, Any]:
        normalized = self.validate(envelope)
        result = {
            **normalized,
            "modality": list(normalized["modality"]),
            "content": dict(normalized["content"]),
            "provenance": {
                "source_ids": list(normalized["provenance"]["source_ids"]),
                "tool_action_ids": list(normalized["provenance"]["tool_action_ids"]),
            },
            "disclosure": dict(normalized["disclosure"]),
        }
        if not audio_available:
            result["modality"] = [item for item in result["modality"] if item != "audio"]
            result["content"]["audio_preset_id"] = None
            result["disclosure"]["audio_generated"] = False
        if not visual_available:
            result["modality"] = [item for item in result["modality"] if item != "visual"]
            result["content"]["visual_state_id"] = None
        elif reduced_motion and "visual" in result["modality"]:
            result["content"]["visual_state_id"] = f"{result['entity_id']}.static.{result['state']}"
        if "text" not in result["modality"]:
            result["modality"].insert(0, "text")
        return result

    def transition(self, envelope: dict[str, Any], target_state: str) -> dict[str, Any]:
        """Apply a host-owned presentation state transition; never imply task completion."""
        current = self.validate(envelope)
        transitions = {
            "idle": {"listening", "thinking", "offline"},
            "listening": {"thinking", "paused", "warning", "error", "offline", "idle"},
            "thinking": {"speaking", "tool_active", "warning", "error", "paused", "offline"},
            "speaking": {"idle", "success", "warning", "error", "paused", "offline"},
            "tool_active": {"thinking", "success", "warning", "error", "paused", "offline"},
            "success": {"idle"},
            "warning": {"thinking", "speaking", "paused", "offline", "idle"},
            "error": {"idle", "thinking", "offline"},
            "paused": {"idle", "listening", "thinking", "offline"},
            "offline": {"idle"},
        }
        if target_state not in ENTITY_STATES or target_state not in transitions[current["state"]]:
            raise EntityEnvelopeError(f"invalid presentation state transition: {current['state']} -> {target_state}")
        result = {**current, "state": target_state}
        return self.validate(result)

    def validate(self, envelope: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(envelope, dict):
            raise EntityEnvelopeError("envelope must be an object")
        required = {"schema_version", "entity_id", "turn_id", "state", "intensity",
                    "modality", "content", "provenance", "disclosure"}
        if set(envelope) != required:
            raise EntityEnvelopeError("envelope fields do not match schema v1.0")
        if envelope["schema_version"] != self.schema_version:
            raise EntityEnvelopeError("unsupported schema version")
        if (
            not isinstance(envelope["entity_id"], str)
            or envelope["entity_id"] not in ENTITY_IDS
            or not isinstance(envelope["state"], str)
            or envelope["state"] not in ENTITY_STATES
        ):
            raise EntityEnvelopeError("unknown entity or state")
        if not isinstance(envelope["intensity"], (int, float)) or isinstance(envelope["intensity"], bool) or not 0 <= envelope["intensity"] <= 1:
            raise EntityEnvelopeError("intensity is outside 0..1")
        if not isinstance(envelope["turn_id"], str) or not 1 <= len(envelope["turn_id"]) <= 256:
            raise EntityEnvelopeError("invalid turn_id")
        if not isinstance(envelope["modality"], list) or not envelope["modality"] or "text" not in envelope["modality"]:
            raise EntityEnvelopeError("text modality is mandatory")
        if (
            any(not isinstance(item, str) or item not in MODALITIES for item in envelope["modality"])
            or len(set(envelope["modality"])) != len(envelope["modality"])
        ):
            raise EntityEnvelopeError("invalid modality list")
        content = envelope["content"]
        if not isinstance(content, dict) or set(content) != {"text", "audio_preset_id", "visual_state_id"} or not isinstance(content["text"], str):
            raise EntityEnvelopeError("invalid content object")
        for field in ("audio_preset_id", "visual_state_id"):
            if content[field] is not None and not isinstance(content[field], str):
                raise EntityEnvelopeError(f"{field} must be a string or null")
        provenance = envelope["provenance"]
        if not isinstance(provenance, dict) or set(provenance) != {"source_ids", "tool_action_ids"}:
            raise EntityEnvelopeError("invalid provenance object")
        if self._string_list(provenance["source_ids"], "source_ids") != provenance["source_ids"]:
            raise EntityEnvelopeError("source_ids must be unique")
        if self._string_list(provenance["tool_action_ids"], "tool_action_ids") != provenance["tool_action_ids"]:
            raise EntityEnvelopeError("tool_action_ids must be unique")
        disclosure = envelope["disclosure"]
        if not isinstance(disclosure, dict) or set(disclosure) != {"audio_generated", "tool_result_confirmed"}:
            raise EntityEnvelopeError("invalid disclosure object")
        if any(not isinstance(disclosure[field], bool) for field in disclosure):
            raise EntityEnvelopeError("disclosure values must be booleans")
        if disclosure["tool_result_confirmed"] and not provenance["tool_action_ids"]:
            raise EntityEnvelopeError("tool result cannot be confirmed without an action reference")
        if "audio" not in envelope["modality"] and (content["audio_preset_id"] is not None or disclosure["audio_generated"]):
            raise EntityEnvelopeError("audio fields require audio modality")
        if "visual" not in envelope["modality"] and content["visual_state_id"] is not None:
            raise EntityEnvelopeError("visual state requires visual modality")
        return envelope
