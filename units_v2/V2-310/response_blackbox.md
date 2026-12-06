# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-310` (`add_html_below_session_pages`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/receivers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_310_add_html_below_session_pages.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Văn bản hiển thị dưới trang phiên (agenda_session_below) | Độ dài chuỗi (bước nhảy 1 ký tự) | 20 ký tự | 0, 1 (không thể < 0) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Văn bản hiển thị dưới trang phiên (agenda_session_below) | P1: chuỗi khác rỗng (hiển thị HTML đã render) | P2: thiếu khóa texts hoặc agenda_session_below (trả về rỗng); P3: chuỗi rỗng (trả về rỗng); P4: giá trị texts là None (ném AttributeError - NGHI LỖI) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-310-BB-01` | Phân hoạch | display_settings['texts']['agenda_session_below']: P1 | event.display_settings={'texts':{'agenda_session_below':'**Hi**'}} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về HTML rich_text chứa '<strong>Hi</strong>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-310-BB-02` | Phân hoạch | display_settings['texts']['agenda_session_below']: P2 | display_settings={} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-310-BB-03` | Phân hoạch | display_settings['texts']['agenda_session_below']: P3 | texts={'agenda_session_below':''} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-310-BB-04` | Phân hoạch | display_settings['texts']['agenda_session_below']: P4 | display_settings={'texts': None} | add_html_below_session_pages(sender=event, request=req, submission=s) | Mong đợi trả về ''; thực tế AttributeError 'NoneType' object has no attribute 'get' [NGHI LỖI: không xử lý texts=None] | Fail (NGHI LỖI: không xử lý texts=None (AttributeError)) | **Fail** |
| `V2-310-BB-05` | Cận biên | độ dài: 1 | texts={'agenda_session_below':'a'} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về rich_text('a') (vd '<p>a</p>'), khác '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-310-BB-06` | Cận biên | độ dài: 2 | texts={'agenda_session_below':'ab'} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về rich_text('ab') (vd '<p>ab</p>') | Đúng như kết quả mong đợi | **Pass** |
| `V2-310-BB-07` | Biên | độ dài: 0 | texts={'agenda_session_below':''} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_310_add_html_below_session_pages.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_310_add_html_below_session_pages.py
"""V2-310 (add_html_below_session_pages) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): display_settings['texts']['agenda_session_below']
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.templatetags.rich_text import rich_text
from pretalx.orga.receivers import add_html_below_session_pages


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


@pytest.fixture
def event():
    return SimpleNamespace(name="Demo", display_settings={})


def call_below(event):
    request = RequestFactory().get("/")
    request.event = event
    sub = SimpleNamespace(pk=1, event=event)
    return add_html_below_session_pages(
        sender=event, request=request, submission=sub
    )


def test_V2_310_BB_01(event):
    event.display_settings = {"texts": {"agenda_session_below": "**Hi**"}}
    assert "<strong>Hi</strong>" in call_below(event)


@pytest.mark.parametrize(
    "settings",
    [{}, {"texts": {"agenda_session_below": ""}}],
    ids=["V2-310-BB-02", "V2-310-BB-03"],
)
def test_below_empty(event, settings):
    event.display_settings = settings
    assert call_below(event) == ""


# NGHI LỖI: không xử lý texts=None (AttributeError)
def test_V2_310_BB_04(event):
    event.display_settings = {"texts": None}
    assert call_below(event) == ""


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize("text", ["a", "ab"], ids=["V2-310-BB-05", "V2-310-BB-06"])
def test_below_length(event, text):
    event.display_settings = {"texts": {"agenda_session_below": text}}
    result = call_below(event)
    assert result == rich_text(text)
    assert result != ""


def test_U360_BB_07_boundary_empty_text(event):
    event.display_settings = {"texts": {"agenda_session_below": ""}}
    assert call_below(event) == ""
```
