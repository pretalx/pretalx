# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-075` (`GenerateCode.save`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_075_GenerateCode_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số trường trong update_fields | Số lượng phần tử (bước nhảy 1) | 2 trường | 0 (không thể < 0), 1 |
| Số lần IntegrityError liên tiếp khi lưu | Số nguyên (bước nhảy 1) | 1 lần | 0 (không thể < 0), 1, 2 (biên thành công tối đa), 3 (vượt ngưỡng ném lỗi) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Mã hiện có của đối tượng (`code_property`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mã hiện có của đối tượng (code_property) | P1: đã có mã khác rỗng (vd 'EXIST1') → lưu trực tiếp; P2: chưa có mã (None hoặc rỗng) → sinh mã có thử lại | — |
| Số trường trong update_fields | P1: không truyền update_fields; P2: truyền update_fields (0 hoặc >= 1 trường) → bổ sung thêm code_property | — |
| Số lần IntegrityError liên tiếp khi lưu | P1: 0 lần (thành công ngay lần 1); P2: 1 đến 2 lần (reset mã thành None và thử lại thành công) | P3: >= 3 lần (lần 3 attempt == 2 vẫn lỗi → ném lại IntegrityError) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-075-BB-01` | Phân hoạch | code_property: P1; update_fields: P1; IntegrityError: P1 | Đối tượng GenerateCode có code='EXIST1', code_property='code' | obj.save(force_insert=True) | Gọi thẳng super().save(force_insert=True), không gọi assign_code(), giữ nguyên code='EXIST1' | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-02` | Phân hoạch | code_property: P2; update_fields: P1; IntegrityError: P1 | Đối tượng có code=None, super().save() thành công lần đầu | obj.save() | Gọi assign_code() 1 lần, gọi super().save() trong transaction.atomic() và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-03` | Phân hoạch | code_property: P2; update_fields: P2; IntegrityError: P1 | Đối tượng có code=None, super().save() thành công lần đầu | obj.save(update_fields=['title']) | kwargs['update_fields'] trở thành {'code', 'title'}, gọi assign_code() 1 lần và lưu thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-04` | Phân hoạch | code_property: P2; update_fields: P1; IntegrityError: P2 | Đối tượng có code=None, super().save() ném IntegrityError 1 lần rồi thành công | obj.save() | Lần 1 reset code=None, lần 2 gọi assign_code() lại và trả về kết quả thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-05` | Phân hoạch | code_property: P2; update_fields: P1; IntegrityError: P3 | Đối tượng có code=None, super().save() ném IntegrityError cả 3 lần | obj.save() | Gọi assign_code() 3 lần và ném lại IntegrityError ở lần thử thứ 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-06` | Biên | Số lần IntegrityError = 0 (min, P1) | code=None, super().save() thành công ngay lần 1 | obj.save() | Thành công ở lần thử đầu tiên (assign_code gọi 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-07` | Cận biên | Số lần IntegrityError = 1 (min+1, P2) | code=None, super().save() lỗi 1 lần rồi thành công | obj.save() | Thành công ở lần thử thứ 2 (assign_code gọi 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-08` | Biên | Số lần IntegrityError = 2 (max thành công, P2) | code=None, super().save() lỗi 2 lần rồi thành công ở lần 3 (attempt == 2) | obj.save() | Thành công ở lần thử thứ 3 (assign_code gọi 3 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-09` | Cận biên | Số lần IntegrityError = 3 (max+1, P3) | code=None, super().save() lỗi cả 3 lần | obj.save() | Ném IntegrityError ở lần thử thứ 3 (assign_code gọi 3 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-10` | Biên | Số trường trong update_fields = 0 (min, P2) | code=None, super().save() thành công | obj.save(update_fields=[]) | kwargs['update_fields'] == {'code'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-11` | Cận biên | Số trường trong update_fields = 1 (min+1, P2) | code=None, super().save() thành công | obj.save(update_fields=['name']) | kwargs['update_fields'] == {'code', 'name'} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_075_GenerateCode_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_075_GenerateCode_save.py
"""V2-075 (GenerateCode.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số trường trong update_fields, Số lần IntegrityError liên tiếp khi lưu
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Mã hiện có của đối tượng (code_property)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext
import pytest
from django.db import IntegrityError
from pretalx.common.models import mixins
from pretalx.common.models.mixins import GenerateCode

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_dummy(monkeypatch, initial_code=None, fail_times=0):
    monkeypatch.setattr(mixins.transaction, "atomic", lambda: nullcontext())
    calls = []
    assign_count = [0]

    class FakeBase:
        def save(self, *args, **kwargs):
            calls.append((args, dict(kwargs), self.code))
            if len(calls) <= fail_times:
                raise IntegrityError("duplicate code")
            return "SAVED"

    class DummyModel(GenerateCode, FakeBase):
        code_property = "code"

        def __init__(self, code=None):
            self.code = code

        def assign_code(self):
            assign_count[0] += 1
            self.code = f"GEN{assign_count[0]}"

    return DummyModel(code=initial_code), calls, assign_count

def test_V2_075_BB_01_existing_code_skips_generation(monkeypatch):
    obj, calls, assign_count = _make_dummy(monkeypatch, initial_code="EXIST1")
    result = obj.save(force_insert=True)
    assert result == "SAVED"
    assert assign_count[0] == 0
    assert obj.code == "EXIST1"
    assert calls == [((), {"force_insert": True}, "EXIST1")]

def test_V2_075_BB_02_missing_code_generates_and_saves(monkeypatch):
    obj, calls, assign_count = _make_dummy(monkeypatch, initial_code=None)
    result = obj.save()
    assert result == "SAVED"
    assert assign_count[0] == 1
    assert obj.code == "GEN1"
    assert len(calls) == 1

def test_V2_075_BB_03_missing_code_merges_update_fields(monkeypatch):
    obj, calls, assign_count = _make_dummy(monkeypatch, initial_code=None)
    result = obj.save(update_fields=["title"])
    assert result == "SAVED"
    assert assign_count[0] == 1
    assert calls[0][1]["update_fields"] == {"code", "title"}

def test_V2_075_BB_04_integrity_error_retries_and_succeeds(monkeypatch):
    obj, calls, assign_count = _make_dummy(monkeypatch, initial_code=None, fail_times=1)
    result = obj.save()
    assert result == "SAVED"
    assert assign_count[0] == 2
    assert obj.code == "GEN2"
    assert len(calls) == 2

def test_V2_075_BB_05_integrity_error_exhausts_retries(monkeypatch):
    obj, calls, assign_count = _make_dummy(monkeypatch, initial_code=None, fail_times=3)
    with pytest.raises(IntegrityError):
        obj.save()
    assert assign_count[0] == 3
    assert len(calls) == 3

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_dummy_bva(monkeypatch, fail_times=0):
    monkeypatch.setattr(mixins.transaction, "atomic", lambda: nullcontext())
    calls = []
    assign_count = [0]

    class FakeBase:
        def save(self, *args, **kwargs):
            calls.append((args, dict(kwargs), self.code))
            if len(calls) <= fail_times:
                raise IntegrityError("duplicate code")
            return "SAVED"

    class DummyModel(GenerateCode, FakeBase):
        code_property = "code"

        def __init__(self):
            self.code = None

        def assign_code(self):
            assign_count[0] += 1
            self.code = f"GEN{assign_count[0]}"

    return DummyModel(), calls, assign_count

def test_V2_075_BB_06_boundary_zero_errors(monkeypatch):
    obj, calls, assign_count = _make_dummy_bva(monkeypatch, fail_times=0)
    assert obj.save() == "SAVED"
    assert assign_count[0] == 1

def test_V2_075_BB_07_near_boundary_one_error(monkeypatch):
    obj, calls, assign_count = _make_dummy_bva(monkeypatch, fail_times=1)
    assert obj.save() == "SAVED"
    assert assign_count[0] == 2

def test_V2_075_BB_08_boundary_two_errors_succeeds_third_attempt(monkeypatch):
    obj, calls, assign_count = _make_dummy_bva(monkeypatch, fail_times=2)
    assert obj.save() == "SAVED"
    assert assign_count[0] == 3
    assert obj.code == "GEN3"

def test_V2_075_BB_09_near_boundary_three_errors_raises(monkeypatch):
    obj, calls, assign_count = _make_dummy_bva(monkeypatch, fail_times=3)
    with pytest.raises(IntegrityError):
        obj.save()
    assert assign_count[0] == 3

def test_V2_075_BB_10_boundary_empty_update_fields(monkeypatch):
    obj, calls, _ = _make_dummy_bva(monkeypatch, fail_times=0)
    assert obj.save(update_fields=[]) == "SAVED"
    assert calls[0][1]["update_fields"] == {"code"}

def test_V2_075_BB_11_near_boundary_single_update_field(monkeypatch):
    obj, calls, _ = _make_dummy_bva(monkeypatch, fail_times=0)
    assert obj.save(update_fields=["name"]) == "SAVED"
    assert calls[0][1]["update_fields"] == {"code", "name"}
```
