"""V2-236 (url_info) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `request.resolver_match` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-236 (url_info) — Bộ test Biên & Cận biên (BVA)
from types import SimpleNamespace
import pytest

from pretalx.common import context_processors as cp

pytestmark = pytest.mark.unit


def _req(namespaces):
    return SimpleNamespace(
        resolver_match=SimpleNamespace(namespaces=namespaces),
        user=SimpleNamespace(is_anonymous=False),
        path_info="/orga/ev/",
    )


def test_V2_236_BVA_01_boundary_empty_namespaces():
    assert cp.url_info(_req([])) == {}


def test_V2_236_BVA_02_near_boundary_one_matching_namespace(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="dashboard"))
    assert cp.url_info(_req(["orga"])) == {"url_name": "dashboard"}


def test_V2_236_BVA_03_near_boundary_two_matching_namespaces(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="plugin.settings"))
    assert cp.url_info(_req(["orga", "plugins"])) == {"url_name": "plugin.settings"}
