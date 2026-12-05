from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

import pretalx.api.versions as versions_module
from pretalx.api.versions import get_api_version_from_request


def test_V2_135_C2_branch_L60_true_unsupported(monkeypatch):
    """Phủ nhánh L60->L61 (if message := get_unsupported_version_message(...): Đúng)."""
    monkeypatch.setattr(versions_module, "get_unsupported_version_message", lambda v: f"bad:{v}")
    req = SimpleNamespace(headers={"pretalx-version": "bad"}, auth=None)
    with pytest.raises(exceptions.APIException, match="bad:bad"):
        get_api_version_from_request(req)


def test_V2_135_C2_branch_L60_false_L63_true(monkeypatch):
    """Phủ nhánh L60->L63 (Sai) và L63->L64 (if request.auth and not request.auth.version: Đúng)."""
    monkeypatch.setattr(versions_module, "get_unsupported_version_message", lambda v: None)
    auth = SimpleNamespace(version="", save=MagicMock())
    req = SimpleNamespace(headers={"pretalx-version": "v2"}, auth=auth)
    assert get_api_version_from_request(req) == "v2"
    assert auth.version == "v2"
    auth.save.assert_called_once_with(update_fields=["version"])


def test_V2_135_C2_branch_L60_false_L63_false(monkeypatch):
    """Phủ nhánh L60->L63 (Sai) và L63->L67 (if request.auth and not request.auth.version: Sai)."""
    monkeypatch.setattr(versions_module, "get_unsupported_version_message", lambda v: None)
    req = SimpleNamespace(headers={}, auth=None)
    assert get_api_version_from_request(req) == versions_module.CURRENT_VERSION
