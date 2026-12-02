import tempfile
import unittest
from pathlib import Path

from saeqe_memory import AccessDenied, MemoryPrincipal, MemoryService, MemoryStore
from saeqe_memory.nexus_runtime import CapabilityDenied, MissionConflict, NexusRuntime


class Authorizer:
    def scopes_for(self, principal):
        return {("project", "P-1")} if principal.subject_id == "owner" else set()


class NexusRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / "runtime.sqlite3"
        self.store = MemoryStore(self.db)
        self.store.initialize()
        self.principal = MemoryPrincipal("owner")
        self.authorizer = Authorizer()
        self.memory = MemoryService(self.store, self.authorizer)
        self.runtime = NexusRuntime(self.db, scope_authorizer=self.authorizer, memory_service=self.memory)
        self.runtime.initialize()
        self.runtime.register_agent(
            self.principal, agent_id="agent-1", scope=("project", "P-1"),
            display_name="Research Agent", persona={"role": "researcher", "mission": "internal knowledge search"},
        )

    def tearDown(self):
        self.temp.cleanup()

    def create_mission(self, capabilities=None):
        return self.runtime.create_mission(
            self.principal, mission_id="mission-1", agent_id="agent-1",
            scope=("project", "P-1"), objective="Find project context",
            capabilities=capabilities or ["memory.search"],
        )

    def test_agent_profile_is_persisted_and_scope_protected(self):
        agent = self.runtime.get_agent(self.principal, "agent-1")
        self.assertEqual(agent["persona"]["role"], "researcher")
        with self.assertRaises(AccessDenied):
            self.runtime.get_agent(MemoryPrincipal("other"), "agent-1")

    def test_mission_lifecycle_and_session_are_linked(self):
        mission = self.create_mission()
        self.assertEqual(mission["state"], "draft")
        for state in ("proposed", "authorized", "queued", "running", "paused", "running", "succeeded"):
            mission = self.runtime.transition_mission(
                self.principal, mission["mission_id"], expected_version=mission["version"], target_state=state,
            )
        self.assertEqual(mission["state"], "succeeded")
        session = self.runtime.sessions.get_session(mission["session_id"], allowed_scopes={("project", "P-1")})
        self.assertEqual(session["state"], "completed")

    def test_mission_can_be_cancelled_before_execution(self):
        mission = self.create_mission()
        mission = self.runtime.transition_mission(
            self.principal, mission["mission_id"], expected_version=1, target_state="cancelled",
        )
        self.assertEqual(mission["state"], "cancelled")
        session = self.runtime.sessions.get_session(mission["session_id"], allowed_scopes={("project", "P-1")})
        self.assertEqual(session["state"], "completed")

    def test_missing_linked_session_rolls_back_mission_transition(self):
        mission = self.create_mission()
        mission = self.runtime.transition_mission(self.principal, mission["mission_id"],
                                                 expected_version=1, target_state="proposed")
        mission = self.runtime.transition_mission(self.principal, mission["mission_id"],
                                                 expected_version=2, target_state="authorized")
        mission = self.runtime.transition_mission(self.principal, mission["mission_id"],
                                                 expected_version=3, target_state="queued")
        with self.runtime._connect() as db:
            db.execute("DELETE FROM task_sessions WHERE session_id=?", (mission["session_id"],))
        with self.assertRaises(MissionConflict):
            self.runtime.transition_mission(self.principal, mission["mission_id"],
                                            expected_version=4, target_state="running")
        unchanged = self.runtime.get_mission(self.principal, mission["mission_id"])
        self.assertEqual(unchanged["state"], "queued")
        self.assertEqual(unchanged["version"], 4)

    def test_stale_mission_version_is_rejected(self):
        mission = self.create_mission()
        self.runtime.transition_mission(self.principal, mission["mission_id"], expected_version=1, target_state="proposed")
        with self.assertRaises(MissionConflict):
            self.runtime.transition_mission(self.principal, mission["mission_id"], expected_version=1, target_state="cancelled")

    def test_unapproved_external_capability_is_denied(self):
        mission = self.create_mission(["memory.search", "external.message.send"])
        mission = self.runtime.transition_mission(self.principal, mission["mission_id"], expected_version=1, target_state="proposed")
        with self.assertRaises(CapabilityDenied):
            self.runtime.transition_mission(self.principal, mission["mission_id"], expected_version=2, target_state="authorized")

    def test_external_capability_requires_verified_approval_callback(self):
        verifier = lambda principal, approval, capabilities: approval == "APR-1" and capabilities == ["external.message.send"]
        runtime = NexusRuntime(self.db, scope_authorizer=self.authorizer, memory_service=self.memory, approval_verifier=verifier)
        runtime.initialize()
        runtime.register_agent(self.principal, agent_id="agent-2", scope=("project", "P-1"), display_name="Agent 2", persona={})
        mission = runtime.create_mission(self.principal, mission_id="mission-2", agent_id="agent-2",
                                         scope=("project", "P-1"), objective="Notify user",
                                         capabilities=["external.message.send"])
        mission = runtime.transition_mission(self.principal, mission["mission_id"], expected_version=1, target_state="proposed")
        mission = runtime.transition_mission(self.principal, mission["mission_id"], expected_version=2,
                                             target_state="authorized", approval_id="APR-1")
        self.assertEqual(mission["state"], "authorized")

    def test_memory_search_requires_running_mission_and_declared_capability(self):
        mission = self.create_mission()
        with self.assertRaises(MissionConflict):
            self.runtime.execute_memory_search(self.principal, mission["mission_id"], query="context")
        mission = self.runtime.transition_mission(self.principal, mission["mission_id"], expected_version=1, target_state="proposed")
        mission = self.runtime.transition_mission(self.principal, mission["mission_id"], expected_version=2, target_state="authorized")
        mission = self.runtime.transition_mission(self.principal, mission["mission_id"], expected_version=3, target_state="queued")
        mission = self.runtime.transition_mission(self.principal, mission["mission_id"], expected_version=4, target_state="running")
        result = self.runtime.execute_memory_search(self.principal, mission["mission_id"], query="context")
        self.assertEqual(result["capability"], "memory.search")
        self.assertEqual(len(result["query_sha256"]), 64)

    def test_unknown_capability_cannot_be_invoked(self):
        runtime = NexusRuntime(self.db, scope_authorizer=self.authorizer, memory_service=self.memory,
                               approval_verifier=lambda principal, approval, capabilities: True)
        runtime.initialize()
        runtime.register_agent(self.principal, agent_id="agent-shell", scope=("project", "P-1"),
                               display_name="Agent Shell", persona={})
        mission = runtime.create_mission(self.principal, mission_id="mission-shell", agent_id="agent-shell",
                                         scope=("project", "P-1"), objective="Run shell",
                                         capabilities=["shell.exec"])
        mission = runtime.transition_mission(self.principal, mission["mission_id"], expected_version=1, target_state="proposed")
        mission = runtime.transition_mission(self.principal, mission["mission_id"], expected_version=2, target_state="authorized", approval_id="APR-TEST")
        mission = runtime.transition_mission(self.principal, mission["mission_id"], expected_version=3, target_state="queued")
        mission = runtime.transition_mission(self.principal, mission["mission_id"], expected_version=4, target_state="running")
        with self.assertRaises(CapabilityDenied):
            runtime.execute_memory_search(self.principal, mission["mission_id"], query="x")

    def test_model_adapter_drafts_plan_without_executing_tools(self):
        class FakeModel:
            def complete(self, messages, *, max_tokens=1024, temperature=0.2):
                self.messages = messages
                return "1. Search authorized context. 2. Summarize evidence."
        model = FakeModel()
        runtime = NexusRuntime(self.db, scope_authorizer=self.authorizer,
                               memory_service=self.memory, model_adapter=model)
        runtime.initialize()
        runtime.register_agent(self.principal, agent_id="agent-plan", scope=("project", "P-1"),
                               display_name="Planner", persona={"role": "planner"})
        mission = runtime.create_mission(self.principal, mission_id="mission-plan", agent_id="agent-plan",
                                         scope=("project", "P-1"), objective="Plan a context review",
                                         capabilities=["memory.search"])
        mission = runtime.transition_mission(self.principal, mission["mission_id"], expected_version=1,
                                             target_state="proposed")
        mission = runtime.transition_mission(self.principal, mission["mission_id"], expected_version=2,
                                             target_state="authorized")
        result = runtime.draft_mission_plan(self.principal, mission["mission_id"])
        self.assertFalse(result["execution_performed"])
        self.assertEqual(result["plan"], "1. Search authorized context. 2. Summarize evidence.")
        self.assertEqual(model.messages[0]["role"], "system")

    def test_mission_events_are_auditable_and_content_minimized(self):
        mission = self.create_mission()
        events = self.runtime.mission_events(self.principal, mission["mission_id"])
        self.assertEqual(events[0]["event_type"], "mission.created")
        self.assertNotIn("objective", events[0]["payload"])


if __name__ == "__main__":
    unittest.main()
