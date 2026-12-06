# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-157` (`TemplateColumn.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/columns.py` (dòng 166–172)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_157_TemplateColumn___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-157-WB-01 | `START → 1 → 3 → 5 → EXIT` | L167→L169 (Sai); L169→L171 (Sai) |
| P2 | V2-157-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L167→L169 (Sai); L169→L170 (Đúng) |
| P3 | V2-157-WB-03 | `START → 1 → 2 → 3 → 4 → 5 → EXIT` | L167→L168 (Đúng); L169→L170 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-157-WB-01 | P1 | `test_c2_l167_false_and_l169_false` | super_calls = []; col = TemplateColumn(template_code='tpl') | assert col.context_object_name == 'record'; assert col.placeholder == '&mdash;'; assert col.template_context == {} (+1 assert) | L167→L169 (Sai); L169→L171 (Sai) | Pass |
| V2-157-WB-02 | P2 | `test_c2_l167_false_falsy_name_and_l169_true_empty_placeholder` | super_calls = []; col = TemplateColumn(context_object_name='', placeholder='') | assert col.context_object_name == 'record'; assert col.placeholder == ''; assert col.template_context == {} (+1 assert) | L167→L169 (Sai); L169→L170 (Đúng) | Pass |
| V2-157-WB-03 | P3 | `test_c2_l167_true_and_l169_true` | super_calls = []; col = TemplateColumn('arg1', template_context={'k': 'v'}, placeholder='N/A', context_obje… | assert col.context_object_name == 'item'; assert col.placeholder == 'N/A'; assert col.template_context == {'k': 'v'} (+1 assert) | L167→L168 (Đúng); L169→L170 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_157_TemplateColumn___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_157_TemplateColumn___init.py
import django_tables2 as tables

from pretalx.common.tables.columns import TemplateColumn


def test_c2_l167_true_and_l169_true(monkeypatch):
    """Nhánh L167->L168 (Đúng) và L169->L170 (Đúng): có context_object_name và placeholder."""
    super_calls = []

    def fake_super_init(self, *args, **kwargs):
        super_calls.append((args, kwargs))

    monkeypatch.setattr(tables.TemplateColumn, "__init__", fake_super_init)

    col = TemplateColumn(
        "arg1",
        template_context={"k": "v"},
        placeholder="N/A",
        context_object_name="item",
        extra="ok",
    )

    assert col.context_object_name == "item"
    assert col.placeholder == "N/A"
    assert col.template_context == {"k": "v"}
    assert super_calls == [(("arg1",), {"extra": "ok"})]


def test_c2_l167_false_and_l169_false(monkeypatch):
    """Nhánh L167->L169 (Sai) và L169->L171 (Sai): không truyền context_object_name và placeholder=None."""
    super_calls = []

    def fake_super_init(self, *args, **kwargs):
        super_calls.append((args, kwargs))

    monkeypatch.setattr(tables.TemplateColumn, "__init__", fake_super_init)

    col = TemplateColumn(template_code="tpl")

    assert col.context_object_name == "record"
    assert col.placeholder == "&mdash;"
    assert col.template_context == {}
    assert super_calls == [((), {"template_code": "tpl"})]


def test_c2_l167_false_falsy_name_and_l169_true_empty_placeholder(monkeypatch):
    """Nhánh L167->L169 (Sai với '') và L169->L170 (Đúng với '' không phải None)."""
    super_calls = []

    def fake_super_init(self, *args, **kwargs):
        super_calls.append((args, kwargs))

    monkeypatch.setattr(tables.TemplateColumn, "__init__", fake_super_init)

    col = TemplateColumn(context_object_name="", placeholder="")

    assert col.context_object_name == "record"
    assert col.placeholder == ""
    assert col.template_context == {}
    assert super_calls == [((), {})]
```
