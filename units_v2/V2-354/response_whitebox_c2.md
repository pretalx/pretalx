# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-354` (`SubmissionContent.new_speaker_form`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/submission.py` (dòng 608–614)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_354_SubmissionContent_new_speaker_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-354-WB-01 | `START → 1 → 2 → EXIT` | L609→L610 (Đúng) |
| P2 | V2-354-WB-02 | `START → 1 → EXIT` | L609→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-354-WB-01 | P1 | `test_V2_354_c2_no_submission_post_and_get` | calls = []; event = SimpleNamespace(slug='ev'); post_data = {'speaker-name': 'Alice'} (+4 thiết lập) | assert res_post == ('form', {'data': post_data, 'event': event, 'prefix': 'speaker'}); assert res_get == ('form', {'data': None, 'event': event, 'prefix': 'speaker'}); assert len(calls) == 2 | L609→L610 (Đúng) | Pass |
| V2-354-WB-02 | P2 | `test_V2_354_c2_has_submission_returns_none` | view = SimpleNamespace(submission=SimpleNamespace(pk=42), request=SimpleNamespace(method=… | assert SubmissionContent.new_speaker_form.__get__(view, SubmissionContent) is None | L609→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_354_SubmissionContent_new_speaker_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_354_SubmissionContent_new_speaker_form.py
# V2-354 (SubmissionContent.new_speaker_form) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionContent


pytestmark = pytest.mark.unit


def test_V2_354_c2_no_submission_post_and_get(monkeypatch):
    """Phủ nhánh L609->L610 (Đúng) với cả method=='POST' và method!='POST'."""
    calls = []

    def fake_form(**kwargs):
        calls.append(kwargs)
        return ("form", kwargs)

    monkeypatch.setattr(submission_views, "AddSpeakerForm", fake_form)
    event = SimpleNamespace(slug="ev")

    post_data = {"speaker-name": "Alice"}
    view_post = SimpleNamespace(
        submission=None,
        request=SimpleNamespace(method="POST", POST=post_data, event=event),
    )
    res_post = SubmissionContent.new_speaker_form.__get__(view_post, SubmissionContent)
    assert res_post == ("form", {"data": post_data, "event": event, "prefix": "speaker"})

    view_get = SimpleNamespace(
        submission=None,
        request=SimpleNamespace(method="GET", POST=post_data, event=event),
    )
    res_get = SubmissionContent.new_speaker_form.__get__(view_get, SubmissionContent)
    assert res_get == ("form", {"data": None, "event": event, "prefix": "speaker"})
    assert len(calls) == 2


def test_V2_354_c2_has_submission_returns_none(monkeypatch):
    """Phủ nhánh L609->thoát hàm (Sai): self.submission truthy."""
    monkeypatch.setattr(
        submission_views,
        "AddSpeakerForm",
        lambda **kwargs: (_ for _ in ()).throw(AssertionError("Không được gọi AddSpeakerForm")),
    )
    view = SimpleNamespace(
        submission=SimpleNamespace(pk=42),
        request=SimpleNamespace(method="GET", POST={}, event=SimpleNamespace()),
    )
    assert SubmissionContent.new_speaker_form.__get__(view, SubmissionContent) is None
```
