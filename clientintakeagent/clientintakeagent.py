from agency_swarm import Agent, ModelSettings


clientintakeagent = Agent(
    name="ClientIntakeAgent",
    description="Processes client briefs and converts them into structured JSON profiles",
    instructions="./instructions.md",
    files_folder="./files",
    tools_folder="./tools",
    model="gpt-4o-mini",
    model_settings=ModelSettings(
        temperature=0.3,
    ),
)
