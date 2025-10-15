from app.services import asr, llm, storage


def test_mock_asr():
    text = asr.transcribe_bytes(b"dummy")
    assert isinstance(text, str)
    assert "mock transcript" in text.lower()


def test_mock_llm():
    transcript = "Decision: We will go ahead. Action: Bob to send report."
    s = llm.summarize_transcript(transcript)
    assert "decisions" in s
    assert "action_items" in s


def test_storage_cycle(tmp_path):
    mid = storage.generate_id()
    storage.save_audio(mid, b"abc")
    storage.save_meeting(mid, {"transcript": "t", "summary": {}})
    assert storage.get_meeting(mid) is not None
