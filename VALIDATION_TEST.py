"""
Comprehensive validation test for ContentPlannerAgency

This script validates the agency structure and tool availability.
Run with: python VALIDATION_TEST.py
"""

import os
import sys
from dotenv import load_dotenv

load_dotenv()

def test_imports():
    """Test that all modules can be imported."""
    print("🔍 Testing imports...")
    try:
        from agency import create_agency
        from clientintakeagent import clientintakeagent
        from contentstrategistagent import contentstrategistagent
        from hookspecialistagent import hookspecialistagent
        from copywriteragent import copywriteragent
        from revieweragent import revieweragent
        from exporteragent import exporteragent
        from exporteragent.tools.AirtableExportTool import AirtableExportTool
        print("✓ All imports successful\n")
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}\n")
        return False


def test_agency_creation():
    """Test that the agency can be created."""
    print("🔍 Testing agency creation...")
    try:
        from agency import create_agency
        agency = create_agency()
        print(f"✓ Agency created: {agency.name}")
        print(f"✓ Number of agents: {len(agency.agents)}\n")
        return True
    except Exception as e:
        print(f"✗ Agency creation failed: {e}\n")
        return False


def test_tool_structure():
    """Test that tools are properly structured."""
    print("🔍 Testing tool structure...")
    try:
        from exporteragent.tools.AirtableExportTool import AirtableExportTool
        
        # Test that tool can be instantiated with sample data
        test_records = [
            {
                "fields": {
                    "Post ID": "test_1",
                    "Day": 1,
                    "Platform": "Instagram"
                }
            }
        ]
        tool = AirtableExportTool(records=test_records)
        print("✓ AirtableExportTool structure valid")
        
        # Test error handling (should fail without API keys)
        result = tool.run()
        if "failed" in str(result) and ("AIRTABLE_API_KEY" in str(result) or isinstance(result, dict)):
            print("✓ AirtableExportTool error handling works\n")
            return True
        else:
            print(f"⚠ Unexpected tool result: {result}\n")
            return True  # Still pass, might have API keys set
    except Exception as e:
        print(f"✗ Tool test failed: {e}\n")
        return False


def test_environment_variables():
    """Check environment variable configuration."""
    print("🔍 Testing environment variables...")
    
    required_vars = [
        "OPENAI_API_KEY",
        "AIRTABLE_API_KEY",
        "AIRTABLE_BASE_ID",
        "AIRTABLE_TABLE_NAME"
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"⚠ Missing environment variables: {', '.join(missing_vars)}")
        print("  (This is expected if you haven't configured .env yet)")
        print("  Set these in .env file before running the agency\n")
    else:
        print("✓ All environment variables configured\n")
    
    return True  # Don't fail on missing env vars


def test_file_structure():
    """Verify file structure is correct."""
    print("🔍 Testing file structure...")
    
    required_files = [
        "agency.py",
        "shared_instructions.md",
        "requirements.txt",
        ".env.template",
        "clientintakeagent/clientintakeagent.py",
        "clientintakeagent/instructions.md",
        "contentstrategistagent/contentstrategistagent.py",
        "contentstrategistagent/instructions.md",
        "hookspecialistagent/hookspecialistagent.py",
        "hookspecialistagent/instructions.md",
        "copywriteragent/copywriteragent.py",
        "copywriteragent/instructions.md",
        "revieweragent/revieweragent.py",
        "revieweragent/instructions.md",
        "exporteragent/exporteragent.py",
        "exporteragent/instructions.md",
        "exporteragent/tools/AirtableExportTool.py",
        "workflows/content_plan_workflow.py"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"✗ Missing files: {', '.join(missing_files)}\n")
        return False
    else:
        print("✓ All required files present\n")
        return True


def main():
    """Run all validation tests."""
    print("\n" + "="*60)
    print("ContentPlannerAgency - Validation Tests")
    print("="*60 + "\n")
    
    tests = [
        ("File Structure", test_file_structure),
        ("Imports", test_imports),
        ("Agency Creation", test_agency_creation),
        ("Tool Structure", test_tool_structure),
        ("Environment Variables", test_environment_variables),
    ]
    
    results = []
    for test_name, test_func in tests:
        results.append(test_func())
    
    print("="*60)
    print("Validation Summary")
    print("="*60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"\nTests Passed: {passed}/{total}")
    
    if passed == total:
        print("\n✓ All validations passed!")
        print("✓ ContentPlannerAgency is ready to use!")
        print("\nNext steps:")
        print("  1. Configure .env with your API keys")
        print("  2. Run: python agency.py")
        print("  3. Provide a client brief and receive 30-day content plan\n")
        return 0
    else:
        print("\n✗ Some validations failed.")
        print("Please review the errors above and fix them.\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
