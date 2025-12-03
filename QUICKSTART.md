# ContentPlannerAgency - Quick Start Guide

Get your agency running in under 5 minutes!

## 📦 Installation (2 minutes)

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.template .env
# Edit .env and add your OPENAI_API_KEY
```

## 🚀 Run Your First Content Plan (2 minutes)

### Option 1: Interactive Mode (Recommended for First Use)

```bash
python agency.py
```

When prompted, paste this example brief:

```
Brand: TechFlow
Audience: Software developers and tech leads aged 28-45
Goals: Increase newsletter signups and drive GitHub stars
Platforms: LinkedIn, Twitter
Tone: Technical but approachable, helpful, community-focused
Notes: Focus on developer productivity and open-source tools
```

### Option 2: Automated Workflow

```bash
python workflows/content_plan_workflow.py
```

This runs with a pre-configured example brief.

## 📊 What Happens Next?

The agency will:

1. ✅ **ClientIntakeAgent** - Structure your brief into JSON
2. ✅ **ContentStrategistAgent** - Create 30-day content calendar
3. ✅ **HookSpecialistAgent** - Generate 3 hooks per post
4. ✅ **CopywriterAgent** - Write captions, CTAs, hashtags
5. ✅ **ReviewerAgent** - Score and improve content (aim for 7+/10)
6. ✅ **ExporterAgent** - Export to Airtable

⏱️ **Processing Time**: 5-15 minutes depending on OpenAI API speed

## 📤 Airtable Export (Optional)

To enable Airtable export:

1. **Create Airtable Account**: https://airtable.com
2. **Get API Token**: https://airtable.com/create/tokens
3. **Create Base** with table fields (see README.md)
4. **Update .env**:
   ```
   AIRTABLE_API_KEY=your_token_here
   AIRTABLE_BASE_ID=appXXXXXXXXXXXXXX
   AIRTABLE_TABLE_NAME=Content_Calendar
   ```

## ✅ Validate Installation

```bash
python VALIDATION_TEST.py
```

Should show:
```
Tests Passed: 5/5
✓ All validations passed!
```

## 🐛 Troubleshooting

### "ModuleNotFoundError"
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "OPENAI_API_KEY not found"
Edit `.env` file and add your key:
```
OPENAI_API_KEY=sk-...
```

### Airtable export fails
This is normal if you haven't configured Airtable credentials. The content plan will still be generated and displayed in the terminal.

## 🎯 Expected Output

After completion, you'll have:

- ✅ 30 fully-written social media posts
- ✅ Platform-optimized content (Instagram, LinkedIn, TikTok, etc.)
- ✅ Hooks, captions, CTAs, hashtags for each post
- ✅ Visual direction for designers
- ✅ Quality scores and reviewer notes
- ✅ Content exported to Airtable (if configured)

## 📚 Next Steps

- Read full documentation: `README.md`
- Customize agent instructions: `agentname/instructions.md`
- Modify workflow: `agency.py`
- Add custom tools: `agentname/tools/`

---

**Questions?** Check the [README.md](README.md) for detailed documentation.

**Ready to deploy?** See [main.py](main.py) for deployment options.
