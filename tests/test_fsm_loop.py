from cb_demo.factories.controller_provider_factory import ControllerProviderFactory
from cb_demo.factories.system_provider_factory import SystemProviderFactory
from cb_demo.factories.agent_provider_factory import AgentProviderFactory
from cb_demo.factories.tool_provider_factory import ToolProviderFactory
from cb_demo.factories.score_provider_factory import ScoreProviderFactory
from cb_demo.factories.prompt_provider_factory import PromptProviderFactory

def test_fsm_happy_path():
    controller = ControllerProviderFactory().create("hello_controller")

    tool = ToolProviderFactory().create("hello_tool")
    scorer = ScoreProviderFactory().create("hello_score")
    prompt = PromptProviderFactory().create("hello_prompt")
    agent = AgentProviderFactory().create("hello_agent", tool=tool, scorer=scorer, prompt=prompt)

    system = SystemProviderFactory().create("hello_system", agent=agent, max_steps=4)
    out = controller.orchestrate(system)

    assert out.state.value == "END"
    assert out.step <= 4
    assert out.done is True
