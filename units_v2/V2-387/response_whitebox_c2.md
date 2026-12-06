# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-387` (`Answer.save`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/question.py` (dòng 519–523)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_387_Answer_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-387-WB-01 | `START → 1 → 3 → EXIT` | L520→L523 (Sai) |
| P2 | V2-387-WB-02 | `START → 1 → 2 → 3 → EXIT` | L520→L521 (Đúng) |
| P3 | V2-387-WB-03 | `START → 1 → 3 → EXIT` | L520→L523 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-387-WB-01 | P1 | `test_V2_387_C2_L520_false_answer_file_not_in_update_fields` | super_save = MagicMock(return_value='ok'); obj = _make_answer(answer='initial'); result = obj.save(update_fields=['answer']) | assert result == 'ok'; assert obj.answer == 'initial'; super_save.assert_called_once_with(update_fields=['answer']) | L520→L523 (Sai) | Pass |
| V2-387-WB-02 | P2 | `test_V2_387_C2_L520_true_answer_file_in_update_fields` | super_save = MagicMock(return_value='ok'); obj = _make_answer(answer='initial', file_name='docs/report.pdf'); result = obj.save(update_fields=['answer_file']) | assert result == 'ok'; assert obj.answer == 'file://docs/report.pdf'; super_save.assert_called_once_with(update_fields={'answer_file', 'answer'}) | L520→L521 (Đúng) | Pass |
| V2-387-WB-03 | P3 | `test_V2_387_C2_L520_false_update_fields_none` | super_save = MagicMock(return_value='ok'); obj = _make_answer(answer='initial'); result = obj.save() | assert result == 'ok'; assert obj.answer == 'initial'; super_save.assert_called_once_with(update_fields=None) | L520→L523 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_387_Answer_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_387_Answer_save.py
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
```
