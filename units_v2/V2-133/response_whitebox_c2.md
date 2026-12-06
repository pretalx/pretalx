# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-133` (`SubmissionSerializer.get_resources`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 280–289)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_133_SubmissionSerializer_get_resources.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-133-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L284→L285 (Đúng); L287→L288 (Đúng) |
| P2 | V2-133-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT ; START → 1 → 2 → 3 → 5 → EXIT` | L284→L285 (Đúng); L287→L289 (Sai) |
| P3 | V2-133-WB-03 | `START → 1 → 3 → 4 → EXIT ; START → 1 → 3 → 5 → EXIT` | L284→L286 (Sai); L287→L289 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-133-WB-01 | P1 | `test_submission_serializer_get_resources_uses_expanded_serializer` | resources = [SimpleNamespace(pk=1, url='/r1', is_public=True, link='https://a')]; serializer = SubmissionSerializer(context={}); expanded = SimpleNamespace(to_representation=lambda items: [{'id': item.pk} for item in i… | assert serializer.get_resources(_submission_obj(resources=resources)) == [{'id': 1}] | L284→L285 (Đúng); L287→L288 (Đúng) | Pass |
| V2-133-WB-02 | P2 | `test_submission_serializer_get_resources_filters_sorts_and_returns_pks[True-expected_pks0]` | Tham số (public_resources, expected_pks) = (True, [2, 1]); resources = [SimpleNamespace(pk=1, url='/r1', is_public=True, link='https://b.example'), …; serializer = SubmissionSerializer(context={'public_resources': publi… | assert serializer.get_resources(_submission_obj(resources=resources)) == expected_pks | L284→L285 (Đúng); L287→L289 (Sai) | Pass |
| V2-133-WB-03 | P3 | `test_submission_serializer_get_resources_filters_sorts_and_returns_pks[False-expected_pks1]` | Tham số (public_resources, expected_pks) = (False, [2, 3, 1]); resources = [SimpleNamespace(pk=1, url='/r1', is_public=True, link='https://b.example'), …; serializer = SubmissionSerializer(context={'public_resources': p… | assert serializer.get_resources(_submission_obj(resources=resources)) == expected_pks | L284→L286 (Sai); L287→L289 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_133_SubmissionSerializer_get_resources.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_133_SubmissionSerializer_get_resources.py
# U113 (SubmissionSerializer.get_resources) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.serializers.submission import SubmissionSerializer


pytestmark = pytest.mark.unit

def _submission_obj(*, tags=(), resources=()):
    return SimpleNamespace(
        tags=SimpleNamespace(all=lambda: list(tags)),
        resources=SimpleNamespace(all=lambda: list(resources)),
    )


@pytest.mark.parametrize(
    ("public_resources", "expected_pks"),
    (
        (True, [2, 1]),
        (False, [2, 3, 1]),
    ),
)
def test_submission_serializer_get_resources_filters_sorts_and_returns_pks(
    monkeypatch, public_resources, expected_pks
):
    resources = [
        SimpleNamespace(pk=1, url="/r1", is_public=True, link="https://b.example"),
        SimpleNamespace(pk=2, url="/r2", is_public=True, link=None),
        SimpleNamespace(pk=3, url="/r3", is_public=False, link="https://a.example"),
        SimpleNamespace(pk=4, url="", is_public=True, link="https://ignored.example"),
    ]
    serializer = SubmissionSerializer(
        context={"public_resources": public_resources}
    )
    monkeypatch.setattr(serializer, "get_extra_flex_field", lambda name: None)

    assert (
        serializer.get_resources(_submission_obj(resources=resources)) == expected_pks
    )


def test_submission_serializer_get_resources_uses_expanded_serializer(monkeypatch):
    resources = [SimpleNamespace(pk=1, url="/r1", is_public=True, link="https://a")]
    serializer = SubmissionSerializer(context={})
    expanded = SimpleNamespace(
        to_representation=lambda items: [{"id": item.pk} for item in items]
    )
    monkeypatch.setattr(serializer, "get_extra_flex_field", lambda name: expanded)

    assert serializer.get_resources(_submission_obj(resources=resources)) == [{"id": 1}]
```
