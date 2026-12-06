# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-388` (`ReviewScoreCategory.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_388_ReviewScoreCategory_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Is_independent | P1: False; P2: True | — |
| _state.adding | P1: True (mới); P2: False (đã lưu) | — |
| Category non-independent khác trong event | P1: còn >=1 | P2: không còn |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-388-BB-01` | Phân hoạch | is_independent: P1; _state.adding: P2 | category đã lưu, không còn category nào khác | is_independent=False; clean() | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-388-BB-02` | Phân hoạch | is_independent: P2; _state.adding: P1 | category mới, event không category khác | is_independent=True; clean() | Không lỗi (bỏ qua kiểm tra khi tạo mới) | Đúng như kết quả mong đợi | **Pass** |
| `V2-388-BB-03` | Phân hoạch | is_independent: P2; _state.adding: P2; category non-independent khác: P1 | C1 đã lưu, C2 non-independent | C1.is_independent=True; clean() | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-388-BB-04` | Phân hoạch | category non-independent khác: P2 | C1 đã lưu là category non-independent duy nhất | C1.is_independent=True; clean() | ValidationError 'You need to keep at least one non-independent score category!' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_388_ReviewScoreCategory_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_388_ReviewScoreCategory_clean.py
"""V2-388 (ReviewScoreCategory.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_independent, _state.adding, category non-independent khác trong event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError

from pretalx.submission.models import ReviewScoreCategory


class _StubScoreCategoryQuerySet:
    def __init__(self, categories):
        self._categories = list(categories)

    def exclude(self, *, pk):
        return _StubScoreCategoryQuerySet(
            [c for c in self._categories if c.pk != pk]
        )

    def filter(self, *, is_independent):
        return _StubScoreCategoryQuerySet(
            [c for c in self._categories if c.is_independent == is_independent]
        )

    def exists(self):
        return bool(self._categories)


def _make_categories(monkeypatch, specs):
    event = SimpleNamespace()
    categories = []
    for pk, is_independent, adding in specs:
        cat = object.__new__(ReviewScoreCategory)
        cat._state = SimpleNamespace(adding=adding)
        cat.pk = pk
        cat.is_independent = is_independent
        cat._fake_event = event
        categories.append(cat)
    event.score_categories = _StubScoreCategoryQuerySet(categories)
    monkeypatch.setattr(
        ReviewScoreCategory, "event", property(lambda self: self._fake_event)
    )
    return categories


def test_V2_388_BB_01(monkeypatch):
    (cat,) = _make_categories(monkeypatch, [(1, False, False)])
    cat.clean()


def test_V2_388_BB_02(monkeypatch):
    (cat,) = _make_categories(monkeypatch, [(None, True, True)])
    cat.clean()


def test_V2_388_BB_03(monkeypatch):
    c1, _c2 = _make_categories(
        monkeypatch,
        [(1, False, False), (2, False, False)],
    )
    c1.is_independent = True
    c1.clean()


def test_V2_388_BB_04(monkeypatch):
    (c1,) = _make_categories(monkeypatch, [(1, False, False)])
    c1.is_independent = True
    with pytest.raises(ValidationError) as exc:
        c1.clean()
    assert exc.value.messages == [
        "You need to keep at least one non-independent score category!"
    ]
```
