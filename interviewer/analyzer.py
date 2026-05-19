import json
from services.gemini_client import send_prompt


def analyze_transcript(topic: str, history: list[dict]) -> dict:
    transcript = ""
    for i, turn in enumerate(history, 1):
        transcript += f"Q{i}: {turn['question']}\n"
        transcript += f"A{i}: {turn['answer']}\n\n"

    prompt = f"""Analyze this interview and respond with ONLY a valid JSON object, no markdown, no backticks, no explanation.
    The interview was conducted "{topic}"

    {transcript}
    Your response should follow the following format:

    {{ 
    "name": [name], -- interviewee's entered name
    "occupation": [ocupation], -- interviewee's entered occupation
    "summary": [summary], -- a short summary, a sentence or a few sentences.
    "themes": ["theme 1", "theme 2", "theme 3", ...], -- themes present in the interview, should be a word or a few words
    "sentiment_score": <integer from 0 (very negative) to 10 (very positive)>, -- just the number
    "sentiment": "positive" | "mixed" | "negative", -- converted from the score above; [0,  3] -> negative; [4, 6] -> mixed, [7, 10] -> positive
    "key_points": ["key point 1", "key point 2", "key point 3"], -- each key point should be main ideas summarized in a couple of words, without punctuation and uncapitalized unless there are things like names
    "keywords": ["word1", "word2", "word3", "word4", "word5", ...] -- just simple words, uncapitalized unless there are things like names
    "additional_observations": [additional observation] --optional, if you think there is something worth mentioning that is not fit to other categories, it should be either the empty string "" if there is nothing worth mentioning, or a sentence.
    }}

    """

    raw = send_prompt(prompt)

    return _parse_response(raw)


def _parse_response(raw: str) -> dict:
    try:
        cleaned = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        return json.loads(cleaned)
    except (json.JSONDecodeError, AttributeError):
        return {
            "name": "",
            "occupation": "",
            "summary": raw,
            "themes": [],
            "sentiment": "unknown",
            "sentiment_score": 0,
            "key_points": [],
            "keywords": [],
            "additional_observations": "",
        }