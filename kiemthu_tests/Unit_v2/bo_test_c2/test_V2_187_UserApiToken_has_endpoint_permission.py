"""V2-187 · UserApiToken.has_endpoint_permission — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace

from pretalx.person.models.auth_token import UserApiToken


def test_V2_187_C2_01_partial_update_branch():
    # Phủ L111->L113 (Đúng)
    token = SimpleNamespace(endpoints={"events": ["update"]})
    assert UserApiToken.has_endpoint_permission(token, "events", "partial_update") is True


def test_V2_187_C2_02_unknown_method_maps_to_actions():
    # Phủ L111->L114 (Sai) và L114->L115 (Đúng)
    token = SimpleNamespace(endpoints={"events": ["actions"]})
    assert UserApiToken.has_endpoint_permission(token, "events", "accept") is True


def test_V2_187_C2_03_known_permission_choice():
    # Phủ L111->L114 (Sai) và L114->L116 (Sai)
    token = SimpleNamespace(endpoints={"events": ["create"]})
    assert UserApiToken.has_endpoint_permission(token, "events", "create") is True
    assert UserApiToken.has_endpoint_permission(token, "events", "destroy") is False
