# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-322` (`AdminUserView.get_context_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_322_AdminUserView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.action | P1: 'detail' → bổ sung đầy đủ thông tin chi tiết user (pending_email_expired, teams, submissions, tablist, history_with_objects, history_show_event); P2: khác 'detail' (ví dụ 'list', 'update', None) → chỉ trả về context lớp cha | không có phân hoạch không hợp lệ |
| **tham số bổ sung | P1: không có hoặc có tham số bổ sung truyền qua super().get_context_data(**kwargs) | không có phân hoạch không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-322-BB-01` | Phân hoạch | self.action: P1; **kwargs: P1 | self.action = 'detail'; self.object = user; self.history_tablist = {'history': 'History'}; stub super().get_context_data, pending_email_expired, Submission.objects | view.get_context_data(extra=1) | Dict chứa extra=1, pending_email_expired, teams, submissions, tablist (gồm teams, submissions, history), history_with_objects=True, history_show_event=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-322-BB-02` | Phân hoạch | self.action: P2 ('list'); **kwargs: P1 | self.action = 'list'; stub super().get_context_data trả về {'base': True} | view.get_context_data() | Trả về đúng {'base': True}, không gọi pending_email_expired hay truy vấn Submission | Đúng như kết quả mong đợi | **Pass** |
| `V2-322-BB-03` | Phân hoạch | self.action: P2 (None); **kwargs: P1 | self.action = None; stub super().get_context_data trả về {'k': 'v'} | view.get_context_data(k='v') | Trả về đúng {'k': 'v'}, không bổ sung khóa detail | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_322_AdminUserView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_322_AdminUserView_get_context_data.py
"""V2-322 (AdminUserView.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.action, **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.orga.views import admin as admin_module

from pretalx.orga.views.admin import AdminUserView

def test_v2_322_bb_01_action_detail(monkeypatch):
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: dict(kw))

    pending_mock = MagicMock(return_value=True)
    monkeypatch.setattr(admin_module, "pending_email_expired", pending_mock)

    selected_subs = ["sub1"]
    filtered_qs = MagicMock()
    filtered_qs.select_related.return_value = selected_subs
    unscoped_qs = MagicMock()
    unscoped_qs.filter.return_value = filtered_qs
    sub_objects = MagicMock()
    sub_objects.with_scopes_disabled.return_value = unscoped_qs
    monkeypatch.setattr(admin_module, "Submission", SimpleNamespace(objects=sub_objects))

    prefetched_teams = ["team1"]
    teams_mgr = MagicMock()
    teams_mgr.prefetch_related.return_value = prefetched_teams
    user_obj = SimpleNamespace(teams=teams_mgr)

    view = AdminUserView.__new__(AdminUserView)
    view.action = "detail"
    view.object = user_obj
    view.history_tablist = {"history": "History"}

    result = view.get_context_data(extra=1)

    assert result["extra"] == 1
    assert result["pending_email_expired"] is True
    assert result["teams"] == prefetched_teams
    assert result["submissions"] == selected_subs
    assert set(result["tablist"].keys()) == {"teams", "submissions", "history"}
    assert result["history_with_objects"] is True
    assert result["history_show_event"] is True

    pending_mock.assert_called_once_with(user_obj)
    teams_mgr.prefetch_related.assert_called_once_with(
        "organiser", "limit_events", "organiser__events"
    )
    unscoped_qs.filter.assert_called_once_with(speakers__user=user_obj)
    filtered_qs.select_related.assert_called_once_with("event")

def test_v2_322_bb_02_action_list(monkeypatch):
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: {"base": True})
    pending_mock = MagicMock()
    monkeypatch.setattr(admin_module, "pending_email_expired", pending_mock)

    view = AdminUserView.__new__(AdminUserView)
    view.action = "list"

    result = view.get_context_data()

    assert result == {"base": True}
    pending_mock.assert_not_called()

def test_v2_322_bb_03_action_none(monkeypatch):
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: dict(kw))
    pending_mock = MagicMock()
    monkeypatch.setattr(admin_module, "pending_email_expired", pending_mock)

    view = AdminUserView.__new__(AdminUserView)
    view.action = None

    result = view.get_context_data(k="v")

    assert result == {"k": "v"}
    pending_mock.assert_not_called()
```
