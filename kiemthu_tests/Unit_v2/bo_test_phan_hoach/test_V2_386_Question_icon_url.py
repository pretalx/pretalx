from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.models import question as question_mod
from pretalx.submission.models.question import Question


def test_V2_386_BB_01_show_icon_true_returns_reversed_url(monkeypatch):
    reverse_mock = MagicMock(return_value="/api/events/demo/questions/42/icon/")
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=True, event=SimpleNamespace(slug="demo"), pk=42)

    result = Question.icon_url.func(q)
    assert result == "/api/events/demo/questions/42/icon/"
    reverse_mock.assert_called_once_with(
        "api:question-icon", kwargs={"event": "demo", "pk": 42}
    )


def test_V2_386_BB_02_show_icon_false_returns_none(monkeypatch):
    reverse_mock = MagicMock()
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=False, event=SimpleNamespace(slug="demo"), pk=42)

    assert Question.icon_url.func(q) is None
    reverse_mock.assert_not_called()
