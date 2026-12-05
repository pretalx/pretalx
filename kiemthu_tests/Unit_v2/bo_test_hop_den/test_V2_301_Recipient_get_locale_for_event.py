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
