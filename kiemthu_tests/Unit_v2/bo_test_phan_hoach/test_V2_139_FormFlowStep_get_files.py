"""V2-139 (FormFlowStep.get_files) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.cfp_session["files"][self.identifier]`, `self.file_storage.open(tmp_name)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-139 (FormFlowStep.get_files) — Bộ test Phân hoạch
from io import BytesIO
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import UploadedFile
from pretalx.cfp.flow.base import FormFlowStep

pytestmark = pytest.mark.unit


def _make_step(files_by_step, open_fn, identifier="info"):
    return SimpleNamespace(
        identifier=identifier,
        cfp_session={"files": files_by_step},
        file_storage=SimpleNamespace(open=open_fn),
    )


def test_V2_139_BB_01_missing_identifier():
    step = _make_step({}, lambda name: BytesIO(b""))
    result = FormFlowStep.get_files(step)
    assert result is None
    assert step.cfp_session["files"] == {}


def test_V2_139_BB_02_all_files_valid():
    entry = {
        "tmp_name": "tmp1",
        "name": "a.png",
        "content_type": "image/png",
        "size": 4,
    }
    step = _make_step({"info": {"avatar": entry}}, lambda name: BytesIO(b"data"))
    result = FormFlowStep.get_files(step)
    assert isinstance(result, dict)
    assert set(result.keys()) == {"avatar"}
    assert isinstance(result["avatar"], UploadedFile)
    assert result["avatar"].name == "a.png"
    assert result["avatar"].size == 4
    assert entry["tmp_name"] == "tmp1"


def test_V2_139_BB_03_partial_missing_file():
    def _open(name):
        if name == "tmp_miss":
            raise FileNotFoundError(name)
        return BytesIO(b"ok")

    saved = {
        "ok": {"tmp_name": "tmp_ok", "name": "ok.txt", "size": 2},
        "missing": {"tmp_name": "tmp_miss", "name": "miss.txt", "size": 3},
    }
    step = _make_step({"info": saved}, _open)
    result = FormFlowStep.get_files(step)
    assert list(result.keys()) == ["ok"]
    assert list(step.cfp_session["files"]["info"].keys()) == ["ok"]


def test_V2_139_BB_04_all_files_missing():
    def _open(name):
        raise FileNotFoundError(name)

    saved = {"missing": {"tmp_name": "tmp_miss", "name": "miss.txt", "size": 3}}
    step = _make_step({"info": saved}, _open)
    result = FormFlowStep.get_files(step)
    assert result is None
    assert step.cfp_session["files"]["info"] == {}


def test_V2_139_BB_05_missing_tmp_name_key():
    step = _make_step({"info": {"broken": {"name": "x.txt"}}}, lambda name: BytesIO(b""))
    with pytest.raises(KeyError):
        FormFlowStep.get_files(step)
