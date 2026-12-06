# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-300` (`Recipient.get_display_name`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/domain/recipient.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_300_Recipient_get_display_name.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Hồ sơ diễn giả mặc định (self._speaker) | P1: có sẵn đối tượng diễn giả → ưu tiên dùng trực tiếp; P2: None → tra cứu theo sự kiện hoặc dùng người dùng gốc | không có |
| Sự kiện (event) | P1: None (mặc định) → không tra cứu theo sự kiện; P2: có đối tượng sự kiện → gọi tra cứu khi chưa có hồ sơ diễn giả | không có |
| Cho phép rỗng (allow_empty) | P1: False (mặc định); P2: True (truyền nguyên vẹn vào hàm lấy tên hiển thị) | không có |
| Kết quả tra cứu diễn giả theo sự kiện | P1: tìm thấy đối tượng diễn giả; P2: None → dùng tên hiển thị của người dùng gốc | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-300-BB-01` | Phân hoạch | self._speaker: P1; event: P1; allow_empty: P1 | self._speaker có tên "Speaker A", self.user có tên "User A" | get_display_name(event=None, allow_empty=False) | Trả về "Speaker A", không gọi self.user.get_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-02` | Phân hoạch | self._speaker: P1; event: P2; allow_empty: P2 | self._speaker có sẵn, event khác None | get_display_name(event=event, allow_empty=True) | Trả về tên từ self._speaker.get_display_name(allow_empty=True), không gọi self.user.get_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-03` | Phân hoạch | self._speaker: P2; event: P2; get_speaker: P1; allow_empty: P1 | self._speaker=None, user.get_speaker(event, create=False) trả về speaker "Event Speaker" | get_display_name(event=event, allow_empty=False) | Gọi get_speaker(event, create=False) và trả về "Event Speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-04` | Phân hoạch | self._speaker: P2; event: P2; get_speaker: P2; allow_empty: P2 | self._speaker=None, user.get_speaker(event, create=False) trả về None, user trả về "" khi allow_empty=True | get_display_name(event=event, allow_empty=True) | Gọi get_speaker(event, create=False), fallback sang self.user.get_display_name(allow_empty=True) và trả về "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-300-BB-05` | Phân hoạch | self._speaker: P2; event: P1; allow_empty: P1 | self._speaker=None, self.user có tên "User Only" | get_display_name(event=None, allow_empty=False) | Không gọi get_speaker, trả về "User Only" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_300_Recipient_get_display_name.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_300_Recipient_get_display_name.py
"""V2-300 (Recipient.get_display_name) — Bộ test Hộp đen hợp nhất (Weak ECT).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Không có biến mang biên số (chỉ áp dụng phân hoạch tương đương)
  - Biến phân hoạch tương đương: self._speaker, event, allow_empty, self.user.get_speaker(event, create=False)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.mail.domain.recipient import Recipient

pytestmark = pytest.mark.unit

def _make_recipient(speaker=None, user=None):
    if user is None:
        user = MagicMock()
        user.get_display_name.side_effect = lambda allow_empty=False: (
            "" if allow_empty else "User Default"
        )
        user.get_speaker.return_value = None
    return SimpleNamespace(_speaker=speaker, user=user)

def test_V2_300_BB_01_existing_speaker_no_event():
    speaker = MagicMock()
    speaker.get_display_name.return_value = "Speaker A"
    user = MagicMock()
    recipient = _make_recipient(speaker=speaker, user=user)

    result = Recipient.get_display_name(recipient, event=None, allow_empty=False)

    assert result == "Speaker A"
    speaker.get_display_name.assert_called_once_with(allow_empty=False)
    user.get_speaker.assert_not_called()

def test_V2_300_BB_02_existing_speaker_with_event_and_allow_empty():
    speaker = MagicMock()
    speaker.get_display_name.return_value = ""
    user = MagicMock()
    event = SimpleNamespace(slug="conf")
    recipient = _make_recipient(speaker=speaker, user=user)

    result = Recipient.get_display_name(recipient, event=event, allow_empty=True)

    assert result == ""
    speaker.get_display_name.assert_called_once_with(allow_empty=True)
    user.get_speaker.assert_not_called()

def test_V2_300_BB_03_no_speaker_event_found_speaker():
    resolved_speaker = MagicMock()
    resolved_speaker.get_display_name.return_value = "Event Speaker"
    user = MagicMock()
    user.get_speaker.return_value = resolved_speaker
    event = SimpleNamespace(slug="conf")
    recipient = _make_recipient(speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=event, allow_empty=False)

    assert result == "Event Speaker"
    user.get_speaker.assert_called_once_with(event, create=False)
    resolved_speaker.get_display_name.assert_called_once_with(allow_empty=False)

def test_V2_300_BB_04_no_speaker_event_not_found_fallback_user():
    user = MagicMock()
    user.get_speaker.return_value = None
    user.get_display_name.return_value = ""
    event = SimpleNamespace(slug="conf")
    recipient = _make_recipient(speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=event, allow_empty=True)

    assert result == ""
    user.get_speaker.assert_called_once_with(event, create=False)
    user.get_display_name.assert_called_once_with(allow_empty=True)

def test_V2_300_BB_05_no_speaker_no_event_uses_user():
    user = MagicMock()
    user.get_display_name.return_value = "User Only"
    recipient = _make_recipient(speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=None, allow_empty=False)

    assert result == "User Only"
    user.get_speaker.assert_not_called()
    user.get_display_name.assert_called_once_with(allow_empty=False)
```
