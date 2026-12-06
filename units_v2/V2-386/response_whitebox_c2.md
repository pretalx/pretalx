# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-386` (`Question.icon_url`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/submission/models/question.py` (dòng 337–341)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_386_Question_icon_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-386-WB-01 | `START → 1 → 2 → EXIT` | L338→L339 (Đúng) |
| P2 | V2-386-WB-02 | `START → 1 → EXIT` | L338→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-386-WB-01 | P1 | `test_V2_386_C2_L338_true_show_icon` | reverse_mock = MagicMock(return_value='/api/events/conf/questions/7/icon/'); q = SimpleNamespace(show_icon=True, event=SimpleNamespace(slug='conf'), pk=7) | assert Question.icon_url.func(q) == '/api/events/conf/questions/7/icon/'; reverse_mock.assert_called_once_with('api:question-icon', kwargs={'event': 'conf', 'pk': 7}) | L338→L339 (Đúng) | Pass |
| V2-386-WB-02 | P2 | `test_V2_386_C2_L338_false_hide_icon` | reverse_mock = MagicMock(); q = SimpleNamespace(show_icon=False, event=SimpleNamespace(slug='conf'), pk=7) | assert Question.icon_url.func(q) is None; reverse_mock.assert_not_called() | L338→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_386_Question_icon_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_386_Question_icon_url.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.models import question as question_mod
from pretalx.submission.models.question import Question


def test_V2_386_C2_L338_true_show_icon(monkeypatch):
    """Phủ nhánh L338->L339 (Đúng): self.show_icon là True."""
    reverse_mock = MagicMock(return_value="/api/events/conf/questions/7/icon/")
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=True, event=SimpleNamespace(slug="conf"), pk=7)

    assert Question.icon_url.func(q) == "/api/events/conf/questions/7/icon/"
    reverse_mock.assert_called_once_with(
        "api:question-icon", kwargs={"event": "conf", "pk": 7}
    )


def test_V2_386_C2_L338_false_hide_icon(monkeypatch):
    """Phủ nhánh L338->thoát hàm (Sai): self.show_icon là False."""
    reverse_mock = MagicMock()
    monkeypatch.setattr(question_mod, "reverse", reverse_mock)
    q = SimpleNamespace(show_icon=False, event=SimpleNamespace(slug="conf"), pk=7)

    assert Question.icon_url.func(q) is None
    reverse_mock.assert_not_called()
```
