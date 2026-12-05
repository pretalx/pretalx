# V2-209 (api_exception_handler) — Bộ test Hộp trắng (C2)
import json
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api import exceptions as api_exceptions
from pretalx.api.exceptions import api_exception_handler

pytestmark = pytest.mark.unit


def test_V2_209_C2_branch_L14_true_api_exception_logs_and_delegates(monkeypatch):
    debug_mock = MagicMock()
    sentinel = object()
    handler_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(api_exceptions.logger, "debug", debug_mock)
    monkeypatch.setattr(api_exceptions, "exception_handler", handler_mock)

    exc = exceptions.NotFound("Missing")
    ctx = {"view": "dummy"}

    result = api_exception_handler(exc, ctx)

    assert result is sentinel
    debug_mock.assert_called_once_with(
        "API Exception [%s]: %s", exc.status_code, json.dumps(exc.detail)
    )
    handler_mock.assert_called_once_with(exc, ctx)


def test_V2_209_C2_branch_L14_false_non_api_exception_skips_log(monkeypatch):
    debug_mock = MagicMock()
    sentinel = object()
    handler_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(api_exceptions.logger, "debug", debug_mock)
    monkeypatch.setattr(api_exceptions, "exception_handler", handler_mock)

    exc = RuntimeError("unexpected")
    ctx = {}

    result = api_exception_handler(exc, ctx)

    assert result is sentinel
    debug_mock.assert_not_called()
    handler_mock.assert_called_once_with(exc, ctx)
