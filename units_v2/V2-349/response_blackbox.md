# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-349` (`SpeakerPasswordReset.get_object`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_349_SpeakerPasswordReset_get_object.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Speaker.user (của đối tượng trả về bởi super().get_object()) | P1: speaker.user tồn tại (truthy) → trả về speaker | P2: speaker.user là None (falsy) → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-349-BB-01` | Phân hoạch | speaker.user: P1 (tồn tại) | super().get_object() trả về speaker có user = User(pk=1) | view.get_object() | Trả về đúng đối tượng speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-349-BB-02` | Phân hoạch | speaker.user: P2 (None) | super().get_object() trả về speaker có user = None | view.get_object() | Ném ngoại lệ Http404 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_349_SpeakerPasswordReset_get_object.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_349_SpeakerPasswordReset_get_object.py
"""V2-349 (SpeakerPasswordReset.get_object) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): speaker.user (của đối tượng trả về bởi super().get_object())
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.http import Http404

from pretalx.orga.views.speaker import SpeakerPasswordReset, SpeakerViewMixin

pytestmark = pytest.mark.unit

def test_V2_349_BB_01_speaker_with_user_returns_speaker(monkeypatch):
    speaker = SimpleNamespace(pk=1, user=SimpleNamespace(pk=10, email="s@example.com"))
    monkeypatch.setattr(SpeakerViewMixin, "get_object", lambda self: speaker)

    view = SpeakerPasswordReset()

    assert view.get_object() is speaker

def test_V2_349_BB_02_speaker_without_user_raises_http404(monkeypatch):
    speaker = SimpleNamespace(pk=2, user=None)
    monkeypatch.setattr(SpeakerViewMixin, "get_object", lambda self: speaker)

    view = SpeakerPasswordReset()

    with pytest.raises(Http404):
        view.get_object()
```
