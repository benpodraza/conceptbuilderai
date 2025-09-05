import pytest
from cb_demo.providers.tool_provider_base import ToolProviderBase
from cb_demo.schemas import ToolOutput

class BadTool(ToolProviderBase):
    def _run(self, **kwargs):
        # Invalid: missing/empty summary
        return ToolOutput(return_code=0, summary="")

def test_tool_requires_nonempty_summary():
    with pytest.raises(ValueError):
        BadTool(provider_id="bad").run()
