# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-250` (`get_language_from_user`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/middleware/locale.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_250_get_language_from_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user.is_authenticated | P1: True → gọi validate_language(request.user.locale, supported); P2: False → trả về None | không có |
| Request.user.locale (khi is_authenticated=True) | P1: mã ngôn ngữ thuộc supported → trả về mã ngôn ngữ; P2: mã ngôn ngữ không thuộc supported hoặc không hợp lệ → trả về None | không có |
| Supported | P1: tập không rỗng; P2: tập rỗng [] → trả về None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-250-BB-01` | Phân hoạch | is_authenticated: P1; locale: P1; supported: P1 | request.user = SimpleNamespace(is_authenticated=True, locale="en") | get_language_from_user(request, ["en", "de"]) | "en" | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-02` | Phân hoạch | is_authenticated: P1; locale: P2; supported: P1 | request.user = SimpleNamespace(is_authenticated=True, locale="fr") | get_language_from_user(request, ["en", "de"]) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-03` | Phân hoạch | is_authenticated: P1; supported: P2 | request.user = SimpleNamespace(is_authenticated=True, locale="en") | get_language_from_user(request, []) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-250-BB-04` | Phân hoạch | is_authenticated: P2 | request.user = SimpleNamespace(is_authenticated=False, locale="en") | get_language_from_user(request, ["en", "de"]) | None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_250_get_language_from_user.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_250_get_language_from_user.py
"""V2-250 (get_language_from_user) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.is_authenticated, request.user.locale (khi is_authenticated=True), supported
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.middleware.locale import get_language_from_user

pytestmark = pytest.mark.unit

def test_v2_250_bb_01_authenticated_supported_locale():
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=True, locale="en")
    )
    assert get_language_from_user(request, ["en", "de"]) == "en"

def test_v2_250_bb_02_authenticated_unsupported_locale():
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=True, locale="fr")
    )
    assert get_language_from_user(request, ["en", "de"]) is None

def test_v2_250_bb_03_authenticated_empty_supported():
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=True, locale="en")
    )
    assert get_language_from_user(request, []) is None

def test_v2_250_bb_04_unauthenticated_returns_none():
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=False, locale="en")
    )
    assert get_language_from_user(request, ["en", "de"]) is None
```
