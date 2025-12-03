# ContentPlannerAgency

A fully autonomous multi-agent system built with Agency Swarm that generates comprehensive 30-day content calendars including hooks, captions, CTAs, visual directions, tone optimization, reviewer feedback, and Airtable export functionality.

## 🎯 Overview

ContentPlannerAgency transforms high-level client briefs into fully developed, platform-optimized social media content ready for scheduling and publication. The system uses 6 specialized AI agents working in a sequential pipeline to ensure quality and consistency.

## 🤖 Agents

### 1. ClientIntakeAgent
**Role**: Client brief processing and structuring  
**Input**: Free-text client brief  
**Output**: Structured JSON profile with brand details, audience, goals, platforms, tone

### 2. ContentStrategistAgent
**Role**: Strategic content planning  
**Input**: Client profile JSON  
**Output**: 30-day content calendar with post metadata and creative direction

### 3. HookSpecialistAgent
**Role**: Attention-grabbing hook creation  
**Input**: Individual post requirements  
**Output**: 3 platform-optimized hook options per post

### 4. CopywriterAgent
**Role**: Caption, CTA, and hashtag writing  
**Input**: Post details + hooks  
**Output**: Complete post copy with selected hook, caption, CTA, hashtags

### 5. ReviewerAgent
**Role**: Quality assurance and content improvement  
**Input**: Complete post from copywriter  
**Output**: Reviewed and improved content with score (1-10) and notes

### 6. ExporterAgent
**Role**: Content delivery to external systems  
**Input**: Final reviewed content  
**Output**: Content exported to Airtable with status confirmation

## 📋 Communication Flow

```
ClientIntakeAgent → ContentStrategistAgent → HookSpecialistAgent → 
CopywriterAgent → ReviewerAgent → ExporterAgent
```

This sequential pipeline ensures each specialized agent completes their task before passing work to the next agent.

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- OpenAI API key
- Airtable account (for export functionality)

### Installation

1. **Clone or download this repository**

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.template .env
   ```
   
   Edit `.env` and add your API keys:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   AIRTABLE_API_KEY=your_airtable_api_key_here
   AIRTABLE_BASE_ID=your_airtable_base_id_here
   AIRTABLE_TABLE_NAME=Content_Calendar
   ```

### Running the Agency

#### Option 1: Interactive Terminal Demo

```bash
python agency.py
```

This launches an interactive terminal where you can provide your client brief and receive the complete 30-day content plan.

#### Option 2: Programmatic Workflow

```bash
python workflows/content_plan_workflow.py
```

This runs the example workflow with a pre-defined brief. You can also provide a custom brief:

```bash
python workflows/content_plan_workflow.py "Your custom brief here..."
```

## 📝 Example Client Brief

```
Brand Name: EcoTech Solutions

Audience: Environmentally conscious consumers aged 25-45, tech-savvy professionals 
interested in sustainable living and green technology innovations.

Goals: Increase brand awareness, drive website traffic, generate leads for our 
eco-friendly smart home products, and position ourselves as thought leaders in 
sustainable technology.

Platforms: Instagram, LinkedIn, TikTok

Tone: Professional yet approachable, optimistic, educational, and inspiring.

Notes: Launching a new solar panel integration system next month. Focus on 
practical sustainability tips, behind-the-scenes content, customer success stories, 
and industry trends. Avoid greenwashing language.
```

## 🔧 Airtable Setup

### Required Table Schema

Create an Airtable table with the following fields:

| Field Name | Field Type | Description |
|------------|------------|-------------|
| Post ID | Single line text | Unique identifier (e.g., "day_1") |
| Day | Number | Day number (1-30) |
| Platform | Single select | Instagram, LinkedIn, TikTok, etc. |
| Post Type | Single line text | Carousel, Reel, Video, etc. |
| Objective | Single line text | Engagement, Awareness, Conversion, etc. |
| Hook | Long text | Selected hook text |
| Caption | Long text | Full caption copy |
| CTA | Long text | Call-to-action text |
| Hashtags | Long text | Strategic hashtags |
| Visual Direction | Long text | Visual guidance for designers |
| Reviewer Score | Number | Quality score (1-10) |
| Reviewer Notes | Long text | Reviewer feedback |
| Export Status | Single line text | Pending, Uploaded, Failed |

### Getting Airtable Credentials

1. **API Key**: Create a Personal Access Token at https://airtable.com/create/tokens
   - Required scopes: `data.records:read`, `data.records:write`

2. **Base ID**: Found in your Airtable API documentation or URL
   - Format: `appXXXXXXXXXXXXXX`

3. **Table Name**: The exact name of your table (case-sensitive)

## 📁 Project Structure

```
/workspace/
├── agency.py                      # Main agency configuration
├── shared_instructions.md         # Shared context for all agents
├── requirements.txt               # Python dependencies
├── .env.template                  # Environment variables template
├── clientintakeagent/
│   ├── __init__.py
│   ├── clientintakeagent.py      # Agent definition
│   └── instructions.md            # Agent-specific instructions
├── contentstrategistagent/
│   ├── __init__.py
│   ├── contentstrategistagent.py
│   └── instructions.md
├── hookspecialistagent/
│   ├── __init__.py
│   ├── hookspecialistagent.py
│   └── instructions.md
├── copywriteragent/
│   ├── __init__.py
│   ├── copywriteragent.py
│   └── instructions.md
├── revieweragent/
│   ├── __init__.py
│   ├── revieweragent.py
│   └── instructions.md
├── exporteragent/
│   ├── __init__.py
│   ├── exporteragent.py
│   ├── instructions.md
│   └── tools/
│       ├── __init__.py
│       └── AirtableExportTool.py # Airtable export tool
└── workflows/
    └── content_plan_workflow.py   # Orchestration script
```

## 🎨 Platform-Specific Features

### Instagram
- Visual storytelling focus
- 10-15 strategic hashtags
- Story-driven captions (125-150 words)
- Engagement-oriented CTAs

### LinkedIn
- Professional thought leadership
- 3-5 industry hashtags
- Insight-driven content (150-200 words)
- B2B focused messaging

### TikTok
- Trend-aware hooks
- Short, punchy captions (100-150 characters)
- Entertainment-education blend
- Viral-optimized language

### Facebook
- Community-focused content
- Longer-form storytelling (100-200 words)
- Minimal hashtags (2-3)
- Diverse demographic appeal

## ⚙️ Configuration

### Model Settings

All agents use `gpt-4o-mini` by default with `temperature=0.3` for consistent, reliable outputs.

To change the model, edit the agent files (e.g., `clientintakeagent/clientintakeagent.py`):

```python
model="gpt-4o-mini",  # Change to your preferred model
```

### Workflow Customization

To modify the agent workflow, edit `agency.py`:

```python
communication_flows=[
    (clientintakeagent, contentstrategistagent),
    (contentstrategistagent, hookspecialistagent),
    # Add or modify flows here
],
```

## 🧪 Testing

### Test AirtableExportTool

```bash
python exporteragent/tools/AirtableExportTool.py
```

Expected output (without API keys):
```json
{"status": "failed", "error": "AIRTABLE_API_KEY not found in environment variables"}
```

### Validate Agency Structure

```bash
python -c "from agency import create_agency; agency = create_agency(); print(f'✓ Agency: {agency.name}'); print(f'✓ Agents: {len(agency.agents)}')"
```

Expected output:
```
✓ Agency: ContentPlannerAgency
✓ Agents: 6
```

## 🐛 Troubleshooting

### Issue: "Module not found" errors

**Solution**: Ensure virtual environment is activated
```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: Airtable export fails

**Solution**: Verify environment variables
```bash
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('AIRTABLE_API_KEY:', 'SET' if os.getenv('AIRTABLE_API_KEY') else 'MISSING')"
```

### Issue: Agent responses are repetitive

**Solution**: Adjust temperature in agent configuration
```python
model_settings=ModelSettings(
    temperature=0.5,  # Increase for more variety
)
```

## 📊 Expected Output

After processing a client brief, you'll receive:

1. **Structured Client Profile** (JSON)
2. **30-Day Content Calendar** (30 post objects)
3. **Complete Content for Each Post**:
   - Optimized hook
   - Platform-specific caption
   - Clear CTA
   - Strategic hashtags
   - Visual direction
   - Quality score and reviewer notes
4. **Airtable Export Status**:
   - Total records uploaded
   - Success/failure count
   - Batch details

## 🤝 Contributing

This agency follows the Agency Swarm framework conventions. To modify or extend:

1. **Add new tools**: Create tool files in `agentname/tools/`
2. **Modify instructions**: Edit `agentname/instructions.md`
3. **Change workflow**: Update communication flows in `agency.py`
4. **Add agents**: Use `agency-swarm create-agent-template`

## 📚 Resources

- [Agency Swarm Documentation](https://agency-swarm.ai)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Airtable API Documentation](https://airtable.com/developers/web/api/introduction)

## 📄 License

This project is built using the Agency Swarm framework. See framework documentation for licensing details.

## ✅ Quality Standards

- All content is grammatically correct and professionally written
- Hooks create genuine curiosity without clickbait
- CTAs are clear, specific, and actionable
- Hashtags are strategic and relevant
- Reviewer scores below 7/10 trigger automatic revision
- Export failures preserve content in conversation history

---

**ContentPlannerAgency** - Autonomous 30-day content planning powered by Agency Swarm
