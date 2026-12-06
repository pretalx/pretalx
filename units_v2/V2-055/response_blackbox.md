# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-055` (`FileCleanupMixin.save`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_055_FileCleanupMixin_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử danh sách trường cập nhật (update_fields) | Số lượng phần tử (bước nhảy 1) | 1 trường | 0, 1 (không thể < 0) |
| Số trường file của model (self._file_fields) | Số lượng phần tử (bước nhảy 1) | 1 trường | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái tạo mới (self._state.adding), Bản ghi cũ trong CSDL (pre_save_instance).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái tạo mới (self._state.adding) | P1: True (bản ghi mới → bỏ qua dọn file); P2: False (cập nhật) | — |
| Danh sách trường cập nhật (update_fields) | P1: None hoặc rỗng (kiểm tra tất cả _file_fields); P2: không giao với _file_fields (bỏ qua dọn file); P3: có giao với _file_fields (kiểm tra dọn file) | — |
| Số trường file của model (self._file_fields) | P1: 0 trường; P2: 1 trường; P3: ≥ 2 trường | — |
| Bản ghi cũ trong CSDL (pre_save_instance) | P1: tồn tại, đường dẫn file cũ khác mới → gọi _schedule_file_cleanup; P2: tồn tại, file cũ rỗng hoặc cùng đường dẫn hoặc file mới rỗng → không dọn file; P3: ném ObjectDoesNotExist → gọi super().save trực tiếp | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-055-BB-01` | Phân hoạch | adding: P1 | _state.adding=True | save() | Gọi super().save(), không gọi objects.get hay _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-02` | Phân hoạch | adding: P2; update_fields: P2 | _state.adding=False, _file_fields=("avatar",) | save(update_fields=["name"]) | Gọi super().save(), không gọi objects.get hay _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-03` | Phân hoạch | adding: P2; update_fields: P3; pre_save: P1 | old.avatar.path="/old.png", new.avatar.path="/new.png" | save(update_fields=["avatar"]) | Gọi super().save() và _schedule_file_cleanup(field="avatar", path="/old.png") | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-04` | Phân hoạch | adding: P2; update_fields: P1; pre_save: P2 | old.avatar.path="/same.png", new.avatar.path="/same.png" | save() | Gọi super().save(), không gọi _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-05` | Phân hoạch | adding: P2; update_fields: P1; pre_save: P3 | objects.get ném ObjectDoesNotExist | save() | Gọi super().save(), không gọi _schedule_file_cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-06` | Biên | self._file_fields có 0 phần tử | _state.adding=False, _file_fields=() | save() | Gọi super().save(), 0 lần cleanup | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-07` | Cận biên | self._file_fields có 1 phần tử | _file_fields=("f1",), old.f1.path="/a", new.f1.path="/b" | save() | Gọi _schedule_file_cleanup đúng 1 lần cho "f1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-08` | Cận biên | self._file_fields có 2 phần tử | _file_fields=("f1", "f2"), cả 2 đổi path | save() | Gọi _schedule_file_cleanup đúng 2 lần cho "f1" và "f2" | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-09` | Biên | update_fields có 0 phần tử ([]) | _file_fields=("f1",), old.f1.path="/a", new.f1.path="/b" | save(update_fields=[]) | Không bỏ qua cleanup; gọi _schedule_file_cleanup cho "f1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-055-BB-10` | Cận biên | update_fields có 1 phần tử (['f1']) | _file_fields=("f1",), old.f1.path="/a", new.f1.path="/b" | save(update_fields=["f1"]) | Có giao với _file_fields; gọi _schedule_file_cleanup cho "f1" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_055_FileCleanupMixin_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_055_FileCleanupMixin_save.py
"""V2-055 (FileCleanupMixin.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): kwargs["update_fields"], pre_save_instance (truy vấn DB), `pre_save_instance` (truy vấn DB)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._state.adding
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.core.exceptions import ObjectDoesNotExist
from pretalx.common.models.mixins import FileCleanupMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_model(file_fields=("avatar",), adding=False, pre_save=None, new_vals=None):
    calls = {"super_save": 0, "get": 0, "cleanup": []}

    class _Base:
        def save(self, *args, **kwargs):
            calls["super_save"] += 1
            return "ok"

    class _Dummy(FileCleanupMixin, _Base):
        _file_fields = file_fields

        class objects:
            @staticmethod
            def get(pk):
                calls["get"] += 1
                if isinstance(pre_save, Exception):
                    raise pre_save
                return pre_save

        def _schedule_file_cleanup(self, field, path):
            calls["cleanup"].append((field, path))

    obj = _Dummy()
    obj.pk = 1
    obj._state = SimpleNamespace(adding=adding)
    for k, v in (new_vals or {}).items():
        setattr(obj, k, v)
    return obj, calls

def test_V2_055_BB_01_adding_true_skips_cleanup():
    obj, calls = _make_model(adding=True)
    assert obj.save() == "ok"
    assert calls["super_save"] == 1
    assert calls["get"] == 0
    assert calls["cleanup"] == []

def test_V2_055_BB_02_disjoint_update_fields_skips_cleanup():
    obj, calls = _make_model(adding=False)
    assert obj.save(update_fields=["name"]) == "ok"
    assert calls["super_save"] == 1
    assert calls["get"] == 0

def test_V2_055_BB_03_overlapping_update_fields_schedules_cleanup():
    pre = SimpleNamespace(avatar=SimpleNamespace(path="/old.png"))
    obj, calls = _make_model(
        adding=False,
        pre_save=pre,
        new_vals={"avatar": SimpleNamespace(path="/new.png")},
    )
    assert obj.save(update_fields=["avatar"]) == "ok"
    assert calls["cleanup"] == [("avatar", "/old.png")]

def test_V2_055_BB_04_same_path_does_not_schedule_cleanup():
    pre = SimpleNamespace(avatar=SimpleNamespace(path="/same.png"))
    obj, calls = _make_model(
        adding=False,
        pre_save=pre,
        new_vals={"avatar": SimpleNamespace(path="/same.png")},
    )
    assert obj.save() == "ok"
    assert calls["cleanup"] == []

def test_V2_055_BB_05_object_does_not_exist_falls_back_to_super_save():
    obj, calls = _make_model(adding=False, pre_save=ObjectDoesNotExist())
    assert obj.save() == "ok"
    assert calls["super_save"] == 1
    assert calls["cleanup"] == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_model_bva(file_fields, pre_save, new_vals):
    cleanups = []

    class _Base:
        def save(self, *args, **kwargs):
            return "ok"

    class _Dummy(FileCleanupMixin, _Base):
        _file_fields = file_fields
        objects = SimpleNamespace(get=lambda pk: pre_save)

        def _schedule_file_cleanup(self, field, path):
            cleanups.append((field, path))

    obj = _Dummy()
    obj.pk = 1
    obj._state = SimpleNamespace(adding=False)
    for k, v in new_vals.items():
        setattr(obj, k, v)
    return obj, cleanups

def test_V2_055_BB_06_file_fields_len_0():
    obj, cleanups = _make_model_bva((), SimpleNamespace(), {})
    assert obj.save() == "ok"
    assert cleanups == []

def test_V2_055_BB_07_file_fields_len_1():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a"))
    obj, cleanups = _make_model_bva(("f1",), pre, {"f1": SimpleNamespace(path="/b")})
    assert obj.save() == "ok"
    assert cleanups == [("f1", "/a")]

def test_V2_055_BB_08_file_fields_len_2():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a1"), f2=SimpleNamespace(path="/a2"))
    obj, cleanups = _make_model_bva(
        ("f1", "f2"),
        pre,
        {"f1": SimpleNamespace(path="/b1"), "f2": SimpleNamespace(path="/b2")},
    )
    assert obj.save() == "ok"
    assert cleanups == [("f1", "/a1"), ("f2", "/a2")]

def test_V2_055_BB_09_empty_update_fields_still_checks():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a"))
    obj, cleanups = _make_model_bva(("f1",), pre, {"f1": SimpleNamespace(path="/b")})
    assert obj.save(update_fields=[]) == "ok"
    assert cleanups == [("f1", "/a")]


def test_V2_055_BB_10_update_fields_len_1_checks():
    pre = SimpleNamespace(f1=SimpleNamespace(path="/a"))
    obj, cleanups = _make_model_bva(("f1",), pre, {"f1": SimpleNamespace(path="/b")})
    assert obj.save(update_fields=["f1"]) == "ok"
    assert cleanups == [("f1", "/a")]
```
