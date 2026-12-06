# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-113` (`Organiser.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/models/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_113_Organiser_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.slug | P1: '' / None (rỗng); P2: chuỗi chữ thường hợp lệ; P3: chuỗi có chữ hoa/hỗn hợp | — |
| Self._state.adding | P1: True (tạo mới); P2: False (cập nhật bản ghi có pk) | — |
| Trạng thái trùng slug trong CSDL | P1: không trùng (exists() == False) | P2: trùng với bản ghi khác (exists() == True → ValidationError) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-113-BB-01` | Phân hoạch | slug: P1 ('') | org = Organiser(slug='') | org.clean() | Trả về None và không truy vấn Organiser.objects | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-02` | Phân hoạch | slug: P3 ('MyOrg'); adding: P1 (True); trùng: P1 (False) | qs.exists() trả về False | org.clean() | org.slug == 'myorg', không gọi exclude, không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-03` | Phân hoạch | slug: P3 ('MyOrg'); adding: P1 (True); trùng: P2 (True) | qs.exists() trả về True | org.clean() | org.slug == 'myorg' và ném ValidationError chứa khóa 'slug' | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-04` | Phân hoạch | slug: P2 ('existing'); adding: P2 (False; pk=10); trùng: P1 (False) | qs.exclude(pk=10).exists() trả về False | org.clean() | Gọi exclude(pk=10), không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-113-BB-05` | Phân hoạch | slug: P2 ('dup'); adding: P2 (False; pk=10); trùng: P2 (True) | qs.exclude(pk=10).exists() trả về True | org.clean() | Gọi exclude(pk=10) và ném ValidationError chứa khóa 'slug' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_113_Organiser_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_113_Organiser_clean.py
"""V2-113 (Organiser.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.slug, self._state.adding, Trạng thái trùng slug trong CSDL
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django.core.exceptions import ValidationError

from pretalx.event.models.organiser import Organiser

pytestmark = pytest.mark.unit

class _FakeQS:
    def __init__(self, exists_val):
        self._exists = exists_val
        self.exclude_calls = []

    def exclude(self, **kw):
        self.exclude_calls.append(kw)
        return self

    def exists(self):
        return self._exists

def _stub_manager(monkeypatch, exists_val):
    qs = _FakeQS(exists_val)
    filter_calls = []

    class _Mgr:
        def filter(self, **kw):
            filter_calls.append(kw)
            return qs

    monkeypatch.setattr(Organiser, "objects", _Mgr())
    return filter_calls, qs

def test_V2_113_BB_01_empty_slug_returns_without_query(monkeypatch):
    filter_calls, _ = _stub_manager(monkeypatch, True)
    org = Organiser(slug="")
    assert org.clean() is None
    assert filter_calls == []

def test_V2_113_BB_02_new_organiser_lowercases_slug_and_passes(monkeypatch):
    filter_calls, qs = _stub_manager(monkeypatch, False)
    org = Organiser(slug="MyOrg")
    assert org.clean() is None
    assert org.slug == "myorg"
    assert filter_calls == [{"slug__iexact": "myorg"}]
    assert qs.exclude_calls == []

def test_V2_113_BB_03_new_organiser_duplicate_slug_raises(monkeypatch):
    filter_calls, qs = _stub_manager(monkeypatch, True)
    org = Organiser(slug="MyOrg")
    with pytest.raises(ValidationError) as exc:
        org.clean()
    assert org.slug == "myorg"
    assert "slug" in exc.value.message_dict
    assert filter_calls == [{"slug__iexact": "myorg"}]
    assert qs.exclude_calls == []

def test_V2_113_BB_04_existing_organiser_excludes_self_and_passes(monkeypatch):
    _, qs = _stub_manager(monkeypatch, False)
    org = Organiser(pk=10, slug="existing")
    org._state.adding = False
    assert org.clean() is None
    assert qs.exclude_calls == [{"pk": 10}]

def test_V2_113_BB_05_existing_organiser_conflicts_with_other_raises(monkeypatch):
    _, qs = _stub_manager(monkeypatch, True)
    org = Organiser(pk=10, slug="dup")
    org._state.adding = False
    with pytest.raises(ValidationError) as exc:
        org.clean()
    assert "slug" in exc.value.message_dict
    assert qs.exclude_calls == [{"pk": 10}]
```
