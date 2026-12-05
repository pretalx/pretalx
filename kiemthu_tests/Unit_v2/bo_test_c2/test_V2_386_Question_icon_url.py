from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.models import question as question_mod
from pretalx.submission.models.question import Question


def test_V2_386_C2_L338_true_show_icon(monkeypatch):
    """Phủ nhánh L338->L339 (Đúng): self.show_icon là True."""
    reverse_mock = MagicMock(return_value="/api/events/conf/questions/7/icon/")
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=True, event=SimpleNamespace(slug="conf"), pk=7)

    assert Question.icon_url.func(q) == "/api/events/conf/questions/7/icon/"
    reverse_mock.assert_called_once_with(
        "api:question-icon", kwargs={"event": "conf", "pk": 7}
    )


def test_V2_386_C2_L338_false_hide_icon(monkeypatch):
    """Phủ nhánh L338->thoát hàm (Sai): self.show_icon là False."""
    reverse_mock = MagicMock()
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=False, event=SimpleNamespace(slug="conf"), pk=7)

    assert Question.icon_url.func(q) is None
    reverse_mock.assert_not_called()
