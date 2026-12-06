# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-113` (`Organiser.clean`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/models/organiser.py` (dòng 72–83)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_113_Organiser_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-113-WB-01 | `START → 1 → 2 → EXIT` | L74→L75 (Đúng) |
| P2 | V2-113-WB-02 | `START → 1 → 3 → 5 → EXIT` | L74→L76 (Sai); L78→L80 (Sai); L80→thoát hàm (Sai) |
| P3 | V2-113-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L74→L76 (Sai); L78→L79 (Đúng); L80→L81 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-113-WB-01 | P1 | `test_c2_empty_slug_returns_early` | _patch_objects(monkeypatch, True); org = Organiser(slug='') | assert org.clean() is None | L74→L75 (Đúng) | Pass |
| V2-113-WB-02 | P2 | `test_c2_adding_true_and_exists_false` | qs = _patch_objects(monkeypatch, False); org = Organiser(slug='OrgA'); org._state.adding = True | assert org.clean() is None; assert org.slug == 'orga'; assert qs.excluded == [] | L74→L76 (Sai); L78→L80 (Sai); L80→thoát hàm (Sai) | Pass |
| V2-113-WB-03 | P3 | `test_c2_adding_false_and_exists_true` | qs = _patch_objects(monkeypatch, True); org = Organiser(pk=5, slug='OrgB'); org._state.adding = False (+1 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)); assert org.slug == 'orgb'; assert qs.excluded == [{'pk': 5}] (+1 assert) | L74→L76 (Sai); L78→L79 (Đúng); L80→L81 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_113_Organiser_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_113_Organiser_clean.py
# V2-113 (Organiser.clean) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.models.organiser import Organiser


pytestmark = pytest.mark.unit


class _FakeQS:
    def __init__(self, exists_val):
        self._exists = exists_val
        self.excluded = []

    def exclude(self, **kw):
        self.excluded.append(kw)
        return self

    def exists(self):
        return self._exists


def _patch_objects(monkeypatch, exists_val):
    qs = _FakeQS(exists_val)
    monkeypatch.setattr(
        Organiser,
        "objects",
        type("_Mgr", (), {"filter": staticmethod(lambda **kw: qs)})(),
    )
    return qs


def test_c2_empty_slug_returns_early(monkeypatch):
    # Phủ L74→L75 (Đúng)
    _patch_objects(monkeypatch, True)
    org = Organiser(slug="")
    assert org.clean() is None


def test_c2_adding_true_and_exists_false(monkeypatch):
    # Phủ L74→L76 (Sai), L78→L80 (Sai), L80→thoát hàm (Sai)
    qs = _patch_objects(monkeypatch, False)
    org = Organiser(slug="OrgA")
    org._state.adding = True
    assert org.clean() is None
    assert org.slug == "orga"
    assert qs.excluded == []


def test_c2_adding_false_and_exists_true(monkeypatch):
    # Phủ L74→L76 (Sai), L78→L79 (Đúng), L80→L81 (Đúng)
    qs = _patch_objects(monkeypatch, True)
    org = Organiser(pk=5, slug="OrgB")
    org._state.adding = False
    with pytest.raises(ValidationError) as exc:
        org.clean()
    assert org.slug == "orgb"
    assert qs.excluded == [{"pk": 5}]
    assert "slug" in exc.value.message_dict
```
