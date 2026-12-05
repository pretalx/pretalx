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
