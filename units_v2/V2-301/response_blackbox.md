# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-301` (`Recipient.get_locale_for_event`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/domain/recipient.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_301_Recipient_get_locale_for_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._speaker | P1: đối tượng speaker khác None (có effective_locale) → trả về self._speaker.effective_locale; P2: None → ủy quyền sang self.user.get_locale_for_event(event) | không có |
| Event | P1: đối tượng Event truyền vào get_locale_for_event | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-301-BB-01` | Phân hoạch | self._speaker: P1; event: P1 | self._speaker.effective_locale = "de", self.user có get_locale_for_event | get_locale_for_event(event) | Trả về "de", không gọi self.user.get_locale_for_event | Đúng như kết quả mong đợi | **Pass** |
| `V2-301-BB-02` | Phân hoạch | self._speaker: P2; event: P1 | self._speaker = None, self.user.get_locale_for_event(event) trả về "en" | get_locale_for_event(event) | Gọi self.user.get_locale_for_event(event) và trả về "en" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_301_Recipient_get_locale_for_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_301_Recipient_get_locale_for_event.py
"""V2-301 (Recipient.get_locale_for_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._speaker, event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.mail.domain.recipient import Recipient

pytestmark = pytest.mark.unit

def test_V2_301_BB_01_speaker_present_returns_speaker_locale():
    speaker = SimpleNamespace(effective_locale="de")
    user = MagicMock()
    event = SimpleNamespace(slug="conf")
    recipient = SimpleNamespace(_speaker=speaker, user=user)

    result = Recipient.get_locale_for_event(recipient, event)

    assert result == "de"
    user.get_locale_for_event.assert_not_called()

def test_V2_301_BB_02_no_speaker_delegates_to_user():
    user = MagicMock()
    user.get_locale_for_event.return_value = "en"
    event = SimpleNamespace(slug="conf")
    recipient = SimpleNamespace(_speaker=None, user=user)

    result = Recipient.get_locale_for_event(recipient, event)

    assert result == "en"
    user.get_locale_for_event.assert_called_once_with(event)
```
