# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-346` (`OrganiserDetail.get_context_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_346_OrganiserDetail_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user.is_administrator | P1: True; P2: False | — |
| Request.organiser | P1: có; P2: None/không có thuộc tính | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-346-BB-01` | Phân hoạch | request.user.is_administrator: P1; request.organiser: P1 | user is_administrator=True; request.organiser=org | GET trang organiser | context['submit_buttons_extra']==[delete_link(org.orga_urls.delete)]; context['submit_buttons'] là list 1 Button | Đúng như kết quả mong đợi | **Pass** |
| `V2-346-BB-02` | Phân hoạch | request.user.is_administrator: P2 | user thường có quyền organiser; request.organiser=org | GET trang organiser | 'submit_buttons_extra' không có; submit_buttons có 1 Button | Đúng như kết quả mong đợi | **Pass** |
| `V2-346-BB-03` | Phân hoạch | request.organiser: P2 | admin; request không có thuộc tính organiser | get_context_data() | Không AttributeError; không có 'submit_buttons_extra'; submit_buttons có 1 Button | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_346_OrganiserDetail_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_346_OrganiserDetail_get_context_data.py
"""V2-346 (OrganiserDetail.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user.is_administrator, request.organiser
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.ui import Button, LinkButton
from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import OrganiserDetail


def _get_context(monkeypatch, *, is_administrator, organiser=None, has_organiser_attr=True):
    monkeypatch.setattr(
        organiser_views.CreateOrUpdateView,
        "get_context_data",
        lambda self, **kwargs: {},
    )
    view = OrganiserDetail()
    request = SimpleNamespace(
        user=SimpleNamespace(
            is_administrator=is_administrator,
            has_perm=lambda *a: True,
        ),
    )
    if has_organiser_attr:
        request.organiser = organiser
    view.request = request
    return view.get_context_data()


def test_V2_346_BB_01(monkeypatch):
    organiser = SimpleNamespace(
        orga_urls=SimpleNamespace(delete="/orga/organiser/demo/delete/")
    )
    context = _get_context(
        monkeypatch, is_administrator=True, organiser=organiser
    )
    extra = context["submit_buttons_extra"]
    assert len(extra) == 1 and isinstance(extra[0], LinkButton)
    assert extra[0].href == organiser.orga_urls.delete
    buttons = context["submit_buttons"]
    assert len(buttons) == 1 and isinstance(buttons[0], Button)


def test_V2_346_BB_02(monkeypatch):
    organiser = SimpleNamespace(
        orga_urls=SimpleNamespace(delete="/orga/organiser/demo/delete/")
    )
    context = _get_context(
        monkeypatch, is_administrator=False, organiser=organiser
    )
    assert "submit_buttons_extra" not in context
    assert len(context["submit_buttons"]) == 1
    assert isinstance(context["submit_buttons"][0], Button)


def test_V2_346_BB_03(monkeypatch):
    context = _get_context(
        monkeypatch, is_administrator=True, has_organiser_attr=False
    )
    assert "submit_buttons_extra" not in context
    assert len(context["submit_buttons"]) == 1
    assert isinstance(context["submit_buttons"][0], Button)
```
