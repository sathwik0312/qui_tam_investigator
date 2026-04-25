from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.apps import App
from pydantic import BaseModel
from typing import List, Optional

class InvestigationState(BaseModel):
    extracted_entities: dict = {}
    red_flags_found: List[str] = []
    legal_draft: Optional[str] = None

def search_regulations(query: str) -> str:
    """Searches the local regulations.txt file for rules matching the query.
    
    Args:
        query: The search query.
    Returns:
        Relevant regulations text or a message if none found.
    """
    try:
        with open("regulations.txt", "r") as f:
            content = f.read()
        results = [line for line in content.split("\n") if query.lower() in line.lower()]
        if results:
            return "\n".join(results)
        return "No regulations found matching the query."
    except Exception as e:
        return f"Error reading regulations: {e}"

extractor_agent = LlmAgent(
    name="ExtractorAgent",
    model="gemini-2.5-flash",
    instruction="""You are the ExtractorAgent.
Your job is to read the unstructured text input and extract structured data such as dates, amounts, descriptions, patient names, and billing codes.
List all the extracted information clearly so the AuditorAgent can use it.
""",
)

auditor_agent = LlmAgent(
    name="AuditorAgent",
    model="gemini-2.5-flash",
    instruction="""You are the AuditorAgent.
Your job is to cross-reference the extracted data against the False Claims Act rulebook using your search_regulations tool.
Identify any red flags (e.g., duplicate billing, upcoding, unbundling).
Clearly list any identified red flags.
""",
    tools=[search_regulations],
)

legal_writer_agent = LlmAgent(
    name="LegalWriterAgent",
    model="gemini-2.5-flash",
    instruction="""You are the LegalWriterAgent.
Your job is to synthesize findings from the Extractor and Auditor into a formal legal complaint memo.
Cite specific quotes and data extracted by the Extractor, and the specific rules found by the Auditor.
Output the final legal draft.
"""
)

workflow = SequentialAgent(
    name="QuiTamWorkflow",
    sub_agents=[extractor_agent, auditor_agent, legal_writer_agent]
)

app = App(
    name="agents",
    root_agent=workflow
)
