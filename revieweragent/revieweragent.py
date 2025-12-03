from agency_swarm import Agent, ModelSettings


revieweragent = Agent(
    name="ReviewerAgent",
    description="Reviews and improves content with scoring and feedback",
    instructions="./instructions.md",
    files_folder="./files",
    tools_folder="./tools",
    model="gpt-4o-mini",
    model_settings=ModelSettings(
        temperature=0.3,
    ),
)
