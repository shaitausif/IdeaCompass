# IdeaCompass AI — Multi-Agent Startup Research System (Google ADK)

### IdeaCompass is a multi-agent system built using the Google Agent Development Kit (ADK).
It provides deep startup analysis, competitor mapping, market sizing, and productivity automations through Notion and Gmail MCP servers.

## Features
1. Normal Mode (Default)

- General business insight

- Light strategic analysis

- Financial reasoning

- No tools called

2. Research Mode (Multi-Agent Pipeline)

- Triggered only when the user explicitly asks for deep analysis.

- Pipeline includes:

- IntentParserAgent

- DataCollectorAgent (Google Search)

- TrendAnalyzerAgent

- CompetitorMapperAgent

- MarketSizingAgent

- ReportComposerAgent

3. Notion Automation

- Create pages

- Update pages

- Search pages

- Write arbitrary content

- Store research reports

4. Gmail Automation

- Send emails

- Search inbox

- Read messages

- Summarize threads

- Create drafts

## Architecture
### High-Level
```
root_agent (IdeaCompass)
│
├── Research Mode → use_research_pipeline
│   ├── IntentParserAgent
│   ├── DataCollectorAgent
│   ├── TrendAnalyzerAgent
│   ├── CompetitorMapperAgent
│   ├── MarketSizingAgent
│   └── ReportComposerAgent
│
├── Notion Mode → write_to_notion
└── Email Mode  → send_email

Research Pipeline Flow
CoordinatorAgent (SequentialAgent)
│
├── ParallelResearchTeam (ParallelAgent)
│   ├── IntentParserAgent
│   ├── DataCollectorAgent
│   ├── TrendAnalyzerAgent
│   └── CompetitorMapperAgent
│
├── MarketSizingAgent
└── ReportComposerAgent → final_report
```

### Folder Structure
```
ideacompass_ai/
│
├── agent.py                   # root_agent (ADK entry file)
│
├── agents/
│   ├── __init__.py
│   ├── intent_parser.py
│   ├── data_collector.py
│   ├── trend_analyzer.py
│   ├── competitor_mapper.py
│   ├── market_sizing.py
│   ├── report_composer.py
│   ├── notion_writer.py
│   └── email_sender.py
│
└── tools/                     # optional future MCP tools
```

### Required

ideacompass_ai/__init__.py must contain:
```
from .agent import root_agent
```

### Setup
#### Install dependencies
```
pip install -r requirements.txt
```

#### Install MCP servers

Notion MCP
```
npm install -g @notionhq/notion-mcp-server
```

Gmail MCP
```
npm install -g @gongrzhe/server-gmail-autoauth-mcp
```

#### Environment Variables

Create .env:

```
NOTION_TOKEN=your_notion_token_here
```

#### Run ADK Web UI
```
adk web
```

#### Example Prompts
```
Run full analysis
Analyze this idea: an app that auto-reorders inventory for small grocery shops.
```

#### Save to Notion
```
Save this analysis to a Notion page called "Inventory Automation Analysis".
```

#### Send email
```
Email a summary of this research to someone@example.com.
```

#### Testing MCP Servers

Notion

```
npx @notionhq/notion-mcp-server
```

Gmail

```
npx @gongrzhe/server-gmail-autoauth-mcp
```