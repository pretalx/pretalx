# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-386` (`Question.icon_url`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_386_Question_icon_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.show_icon | P1: True (hiển thị icon); P2: False (ẩn icon) | — |
| Self.event.slug | P1: slug hợp lệ (vd. "demo") | — |
| Self.pk | P1: khóa chính nguyên dương (vd. 42) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-386-BB-01` | Phân hoạch | show_icon: P1; slug: P1; pk: P1 | event.slug="demo", pk=42 | Question.icon_url.func(q) với show_icon=True | URL trả về bởi reverse("api:question-icon", kwargs={"event": "demo", "pk": 42}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-386-BB-02` | Phân hoạch | show_icon: P2; slug: P1; pk: P1 | event.slug="demo", pk=42 | Question.icon_url.func(q) với show_icon=False | None, không gọi reverse | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_386_Question_icon_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_386_Question_icon_url.py
"""V2-386 (Question.icon_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.show_icon, self.event.slug, self.pk
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.submission.models import question as question_mod

from pretalx.submission.models.question import Question

def test_V2_386_BB_01_show_icon_true_returns_reversed_url(monkeypatch):
    reverse_mock = MagicMock(return_value="/api/events/demo/questions/42/icon/")
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=True, event=SimpleNamespace(slug="demo"), pk=42)

    result = Question.icon_url.func(q)
    assert result == "/api/events/demo/questions/42/icon/"
    reverse_mock.assert_called_once_with(
        "api:question-icon", kwargs={"event": "demo", "pk": 42}
    )

def test_V2_386_BB_02_show_icon_false_returns_none(monkeypatch):
    reverse_mock = MagicMock()
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=False, event=SimpleNamespace(slug="demo"), pk=42)

    assert Question.icon_url.func(q) is None
    reverse_mock.assert_not_called()
```
