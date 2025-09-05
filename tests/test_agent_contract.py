from cb_demo.factories.agent_provider_factory import AgentProviderFactory

def test_agent_contract_defaults():
    agent = AgentProviderFactory().create("hello_agent")
    out = agent.run(input={})
    assert out.score is not None
    assert out.agent_type == "HelloAgent"
