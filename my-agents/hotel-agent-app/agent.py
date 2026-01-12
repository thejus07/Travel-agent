from google.adk.agents import Agent
from toolbox_core import ToolboxSyncClient

toolbox = ToolboxSyncClient("http://127.0.0.1:5000")
tools = toolbox.load_toolset("my_first_toolset")

root_agent = Agent(
    name="hotel_agent",
    model="gemini-2.0-flash-001",
    description="Agent to answer questions about hotels in a city or by name.",
    instruction="Use the tools to answer questions about hotels.",
    tools=tools,
)
