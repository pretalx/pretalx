# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-303` (`queued_mail_filters`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/interfaces/filters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_303_queued_mail_filters.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Context (context.get("sent")) | P1: thiếu khóa "sent" hoặc context["sent"] falsy (False, None) → bao gồm cả MailStatusFilter; P2: context["sent"] truthy (True) → bỏ qua MailStatusFilter | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-303-BB-01` | Phân hoạch | context: P1 (thiếu "sent") | không có | queued_mail_filters({}) | Trả về list 3 bộ lọc: [SearchFilter, MailStatusFilter, MailTrackFilter] với tham số chuẩn | Đúng như kết quả mong đợi | **Pass** |
| `V2-303-BB-02` | Phân hoạch | context: P1 (sent=False) | không có | queued_mail_filters({"sent": False}) | Trả về list 3 bộ lọc: [SearchFilter, MailStatusFilter, MailTrackFilter] | Đúng như kết quả mong đợi | **Pass** |
| `V2-303-BB-03` | Phân hoạch | context: P2 (sent=True) | không có | queued_mail_filters({"sent": True}) | Trả về list 2 bộ lọc: [SearchFilter, MailTrackFilter] (không có MailStatusFilter) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_303_queued_mail_filters.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_303_queued_mail_filters.py
"""V2-303 (queued_mail_filters) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): context (context.get("sent"))
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.common.tables.filters import SearchFilter

from pretalx.mail.domain.queries import search_mails

from pretalx.mail.interfaces.filters import (
    MailStatusFilter,
    MailTrackFilter,
    queued_mail_filters,
)

pytestmark = pytest.mark.unit

def test_V2_303_BB_01_missing_sent_key_includes_status_filter():
    filters = queued_mail_filters({})

    assert len(filters) == 3
    assert isinstance(filters[0], SearchFilter)
    assert filters[0]._search is search_mails
    assert isinstance(filters[1], MailStatusFilter)
    assert filters[1].name == "status"
    assert filters[1].field == "computed_state"
    assert filters[1].with_counts is True
    assert isinstance(filters[2], MailTrackFilter)
    assert filters[2].name == "track"
    assert filters[2].field == "submissions__track"
    assert filters[2].count_attr == "mail_count"
    assert filters[2].distinct is True

def test_V2_303_BB_02_sent_false_includes_status_filter():
    filters = queued_mail_filters({"sent": False})

    assert len(filters) == 3
    assert isinstance(filters[0], SearchFilter)
    assert isinstance(filters[1], MailStatusFilter)
    assert isinstance(filters[2], MailTrackFilter)

def test_V2_303_BB_03_sent_true_excludes_status_filter():
    filters = queued_mail_filters({"sent": True})

    assert len(filters) == 2
    assert isinstance(filters[0], SearchFilter)
    assert isinstance(filters[1], MailTrackFilter)
```
