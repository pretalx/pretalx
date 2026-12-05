from contextlib import nullcontext

import pytest
from django.db import IntegrityError

from pretalx.common.models import mixins
from pretalx.common.models.mixins import GenerateCode


def _make_model(monkeypatch, initial_code=None, fail_times=0):
    monkeypatch.setattr(mixins.transaction, "atomic", lambda: nullcontext())
    calls = []
    reset_log = []

    class FakeBase:
        def save(self, *args, **kwargs):
            calls.append(dict(kwargs))
            if len(calls) <= fail_times:
                raise IntegrityError("collision")
            return f"ok:{self.code}"

    class DummyModel(GenerateCode, FakeBase):
        code_property = "code"

        def __init__(self):
            self.code = initial_code

        def assign_code(self):
            reset_log.append(self.code)
            self.code = f"C{len(reset_log)}"

    return DummyModel(), calls, reset_log


def test_V2_075_C2_branch_has_code_true(monkeypatch):
    # Nhánh L359→L360 (Đúng)
    obj, calls, reset_log = _make_model(monkeypatch, initial_code="FIXED")
    assert obj.save(force_update=True) == "ok:FIXED"
    assert reset_log == []
    assert calls == [{"force_update": True}]


def test_V2_075_C2_branch_no_code_with_update_fields_succeeds(monkeypatch):
    # Nhánh L359→L363 (Sai), L363→L364 (Đúng)
    obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=0)
    assert obj.save(update_fields=["slug"]) == "ok:C1"
    assert calls[0]["update_fields"] == {"code", "slug"}
    assert reset_log == [None]


def test_V2_075_C2_branch_no_update_fields_retry_then_succeed(monkeypatch):
    # Nhánh L359→L363 (Sai), L363→L367 (Sai), L375→L377 (Sai)
    obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=2)
    assert obj.save() == "ok:C3"
    assert reset_log == [None, None, None]
    assert len(calls) == 3


def test_V2_075_C2_branch_retry_exhausted_raises(monkeypatch):
    # Nhánh L375→L376 (Đúng)
    obj, calls, reset_log = _make_model(monkeypatch, initial_code=None, fail_times=3)
    with pytest.raises(IntegrityError):
        obj.save()
    assert len(calls) == 3
    assert reset_log == [None, None, None]
