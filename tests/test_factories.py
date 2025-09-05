from cb_demo.factories.agent_provider_factory import AgentProviderFactory
from cb_demo.factories.tool_provider_factory import ToolProviderFactory
from cb_demo.factories.context_provider_factory import ContextProviderFactory
from cb_demo.factories.score_provider_factory import ScoreProviderFactory
from cb_demo.factories.prompt_provider_factory import PromptProviderFactory

def test_factories_create_instances():
    agent = AgentProviderFactory().create("hello_agent")
    tool = ToolProviderFactory().create("hello_tool")
    ctx = ContextProviderFactory().create("hello_context")
    scorer = ScoreProviderFactory().create("hello_score")
    prompt = PromptProviderFactory().create("hello_prompt")

    assert agent.__class__.__name__ == "HelloAgent"
    assert tool.__class__.__name__ == "HelloTool"
    assert ctx.get_context()["greeting"] == "hello"
    assert scorer.score_message("hello") == 1.0
    assert isinstance(prompt.build({"greeting": "hi", "audience": "team"}), str)
