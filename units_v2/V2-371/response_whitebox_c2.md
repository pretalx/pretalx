# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-371` (`User.delete_files`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/models/user.py` (dòng 262–265)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_371_User_delete_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-371-WB-01 | `START → 1 → 3 → EXIT` | L263→L265 (thoát vòng lặp) |
| P2 | V2-371-WB-02 | `START → 1 → 2 → 1 → 3 → EXIT` | L263→L264 (lặp); L263→L265 (thoát vòng lặp) |
| P3 | V2-371-WB-03 | `START → 1 → 2 → 1 → 3 → EXIT` | L263→L264 (lặp); L263→L265 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-371-WB-01 | P1 | `test_V2_371_C2_loop_0_iterations` | u, super_mock = _setup_user(monkeypatch, []) | assert u.delete_files() == 'ok'; super_mock.assert_called_once_with() | L263→L265 (thoát vòng lặp) | Pass |
| V2-371-WB-02 | P2 | `test_V2_371_C2_loop_1_iteration` | pic = SimpleNamespace(delete=MagicMock()); u, super_mock = _setup_user(monkeypatch, [pic]) | assert u.delete_files() == 'ok'; pic.delete.assert_called_once_with(); super_mock.assert_called_once_with() | L263→L264 (lặp); L263→L265 (thoát vòng lặp) | Pass |
| V2-371-WB-03 | P3 | `test_V2_371_C2_loop_2_iterations` | pics = [SimpleNamespace(delete=MagicMock()), SimpleNamespace(delete=MagicMock())]; u, super_mock = _setup_user(monkeypatch, pics) | assert u.delete_files() == 'ok'; super_mock.assert_called_once_with() | L263→L264 (lặp); L263→L265 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_371_User_delete_files.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_371_User_delete_files.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.person.models.user import User

_PARENT_DELETE_CLS = next(
    c for c in User.__mro__ if "delete_files" in c.__dict__ and c is not User
)


def _setup_user(monkeypatch, pictures):
    super_mock = MagicMock(return_value="ok")
    monkeypatch.setattr(_PARENT_DELETE_CLS, "delete_files", super_mock)
    monkeypatch.setattr(User, "pictures", SimpleNamespace(all=lambda: pictures))
    return object.__new__(User), super_mock


def test_V2_371_C2_loop_0_iterations(monkeypatch):
    """Phủ nhánh L263→L265 (thoát vòng lặp ngay): 0 ảnh."""
    u, super_mock = _setup_user(monkeypatch, [])
    assert u.delete_files() == "ok"
    super_mock.assert_called_once_with()


def test_V2_371_C2_loop_1_iteration(monkeypatch):
    """Phủ nhánh L263→L264 (lặp 1 lần) rồi L263→L265."""
    pic = SimpleNamespace(delete=MagicMock())
    u, super_mock = _setup_user(monkeypatch, [pic])
    assert u.delete_files() == "ok"
    pic.delete.assert_called_once_with()
    super_mock.assert_called_once_with()


def test_V2_371_C2_loop_2_iterations(monkeypatch):
    """Phủ nhánh L263→L264 lặp nhiều lần (2 ảnh) rồi thoát vòng lặp."""
    pics = [SimpleNamespace(delete=MagicMock()), SimpleNamespace(delete=MagicMock())]
    u, super_mock = _setup_user(monkeypatch, pics)
    assert u.delete_files() == "ok"
    for p in pics:
        p.delete.assert_called_once_with()
    super_mock.assert_called_once_with()
```
