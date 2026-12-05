"""V2-075 (GenerateCode.save) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `kwargs["update_fields"]`, Số lần `IntegrityError` liên tiếp khi `super().save()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from contextlib import nullcontext

import pytest
from django.db import IntegrityError

from pretalx.common.models import mixins
from pretalx.common.models.mixins import GenerateCode


def _make_dummy(monkeypatch, fail_times=0):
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
    obj, calls, assign_count = _make_dummy(monkeypatch, fail_times=0)
    assert obj.save() == "SAVED"
    assert assign_count[0] == 1


def test_V2_075_BB_07_near_boundary_one_error(monkeypatch):
    obj, calls, assign_count = _make_dummy(monkeypatch, fail_times=1)
    assert obj.save() == "SAVED"
    assert assign_count[0] == 2


def test_V2_075_BB_08_boundary_two_errors_succeeds_third_attempt(monkeypatch):
    obj, calls, assign_count = _make_dummy(monkeypatch, fail_times=2)
    assert obj.save() == "SAVED"
    assert assign_count[0] == 3
    assert obj.code == "GEN3"


def test_V2_075_BB_09_near_boundary_three_errors_raises(monkeypatch):
    obj, calls, assign_count = _make_dummy(monkeypatch, fail_times=3)
    with pytest.raises(IntegrityError):
        obj.save()
    assert assign_count[0] == 3


def test_V2_075_BB_10_boundary_empty_update_fields(monkeypatch):
    obj, calls, _ = _make_dummy(monkeypatch, fail_times=0)
    assert obj.save(update_fields=[]) == "SAVED"
    assert calls[0][1]["update_fields"] == {"code"}


def test_V2_075_BB_11_near_boundary_single_update_field(monkeypatch):
    obj, calls, _ = _make_dummy(monkeypatch, fail_times=0)
    assert obj.save(update_fields=["name"]) == "SAVED"
    assert calls[0][1]["update_fields"] == {"code", "name"}
