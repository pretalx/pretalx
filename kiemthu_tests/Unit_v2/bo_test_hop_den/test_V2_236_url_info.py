"""V2-236 (url_info) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): request.resolver_match
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.is_anonymous, request.path_info (khi qua điều kiện if), `request.path_info` (khi qua điều kiện `if`)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.http import Http404
from pretalx.common import context_processors as cp

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _req(namespaces=None, is_anonymous=False, path_info="/orga/ev/"):
    rm = None if namespaces is None else SimpleNamespace(namespaces=namespaces)
    return SimpleNamespace(
        resolver_match=rm,
        user=SimpleNamespace(is_anonymous=is_anonymous),
        path_info=path_info,
    )

def test_V2_236_BB_01_orga_authenticated_resolved(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="event.dashboard"))
    assert cp.url_info(_req(namespaces=["orga"], is_anonymous=False)) == {
        "url_name": "event.dashboard"
    }

def test_V2_236_BB_02_plugins_authenticated_http404(monkeypatch):
    def raise_404(path):
        raise Http404()

    monkeypatch.setattr(cp, "resolve", raise_404)
    assert cp.url_info(_req(namespaces=["plugins"], is_anonymous=False)) == {"url_name": ""}

def test_V2_236_BB_03_non_matching_namespace():
    assert cp.url_info(_req(namespaces=["cfp"], is_anonymous=False)) == {}

def test_V2_236_BB_04_resolver_match_none():
    assert cp.url_info(_req(namespaces=None, is_anonymous=False)) == {}

def test_V2_236_BB_05_anonymous_user():
    assert cp.url_info(_req(namespaces=["orga"], is_anonymous=True)) == {}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _req_bva(namespaces):
    return SimpleNamespace(
        resolver_match=SimpleNamespace(namespaces=namespaces),
        user=SimpleNamespace(is_anonymous=False),
        path_info="/orga/ev/",
    )

def test_V2_236_BVA_01_boundary_empty_namespaces():
    assert cp.url_info(_req_bva([])) == {}

def test_V2_236_BVA_02_near_boundary_one_matching_namespace(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="dashboard"))
    assert cp.url_info(_req_bva(["orga"])) == {"url_name": "dashboard"}

def test_V2_236_BVA_03_near_boundary_two_matching_namespaces(monkeypatch):
    monkeypatch.setattr(cp, "resolve", lambda path: SimpleNamespace(url_name="plugin.settings"))
    assert cp.url_info(_req_bva(["orga", "plugins"])) == {"url_name": "plugin.settings"}
