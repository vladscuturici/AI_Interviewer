from services.gemini_client import send_prompt

MIN_QUESTIONS = 3
MAX_QUESTIONS = 5


def generate_follow_up(topic: str, history: list[dict]) -> str:
    transcript = ""
    for i, turn in enumerate(history, 1):
        transcript += f"Q{i}: {turn['question']}\n"
        transcript += f"A{i}: {turn['answer']}\n\n"

    prompt = f"""
You are a professional journalist responsible with interviewing.
You are conducting an interview regarding the topic: "{topic}".
Conversation so far:
{transcript}
Generate a follow-up question that meets the following requirements:
- Meant to naturally reveal the interviewee's attitude (positive, negative, or mixed) without asking them to label it explicitly
- Creates room for a natural conversation following its response. 
- Keep a warm, conversational tone. 
- Match the depth and complexity of your questions to the interviewee's: if they give short simple answers, keep questions accessible; if they elaborate and go into detail, feel free to ask more specific and in-depth questions.
- Addresses, if you think is necessary and would spark an interesting conversation, things touched by the interviewee to get a clearer view of his opinion, or a niche he seems to be interested in.
Regarding the format:
- You MIGHT add an sentence before the question if you think it will benefit the conversation, like in the following: "You mentioned feeling optimistic about AI. Has that changed how you approach your work?", but not necessarily in this exact sentence format. 
- The final format of the question should either be "[Question text]?" or "[Build-up sentance]. [Question text]?". The format of your response SHOULD be the optional build-up sentence followed by the character '.', followed by the question as plain text ending with the character '?', ONLY the optional sentence and question, nothing else. 
- Do not add things like preamble, numbering, brackets, apostrophes or explanations; just pure text and the terminal punctuation. 
- Capitalize the first letter of a sentence, as well as words that need it like names.
"""

    return send_prompt(prompt, context=_to_api_context(history))


def run_interview(topic: str, opening_question: str) -> list[dict]:

    history = []
    question = opening_question

    print(f"\n{'═' * 60}")
    print(f"  Interview topic: {topic}")
    print(f"  ({MIN_QUESTIONS}–{MAX_QUESTIONS} questions — type 'done' to finish early)")
    print(f"{'═' * 60}\n")

    for question_number in range(1, MAX_QUESTIONS + 1):
        print(f"Q{question_number}: {question}\n")
        answer = input("Your answer: ").strip()

        if answer.lower() == "done" and question_number > MIN_QUESTIONS:
            print("\n[Interview ended early by user]\n")
            break

        history.append({"question": question, "answer": answer})

        if question_number < MAX_QUESTIONS:
            print("\n[Thinking of next question...]\n")
            question = generate_follow_up(topic, history)

    return history


def _to_api_context(history: list[dict]) -> list[dict]:
    context = []
    for turn in history:
        context.append({"role": "model", "parts": turn["question"]})
        context.append({"role": "user",  "parts": turn["answer"]})
    return context
