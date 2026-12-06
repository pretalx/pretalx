# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-139` (`FormFlowStep.get_files`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/base.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_139_FormFlowStep_get_files.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách tệp đã lưu theo bước (self.cfp_session["files"][self.identifier]) | Số lượng phần tử (bước nhảy 1) | 3 tệp | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Khóa định danh bước (self.identifier), Hàm mở tệp tạm (self.file_storage.open).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách tệp đã lưu theo bước (self.cfp_session["files"][self.identifier]) | P1: không có khóa bước hoặc rỗng {} → trả về None; P2: có ≥1 mục hợp lệ {field: {"tmp_name": ..., ...}} | P3: mục thiếu khóa "tmp_name" → KeyError |
| Khóa định danh bước (self.identifier) | P1: có mặt trong cfp_session["files"]; P2: chưa có mặt trong cfp_session["files"] | Không áp dụng |
| Hàm mở tệp tạm (self.file_storage.open) | P1: mở thành công mọi file → trả về dict[str, UploadedFile]; P2: một phần file ném FileNotFoundError → trả về các file còn lại & dọn session; P3: mọi file ném FileNotFoundError → trả về None & dọn session thành {} | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-139-BB-01` | Phân hoạch | saved_files: P1 (chưa có khóa identifier) | cfp_session={"files": {}}, identifier="info" | FormFlowStep.get_files(step) | Trả về None; cfp_session["files"] vẫn là {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-02` | Phân hoạch | saved_files: P2; file_storage.open: P1 (tất cả mở thành công) | saved_files={"avatar": {"tmp_name": "tmp1", "name": "a.png", "content_type": "image/png", "size": 4}}, open("tmp1") trả về BytesIO(b"data") | FormFlowStep.get_files(step) | Trả về {"avatar": UploadedFile(name="a.png", size=4)}; "tmp_name" vẫn còn trong saved_files["avatar"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-03` | Phân hoạch | saved_files: P2; file_storage.open: P2 (1 thành công, 1 FileNotFoundError) | saved_files gồm "ok" (tmp_ok) và "missing" (tmp_miss); open("tmp_miss") ném FileNotFoundError | FormFlowStep.get_files(step) | Trả về dict chỉ chứa "ok"; cfp_session["files"]["info"] chỉ còn khóa "ok" | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-04` | Phân hoạch | saved_files: P2; file_storage.open: P3 (tất cả FileNotFoundError) | saved_files có "missing" (tmp_miss); open ném FileNotFoundError | FormFlowStep.get_files(step) | Trả về None; cfp_session["files"]["info"] == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-05` | Phân hoạch | saved_files: P3 (thiếu khóa "tmp_name") | saved_files={"broken": {"name": "x.txt"}} | FormFlowStep.get_files(step) | Ném KeyError("tmp_name") | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-06` | Biên | len(saved_files) = 0 (min, vòng lặp 0 lần) | cfp_session={"files": {"info": {}}} | FormFlowStep.get_files(step) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-07` | Cận biên | len(saved_files) = 1 (min+1, vòng lặp 1 lần, hợp lệ) | saved_files có 1 mục "f1" mở thành công | FormFlowStep.get_files(step) | Trả về dict độ dài 1 chứa khóa "f1" (UploadedFile) | Đúng như kết quả mong đợi | **Pass** |
| `V2-139-BB-08` | Cận biên | len(saved_files) = 2 (min+2, vòng lặp 2 lần, 1 hợp lệ + 1 mất) | saved_files có 2 mục "f1" (tồn tại) và "f2" (FileNotFoundError) | FormFlowStep.get_files(step) | Trả về dict độ dài 1 chứa "f1"; cfp_session["files"]["info"] còn 1 khóa "f1" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_139_FormFlowStep_get_files.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_139_FormFlowStep_get_files.py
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
```
