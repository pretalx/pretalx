# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-327` (`CfPQuestionRemind.form_valid`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 594–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_327_CfPQuestionRemind_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-327-WB-01 | `START → 1 → 2 → 5 → EXIT` | L599→L618 (thoát vòng lặp) |
| P2 | V2-327-WB-02 | `START → 1 → 2 → 3 → 2 → 5 → EXIT ; START → 1 → 2 → 3 → 4 → 2 → 5 → EXIT` | L599→L600 (lặp); L599→L618 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-327-WB-01 | P1 | `test_v2_327_c2_loop_zero_iterations` | missing_mock = MagicMock(); save_draft_mock = MagicMock(); view = CfPQuestionRemind.__new__(CfPQuestionRemind) (+2 thiết lập) | assert view.form_valid(form) == 'OK'; form.get_question_queryset.assert_called_once_with(); missing_mock.assert_not_called() (+1 assert) | L599→L618 (thoát vòng lặp) | Pass |
| V2-327-WB-02 | P2 | `test_v2_327_c2_loop_multiple_iterations_both_missing_branches` | q1 = SimpleNamespace(question='Question 1'); p1 = SimpleNamespace(effective_locale='en'); p2 = SimpleNamespace(effective_locale='de') (+4 thiết lập) | assert view.form_valid(form) == 'OK'; save_draft_mock.assert_called_once_with('MAIL', to_speakers=[p2]) | L599→L600 (lặp); L599→L618 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_327_CfPQuestionRemind_form_valid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_327_CfPQuestionRemind_form_valid.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from django.views.generic import FormView

from pretalx.orga.views import cfp as cfp_module
from pretalx.orga.views.cfp import CfPQuestionRemind


def test_v2_327_c2_loop_zero_iterations(monkeypatch):
    """Phủ nhánh L599->L618 (thoát vòng lặp ngay, 0 lần lặp)."""
    missing_mock = MagicMock()
    save_draft_mock = MagicMock()
    monkeypatch.setattr(cfp_module, "missing_questions_for_speaker", missing_mock)
    monkeypatch.setattr(cfp_module, "save_draft", save_draft_mock)
    monkeypatch.setattr(FormView, "form_valid", MagicMock(return_value="OK"))

    view = CfPQuestionRemind.__new__(CfPQuestionRemind)
    view.request = SimpleNamespace(
        event=SimpleNamespace(urls=SimpleNamespace(user_submissions="/me/"))
    )
    form = SimpleNamespace(
        get_submissions=MagicMock(return_value=[]),
        get_speakers=MagicMock(return_value=[]),
        get_question_queryset=MagicMock(return_value=["q_default"]),
        cleaned_data={"questions": None},
    )

    assert view.form_valid(form) == "OK"
    form.get_question_queryset.assert_called_once_with()
    missing_mock.assert_not_called()
    save_draft_mock.assert_not_called()


def test_v2_327_c2_loop_multiple_iterations_both_missing_branches(monkeypatch):
    """Phủ nhánh L599->L600 (lặp 2 lần) và cả 2 nhánh của if missing (True & False)."""
    q1 = SimpleNamespace(question="Question 1")
    p1 = SimpleNamespace(effective_locale="en")
    p2 = SimpleNamespace(effective_locale="de")

    monkeypatch.setattr(
        cfp_module,
        "missing_questions_for_speaker",
        MagicMock(side_effect=[[], [q1]]),
    )
    monkeypatch.setattr(cfp_module, "mail_template_by_role", MagicMock(return_value=object()))
    monkeypatch.setattr(cfp_module, "render_template_to_mail", MagicMock(return_value="MAIL"))
    save_draft_mock = MagicMock()
    monkeypatch.setattr(cfp_module, "save_draft", save_draft_mock)
    monkeypatch.setattr(cfp_module, "Recipient", MagicMock(side_effect=lambda p: p))
    monkeypatch.setattr(FormView, "form_valid", MagicMock(return_value="OK"))

    view = CfPQuestionRemind.__new__(CfPQuestionRemind)
    view.request = SimpleNamespace(
        event=SimpleNamespace(urls=SimpleNamespace(user_submissions="/me/"))
    )
    form = SimpleNamespace(
        get_submissions=MagicMock(return_value=["sub1"]),
        get_speakers=MagicMock(return_value=[p1, p2]),
        get_question_queryset=MagicMock(),
        cleaned_data={"questions": [q1]},
    )

    assert view.form_valid(form) == "OK"
    save_draft_mock.assert_called_once_with("MAIL", to_speakers=[p2])
```
