"""V2-387 (Answer.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): update_fields, self.answer_file.name
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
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
