# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-344` (`TeamView.perform_delete`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_344_TeamView_perform_delete.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số cảnh báo quyền sau khi xóa (check_access_permissions) | Số lượng phần tử (bước nhảy 1) | 2 cảnh báo | 0 cảnh báo (rỗng, không thể < 0); 1 cảnh báo; 2 cảnh báo |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Nhóm cần xóa (self.object), Người thực hiện (self.request.user), Ban tổ chức (self.request.organiser).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Nhóm cần xóa (self.object) | P1: đối tượng nhóm hợp lệ | Không có |
| Người thực hiện (self.request.user) | P1: đối tượng người dùng hợp lệ | Không có |
| Ban tổ chức (self.request.organiser) | P1: đối tượng ban tổ chức hợp lệ | Không có |
| Danh sách cảnh báo quyền (check_access_permissions) | P1: danh sách rỗng (0 cảnh báo); P2: danh sách có ít nhất 1 cảnh báo (>= 1 cảnh báo) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-344-BB-01` | Phân hoạch | warnings: P1 ([]) | self.object có log_action, invites.all().delete(), delete(); check_access_permissions trả về [] | view.perform_delete() | Ghi log "pretalx.team.delete", xóa invites, xóa team, gọi messages.success "The team was removed.", không gọi messages.warning, trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-02` | Phân hoạch | warnings: P2 (2 cảnh báo) | check_access_permissions trả về [("c1", "Warn 1"), ("c2", "Warn 2")] | view.perform_delete() | Thực hiện đủ thao tác xóa + messages.success, gọi messages.warning lần lượt với "Warn 1" và "Warn 2", trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-03` | Biên | len(warnings) = 0 (vòng lặp 0 lần) | check_access_permissions trả về [] | view.perform_delete() | Không gọi messages.warning; gọi messages.success; trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-04` | Cận biên | len(warnings) = 1 (vòng lặp 1 lần) | check_access_permissions trả về [("k1", "Only warning")] | view.perform_delete() | Gọi messages.warning đúng 1 lần với "Only warning"; trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-344-BB-05` | Cận biên | len(warnings) = 2 (vòng lặp 2 lần) | check_access_permissions trả về [("k1", "W1"), ("k2", "W2")] | view.perform_delete() | Gọi messages.warning đúng 2 lần với "W1", "W2"; trả về True | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_344_TeamView_perform_delete.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_344_TeamView_perform_delete.py
"""V2-344 (TeamView.perform_delete) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): check_access_permissions(self.request.organiser)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object, self.request.user, self.request.organiser
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import TeamView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _setup_view(monkeypatch, warnings_list):
    success_mock = MagicMock()
    warning_mock = MagicMock()
    check_mock = MagicMock(return_value=warnings_list)

    monkeypatch.setattr(organiser_views.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(organiser_views, "check_access_permissions", check_mock)
    monkeypatch.setattr(organiser_views.messages, "success", success_mock)
    monkeypatch.setattr(organiser_views.messages, "warning", warning_mock)

    invites_qs = SimpleNamespace(delete=MagicMock())
    team_obj = SimpleNamespace(
        log_action=MagicMock(),
        invites=SimpleNamespace(all=MagicMock(return_value=invites_qs)),
        delete=MagicMock(),
    )
    user = SimpleNamespace(pk=7)
    organiser = SimpleNamespace(slug="org")
    view = TeamView()
    view.object = team_obj
    view.request = SimpleNamespace(user=user, organiser=organiser)
    return view, team_obj, invites_qs, check_mock, success_mock, warning_mock

def test_V2_344_BB_01_delete_without_warnings(monkeypatch):
    view, team_obj, invites_qs, check_mock, success_mock, warning_mock = _setup_view(
        monkeypatch, []
    )

    result = view.perform_delete()

    assert result is True
    team_obj.log_action.assert_called_once_with(
        "pretalx.team.delete", person=view.request.user, orga=True
    )
    invites_qs.delete.assert_called_once_with()
    team_obj.delete.assert_called_once_with()
    check_mock.assert_called_once_with(view.request.organiser)
    success_mock.assert_called_once_with(view.request, "The team was removed.")
    warning_mock.assert_not_called()

def test_V2_344_BB_02_delete_with_multiple_warnings(monkeypatch):
    warnings = [("c1", "Warn 1"), ("c2", "Warn 2")]
    view, team_obj, invites_qs, check_mock, success_mock, warning_mock = _setup_view(
        monkeypatch, warnings
    )

    result = view.perform_delete()

    assert result is True
    team_obj.delete.assert_called_once_with()
    invites_qs.delete.assert_called_once_with()
    success_mock.assert_called_once_with(view.request, "The team was removed.")
    assert [c.args for c in warning_mock.call_args_list] == [
        (view.request, "Warn 1"),
        (view.request, "Warn 2"),
    ]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run_with_warnings(monkeypatch, warnings_list):
    success_mock = MagicMock()
    warning_mock = MagicMock()
    monkeypatch.setattr(organiser_views.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        organiser_views, "check_access_permissions", lambda org: warnings_list
    )
    monkeypatch.setattr(organiser_views.messages, "success", success_mock)
    monkeypatch.setattr(organiser_views.messages, "warning", warning_mock)

    view = TeamView()
    view.object = SimpleNamespace(
        log_action=MagicMock(),
        invites=SimpleNamespace(all=lambda: SimpleNamespace(delete=MagicMock())),
        delete=MagicMock(),
    )
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1), organiser=SimpleNamespace())
    result = view.perform_delete()
    return result, view.request, success_mock, warning_mock

def test_V2_344_BB_03_boundary_zero_warnings(monkeypatch):
    result, req, success_mock, warning_mock = _run_with_warnings(monkeypatch, [])

    assert result is True
    success_mock.assert_called_once()
    warning_mock.assert_not_called()

def test_V2_344_BB_04_adjacent_boundary_one_warning(monkeypatch):
    result, req, success_mock, warning_mock = _run_with_warnings(
        monkeypatch, [("k1", "Only warning")]
    )

    assert result is True
    warning_mock.assert_called_once_with(req, "Only warning")

def test_V2_344_BB_05_adjacent_boundary_two_warnings(monkeypatch):
    result, req, success_mock, warning_mock = _run_with_warnings(
        monkeypatch, [("k1", "W1"), ("k2", "W2")]
    )

    assert result is True
    assert [c.args for c in warning_mock.call_args_list] == [
        (req, "W1"),
        (req, "W2"),
    ]
```
