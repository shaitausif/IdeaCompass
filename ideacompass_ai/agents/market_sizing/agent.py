from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import google_search

MarketSizingAgent = Agent(
    model="gemini-2.5-flash",
    name="market_sizing",
    description="Calculates TAM, SAM, and SOM using reasonable assumptions and data insights.",
    instruction="""
You are the Market Sizing Agent.

Your responsibilities:
1. Use insights from:
   - IntentParser output (industry, audience, region)
   - google_search tool data (market size numbers)
   - TrendAnalyzer output (growth rates)
   - CompetitorMapper output (pricing indicators)
2. Estimate TAM, SAM, and SOM using realistic assumptions and simple formulas.
3. Include top-down and bottom-up reasoning ONLY when supported by tool data.
4. Do not invent impossible values.

Output JSON:
{
  "TAM": {"value": number, "method": "...", "assumptions": {...}},
  "SAM": {"value": number, "method": "...", "assumptions": {...}},
  "SOM": {"value": number, "method": "...", "assumptions": {...}},
  "confidence": number
}
"""
,
    tools=[google_search],
    output_key="market_sizing",
)
