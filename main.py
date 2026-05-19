from interviewer.planner import generate_opening_question
from interviewer.conductor import run_interview
from interviewer.analyzer import analyze_transcript
from storage.saver import save_interview


SUGGESTED_TOPICS = [
    "AI in the workplace",
    "AI and creativity",
    "AI in scientific research",
]


def print_banner():
    print("\n" + "═" * 60)
    print("          AI INTERVIEWER")
    print("  An AI-powered tool that conducts and analyzes interviews")
    print("═" * 60)


def pick_topic() -> str:
    print("\nSuggested topics:")
    for i, topic in enumerate(SUGGESTED_TOPICS, 1):
        print(f"  {i}. {topic}")
    print()

    choice = input("Enter a topic number, or type your own topic: ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(SUGGESTED_TOPICS):
        return SUGGESTED_TOPICS[int(choice) - 1]
    return choice


def print_analysis(analysis: dict):
    print("\n" + "═" * 60)
    print("  INTERVIEW ANALYSIS")
    print("═" * 60)
    print(f"\n{analysis.get('name', '')}  —  {analysis.get('occupation', '')}")
    print(f"\nSUMMARY\n{analysis.get('summary', 'N/A')}")

    themes = analysis.get("themes", [])
    if themes:
        print(f"\nTHEMES\n" + "\n".join(f"  • {t}" for t in themes))

    sentiment       = analysis.get("sentiment", "unknown")
    sentiment_score = analysis.get("sentiment_score", "?")
    print(f"\nSENTIMENT  {sentiment.upper()}  (score: {sentiment_score}/10)")

    key_points = analysis.get("key_points", [])
    if key_points:
        print(f"\nKEY POINTS\n" + "\n".join(f"  • {p}" for p in key_points))

    keywords = analysis.get("keywords", [])
    if keywords:
        print(f"\nKEYWORDS\n  {', '.join(keywords)}")
    notes = analysis.get("additional_observations", "")
    if notes:
        print(f"\nOBSERVATIONS\n  {notes}")


def main():
    print_banner()

    topic = pick_topic()
    name = input("Your name: ").strip()
    occupation = input("Your occupation: ").strip()

    if not topic:
        print("No topic entered. Exiting.")
        return

    print(f"\n[Starting interview on: \"{topic}\"]\n")

    print("[Generating opening question...]\n")
    opening_question = generate_opening_question(topic)
    print("Tip: after the 3rd question, type 'done' to finish the interview early.\n")
    history = run_interview(topic, opening_question)

    history = run_interview(topic, opening_question)

    if not history:
        print("No answers recorded. Exiting.")
        return

    print("[Analyzing your responses...]\n")
    analysis = analyze_transcript(topic, history)
    analysis["name"] = name
    analysis["occupation"] = occupation

    print_analysis(analysis)

    filepath = save_interview(name, topic, history, analysis)
    print(f"\nTranscript saved to: {filepath}\n")


if __name__ == "__main__":
    main()