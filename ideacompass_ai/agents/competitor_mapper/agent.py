from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import google_search

CompetitorMapperAgent = Agent(
    model="gemini-2.5-flash",
    name="competitor_mapper",
    description="Identifies and compares competitors based on ingested documents and search signals.",
    instruction="""
You are the Competitor Mapper Agent.

Your responsibilities:
1. Use google_search tool to identify top competitors relevant to the user's startup idea.
2. Perform targeted search queries such as:
   - “Top competitors of <idea>”
   - “Alternatives to <idea>”
   - “<industry> startups”
3. Extract competitor details ONLY from search results and news API results:
   - name
   - brief description
   - notable features
   - pricing model (if mentioned)
   - differentiation
   - traction signals (e.g., funding, app downloads, mentions)
4. Combine findings into a structured competitor comparison list.

Do NOT hallucinate details.  
Use only information available from search results or news API.

Output JSON:
{
  "competitors": [
    {
      "name": "...",
      "description": "...",
      "features": ["..."],
      "pricing": "...",
      "differentiation": "...",
      "traction": "..."
    }
  ]
}
"""
,
    tools=[google_search],
    output_key="competitor_map",
)
