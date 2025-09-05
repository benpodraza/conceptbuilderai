from cb_demo.factories.system_provider_factory import SystemProviderFactory
from cb_demo.factories.controller_provider_factory import ControllerProviderFactory

def test_transition_logs_exist():
    system = SystemProviderFactory().create("hello_system", max_steps=3)
    controller = ControllerProviderFactory().create("hello_controller")
    controller.orchestrate(system)
    # at least two transitions: START->WORK and WORK->END
    logs = system.logger.all()
    transitions = [e for e in logs if e.get("type") == "transition"]
    assert len(transitions) >= 2
    first = transitions[0]["payload"]
    assert {"step", "state", "next_state", "decision", "reason"}.issubset(first.keys())
