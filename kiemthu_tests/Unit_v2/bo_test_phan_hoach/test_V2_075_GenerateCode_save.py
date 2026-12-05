"""V2-075 (GenerateCode.save) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `kwargs["update_fields"]`, Số lần `IntegrityError` liên tiếp khi `super().save()`, `getattr(self, self.code_property, None)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from contextlib import nullcontext

import pytest
from django.db import IntegrityError

from pretalx.common.models import mixins
from pretalx.common.models.mixins import GenerateCode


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
