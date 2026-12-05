# Biến đầu vào được kiểm thử: `self.endpoints`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-188 · UserApiToken.get_endpoint_permissions_display — Bộ test Phân hoạch."""

from types import SimpleNamespace

from pretalx.person.models.auth_token import PERMISSION_CHOICES, UserApiToken

LABELS = {key: str(label) for key, label in PERMISSION_CHOICES}


def test_V2_188_BB_01_empty_endpoints():
    token = SimpleNamespace(endpoints={})
    assert UserApiToken.get_endpoint_permissions_display(token) == []


def test_V2_188_BB_02_valid_endpoints_ordered():
    token = SimpleNamespace(endpoints={"events": ["update", "list"], "teams": ["retrieve"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == [
        ("/teams", [LABELS["retrieve"]]),
        ("/events", [LABELS["list"], LABELS["update"]]),
    ]


def test_V2_188_BB_03_endpoints_with_empty_permission_lists():
    token = SimpleNamespace(endpoints={"events": [], "submissions": []})
    assert UserApiToken.get_endpoint_permissions_display(token) == []


def test_V2_188_BB_04_unknown_endpoint_ignored():
    token = SimpleNamespace(endpoints={"unknown-endpoint": ["list"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == []


def test_V2_188_BB_05_unknown_permission_produces_empty_labels():
    token = SimpleNamespace(endpoints={"events": ["invalid_perm"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == [("/events", [])]
