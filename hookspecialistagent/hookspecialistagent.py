from agency_swarm import Agent, ModelSettings


hookspecialistagent = Agent(
    name="HookSpecialistAgent",
    description="Generates engaging, platform-optimized hooks for content",
    instructions="./instructions.md",
    files_folder="./files",
    tools_folder="./tools",
    model="gpt-4o-mini",
    model_settings=ModelSettings(
        temperature=0.3,
    ),
)
