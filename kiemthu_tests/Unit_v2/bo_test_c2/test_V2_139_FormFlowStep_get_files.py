# V2-139 (FormFlowStep.get_files) — Bộ test Hộp trắng (C2)
from io import BytesIO
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import UploadedFile
from pretalx.cfp.flow.base import FormFlowStep

pytestmark = pytest.mark.unit


def test_c2_loop_zero_iterations_and_no_dropped():
    # Phủ nhánh: L245->L257 (thoát vòng lặp 0 lần), L257->L260 (dropped Sai), return None
    step = SimpleNamespace(
        identifier="info",
        cfp_session={"files": {}},
        file_storage=SimpleNamespace(open=lambda name: BytesIO(b"")),
    )
    assert FormFlowStep.get_files(step) is None
    assert "info" not in step.cfp_session["files"]


def test_c2_loop_one_iteration_valid_no_dropped():
    # Phủ nhánh: L245->L246 (lặp 1 lần), không lỗi, L257->L260 (dropped Sai)
    original = {"f1": {"tmp_name": "t1", "name": "a.txt", "size": 3}}
    step = SimpleNamespace(
        identifier="info",
        cfp_session={"files": {"info": original}},
        file_storage=SimpleNamespace(open=lambda name: BytesIO(b"abc")),
    )
    res = FormFlowStep.get_files(step)
    assert isinstance(res["f1"], UploadedFile)
    assert step.cfp_session["files"]["info"] is original


def test_c2_loop_two_iterations_with_file_not_found_and_dropped_true():
    # Phủ nhánh: L245->L246 (lặp 2 lần), except FileNotFoundError, L257->L258 (dropped Đúng)
    def _open(name):
        if name == "t_gone":
            raise FileNotFoundError(name)
        return BytesIO(b"ok")

    step = SimpleNamespace(
        identifier="info",
        cfp_session={
            "files": {
                "info": {
                    "keep": {"tmp_name": "t_ok", "name": "k.txt", "size": 2},
                    "gone": {"tmp_name": "t_gone", "name": "g.txt", "size": 2},
                }
            }
        },
        file_storage=SimpleNamespace(open=_open),
    )
    res = FormFlowStep.get_files(step)
    assert list(res.keys()) == ["keep"]
    assert list(step.cfp_session["files"]["info"].keys()) == ["keep"]
