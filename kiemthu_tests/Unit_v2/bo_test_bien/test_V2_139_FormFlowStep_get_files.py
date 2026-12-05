"""V2-139 (FormFlowStep.get_files) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.cfp_session["files"][self.identifier]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-139 (FormFlowStep.get_files) — Bộ test Biên & Cận biên
from io import BytesIO
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import UploadedFile
from pretalx.cfp.flow.base import FormFlowStep

pytestmark = pytest.mark.unit


def _make_step(saved_files, open_fn):
    return SimpleNamespace(
        identifier="info",
        cfp_session={"files": {"info": saved_files}},
        file_storage=SimpleNamespace(open=open_fn),
    )


def test_V2_139_BB_06_boundary_zero_files():
    step = _make_step({}, lambda name: BytesIO(b""))
    assert FormFlowStep.get_files(step) is None


def test_V2_139_BB_07_near_boundary_one_file():
    step = _make_step(
        {"f1": {"tmp_name": "t1", "name": "one.txt", "size": 1}},
        lambda name: BytesIO(b"x"),
    )
    result = FormFlowStep.get_files(step)
    assert len(result) == 1
    assert isinstance(result["f1"], UploadedFile)


def test_V2_139_BB_08_near_boundary_two_files_one_missing():
    def _open(name):
        if name == "t2":
            raise FileNotFoundError(name)
        return BytesIO(b"x")

    step = _make_step(
        {
            "f1": {"tmp_name": "t1", "name": "one.txt", "size": 1},
            "f2": {"tmp_name": "t2", "name": "two.txt", "size": 2},
        },
        _open,
    )
    result = FormFlowStep.get_files(step)
    assert list(result.keys()) == ["f1"]
    assert list(step.cfp_session["files"]["info"].keys()) == ["f1"]
