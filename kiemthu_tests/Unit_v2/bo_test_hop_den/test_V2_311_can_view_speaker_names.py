"""V2-311 (can_view_speaker_names) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): đội reviewer của user trong event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [user, obj] → event.active_review_phase
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.event.domain.queries import team as team_queries
from pretalx.orga.rules import can_view_speaker_names


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def _build_context(monkeypatch, hides, active, can_see):
    teams = [SimpleNamespace(force_hide_speaker_names=hide) for hide in (hides or [])]
    phase = SimpleNamespace(can_see_speaker_names=can_see) if active else None
    event = SimpleNamespace(active_review_phase=phase)
    user = SimpleNamespace(pk=1)
    sub = SimpleNamespace(event=event)
    monkeypatch.setattr(
        team_queries, "user_reviewer_teams_in_event", lambda u, ev: teams
    )
    return user, sub


@pytest.mark.parametrize(
    "hides, active, can_see, expected",
    [(None, True, False, False), ([True], True, True, False), ([False], False, True, False)],
    ids=["V2-311-BB-01", "V2-311-BB-02", "V2-311-BB-03"],
)
def test_can_view_speaker_names(monkeypatch, hides, active, can_see, expected):
    user, sub = _build_context(monkeypatch, hides, active, can_see)
    assert can_view_speaker_names(user, sub) is expected


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "hides, active, can_see, expected",
    [(None, True, True, True), ([False], True, True, True), ([True, False], True, True, True)],
    ids=["V2-311-BB-04", "V2-311-BB-05", "V2-311-BB-06"],
)
def test_can_view_speaker_names_bva(monkeypatch, hides, active, can_see, expected):
    user, sub = _build_context(monkeypatch, hides, active, can_see)
    assert can_view_speaker_names(user, sub) is expected
