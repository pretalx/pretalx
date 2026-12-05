"""V2-188 · UserApiToken.get_endpoint_permissions_display — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace

from pretalx.person.models import auth_token as auth_token_mod
from pretalx.person.models.auth_token import PERMISSION_CHOICES, UserApiToken

LABELS = {key: str(label) for key, label in PERMISSION_CHOICES}


def test_V2_188_C2_01_empty_endpoints_constant_zero_iterations(monkeypatch):
    # Phủ L172->L181 (thoát vòng lặp ngay ở 0 lần lặp)
    monkeypatch.setattr(auth_token_mod, "ENDPOINTS", ())
    token = SimpleNamespace(endpoints={"events": ["list"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == []


def test_V2_188_C2_02_mixed_empty_and_nonempty_permissions():
    # Phủ L172->L173 (lặp), L174->L172 (Sai), L174->L175 (Đúng), L172->L181 (thoát vòng lặp)
    token = SimpleNamespace(endpoints={"events": ["list", "actions"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == [
        ("/events", [LABELS["list"], LABELS["actions"]])
    ]
