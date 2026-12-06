# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-190` (`validate_email_unique`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/validators.py` (dòng 8–27)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_190_validate_email_unique.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-190-WB-01 | `START → 1 → 2 → 3 → EXIT` | L18→L19 (Đúng); L20→thoát hàm (Sai) |
| P2 | V2-190-WB-02 | `START → 1 → 3 → 4 → EXIT` | L18→L20 (Sai); L20→L21 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-190-WB-01 | P1 | `test_V2_190_C2_01_exclude_user_present_and_no_collision` | qs = _fake_qs(exists_result=False) | assert validate_email_unique('a@b.com', exclude_user=SimpleNamespace(pk=42)) is None; qs.exclude.assert_called_once_with(pk=42); qs.filter.assert_called_once_with(email__iexact='a@b.com') | L18→L19 (Đúng); L20→thoát hàm (Sai) | Pass |
| V2-190-WB-02 | P2 | `test_V2_190_C2_02_exclude_user_none_and_collision_raises` | qs = _fake_qs(exists_result=True); validate_email_unique('dup@b.com', exclude_user=None) | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'email' in exc_info.value.message_dict; qs.exclude.assert_not_called() (+1 assert) | L18→L20 (Sai); L20→L21 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_190_validate_email_unique.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_190_validate_email_unique.py
"""V2-190 · validate_email_unique — Bộ test Hộp trắng C2 (100% nhánh CFG)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.person.models import User
from pretalx.person.validators import validate_email_unique


def _fake_qs(*, exists_result):
    filtered = MagicMock()
    filtered.exists.return_value = exists_result
    qs = MagicMock()
    qs.exclude.return_value = qs
    qs.filter.return_value = filtered
    return qs


def test_V2_190_C2_01_exclude_user_present_and_no_collision(monkeypatch):
    # Phủ L18->L19 (Đúng) và L20->thoát hàm (Sai)
    qs = _fake_qs(exists_result=False)
    monkeypatch.setattr(User.objects, "all", lambda: qs)

    assert validate_email_unique("a@b.com", exclude_user=SimpleNamespace(pk=42)) is None
    qs.exclude.assert_called_once_with(pk=42)
    qs.filter.assert_called_once_with(email__iexact="a@b.com")


def test_V2_190_C2_02_exclude_user_none_and_collision_raises(monkeypatch):
    # Phủ L18->L20 (Sai) và L20->L21 (Đúng)
    qs = _fake_qs(exists_result=True)
    monkeypatch.setattr(User.objects, "all", lambda: qs)

    with pytest.raises(ValidationError) as exc_info:
        validate_email_unique("dup@b.com", exclude_user=None)
    assert "email" in exc_info.value.message_dict
    qs.exclude.assert_not_called()
    qs.filter.assert_called_once_with(email__iexact="dup@b.com")
```
