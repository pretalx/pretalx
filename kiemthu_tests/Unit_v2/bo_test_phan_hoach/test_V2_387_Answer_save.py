"""V2-387 (Answer.save) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `update_fields`, `self.answer_file.name` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from unittest.mock import MagicMock

from pretalx.common.models.mixins import PretalxModel
from pretalx.submission.models.question import Answer


def _make_answer(answer="old", file_name="uploads/slides.pdf"):
    return Answer(answer=answer, answer_file=file_name)


def test_V2_387_BB_01_update_fields_none(monkeypatch):
    super_save = MagicMock(return_value="saved")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="old")

    result = obj.save(update_fields=None)

    assert result == "saved"
    assert obj.answer == "old"
    super_save.assert_called_once_with(update_fields=None)


def test_V2_387_BB_02_update_fields_without_answer_file(monkeypatch):
    super_save = MagicMock(return_value="saved")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="old")

    result = obj.save(update_fields=["question"])

    assert result == "saved"
    assert obj.answer == "old"
    super_save.assert_called_once_with(update_fields=["question"])


def test_V2_387_BB_03_update_fields_with_answer_file(monkeypatch):
    super_save = MagicMock(return_value="saved")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="old", file_name="uploads/slides.pdf")

    result = obj.save(update_fields=["answer_file"])

    assert result == "saved"
    assert obj.answer == "file://uploads/slides.pdf"
    super_save.assert_called_once_with(update_fields={"answer_file", "answer"})


def test_V2_387_BB_04_update_fields_with_answer_file_and_extra_args(monkeypatch):
    super_save = MagicMock(return_value="saved")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="old", file_name="a.txt")

    result = obj.save(
        "arg1", update_fields=("answer_file", "question"), force_update=True
    )

    assert result == "saved"
    assert obj.answer == "file://a.txt"
    super_save.assert_called_once_with(
        "arg1",
        update_fields={"answer_file", "question", "answer"},
        force_update=True,
    )
