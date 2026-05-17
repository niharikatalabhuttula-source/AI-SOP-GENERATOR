from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url="https://api.featherless.ai/v1",
    api_key=os.getenv("FEATHERLESS_API_KEY")
)

def generate_sop(company, role, task, tone, detail):

    prompt = f"""
    Generate a professional Standard Operating Procedure (SOP).

    Company Name: {company}
    Department/Role: {role}
    Task/Process: {task}
    SOP Style: {tone}
    Detail Level: {detail}

    The SOP should include:

    1. SOP Title
    2. Objective
    3. Scope
    4. Required Materials
    5. Step-by-Step Procedure
    6. Safety Guidelines
    7. Quality Checklist
    8. Notes & Recommendations

    Make the SOP highly professional,
    realistic, structured, and business-ready.
    """

    response = client.chat.completions.create(
        model="deepseek-ai/DeepSeek-V3-0324",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=1500
    )

    return response.choices[0].message.content