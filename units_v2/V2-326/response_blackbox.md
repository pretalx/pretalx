# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-326` (`RecoverView.form_valid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_326_RecoverView_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.tham số bổ sung.get('token') | P1: token hợp lệ (change_password_after_reset trả về True) → messages.success + super().form_valid(form) | P2: token không hợp lệ / hết hạn / thiếu (None) (change_password_after_reset trả về False) → trả về self.token_invalid() |
| Form.cleaned_data['password'] | P1: chuỗi mật khẩu mới hợp lệ truyền vào change_password_after_reset | không có phân hoạch lỗi tại unit này (đã qua form validation) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-326-BB-01` | Phân hoạch | token: P1; password: P1 | self.kwargs = {'token': 'valid-tok'}; stub change_password_after_reset -> True; stub super().form_valid -> resp | view.form_valid(form(password='NewPass123')) | Gọi change_password_after_reset('valid-tok', 'NewPass123'), gọi messages.success(request, phrases.cfp.auth_reset_success), trả về resp | Đúng như kết quả mong đợi | **Pass** |
| `V2-326-BB-02` | Phân hoạch | token: P2 (invalid); password: P1 | self.kwargs = {'token': 'bad-tok'}; stub change_password_after_reset -> False | view.form_valid(form(password='NewPass123')) | Trả về self.token_invalid(), không gọi messages.success và không gọi super().form_valid | Đúng như kết quả mong đợi | **Pass** |
| `V2-326-BB-03` | Phân hoạch | token: P2 (missing); password: P1 | self.kwargs = {}; stub change_password_after_reset -> False | view.form_valid(form(password='NewPass123')) | Gọi change_password_after_reset(None, 'NewPass123') và trả về self.token_invalid() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_326_RecoverView_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_326_RecoverView_form_valid.py
"""V2-326 (RecoverView.form_valid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.kwargs.get('token'), form.cleaned_data['password']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.common.text.phrases import phrases

from pretalx.orga.views import auth as auth_module

from pretalx.orga.views.auth import RecoverView

def test_v2_326_bb_01_valid_token_resets_password(monkeypatch):
    change_pw = MagicMock(return_value=True)
    msg_success = MagicMock()
    parent_resp = object()
    parent_form_valid = MagicMock(return_value=parent_resp)

    monkeypatch.setattr(auth_module, "change_password_after_reset", change_pw)
    monkeypatch.setattr(auth_module.messages, "success", msg_success)
    monkeypatch.setattr(RecoverView.__mro__[1], "form_valid", parent_form_valid)

    view = RecoverView.__new__(RecoverView)
    view.kwargs = {"token": "valid-tok"}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock()
    form = SimpleNamespace(cleaned_data={"password": "NewPass123"})

    result = view.form_valid(form)

    assert result is parent_resp
    change_pw.assert_called_once_with("valid-tok", "NewPass123")
    msg_success.assert_called_once_with(view.request, phrases.cfp.auth_reset_success)
    parent_form_valid.assert_called_once_with(form)
    view.token_invalid.assert_not_called()

def test_v2_326_bb_02_invalid_token_returns_token_invalid(monkeypatch):
    change_pw = MagicMock(return_value=False)
    msg_success = MagicMock()
    parent_form_valid = MagicMock()

    monkeypatch.setattr(auth_module, "change_password_after_reset", change_pw)
    monkeypatch.setattr(auth_module.messages, "success", msg_success)
    monkeypatch.setattr(RecoverView.__mro__[1], "form_valid", parent_form_valid)

    invalid_resp = object()
    view = RecoverView.__new__(RecoverView)
    view.kwargs = {"token": "bad-tok"}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock(return_value=invalid_resp)
    form = SimpleNamespace(cleaned_data={"password": "NewPass123"})

    result = view.form_valid(form)

    assert result is invalid_resp
    change_pw.assert_called_once_with("bad-tok", "NewPass123")
    view.token_invalid.assert_called_once_with()
    msg_success.assert_not_called()
    parent_form_valid.assert_not_called()

def test_v2_326_bb_03_missing_token_passes_none(monkeypatch):
    change_pw = MagicMock(return_value=False)
    monkeypatch.setattr(auth_module, "change_password_after_reset", change_pw)

    invalid_resp = object()
    view = RecoverView.__new__(RecoverView)
    view.kwargs = {}
    view.request = SimpleNamespace()
    view.token_invalid = MagicMock(return_value=invalid_resp)
    form = SimpleNamespace(cleaned_data={"password": "NewPass123"})

    result = view.form_valid(form)

    assert result is invalid_resp
    change_pw.assert_called_once_with(None, "NewPass123")
```
