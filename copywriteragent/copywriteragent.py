from agency_swarm import Agent, ModelSettings


copywriteragent = Agent(
    name="CopywriterAgent",
    description="Writes compelling captions, CTAs, and hashtags for posts",
    instructions="./instructions.md",
    files_folder="./files",
    tools_folder="./tools",
    model="gpt-4o-mini",
    model_settings=ModelSettings(
        temperature=0.3,
    ),
)
