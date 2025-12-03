from agency_swarm import Agent, ModelSettings


contentstrategistagent = Agent(
    name="ContentStrategistAgent",
    description="Creates comprehensive 30-day content strategies with post details",
    instructions="./instructions.md",
    files_folder="./files",
    tools_folder="./tools",
    model="gpt-4o-mini",
    model_settings=ModelSettings(
        temperature=0.3,
    ),
)
