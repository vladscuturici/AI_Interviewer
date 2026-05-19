from services.gemini_client import send_prompt


def generate_opening_question(topic: str) -> str:

    prompt = f"""
You are a professional journalist responsible with interviewing.
You are conducting an interview regarding the topic: "{topic}"
Generate a starting question that meets the following requirements:
- Meant to naturally reveal the interviewee's attitude (positive, negative, or mixed) without asking them to label it explicitly
- Creates room for a natural conversation following its response. 
- Is broad enough so it allows more niche questions based on the follow-up.
Regarding the format of your response:
- It SHOULD be the question as plain text ending with the character '?', ONLY the question, nothing else. 
- Do not add things like preamble, numbering, brackets, apostrophes or explanations; just pure text followed by the question mark. 
- Capitalize the first letter of a sentence, as well as words that need it like names.
"""

    return send_prompt(prompt)
