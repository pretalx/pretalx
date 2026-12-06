# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-216` (`PretalxViewSetMixin.get_serializer_context`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_216_PretalxViewSetMixin_get_serializer_context.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: có event với danh sách locales; P2: None | — |
| Self.request.GET["lang"] | P1: có giá trị thuộc self.event.locales (ví dụ "de"); P2: không có hoặc rỗng (None, ""); P3: có giá trị nhưng không thuộc self.event.locales (ví dụ "fr") | — |
| Self.api_version | P1: chuỗi phiên bản (ví dụ "v1") hoặc None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-216-BB-01` | Phân hoạch | event: P1; lang: P1; api_version: P1 | event.locales=["en", "de"], api_version="v1", GET={"lang": "de"} | view.get_serializer_context() | context chứa "api_version": "v1" và "override_locale": "de" | Đúng như kết quả mong đợi | **Pass** |
| `V2-216-BB-02` | Phân hoạch | event: P1; lang: P2; api_version: P1 | event.locales=["en", "de"], api_version="v1", GET={} | view.get_serializer_context() | context chứa "api_version": "v1", không có "override_locale" | Đúng như kết quả mong đợi | **Pass** |
| `V2-216-BB-03` | Phân hoạch | event: P1; lang: P3; api_version: P1 | event.locales=["en", "de"], api_version="v1", GET={"lang": "fr"} | view.get_serializer_context() | context chứa "api_version": "v1", không có "override_locale" | Đúng như kết quả mong đợi | **Pass** |
| `V2-216-BB-04` | Phân hoạch | event: P2; lang: P1; api_version: P1 | event=None, api_version="v1", GET={"lang": "en"} | view.get_serializer_context() | context chứa "api_version": "v1", không có "override_locale" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_216_PretalxViewSetMixin_get_serializer_context.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_216_PretalxViewSetMixin_get_serializer_context.py
"""V2-216 (PretalxViewSetMixin.get_serializer_context) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.request.GET["lang"], self.api_version
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.api.views.mixins import PretalxViewSetMixin

pytestmark = pytest.mark.unit

class _BaseView:
    def get_serializer_context(self):
        return {"base": True}

class _DummyViewSet(PretalxViewSetMixin, _BaseView):
    pass

def _make_view(event, get_params, api_version="v1"):
    view = _DummyViewSet()
    view.api_version = api_version
    view.event = event
    view.request = SimpleNamespace(GET=get_params)
    return view

def test_V2_216_BB_01():
    event = SimpleNamespace(locales=["en", "de"])
    view = _make_view(event=event, get_params={"lang": "de"})

    ctx = view.get_serializer_context()

    assert ctx == {"base": True, "api_version": "v1", "override_locale": "de"}

def test_V2_216_BB_02():
    event = SimpleNamespace(locales=["en", "de"])
    view = _make_view(event=event, get_params={})

    ctx = view.get_serializer_context()

    assert ctx == {"base": True, "api_version": "v1"}
    assert "override_locale" not in ctx

def test_V2_216_BB_03():
    event = SimpleNamespace(locales=["en", "de"])
    view = _make_view(event=event, get_params={"lang": "fr"})

    ctx = view.get_serializer_context()

    assert ctx == {"base": True, "api_version": "v1"}
    assert "override_locale" not in ctx

def test_V2_216_BB_04():
    view = _make_view(event=None, get_params={"lang": "en"})

    ctx = view.get_serializer_context()

    assert ctx == {"base": True, "api_version": "v1"}
    assert "override_locale" not in ctx
```
