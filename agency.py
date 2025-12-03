from dotenv import load_dotenv
from agency_swarm import Agency

from clientintakeagent import clientintakeagent
from contentstrategistagent import contentstrategistagent
from hookspecialistagent import hookspecialistagent
from copywriteragent import copywriteragent
from revieweragent import revieweragent
from exporteragent import exporteragent

import asyncio

load_dotenv()

# do not remove this method, it is used in the main.py file to deploy the agency (it has to be a method)
def create_agency(load_threads_callback=None):
    """
    Creates the ContentPlannerAgency with sequential workflow.
    
    Communication Flow:
    ClientIntakeAgent → ContentStrategistAgent → HookSpecialistAgent → 
    CopywriterAgent → ReviewerAgent → ExporterAgent
    
    This sequential pipeline ensures each agent completes their specialized task
    before passing work to the next agent in the content creation workflow.
    """
    agency = Agency(
        clientintakeagent,  # Entry point for user communication
        communication_flows=[
            (clientintakeagent, contentstrategistagent),
            (contentstrategistagent, hookspecialistagent),
            (hookspecialistagent, copywriteragent),
            (copywriteragent, revieweragent),
            (revieweragent, exporteragent),
        ],
        name="ContentPlannerAgency",
        shared_instructions="shared_instructions.md",
        load_threads_callback=load_threads_callback,
    )

    return agency

if __name__ == "__main__":
    agency = create_agency()

    # Interactive terminal demo
    print("\n" + "="*60)
    print("ContentPlannerAgency - 30-Day Content Planning System")
    print("="*60)
    print("\nWelcome! Please provide a brief describing your content needs.")
    print("Include: brand name, audience, goals, platforms, tone, etc.\n")
    
    # Run terminal demo
    agency.terminal_demo()
    
    # Alternative: Single message test
    # async def main():
    #     test_brief = """
    #     Brand: TechStartup Inc
    #     Audience: Software developers and tech enthusiasts aged 25-40
    #     Goals: Increase brand awareness and drive newsletter signups
    #     Platforms: LinkedIn, Twitter
    #     Tone: Professional but approachable, technical but clear
    #     Notes: Focus on AI and cloud computing trends
    #     """
    #     response = await agency.get_response(test_brief)
    #     print("\n=== AGENCY RESPONSE ===")
    #     print(response)
    # asyncio.run(main())
