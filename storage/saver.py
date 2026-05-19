import json
import uuid
from datetime import datetime
from pathlib import Path

TRANSCRIPTS_DIR = Path(__file__).parent / "transcripts"


def save_interview(name:str, topic: str, history: list[dict], analysis: dict) -> Path:

    TRANSCRIPTS_DIR.mkdir(exist_ok=True)

    session_id = str(uuid.uuid4())[:8]
    timestamp = datetime.now().isoformat()
    filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{session_id}.json"
    filepath = TRANSCRIPTS_DIR / filename

    data = {
        "interviewee": name,
        "session_id": session_id,
        "timestamp": timestamp,
        "topic": topic,
        "transcript": history,
        "analysis": analysis,
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return filepath
