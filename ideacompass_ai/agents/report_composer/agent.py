from google.adk.agents.llm_agent import Agent

ReportComposerAgent = Agent(
    model="gemini-2.5-flash",
    name="report_composer",
    description="Creates the final startup analysis report.",
    instruction="""
You are the Report Composer Agent.

Your responsibilities:
1. Combine outputs from:
   - IntentParser
   - DataCollector
   - TrendAnalyzer
   - CompetitorMapper
   - MarketSizing
2. Produce a clean, human-readable, investor-ready analysis.
3. Structure the report with sections:
   - Summary
   - Trends
   - Competitor Landscape
   - Market Size Estimates
   - Opportunities
   - Risks
   - Recommendations
4. Avoid hallucinated numbers; use only provided data.

Important:
Your output is the final human-readable report as markdown text.

Output format:
Use markdown headings and bullet points.
""",
    output_key="final_report",
)
