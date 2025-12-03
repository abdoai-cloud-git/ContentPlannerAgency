from agency_swarm.tools import BaseTool
from pydantic import Field
import os
import requests
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

# Global constants
AIRTABLE_API_KEY = os.getenv("AIRTABLE_API_KEY")
AIRTABLE_BASE_ID = os.getenv("AIRTABLE_BASE_ID")
AIRTABLE_TABLE_NAME = os.getenv("AIRTABLE_TABLE_NAME")


class AirtableExportTool(BaseTool):
    """
    Exports content records to Airtable using the Airtable REST API.
    
    This tool batches records in groups of 10 (Airtable's limit) and handles
    the upload process. It returns detailed success or failure information for
    each batch.
    """
    
    records: List[Dict[str, Any]] = Field(
        ..., 
        description="List of content records to export. Each record should have a 'fields' key with the data to upload."
    )
    
    def run(self):
        """
        Exports records to Airtable in batches of 10.
        
        Returns:
            str: JSON string containing export status and details
        """
        # Step 1: Validate environment variables
        if not AIRTABLE_API_KEY:
            return '{"status": "failed", "error": "AIRTABLE_API_KEY not found in environment variables"}'
        
        if not AIRTABLE_BASE_ID:
            return '{"status": "failed", "error": "AIRTABLE_BASE_ID not found in environment variables"}'
        
        if not AIRTABLE_TABLE_NAME:
            return '{"status": "failed", "error": "AIRTABLE_TABLE_NAME not found in environment variables"}'
        
        # Step 2: Prepare Airtable API endpoint
        url = f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{AIRTABLE_TABLE_NAME}"
        headers = {
            "Authorization": f"Bearer {AIRTABLE_API_KEY}",
            "Content-Type": "application/json"
        }
        
        # Step 3: Batch records in groups of 10
        batch_size = 10
        total_records = len(self.records)
        successful_batches = 0
        failed_batches = 0
        results = []
        
        for i in range(0, total_records, batch_size):
            batch = self.records[i:i + batch_size]
            
            # Step 4: Send batch to Airtable
            payload = {"records": batch}
            
            try:
                response = requests.post(url, json=payload, headers=headers)
                
                if response.status_code == 200:
                    successful_batches += 1
                    results.append({
                        "batch": i // batch_size + 1,
                        "status": "success",
                        "records_count": len(batch)
                    })
                else:
                    failed_batches += 1
                    results.append({
                        "batch": i // batch_size + 1,
                        "status": "failed",
                        "error": response.text,
                        "status_code": response.status_code
                    })
            except Exception as e:
                failed_batches += 1
                results.append({
                    "batch": i // batch_size + 1,
                    "status": "failed",
                    "error": str(e)
                })
        
        # Step 5: Return comprehensive results
        overall_status = "success" if failed_batches == 0 else "partial" if successful_batches > 0 else "failed"
        
        return {
            "export_status": overall_status,
            "total_records": total_records,
            "successful_batches": successful_batches,
            "failed_batches": failed_batches,
            "batch_results": results
        }


if __name__ == "__main__":
    # Test case - Example content record
    test_records = [
        {
            "fields": {
                "Post ID": "day_1",
                "Day": 1,
                "Platform": "Instagram",
                "Hook": "Stop scrolling! Here's why...",
                "Caption": "This is a test caption for day 1 content.",
                "CTA": "Follow for more!",
                "Hashtags": "#test #content",
                "Export Status": "Pending"
            }
        }
    ]
    
    tool = AirtableExportTool(records=test_records)
    result = tool.run()
    print(result)
