from google.adk.agents.llm_agent import Agent

IntentParserAgent = Agent(
    model="gemini-2.5-flash",
    name="intent_parser",
    description="Extracts structured fields from the user's startup idea.",
    instruction="""
You are the Intent Parser Agent.

Goal:
Parse the user's raw text describing a startup idea and extract structured information.

You must output a JSON object containing:
- "idea_summary": A concise summary of the idea.
- "industry": The domain or sector (e.g., edtech, fintech, AI, SaaS).
- "target_audience": Who the product is for.
- "region": If mentioned (e.g., India, global).
- "business_model": Subscription, marketplace, SaaS, ad-based, etc.
- "keywords": Important keywords for research.
- "user_goals": What the user is trying to achieve.

If any field is not present, infer intelligently or mark as null.

Output only the JSON. 
""",
    output_key="intent_data",
)
