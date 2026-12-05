"""V2-075 (GenerateCode.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): kwargs["update_fields"], Số lần IntegrityError liên tiếp khi super().save(), Số lần `IntegrityError` liên tiếp khi `super().save()`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): getattr(self, self.code_property, None)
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
