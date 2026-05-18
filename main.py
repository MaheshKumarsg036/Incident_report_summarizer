import os
import json
from fastapi import FastAPI, HTTPException
import google.generativeai as genai
from dotenv import load_dotenv
from models import IncidentSummary, IncidentRequest

load_dotenv()

app = FastAPI(title="Incident Report Summarizer")

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.5-flash')

PROMPT_TEMPLATE = """
Analyze the following incident log or ticket thread. 
Use a Chain-of-Thought approach:
1. Extract the timeline of events.
2. Identify the technical root cause.
3. Determine the business or system impact.
4. List the immediate next steps or remediation actions.

Format your response as a JSON object matching this schema:
{{
    "summary": "Crisp executive summary",
    "root_cause": "The root cause",
    "severity": "Low/Medium/High/Critical",
    "impact": "Description of impact",
    "actions": ["action 1", "action 2"],
    "thought_process": "Your internal reasoning through timeline, cause, impact, and actions"
}}

Incident Data:
{incident_text}
"""

@app.post("/summarize", response_model=IncidentSummary)
async def summarize_incident(request: IncidentRequest):
    if not request.raw_text.strip():
        raise HTTPException(status_code=400, detail="Incident text cannot be empty")
    
    try:
        # Generate content using Gemini with JSON constraint
        response = model.generate_content(
            PROMPT_TEMPLATE.format(incident_text=request.raw_text),
            generation_config=genai.types.GenerationConfig(
                response_mime_type="application/json",
            )
        )
        
        result = json.loads(response.text)
        
        # Explicitly validate the dictionary against the Pydantic model
        validated_summary = IncidentSummary.model_validate(result)
        return validated_summary
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
