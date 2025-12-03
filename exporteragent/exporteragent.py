from agency_swarm import Agent, ModelSettings


exporteragent = Agent(
    name="ExporterAgent",
    description="Exports final content to Airtable and other platforms",
    instructions="./instructions.md",
    files_folder="./files",
    tools_folder="./tools",
    model="gpt-4o-mini",
    model_settings=ModelSettings(
        temperature=0.3,
    ),
)
