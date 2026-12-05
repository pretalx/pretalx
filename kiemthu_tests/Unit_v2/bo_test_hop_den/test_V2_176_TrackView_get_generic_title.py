"""V2-176 (TrackView.get_generic_title) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.text.phrases import phrases

from pretalx.orga.views.cfp import TrackView

def test_V2_176_BB_01_with_instance_returns_quoted_track_name():
    view = SimpleNamespace(action="update")
    instance = SimpleNamespace(name="Security")

    result = TrackView.get_generic_title(view, instance=instance)

    expected = (
        phrases.submission.track
        + f" {phrases.base.quotation_open}Security{phrases.base.quotation_close}"
    )
    assert str(result) == str(expected)

def test_V2_176_BB_02_no_instance_create_action_returns_new_track():
    view = SimpleNamespace(action="create")

    result = TrackView.get_generic_title(view, instance=None)

    assert str(result) == "New track"

def test_V2_176_BB_03_no_instance_other_action_returns_tracks():
    view = SimpleNamespace(action="list")

    result = TrackView.get_generic_title(view, instance=None)

    assert str(result) == "Tracks"
