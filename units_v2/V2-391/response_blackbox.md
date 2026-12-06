# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-391` (`Submission.get_content_locale_display`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_391_Submission_get_content_locale_display.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.content_locale | P1: thuộc event.named_content_locales; P2: không thuộc named_content_locales nhưng thuộc event.available_content_locales; P3: không thuộc cả hai danh sách | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-391-BB-01` | Phân hoạch | content_locale: P1 | named_content_locales=[("en", "English")], available_content_locales=[("en", "English"), ("vi", "Vietnamese")] | content_locale="en" | "English" | Đúng như kết quả mong đợi | **Pass** |
| `V2-391-BB-02` | Phân hoạch | content_locale: P2 | named_content_locales=[("en", "English")], available_content_locales=[("en", "English"), ("vi", "Vietnamese")] | content_locale="vi" | "Vietnamese" | Đúng như kết quả mong đợi | **Pass** |
| `V2-391-BB-03` | Phân hoạch | content_locale: P3 | named_content_locales=[("en", "English")], available_content_locales=[("en", "English")] | content_locale="xx" | "xx" (fallback về chính mã ngôn ngữ) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_391_Submission_get_content_locale_display.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_391_Submission_get_content_locale_display.py
"""V2-391 (Submission.get_content_locale_display) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.content_locale
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.submission.models.submission import Submission

def _make_submission(locale, named, available):
    return SimpleNamespace(
        content_locale=locale,
        event=SimpleNamespace(
            named_content_locales=named,
            available_content_locales=available,
        ),
    )

def test_V2_391_BB_01_locale_in_named_content_locales():
    sub = _make_submission(
        "en",
        named=[("en", "English")],
        available=[("en", "English"), ("vi", "Vietnamese")],
    )
    assert Submission.get_content_locale_display(sub) == "English"

def test_V2_391_BB_02_locale_in_available_content_locales():
    sub = _make_submission(
        "vi",
        named=[("en", "English")],
        available=[("en", "English"), ("vi", "Vietnamese")],
    )
    assert Submission.get_content_locale_display(sub) == "Vietnamese"

def test_V2_391_BB_03_locale_unknown_fallback_to_code():
    sub = _make_submission(
        "xx",
        named=[("en", "English")],
        available=[("en", "English")],
    )
    assert Submission.get_content_locale_display(sub) == "xx"
```
