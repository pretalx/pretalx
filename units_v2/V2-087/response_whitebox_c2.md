# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-087` (`ComposeMailBaseView.get_form_kwargs`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/mails.py` (dòng 461–481)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 12`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-087-WB-01 | `START → 1 → 4 → 7 → EXIT` | L465→L474 (Sai); L474→L477 (thoát vòng lặp) |
| P2 | V2-087-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 4 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 6 → 4 → 7 → EXIT` | L465→L466 (Đúng); L469→L470 (Đúng); L474→L475 (lặp); L474→L477 (thoát vòng lặp); L475→L474 (Sai); L475→L476 (Đúng) |
| P3 | V2-087-WB-03 | `START → 1 → 2 → 4 → 5 → 4 → 7 → EXIT` | L465→L466 (Đúng); L469→L474 (Sai); L474→L475 (lặp); L474→L477 (thoát vòng lặp); L475→L474 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-087-WB-01 | P1 | `test_V2_087_C2_no_template_empty_base_fields` | view = _make_view(monkeypatch, get_params={}, base_fields={}, errors=[]); kw = view.get_form_kwargs() | assert kw['initial'] == {}; assert kw['may_skip_queue'] is True | L465→L474 (Sai); L474→L477 (thoát vòng lặp) | Pass |
| V2-087-WB-02 | P2 | `test_V2_087_C2_template_found_and_loop_both_branches` | tpl = SimpleNamespace(subject='S', text='T', reply_to='R', bcc='B'); view = _make_view(monkeypatch, get_params={'template': '1', 'subject': 'S2'}, base_fields…; kw = view.get_form_kwargs() | assert kw['initial'] == {'subject': 'S2', 'text': 'T', 'reply_to': 'R', 'bcc': 'B'}; assert kw['may_skip_queue'] is False | L465→L466 (Đúng); L469→L470 (Đúng); L474→L475 (lặp); L474→L477 (thoát vòng lặp); L475→L474 (Sai); L475→L476 (Đúng) | Pass |
| V2-087-WB-03 | P3 | `test_V2_087_C2_template_not_found` | view = _make_view(monkeypatch, get_params={'template': '404'}, base_fields={'subject': No…; kw = view.get_form_kwargs() | assert kw['initial'] == {}; assert kw['may_skip_queue'] is True | L465→L466 (Đúng); L469→L474 (Sai); L474→L475 (lặp); L474→L477 (thoát vòng lặp); L475→L474 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_087_ComposeMailBaseView_get_form_kwargs.py
from types import SimpleNamespace

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView


def _make_view(monkeypatch, get_params=None, base_fields=None, template=None, errors=()):
    monkeypatch.setattr(
        ComposeMailBaseView.__bases__[0],
        "get_form_kwargs",
        lambda self: {},
        raising=False,
    )

    class FakeManager:
        def filter(self, pk=None):
            return SimpleNamespace(first=lambda: template)

    monkeypatch.setattr(mails_views.MailTemplate, "objects", FakeManager())
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))

    view = ComposeMailBaseView.__new__(ComposeMailBaseView)
    view.request = SimpleNamespace(event="EV", GET=dict(get_params or {}))
    view.form_class = SimpleNamespace(base_fields=dict(base_fields or {}))
    return view


def test_V2_087_C2_no_template_empty_base_fields(monkeypatch):
    # Nhánh L465→L474 (Sai), L474→L477 (thoát vòng lặp ngay)
    view = _make_view(monkeypatch, get_params={}, base_fields={}, errors=[])
    kw = view.get_form_kwargs()
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True


def test_V2_087_C2_template_found_and_loop_both_branches(monkeypatch):
    # Nhánh L465→L466 (Đúng), L469→L470 (Đúng),
    # L474→L475 (lặp), L475→L476 (Đúng: subject), L475→L474 (Sai: text), L474→L477 (thoát)
    tpl = SimpleNamespace(subject="S", text="T", reply_to="R", bcc="B")
    view = _make_view(
        monkeypatch,
        get_params={"template": "1", "subject": "S2"},
        base_fields={"subject": None, "text": None},
        template=tpl,
        errors=["E"],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {"subject": "S2", "text": "T", "reply_to": "R", "bcc": "B"}
    assert kw["may_skip_queue"] is False


def test_V2_087_C2_template_not_found(monkeypatch):
    # Nhánh L465→L466 (Đúng), L469→L474 (Sai)
    view = _make_view(
        monkeypatch,
        get_params={"template": "404"},
        base_fields={"subject": None},
        template=None,
        errors=[],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True
```
