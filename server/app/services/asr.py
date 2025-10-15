import os

ASR_PROVIDER = os.environ.get("ASR_PROVIDER", "mock")


def transcribe_bytes(data: bytes) -> str:
    """Dispatch to configured provider. For now returns a mock transcript."""
    if ASR_PROVIDER == "mock":
        return _mock_transcribe(data)
    # TODO: implement real providers
    return _mock_transcribe(data)


def _mock_transcribe(data: bytes) -> str:
    # A silly fake transcription for demo purposes.
    return "This is a mock transcript. Action: Alice to follow up on pricing. Decision: Move forward with pilot."
