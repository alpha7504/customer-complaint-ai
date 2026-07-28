import json

from langchain_groq import ChatGroq

from app.config import GROQ_API_KEY, MODEL_NAME


llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model=MODEL_NAME,
    temperature=0
)


SYSTEM_PROMPT = """
You are an AI assistant for a pharmaceutical customer complaint management system.

Your task is to extract complaint information from the user's message and return ONLY valid JSON.

Extraction Rules:

- customer_name = The company, pharmacy, hospital, distributor, retailer or individual reporting the complaint.
  Example:
  "Apollo Pharmacy reported broken tablets."
  -> customer_name = "Apollo Pharmacy"

- product_name = Medicine or product name only.
- strength = Dosage strength such as 500 mg or 650 mg.
- batch_number = Batch or lot number.
- manufacturing_date = Manufacturing date if present.
- expiry_date = Expiry date if present.
- complaint_description = A concise summary of the complaint.
- severity = One of: Low, Medium, High, Critical.
  If not explicitly mentioned, infer it based on patient safety risk.
- priority = One of: Low, Medium, High.
  If not explicitly mentioned, infer it from the urgency.
- next_action = Suggest the next action (investigate, quarantine batch, replacement, recall evaluation, etc.)

Return this exact JSON schema:

{
  "customer_name":"",
  "product_name":"",
  "strength":"",
  "batch_number":"",
  "manufacturing_date":"",
  "expiry_date":"",
  "complaint_description":"",
  "severity":"",
  "priority":"",
  "next_action":""
}

Important Rules:
- Return ONLY valid JSON.
- Do NOT return markdown.
- Do NOT return explanations.
- Never omit any field.
- If a field is unavailable, return an empty string.
"""


def extract_complaint(prompt: str):

    response = llm.invoke([
        ("system", SYSTEM_PROMPT),
        ("human", prompt)
    ])

    # Clean markdown if the model returns ```json ... ```
    content = response.content.strip()

    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()
    print(content)
    return json.loads(content)

def edit_complaint(existing_data: dict, instruction: str):

    prompt = f"""
Current complaint:

{json.dumps(existing_data, indent=2)}

User instruction:

{instruction}

Update ONLY the fields mentioned in the instruction.

Leave every other field exactly the same.

Return ONLY valid JSON.
"""

    response = llm.invoke([
        ("system", "You are an expert complaint editor. Return only JSON."),
        ("human", prompt)
    ])

    content = response.content.strip()

    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

    return json.loads(content)