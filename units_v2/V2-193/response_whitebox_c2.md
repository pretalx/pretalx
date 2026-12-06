# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-193` (`search_speakers`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 81–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_193_search_speakers.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-193-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 4 → 6 → EXIT` | L83→L84 (Đúng); L86→L87 (lặp); L86→L88 (thoát vòng lặp) |
| P2 | V2-193-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → 6 → EXIT` | L83→L85 (Sai); L86→L87 (lặp); L86→L88 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-193-WB-01 | P1 | `test_search_speakers_include_email_true_branch` | qs = _StubQuerySet(); res = search_speakers(qs, 'ada', prefix='speakers__', include_email=True) | assert res is qs.result; assert qs.aliases == {'search_speaker_name': 'N:speakers__', 'search_speaker_email': 'E:speakers__'}; assert qs.filter_arg == Q(search_speaker_name__icontains='ada') \| Q(search_speaker_email__ic… | L83→L84 (Đúng); L86→L87 (lặp); L86→L88 (thoát vòng lặp) | Pass |
| V2-193-WB-02 | P2 | `test_search_speakers_include_email_false_branch` | qs = _StubQuerySet(); initial = Q(title__icontains='ada'); res = search_speakers(qs, 'ada', include_email=False, or_q=initial) | assert res is qs.result; assert qs.aliases == {'search_speaker_name': 'N:'}; assert qs.filter_arg == Q(title__icontains='ada') \| Q(search_speaker_name__icontains='ada') | L83→L85 (Sai); L86→L87 (lặp); L86→L88 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_193_search_speakers.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_193_search_speakers.py
# V2-193 (search_speakers) — Bộ test Hộp trắng (C2)
import pytest
from django.db.models import Q

from pretalx.submission.domain.queries import submission as sub_queries
from pretalx.submission.domain.queries.submission import search_speakers

pytestmark = pytest.mark.unit


class _StubQuerySet:
    def __init__(self):
        self.aliases = None
        self.filter_arg = None
        self.result = object()

    def alias(self, **kwargs):
        self.aliases = kwargs
        return self

    def filter(self, q):
        self.filter_arg = q
        return self.result


def test_search_speakers_include_email_true_branch(monkeypatch):
    """Phủ nhánh L83->L84 (Đúng), L86->L87 (lặp 2 lần), L86->L88 (thoát vòng lặp)."""
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"N:{p}")
    monkeypatch.setattr(sub_queries, "speaker_email_expression", lambda p: f"E:{p}")
    qs = _StubQuerySet()

    res = search_speakers(qs, "ada", prefix="speakers__", include_email=True)

    assert res is qs.result
    assert qs.aliases == {
        "search_speaker_name": "N:speakers__",
        "search_speaker_email": "E:speakers__",
    }
    assert qs.filter_arg == (
        Q(search_speaker_name__icontains="ada")
        | Q(search_speaker_email__icontains="ada")
    )


def test_search_speakers_include_email_false_branch(monkeypatch):
    """Phủ nhánh L83->L85 (Sai), L86->L87 (lặp 1 lần), L86->L88 (thoát vòng lặp), or_q khác None."""
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"N:{p}")
    qs = _StubQuerySet()
    initial = Q(title__icontains="ada")

    res = search_speakers(qs, "ada", include_email=False, or_q=initial)

    assert res is qs.result
    assert qs.aliases == {"search_speaker_name": "N:"}
    assert qs.filter_arg == (
        Q(title__icontains="ada") | Q(search_speaker_name__icontains="ada")
    )
```
