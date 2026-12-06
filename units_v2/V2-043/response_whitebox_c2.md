# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-043` (`SpeakerOrgaSerializer.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/speaker.py` (dòng 115–124)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_043_SpeakerOrgaSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 14`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-043-WB-01 | `START → 1 → 2 → 3 → 4 → 2 → EXIT ; START → 1 → 2 → 3 → 5 → 7 → 8 → 2 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L124 (Đúng) |
| P2 | V2-043-WB-02 | `START → 1 → EXIT` | L117→thoát hàm (Sai) |
| P3 | V2-043-WB-03 | `START → 1 → 2 → 3 → 4 → 2 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 2 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L122 (Đúng) |
| P4 | V2-043-WB-04 | `START → 1 → 2 → 3 → 4 → 2 → EXIT ; START → 1 → 2 → 3 → 5 → 7 → 2 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L118 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-043-WB-01 | P1 | `test_speaker_orga_serializer_init_configures_cfp_fields[True-True-True-True]` | Tham số (request_availabilities, require_availabilities, expected_present, expected_required) = (False, False, False, None); cfp = SimpleNamespace(request_avatar=False, require_avatar=False, request_availabilities=…; ev… | assert ('availabilities' in serializer.fields) is expected_present; assert serializer.fields['availabilities'].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L124 (Đúng) | Pass |
| V2-043-WB-02 | P2 | `test_speaker_orga_serializer_init_without_event_keeps_availabilities` | serializer = SpeakerOrgaSerializer(context={}) | assert 'availabilities' in serializer.fields; assert serializer.fields['availabilities'].required is False | L117→thoát hàm (Sai) | Pass |
| V2-043-WB-03 | P3 | `test_speaker_orga_serializer_init_configures_cfp_fields[False-False-False-None]` | Tham số (request_availabilities, require_availabilities, expected_present, expected_required) = (True, False, True, False); cfp = SimpleNamespace(request_avatar=False, require_avatar=False, request_availabilities=…; eve… | assert ('availabilities' in serializer.fields) is expected_present; assert serializer.fields['availabilities'].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L122 (Đúng) | Pass |
| V2-043-WB-04 | P4 | `test_speaker_orga_serializer_init_configures_cfp_fields[True-False-True-False]` | Tham số (request_availabilities, require_availabilities, expected_present, expected_required) = (True, True, True, True); cfp = SimpleNamespace(request_avatar=False, require_avatar=False, request_availabilities=…; event… | assert ('availabilities' in serializer.fields) is expected_present; assert serializer.fields['availabilities'].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L118 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_043_SpeakerOrgaSerializer___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_043_SpeakerOrgaSerializer___init.py
# U179 (SpeakerOrgaSerializer.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.serializers.speaker import SpeakerOrgaSerializer, SpeakerSerializer
from pretalx.submission.models import QuestionTarget


pytestmark = pytest.mark.unit

def _speaker_obj(answers):
    return SimpleNamespace(answers=SimpleNamespace(all=lambda: list(answers)))


def test_speaker_orga_serializer_init_without_event_keeps_availabilities():
    serializer = SpeakerOrgaSerializer(context={})

    assert "availabilities" in serializer.fields
    assert serializer.fields["availabilities"].required is False


@pytest.mark.parametrize(
    ("request_availabilities", "require_availabilities", "expected_present", "expected_required"),
    (
        (False, False, False, None),
        (True, False, True, False),
        (True, True, True, True),
    ),
)
def test_speaker_orga_serializer_init_configures_cfp_fields(
    request_availabilities,
    require_availabilities,
    expected_present,
    expected_required,
):
    cfp = SimpleNamespace(
        request_avatar=False,
        require_avatar=False,
        request_availabilities=request_availabilities,
        require_availabilities=require_availabilities,
    )
    event = SimpleNamespace(cfp=cfp)

    serializer = SpeakerOrgaSerializer(
        context={
            "request": SimpleNamespace(
                event=event,
                query_params=SimpleNamespace(getlist=lambda *args: []),
            )
        }
    )

    assert ("availabilities" in serializer.fields) is expected_present
    if expected_present:
        assert serializer.fields["availabilities"].required is expected_required
```
