"""V2-180 (TeamView.get_generic_title) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `instance`, `self.action` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.common.text.phrases import phrases
from pretalx.orga.views.organiser import TeamView


def test_V2_180_BB_01_with_instance_returns_quoted_team_name():
    view = SimpleNamespace(action="update")
    instance = SimpleNamespace(name="Reviewers")

    result = TeamView.get_generic_title(view, instance=instance)

    expected = (
        phrases.orga.team
        + f" {phrases.base.quotation_open}Reviewers{phrases.base.quotation_close}"
    )
    assert str(result) == str(expected)


def test_V2_180_BB_02_no_instance_create_action_returns_new_team():
    view = SimpleNamespace(action="create")

    result = TeamView.get_generic_title(view, instance=None)

    assert str(result) == "New team"


def test_V2_180_BB_03_no_instance_other_action_returns_teams():
    view = SimpleNamespace(action="list")

    result = TeamView.get_generic_title(view, instance=None)

    assert str(result) == "Teams"
