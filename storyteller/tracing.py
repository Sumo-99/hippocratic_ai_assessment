"""Langfuse tracing, kept in one place so the rest of the code only opens spans.

Langfuse reads LANGFUSE_PUBLIC_KEY / LANGFUSE_SECRET_KEY / LANGFUSE_BASE_URL from the
environment (or .env). With no keys, tracing is switched off here, so the CLI and the tests
never print auth warnings or try the network. The local JSON trace in runs/ is unaffected."""
import os

from . import config  # noqa: F401  (importing it runs load_dotenv(), before we read the keys)

# DECISION: no keys -> disabled, instead of letting the SDK warn on every start. Set before the
# first get_client() call, which is where the SDK reads it.
if not (os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY")):
    os.environ.setdefault("LANGFUSE_TRACING_ENABLED", "false")

from langfuse import get_client, propagate_attributes  # noqa: E402  (after the env guard above)

__all__ = ["get_client", "propagate_attributes", "flush", "current_trace_id"]


def flush() -> None:
    """Send buffered spans now. The CLI is a short-lived process: without this, the last
    turn's trace can be lost on exit."""
    get_client().flush()


def current_trace_id() -> str | None:
    """The active Langfuse trace id (None when tracing is off), so the local runs/ JSON and
    the Langfuse trace can be matched."""
    return get_client().get_current_trace_id()
