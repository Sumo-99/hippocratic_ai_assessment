import asyncio
import os

# Tests use FakeLLM only and must never send traces, even if a developer's .env has Langfuse
# keys. Set before anything imports storyteller (tracing reads it on first use).
os.environ["LANGFUSE_TRACING_ENABLED"] = "false"

import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    """Retry backoff must not slow tests down."""
    async def instant(_seconds):
        return None
    monkeypatch.setattr(asyncio, "sleep", instant)
