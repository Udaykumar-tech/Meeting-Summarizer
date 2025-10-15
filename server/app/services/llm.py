import os

LLM_PROVIDER = os.environ.get("LLM_PROVIDER", "mock")


def summarize_transcript(transcript: str) -> dict:
    if LLM_PROVIDER == "mock":
        return _mock_summarize(transcript)
    # TODO: call real LLM providers (OpenAI, Azure)
    return _mock_summarize(transcript)


def _mock_summarize(transcript: str) -> dict:
    # Basic heuristic: split by sentences and pick lines containing keywords
    decisions = []
    actions = []
    for part in transcript.split('.'):
        p = part.strip()
        if not p:
            continue
        if 'decision' in p.lower():
            decisions.append(p)
        if 'action' in p.lower() or 'follow up' in p.lower():
            actions.append(p)

    summary = {
        "summary": "Auto-generated summary",
        "decisions": decisions,
        "action_items": actions,
        "full_transcript": transcript,
    }
    return summary
