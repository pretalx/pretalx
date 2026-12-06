# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-101` (`AnswerSerializer.validate`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/question.py` (dòng 274–297)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_101_AnswerSerializer_validate.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 12`, `V(G) = 5`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-101-WB-01 | `START → 1 → 2 → 4 → 7 → EXIT` | L277→L278 (Đúng); L284→L297 (Sai) |
| P2 | V2-101-WB-02 | `START → 1 → 4 → 5 → 7 → EXIT` | L277→L284 (Sai); L284→L285 (Đúng); L290→L297 (Sai) |
| P3 | V2-101-WB-03 | `START → 1 → 4 → 5 → 6 → EXIT` | L277→L284 (Sai); L284→L285 (Đúng); L290→L291 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-101-WB-01 | P1 | `test_answer_serializer_validate_multiple_valid_options` | question = SimpleNamespace(variant=QuestionVariant.MULTIPLE, min_options=1, max_options=2); serializer = _make_answer_serializer(question); calls = [] (+2 thiết lập) | assert result == data; assert calls == [(['opt1'], 1, 2)] | L277→L278 (Đúng); L284→L297 (Sai) | Pass |
| V2-101-WB-02 | P2 | `test_answer_serializer_validate_file_allowed_extension` | question = SimpleNamespace(variant=QuestionVariant.FILE, allowed_file_types=['pdf']); serializer = _make_answer_serializer(question); data = {'question': question, 'answer_file': SimpleNamespace(name='slides.PDF')} (+1 … | assert result == data | L277→L284 (Sai); L284→L285 (Đúng); L290→L297 (Sai) | Pass |
| V2-101-WB-03 | P3 | `test_answer_serializer_validate_file_disallowed_extension_raises` | question = SimpleNamespace(variant=QuestionVariant.FILE, allowed_file_types=['pdf']); serializer = _make_answer_serializer(question); serializer.validate({'question': question, 'answer_file': SimpleNamespace(name='scrip… | Ném ngoại lệ (pytest.raises(exceptions.ValidationError)); assert 'answer_file' in exc_info.value.detail | L277→L284 (Sai); L284→L285 (Đúng); L290→L291 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_101_AnswerSerializer_validate.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_101_AnswerSerializer_validate.py
# U112 (AnswerSerializer.validate) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import exceptions
from pretalx.api.serializers import question as question_serializers
from pretalx.submission.models import QuestionVariant


pytestmark = pytest.mark.unit

def _make_answer_serializer(question):
    serializer = question_serializers.AnswerSerializer()
    serializer.get_with_fallback = lambda data, field: (
        question if field == "question" else data.get(field)
    )
    return serializer


def test_answer_serializer_validate_multiple_valid_options(monkeypatch):
    question = SimpleNamespace(
        variant=QuestionVariant.MULTIPLE, min_options=1, max_options=2
    )
    serializer = _make_answer_serializer(question)
    calls = []

    monkeypatch.setattr(
        question_serializers,
        "validate_option_count",
        lambda opts, min_o, max_o: calls.append((opts, min_o, max_o)),
    )

    data = {"question": question, "options": ["opt1"]}
    result = serializer.validate(data)

    assert result == data
    assert calls == [(["opt1"], 1, 2)]


def test_answer_serializer_validate_file_allowed_extension(monkeypatch):
    question = SimpleNamespace(
        variant=QuestionVariant.FILE, allowed_file_types=["pdf"]
    )
    serializer = _make_answer_serializer(question)

    monkeypatch.setattr(
        question_serializers,
        "resolve_file_types",
        lambda allowed: {"pdf": [".pdf"]},
    )

    data = {"question": question, "answer_file": SimpleNamespace(name="slides.PDF")}
    result = serializer.validate(data)

    assert result == data


def test_answer_serializer_validate_file_disallowed_extension_raises(monkeypatch):
    question = SimpleNamespace(
        variant=QuestionVariant.FILE, allowed_file_types=["pdf"]
    )
    serializer = _make_answer_serializer(question)

    monkeypatch.setattr(
        question_serializers,
        "resolve_file_types",
        lambda allowed: {"pdf": [".pdf"]},
    )

    with pytest.raises(exceptions.ValidationError) as exc_info:
        serializer.validate(
            {"question": question, "answer_file": SimpleNamespace(name="script.exe")}
        )

    assert "answer_file" in exc_info.value.detail
```
