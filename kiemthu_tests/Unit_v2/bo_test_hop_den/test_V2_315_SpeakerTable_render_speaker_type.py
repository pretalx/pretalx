"""V2-315 (SpeakerTable.render_speaker_type) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): record.is_managed
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.tables.speaker import SpeakerTable


@pytest.fixture
def event():
    return SimpleNamespace(name="Demo")


@pytest.fixture
def orga_user():
    return SimpleNamespace(pk=1, has_perm=lambda perm, obj=None: True)


@pytest.mark.parametrize(
    "managed, expected",
    [(True, "Managed"), (False, "Self-managed")],
    ids=["V2-315-BB-01", "V2-315-BB-02"],
)
def test_render_speaker_type(event, orga_user, managed, expected):
    profile = SimpleNamespace(is_managed=managed)
    table = SpeakerTable([], event=event, user=orga_user, questions=[])
    assert str(table.render_speaker_type(profile)) == expected
