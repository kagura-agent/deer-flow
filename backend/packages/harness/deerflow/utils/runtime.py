"""Runtime utility functions for working with LangGraph Runtime."""

from langgraph.config import get_config
from langgraph.runtime import Runtime


def resolve_thread_id(runtime: Runtime) -> str | None:
    """Extract thread_id from runtime, with fallback to config.configurable.

    For LangGraph runs.wait requests, thread_id is in config.configurable.thread_id
    rather than runtime.context. This function checks both locations.

    Args:
        runtime: The LangGraph runtime context.

    Returns:
        The thread_id if found, None otherwise.
    """
    # First check runtime.context (standard path)
    thread_id = runtime.context.get("thread_id") if runtime.context else None

    # Fall back to config.configurable (runs.wait path)
    if thread_id is None:
        config = get_config()
        thread_id = config.get("configurable", {}).get("thread_id")

    return thread_id
