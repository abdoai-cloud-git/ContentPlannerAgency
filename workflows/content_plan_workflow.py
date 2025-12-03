"""
Content Planning Workflow Orchestrator

This module provides a programmatic interface to execute the complete
30-day content planning workflow from brief to exported content.

Usage:
    python workflows/content_plan_workflow.py
"""

import asyncio
from agency import create_agency


async def run_content_planning_workflow(client_brief: str):
    """
    Execute the complete content planning workflow.
    
    Args:
        client_brief (str): Free-text client brief with brand details,
                           audience, goals, platforms, tone, etc.
    
    Returns:
        dict: Workflow results including export status
    """
    print("\n" + "="*60)
    print("Starting ContentPlannerAgency Workflow")
    print("="*60 + "\n")
    
    # Step 1: Initialize agency
    print("📋 Step 1: Initializing agency...")
    agency = create_agency()
    print("✓ Agency initialized\n")
    
    # Step 2: Process client brief
    print("📋 Step 2: Processing client brief...")
    print(f"Brief: {client_brief[:100]}..." if len(client_brief) > 100 else f"Brief: {client_brief}")
    print()
    
    # Step 3: Execute workflow
    print("📋 Step 3: Executing content planning workflow...")
    print("This will take several minutes as agents collaborate...")
    print()
    
    response = await agency.get_response(client_brief)
    
    # Step 4: Display results
    print("\n" + "="*60)
    print("Workflow Complete!")
    print("="*60)
    print("\n📊 FINAL RESULTS:\n")
    print(response)
    print("\n" + "="*60 + "\n")
    
    return {
        "status": "completed",
        "response": response
    }


async def main():
    """
    Main workflow execution with example brief.
    """
    # Example client brief
    example_brief = """
    Brand Name: EcoTech Solutions
    
    Audience: Environmentally conscious consumers aged 25-45, tech-savvy professionals 
    interested in sustainable living and green technology innovations.
    
    Goals: Increase brand awareness, drive website traffic, generate leads for our 
    eco-friendly smart home products, and position ourselves as thought leaders in 
    sustainable technology.
    
    Platforms: Instagram, LinkedIn, TikTok
    
    Tone: Professional yet approachable, optimistic, educational, and inspiring. 
    We want to sound like knowledgeable friends helping people make better choices 
    for the planet.
    
    Notes: Launching a new solar panel integration system next month. Focus on 
    practical sustainability tips, behind-the-scenes content, customer success stories, 
    and industry trends. Avoid greenwashing language. Use data and facts to support claims.
    """
    
    # Allow custom brief via command line or use example
    import sys
    if len(sys.argv) > 1:
        # Brief provided as command line argument
        brief = " ".join(sys.argv[1:])
    else:
        # Use example brief
        brief = example_brief
        print("ℹ️  No brief provided. Using example brief.")
        print("   To use your own: python workflows/content_plan_workflow.py 'Your brief here'\n")
    
    # Execute workflow
    results = await run_content_planning_workflow(brief)
    
    # Exit with appropriate status
    if results["status"] == "completed":
        print("✓ Workflow executed successfully!")
        return 0
    else:
        print("✗ Workflow encountered errors.")
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    exit(exit_code)
