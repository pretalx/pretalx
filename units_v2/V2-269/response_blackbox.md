# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-269` (`EmailAlternativeString.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/text/formatting.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_269_EmailAlternativeString___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Plain | P1: kiểu str (chuỗi thường hoặc chuỗi rỗng) | P2: không phải str (ví dụ int, None, bytes) → TypeError |
| Html | P1: kiểu str (chuỗi thường hoặc chuỗi rỗng) | P2: không phải str (ví dụ None, int, bytes) → TypeError |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-269-BB-01` | Phân hoạch | plain: P1; html: P1 | Không | EmailAlternativeString("Hello", "<p>Hello</p>") | Khởi tạo thành công, obj.plain == "Hello" và obj.html == "<p>Hello</p>" | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-02` | Phân hoạch | plain: P1 (rỗng); html: P1 (rỗng) | Không | EmailAlternativeString("", "") | Khởi tạo thành công, obj.plain == "" và obj.html == "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-03` | Phân hoạch | plain: P2; html: P1 | Không | EmailAlternativeString(123, "<p>Hi</p>") | Ném TypeError với thông báo chứa plain='int', html='str' | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-04` | Phân hoạch | plain: P1; html: P2 | Không | EmailAlternativeString("Hi", None) | Ném TypeError với thông báo chứa plain='str', html='NoneType' | Đúng như kết quả mong đợi | **Pass** |
| `V2-269-BB-05` | Phân hoạch | plain: P2; html: P2 | Không | EmailAlternativeString(b"a", b"b") | Ném TypeError với thông báo chứa plain='bytes', html='bytes' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_269_EmailAlternativeString___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_269_EmailAlternativeString___init.py
"""V2-269 (EmailAlternativeString.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): plain, html
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.common.text.formatting import EmailAlternativeString

@pytest.mark.parametrize(
    ("plain", "html"),
    [
        ("Hello", "<p>Hello</p>"),
        ("", ""),
    ],
    ids=["V2-269-BB-01", "V2-269-BB-02"],
)
def test_email_alternative_string_init_valid(plain, html):
    obj = EmailAlternativeString(plain, html)
    assert obj.plain == plain
    assert obj.html == html

@pytest.mark.parametrize(
    ("plain", "html", "expected_snippet"),
    [
        (123, "<p>Hi</p>", "plain='int', html='str'"),
        ("Hi", None, "plain='str', html='NoneType'"),
        (b"a", b"b", "plain='bytes', html='bytes'"),
    ],
    ids=["V2-269-BB-03", "V2-269-BB-04", "V2-269-BB-05"],
)
def test_email_alternative_string_init_invalid(plain, html, expected_snippet):
    with pytest.raises(TypeError) as exc_info:
        EmailAlternativeString(plain, html)
    assert expected_snippet in str(exc_info.value)
```
