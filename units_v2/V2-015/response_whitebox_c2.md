# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-015` (`AnswerCreateSerializer.validate`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/question.py` (dòng 355–388)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_015_AnswerCreateSerializer_validate.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 23`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-015-WB-01 | `START → 1 → 7 → 9 → 10 → 12 → 13 → EXIT` | L358→L374 (Sai); L376→L380 (Sai); L380→L381 (lặp); L381→L383 (Sai); L383→L384 (Đúng) |
| P2 | V2-015-WB-02 | `START → 1 → 2 → 3 → EXIT` | L358→L359 (Đúng); L360→L361 (Đúng) |
| P3 | V2-015-WB-03 | `START → 1 → 2 → 4 → 5 → 4 → 5 → 6 → EXIT` | L358→L359 (Đúng); L360→L366 (Sai); L366→L367 (lặp); L367→L366 (Sai); L367→L368 (Đúng) |
| P4 | V2-015-WB-04 | `START → 1 → 2 → 4 → 5 → 4 → 7 → 9 → 10 → 11 → 9 → 14 → EXIT ; START → 1 → 2 → 4 → 7 → 9 → 10 → 12 → 9 → 14 → EXIT` | L358→L359 (Đúng); L360→L366 (Sai); L366→L367 (lặp); L366→L374 (thoát vòng lặp); L367→L366 (Sai); L376→L380 (Sai); L380→L381 (lặp); L380→L388 (thoát vòng lặp); L381→L382 (Đúng); L381→L383 (Sai); L383→L380 (Sai) |
| P5 | V2-015-WB-05 | `START → 1 → 7 → 8 → EXIT` | L358→L374 (Sai); L376→L377 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-015-WB-01 | P1 | `test_c2_L358_false_L383_true_other_target_set` | s = _StubSerializer(); q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.REVIEWER); s.validate({'question': q, 'review': object(), 'submission': object()}) | Ném ngoại lệ (pytest.raises(exceptions.ValidationError)); assert 'submission' in exc.value.detail | L358→L374 (Sai); L376→L380 (Sai); L380→L381 (lặp); L381→L383 (Sai); L383→L384 (Đúng) | Pass |
| V2-015-WB-02 | P2 | `test_c2_L358_true_L360_true_missing_options` | s = _StubSerializer(); q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSI…; s.validate({'question': q, 'options': None, 'submission': object()}) | Ném ngoại lệ (pytest.raises(exceptions.ValidationError)); assert 'options' in exc.value.detail | L358→L359 (Đúng); L360→L361 (Đúng) | Pass |
| V2-015-WB-03 | P3 | `test_c2_L358_true_L360_false_L366_loop_L367_true` | s = _StubSerializer(); q = SimpleNamespace(pk=1, variant=QuestionVariant.MULTIPLE, target=QuestionTarget.SUBMISS…; opts = [SimpleNamespace(pk=10, question_id=1), SimpleNamespace(pk=11, question_id=99)] (+1 thiết lập) | Ném ngoại lệ (pytest.raises(exceptions.ValidationError)); assert 'Option 11 does not belong to question 1.' in str(exc.value.detail['options']) | L358→L359 (Đúng); L360→L366 (Sai); L366→L367 (lặp); L367→L366 (Sai); L367→L368 (Đúng) | Pass |
| V2-015-WB-04 | P4 | `test_c2_L358_true_L366_exit_L376_false_L380_loop_and_exit` | s = _StubSerializer(); q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSI…; data = {'question': q, 'options': [SimpleNamespace(pk=10, question_id=1)], 'submission': … (+1 thiết lập) | assert res == {'validated': data} | L358→L359 (Đúng); L360→L366 (Sai); L366→L367 (lặp); L366→L374 (thoát vòng lặp); L367→L366 (Sai); L376→L380 (Sai); L380→L381 (lặp); L380→L388 (thoát vòng lặp); L381→L382 (Đúng); L381→L383 (Sai); L383→L380 (Sai) | Pass |
| V2-015-WB-05 | P5 | `test_c2_L358_false_L376_true_missing_required_target` | s = _StubSerializer(); q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.SPEAKER); s.validate({'question': q}) | Ném ngoại lệ (pytest.raises(exceptions.ValidationError)); assert 'person' in exc.value.detail | L358→L374 (Sai); L376→L377 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_015_AnswerCreateSerializer_validate.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_015_AnswerCreateSerializer_validate.py
# V2-015 (AnswerCreateSerializer.validate) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from rest_framework import exceptions

from pretalx.api.serializers.question import AnswerCreateSerializer, AnswerSerializer
from pretalx.submission.models import QuestionTarget, QuestionVariant

pytestmark = pytest.mark.unit


class _StubSerializer(AnswerCreateSerializer):
    def __init__(self, input_fields=None):
        if input_fields is not None:
            self._INPUT_FIELDS = input_fields
        self.fields = {
            "submission": SimpleNamespace(source="submission"),
            "person": SimpleNamespace(source="speaker"),
            "review": SimpleNamespace(source="review"),
        }

    def get_with_fallback(self, data, key):
        return data.get(key)


@pytest.fixture(autouse=True)
def _stub_super_validate(monkeypatch):
    monkeypatch.setattr(AnswerSerializer, "validate", lambda self, data: {"validated": data})


def test_c2_L358_true_L360_true_missing_options():
    """Phủ nhánh: L358->L359 (Đúng), L360->L361 (Đúng)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate({"question": q, "options": None, "submission": object()})
    assert "options" in exc.value.detail


def test_c2_L358_true_L360_false_L366_loop_L367_true():
    """Phủ nhánh: L358->L359 (Đúng), L360->L366 (Sai), L366->L367 (lặp), L367->L368 (Đúng)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.MULTIPLE, target=QuestionTarget.SUBMISSION)
    opts = [
        SimpleNamespace(pk=10, question_id=1),
        SimpleNamespace(pk=11, question_id=99),
    ]
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate({"question": q, "options": opts, "submission": object()})
    assert "Option 11 does not belong to question 1." in str(exc.value.detail["options"])


def test_c2_L358_true_L366_exit_L376_false_L380_loop_and_exit():
    """Phủ nhánh: L366->L374 (thoát vòng lặp), L367->L366 (Sai), L376->L380 (Sai),
    L380->L381 (lặp), L380->L388 (thoát vòng lặp), L381->L382 (Đúng), L381->L383 (Sai), L383->L380 (Sai)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.CHOICES, target=QuestionTarget.SUBMISSION)
    data = {
        "question": q,
        "options": [SimpleNamespace(pk=10, question_id=1)],
        "submission": object(),
    }
    res = s.validate(data)
    assert res == {"validated": data}


def test_c2_L358_false_L376_true_missing_required_target():
    """Phủ nhánh: L358->L374 (Sai), L376->L377 (Đúng)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.SPEAKER)
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate({"question": q})
    assert "person" in exc.value.detail


def test_c2_L358_false_L383_true_other_target_set():
    """Phủ nhánh: L358->L374 (Sai), L376->L380 (Sai), L381->L383 (Sai), L383->L384 (Đúng)."""
    s = _StubSerializer()
    q = SimpleNamespace(pk=1, variant=QuestionVariant.STRING, target=QuestionTarget.REVIEWER)
    with pytest.raises(exceptions.ValidationError) as exc:
        s.validate({"question": q, "review": object(), "submission": object()})
    assert "submission" in exc.value.detail
```
