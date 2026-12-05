"""V2-139 (FormFlowStep.get_files) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.cfp_session["files"][self.identifier]
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.file_storage.open(tmp_name)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from io import BytesIO
from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import UploadedFile
from pretalx.cfp.flow.base import FormFlowStep

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_step_bva(saved_files, open_fn):
    return SimpleNamespace(
        identifier="info",
        cfp_session={"files": {"info": saved_files}},
        file_storage=SimpleNamespace(open=open_fn),
    )

def test_V2_139_BB_06_boundary_zero_files():
    step = _make_step_bva({}, lambda name: BytesIO(b""))
    assert FormFlowStep.get_files(step) is None

def test_V2_139_BB_07_near_boundary_one_file():
    step = _make_step_bva(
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

    step = _make_step_bva(
        {
            "f1": {"tmp_name": "t1", "name": "one.txt", "size": 1},
            "f2": {"tmp_name": "t2", "name": "two.txt", "size": 2},
        },
        _open,
    )
    result = FormFlowStep.get_files(step)
    assert list(result.keys()) == ["f1"]
    assert list(step.cfp_session["files"]["info"].keys()) == ["f1"]
