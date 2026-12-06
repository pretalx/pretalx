# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-399` (`validate_speaker_on_talk`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/validators/feedback.py` (dòng 8–12)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_399_validate_speaker_on_talk.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-399-WB-01 | `START → 1 → EXIT` | L9→thoát hàm (Sai) |
| P2 | V2-399-WB-02 | `START → 1 → 2 → EXIT` | L9→L10 (Đúng) |
| P3 | V2-399-WB-03 | `START → 1 → EXIT` | L9→thoát hàm (Sai) |
| P4 | V2-399-WB-04 | `START → 1 → EXIT` | L9→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-399-WB-01 | P1 | `test_c2_branch_L9_to_exit_false_short_circuit[talk_is_none]` | Tham số (talk, speaker) = (None, SimpleNamespace(pk=7)); Gọi `test_c2_branch_L9_to_exit_false_short_circuit` | assert validate_speaker_on_talk(talk, speaker) is None | L9→thoát hàm (Sai) | Pass |
| V2-399-WB-02 | P2 | `test_c2_branch_L9_to_L10_true_raises_validation_error` | talk = _make_mock_talk(exists_result=False); speaker = SimpleNamespace(pk=42); validate_speaker_on_talk(talk, speaker) | Ném ngoại lệ (pytest.raises(ValidationError)); talk.speakers.filter.assert_called_once_with(pk=42); talk.speakers.filter.return_value.exists.assert_called_once_with() (+1 assert) | L9→L10 (Đúng) | Pass |
| V2-399-WB-03 | P3 | `test_c2_branch_L9_to_exit_false_speaker_exists` | talk = _make_mock_talk(exists_result=True); speaker = SimpleNamespace(pk=7) | assert validate_speaker_on_talk(talk, speaker) is None; talk.speakers.filter.assert_called_once_with(pk=7); talk.speakers.filter.return_value.exists.assert_called_once_with() | L9→thoát hàm (Sai) | Pass |
| V2-399-WB-04 | P4 | `test_c2_branch_L9_to_exit_false_short_circuit[speaker_is_none]` | Tham số (talk, speaker) = (_make_mock_talk(exists_result=False), None); Gọi `test_c2_branch_L9_to_exit_false_short_circuit` | assert validate_speaker_on_talk(talk, speaker) is None | L9→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_399_validate_speaker_on_talk.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_399_validate_speaker_on_talk.py
# V2-399 (validate_speaker_on_talk) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.submission.validators.feedback import validate_speaker_on_talk


def _make_mock_talk(exists_result):
    filtered_qs = MagicMock()
    filtered_qs.exists.return_value = exists_result
    speakers_manager = MagicMock()
    speakers_manager.filter.return_value = filtered_qs
    return SimpleNamespace(speakers=speakers_manager)


def test_c2_branch_L9_to_L10_true_raises_validation_error():
    """Phủ nhánh L9→L10 (Đúng): talk truthy, speaker truthy, exists() == False."""
    talk = _make_mock_talk(exists_result=False)
    speaker = SimpleNamespace(pk=42)

    with pytest.raises(ValidationError) as exc_info:
        validate_speaker_on_talk(talk, speaker)

    talk.speakers.filter.assert_called_once_with(pk=42)
    talk.speakers.filter.return_value.exists.assert_called_once_with()
    assert exc_info.value.message_dict == {
        "speaker": ["This speaker is not a speaker of the given submission."]
    }


def test_c2_branch_L9_to_exit_false_speaker_exists():
    """Phủ nhánh L9→thoát hàm (Sai): talk truthy, speaker truthy, exists() == True."""
    talk = _make_mock_talk(exists_result=True)
    speaker = SimpleNamespace(pk=7)

    assert validate_speaker_on_talk(talk, speaker) is None
    talk.speakers.filter.assert_called_once_with(pk=7)
    talk.speakers.filter.return_value.exists.assert_called_once_with()


@pytest.mark.parametrize(
    ("talk", "speaker"),
    [
        (None, SimpleNamespace(pk=7)),
        (_make_mock_talk(exists_result=False), None),
    ],
    ids=["talk_is_none", "speaker_is_none"],
)
def test_c2_branch_L9_to_exit_false_short_circuit(talk, speaker):
    """Phủ nhánh L9→thoát hàm (Sai) do ngắn mạch khi talk hoặc speaker falsy."""
    assert validate_speaker_on_talk(talk, speaker) is None
    if talk is not None:
        talk.speakers.filter.assert_not_called()
```
