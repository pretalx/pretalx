# Biến đầu vào được kiểm thử: `self.endpoints`
# Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)
"""V2-188 · UserApiToken.get_endpoint_permissions_display — Bộ test Giá trị biên & Cận biên."""

from types import SimpleNamespace

from pretalx.person.models.auth_token import PERMISSION_CHOICES, UserApiToken

LABELS = {key: str(label) for key, label in PERMISSION_CHOICES}


def test_V2_188_BB_06_zero_endpoints():
    token = SimpleNamespace(endpoints={})
    assert UserApiToken.get_endpoint_permissions_display(token) == []


def test_V2_188_BB_07_zero_permissions_on_endpoint():
    token = SimpleNamespace(endpoints={"events": []})
    assert UserApiToken.get_endpoint_permissions_display(token) == []


def test_V2_188_BB_08_one_endpoint_one_permission():
    token = SimpleNamespace(endpoints={"events": ["list"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == [
        ("/events", [LABELS["list"]])
    ]


def test_V2_188_BB_09_two_endpoints_two_permissions_each():
    token = SimpleNamespace(
        endpoints={"teams": ["list", "create"], "events": ["retrieve", "destroy"]}
    )
    assert UserApiToken.get_endpoint_permissions_display(token) == [
        ("/teams", [LABELS["list"], LABELS["create"]]),
        ("/events", [LABELS["retrieve"], LABELS["destroy"]]),
    ]
