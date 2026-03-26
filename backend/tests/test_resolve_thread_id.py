"""Tests for the resolve_thread_id utility function."""

import pytest
from langgraph.runtime import Runtime

from deerflow.utils.runtime import resolve_thread_id


class TestResolveThreadId:
    def test_returns_thread_id_from_context_when_present(self):
        runtime = Runtime(context={"thread_id": "thread-from-context"})

        result = resolve_thread_id(runtime)

        assert result == "thread-from-context"

    def test_returns_thread_id_from_configurable_when_context_is_none(self, monkeypatch):
        runtime = Runtime(context=None)
        monkeypatch.setattr(
            "deerflow.utils.runtime.get_config",
            lambda: {"configurable": {"thread_id": "thread-from-config"}},
        )

        result = resolve_thread_id(runtime)

        assert result == "thread-from-config"

    def test_returns_thread_id_from_configurable_when_context_missing_thread_id(self, monkeypatch):
        runtime = Runtime(context={})
        monkeypatch.setattr(
            "deerflow.utils.runtime.get_config",
            lambda: {"configurable": {"thread_id": "thread-from-config"}},
        )

        result = resolve_thread_id(runtime)

        assert result == "thread-from-config"

    def test_prefers_context_over_configurable_when_both_present(self, monkeypatch):
        runtime = Runtime(context={"thread_id": "thread-from-context"})
        monkeypatch.setattr(
            "deerflow.utils.runtime.get_config",
            lambda: {"configurable": {"thread_id": "thread-from-config"}},
        )

        result = resolve_thread_id(runtime)

        assert result == "thread-from-context"

    def test_returns_none_when_thread_id_missing_everywhere(self, monkeypatch):
        runtime = Runtime(context=None)
        monkeypatch.setattr(
            "deerflow.utils.runtime.get_config",
            lambda: {"configurable": {}},
        )

        result = resolve_thread_id(runtime)

        assert result is None

    def test_returns_none_when_thread_id_missing_from_both_locations(self, monkeypatch):
        runtime = Runtime(context={})
        monkeypatch.setattr(
            "deerflow.utils.runtime.get_config",
            lambda: {},
        )

        result = resolve_thread_id(runtime)

        assert result is None
