# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-071` (`SubmissionOrgaSerializer.create`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 396–415)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_071_SubmissionOrgaSerializer_create.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-071-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → EXIT` | L400→L401 (Đúng); L402→L403 (Đúng); L411→L412 (Đúng); L413→L414 (Đúng) |
| P2 | V2-071-WB-02 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L400→L402 (Sai); L402→L405 (Sai); L411→L413 (Sai); L413→L415 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-071-WB-01 | P1 | `test_c2_all_true_branches` | ser, created_sub, captured = _setup(monkeypatch); img, r1 = (object(), object()); res = SubmissionOrgaSerializer.create(ser, {'title': 'Talk', 'get_duration': 30, 'assigne… | assert res is created_sub; assert captured['submission_kwargs']['duration'] == 30; assert captured['submission_kwargs']['content_locale'] == 'en' (+2 assert) | L400→L401 (Đúng); L402→L403 (Đúng); L411→L412 (Đúng); L413→L414 (Đúng) | Pass |
| V2-071-WB-02 | P2 | `test_c2_all_false_branches` | ser, created_sub, captured = _setup(monkeypatch); res = SubmissionOrgaSerializer.create(ser, {'title': 'Talk', 'content_locale': 'fr'}) | assert res is created_sub; assert 'duration' not in captured['submission_kwargs']; assert captured['submission_kwargs']['content_locale'] == 'fr' (+2 assert) | L400→L402 (Sai); L402→L405 (Sai); L411→L413 (Sai); L413→L415 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_071_SubmissionOrgaSerializer_create.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_071_SubmissionOrgaSerializer_create.py
# V2-071 (SubmissionOrgaSerializer.create) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers import submission as sub_ser_mod
from pretalx.api.serializers.submission import SubmissionOrgaSerializer

pytestmark = pytest.mark.unit


def _setup(monkeypatch):
    captured = {}
    created_sub = SimpleNamespace(
        assigned_reviewers=SimpleNamespace(set=MagicMock()),
    )

    def fake_submission(**kw):
        captured["submission_kwargs"] = dict(kw)
        return created_sub

    monkeypatch.setattr(sub_ser_mod, "Submission", fake_submission)
    monkeypatch.setattr(
        sub_ser_mod,
        "create_submission",
        lambda *, submission, user, orga, tags: submission,
    )
    ser = SimpleNamespace(
        event=SimpleNamespace(locale="en"),
        context={"request": SimpleNamespace(user=SimpleNamespace(pk=1))},
        _store_image=MagicMock(),
    )
    return ser, created_sub, captured


def test_c2_all_true_branches(monkeypatch):
    # L400->L401 (T), L402->L403 (T), L411->L412 (T), L413->L414 (T)
    ser, created_sub, captured = _setup(monkeypatch)
    img, r1 = object(), object()

    res = SubmissionOrgaSerializer.create(
        ser,
        {
            "title": "Talk",
            "get_duration": 30,
            "assigned_reviewers": [r1],
            "image": img,
        },
    )

    assert res is created_sub
    assert captured["submission_kwargs"]["duration"] == 30
    assert captured["submission_kwargs"]["content_locale"] == "en"
    created_sub.assigned_reviewers.set.assert_called_once_with([r1])
    ser._store_image.assert_called_once_with(created_sub, img)


def test_c2_all_false_branches(monkeypatch):
    # L400->L402 (F), L402->L405 (F), L411->L413 (F), L413->L415 (F)
    ser, created_sub, captured = _setup(monkeypatch)

    res = SubmissionOrgaSerializer.create(
        ser,
        {
            "title": "Talk",
            "content_locale": "fr",
        },
    )

    assert res is created_sub
    assert "duration" not in captured["submission_kwargs"]
    assert captured["submission_kwargs"]["content_locale"] == "fr"
    created_sub.assigned_reviewers.set.assert_not_called()
    ser._store_image.assert_not_called()
```
