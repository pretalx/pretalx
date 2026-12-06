# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-303` (`queued_mail_filters`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/interfaces/filters.py` (dòng 58–79)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_303_queued_mail_filters.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-303-WB-01 | `START → 1 → 2 → 3 → EXIT` | L60→L61 (Đúng) |
| P2 | V2-303-WB-02 | `START → 1 → 3 → EXIT` | L60→L69 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-303-WB-01 | P1 | `test_V2_303_C2_branch_L60_true_not_sent` | _stub_filters(monkeypatch); result = queued_mail_filters({'sent': False}) | assert [item[0] for item in result] == ['search', 'status', 'track']; assert result[0][1]['search'] is filters_module.search_mails; assert result[1][1]['name'] == 'status' (+6 assert) | L60→L61 (Đúng) | Pass |
| V2-303-WB-02 | P2 | `test_V2_303_C2_branch_L60_false_sent_true` | _stub_filters(monkeypatch); result = queued_mail_filters({'sent': True}) | assert [item[0] for item in result] == ['search', 'track'] | L60→L69 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_303_queued_mail_filters.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_303_queued_mail_filters.py
# V2-303 (queued_mail_filters) — Bộ test Hộp trắng (C2)
import pytest

from pretalx.mail.interfaces import filters as filters_module
from pretalx.mail.interfaces.filters import queued_mail_filters

pytestmark = pytest.mark.unit


def _stub_filters(monkeypatch):
    monkeypatch.setattr(
        filters_module,
        "SearchFilter",
        lambda **kwargs: ("search", kwargs),
    )
    monkeypatch.setattr(
        filters_module,
        "MailStatusFilter",
        lambda **kwargs: ("status", kwargs),
    )
    monkeypatch.setattr(
        filters_module,
        "MailTrackFilter",
        lambda **kwargs: ("track", kwargs),
    )


def test_V2_303_C2_branch_L60_true_not_sent(monkeypatch):
    """Phủ nhánh L60->L61 (Đúng): not context.get('sent') là True."""
    _stub_filters(monkeypatch)

    result = queued_mail_filters({"sent": False})

    assert [item[0] for item in result] == ["search", "status", "track"]
    assert result[0][1]["search"] is filters_module.search_mails
    assert result[1][1]["name"] == "status"
    assert result[1][1]["field"] == "computed_state"
    assert result[1][1]["with_counts"] is True
    assert result[2][1]["name"] == "track"
    assert result[2][1]["field"] == "submissions__track"
    assert result[2][1]["count_attr"] == "mail_count"
    assert result[2][1]["distinct"] is True


def test_V2_303_C2_branch_L60_false_sent_true(monkeypatch):
    """Phủ nhánh L60->L69 (Sai): context.get('sent') truthy."""
    _stub_filters(monkeypatch)

    result = queued_mail_filters({"sent": True})

    assert [item[0] for item in result] == ["search", "track"]
```
