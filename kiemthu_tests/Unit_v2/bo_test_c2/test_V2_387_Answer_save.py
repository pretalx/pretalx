from unittest.mock import MagicMock

from pretalx.common.models.mixins import PretalxModel
from pretalx.submission.models.question import Answer


def _make_answer(answer="initial", file_name="docs/report.pdf"):
    return Answer(answer=answer, answer_file=file_name)


def test_V2_387_C2_L520_true_answer_file_in_update_fields(monkeypatch):
    """Phủ nhánh L520->L521 (Đúng): update_fields khác None và chứa 'answer_file'."""
    super_save = MagicMock(return_value="ok")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="initial", file_name="docs/report.pdf")

    result = obj.save(update_fields=["answer_file"])

    assert result == "ok"
    assert obj.answer == "file://docs/report.pdf"
    super_save.assert_called_once_with(update_fields={"answer_file", "answer"})


def test_V2_387_C2_L520_false_update_fields_none(monkeypatch):
    """Phủ nhánh L520->L523 (Sai): update_fields là None."""
    super_save = MagicMock(return_value="ok")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="initial")

    result = obj.save()

    assert result == "ok"
    assert obj.answer == "initial"
    super_save.assert_called_once_with(update_fields=None)


def test_V2_387_C2_L520_false_answer_file_not_in_update_fields(monkeypatch):
    """Phủ nhánh L520->L523 (Sai): update_fields khác None nhưng không chứa 'answer_file'."""
    super_save = MagicMock(return_value="ok")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="initial")

    result = obj.save(update_fields=["answer"])

    assert result == "ok"
    assert obj.answer == "initial"
    super_save.assert_called_once_with(update_fields=["answer"])
