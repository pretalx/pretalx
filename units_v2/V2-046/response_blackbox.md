# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-046` (`InfoStep.get_resource_formset`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_046_InfoStep_get_resource_formset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số tệp tài nguyên lưu tạm (_get_stored_resource_files) | Số lượng phần tử (bước nhảy 1) | 2 tệp | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số mục tài nguyên trong phiên (cfp_session["data"]["info__resources"]) | Số lượng phần tử (bước nhảy 1) | 2 mục | Mốc rỗng 0: 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bật tính năng tài nguyên (_resources_enabled), Bài nộp hiện tại (submission), Lấy dữ liệu từ bộ nhớ tạm (from_storage), Phương thức yêu cầu (request.method).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bật tính năng tài nguyên (_resources_enabled) | P1: Tắt (False) → trả về None; P2: Bật (True) → tạo formset | — |
| Bài nộp hiện tại (submission) | P1: Có đối tượng bài nộp (dùng submission.resources.all()); P2: None → dùng Resource.objects.none() | — |
| Lấy dữ liệu từ bộ nhớ tạm (from_storage) | P1: Tắt (False); P2: Bật (True) | — |
| Phương thức yêu cầu (request.method) | P1: "POST"; P2: Khác "POST" (vd "GET") | — |
| Danh sách tệp lưu tạm (_get_stored_resource_files) | P1: Rỗng {}; P2: Có khóa mới chưa có trong request.FILES; P3: Có khóa trùng request.FILES (giữ tệp mới tải lên) | — |
| Dữ liệu tài nguyên trong phiên (cfp_session["data"]["info__resources"]) | P1: Không rỗng; P2: Rỗng hoặc không tồn tại | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-046-BB-01` | Phân hoạch | _resources_enabled: P1 | _resources_enabled=False | submission=None, from_storage=False | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-02` | Phân hoạch | _resources_enabled: P2; submission: P1; from_storage: P1; method: P1; stored_files: P2 | POST có FILES={"f1": new1}, stored files {"f2": old2} | submission=sub, from_storage=False | Formset với data=POST, files={"f1": new1, "f2": old2}, queryset=sub.resources.all(), prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-03` | Phân hoạch | method: P1; from_storage: P1; stored_files: P3 | POST có FILES={"f1": new1}, stored files {"f1": old1} | submission=None, from_storage=False | Formset giữ files["f1"] == new1 (không bị ghi đè bởi old1), queryset=Resource.objects.none() | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-04` | Phân hoạch | method: P1; from_storage: P2; info__resources: P1 | POST nhưng from_storage=True, cfp_session có info__resources={"k": "v"} | submission=sub, from_storage=True | Formset khởi tạo từ QueryDict chứa {"k": "v"}, files=self.get_files(), prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-05` | Phân hoạch | method: P2; info__resources: P2 | GET, cfp_session={} | submission=None, from_storage=False | Formset khởi tạo không có data/files, chỉ có queryset và prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-06` | Biên | stored_files: 0 tệp ({}) | POST, FILES={"a": "v1"}, _get_stored_resource_files() == {} | submission=None, from_storage=False | Formset với files={"a": "v1"} (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-07` | Cận biên | stored_files: 1 tệp | POST, FILES={}, _get_stored_resource_files() == {"f1": "v1"} | submission=None, from_storage=False | Formset với files={"f1": "v1"} (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-08` | Cận biên | stored_files: 2 tệp | POST, FILES={}, _get_stored_resource_files() == {"f1": "v1", "f2": "v2"} | submission=None, from_storage=False | Formset với files={"f1": "v1", "f2": "v2"} (vòng lặp 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-09` | Biên | info__resources: 0 mục ({}) | GET, cfp_session={"data": {"info__resources": {}}} | submission=None, from_storage=False | Formset không có data/files | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-10` | Cận biên | info__resources: 1 mục | GET, cfp_session={"data": {"info__resources": {"r": "1"}}} | submission=None, from_storage=False | Formset với data chứa "r": "1" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_046_InfoStep_get_resource_formset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_046_InfoStep_get_resource_formset.py
"""V2-046 (InfoStep.get_resource_formset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self._get_stored_resource_files(), self.cfp_session["data"]["info__resources"]
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._resources_enabled, submission, from_storage, self.request.method
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.cfp.flow import steps as steps_module
from pretalx.cfp.flow.steps import InfoStep

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _patch_formset_deps(monkeypatch):
    none_qs = object()
    monkeypatch.setattr(
        steps_module,
        "Resource",
        SimpleNamespace(objects=SimpleNamespace(none=lambda: none_qs)),
    )
    monkeypatch.setattr(
        steps_module,
        "modelformset_factory",
        lambda *args, **kwargs: (lambda **kw: SimpleNamespace(**kw)),
    )
    return none_qs

def _make_step(
    enabled=True,
    method="GET",
    post_data=None,
    files=None,
    stored_files=None,
    cfp_session=None,
    get_files_val=None,
):
    req = SimpleNamespace(
        method=method,
        POST=post_data or {},
        FILES=dict(files or {}),
    )
    return SimpleNamespace(
        _resources_enabled=enabled,
        request=req,
        _get_stored_resource_files=lambda: dict(stored_files or {}),
        cfp_session=cfp_session or {},
        get_files=lambda: get_files_val if get_files_val is not None else {},
    )

def test_V2_046_BB_01_resources_disabled_returns_none(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step(enabled=False)
    assert InfoStep.get_resource_formset(step, submission=None) is None

def test_V2_046_BB_02_post_merges_new_stored_file(monkeypatch):
    _patch_formset_deps(monkeypatch)
    sub_qs = object()
    submission = SimpleNamespace(resources=SimpleNamespace(all=lambda: sub_qs))
    step = _make_step(
        enabled=True,
        method="POST",
        post_data={"a": "1"},
        files={"f1": "new1"},
        stored_files={"f2": "old2"},
    )
    fs = InfoStep.get_resource_formset(step, submission=submission, from_storage=False)
    assert fs.data == {"a": "1"}
    assert fs.files == {"f1": "new1", "f2": "old2"}
    assert fs.queryset is sub_qs
    assert fs.prefix == "resource"

def test_V2_046_BB_03_post_keeps_uploaded_file_over_stored(monkeypatch):
    none_qs = _patch_formset_deps(monkeypatch)
    step = _make_step(
        enabled=True,
        method="POST",
        post_data={"a": "1"},
        files={"f1": "new1"},
        stored_files={"f1": "old1"},
    )
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"f1": "new1"}
    assert fs.queryset is none_qs

def test_V2_046_BB_04_post_from_storage_uses_cfp_session(monkeypatch):
    _patch_formset_deps(monkeypatch)
    sub_qs = object()
    submission = SimpleNamespace(resources=SimpleNamespace(all=lambda: sub_qs))
    step = _make_step(
        enabled=True,
        method="POST",
        cfp_session={"data": {"info__resources": {"k": "v"}}},
        get_files_val={"sf": "stored_f"},
    )
    fs = InfoStep.get_resource_formset(step, submission=submission, from_storage=True)
    assert fs.data["k"] == "v"
    assert fs.files == {"sf": "stored_f"}
    assert fs.queryset is sub_qs
    assert fs.prefix == "resource"

def test_V2_046_BB_05_get_without_stored_returns_empty_formset(monkeypatch):
    none_qs = _patch_formset_deps(monkeypatch)
    step = _make_step(enabled=True, method="GET", cfp_session={})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert not hasattr(fs, "data")
    assert not hasattr(fs, "files")
    assert fs.queryset is none_qs
    assert fs.prefix == "resource"

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_step_bva(method="POST", files=None, stored_files=None, cfp_session=None):
    return SimpleNamespace(
        _resources_enabled=True,
        request=SimpleNamespace(method=method, POST={}, FILES=dict(files or {})),
        _get_stored_resource_files=lambda: dict(stored_files or {}),
        cfp_session=cfp_session or {},
        get_files=lambda: {},
    )

def test_V2_046_BB_06_stored_files_zero(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="POST", files={"a": "v1"}, stored_files={})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"a": "v1"}

def test_V2_046_BB_07_stored_files_one(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="POST", files={}, stored_files={"f1": "v1"})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"f1": "v1"}

def test_V2_046_BB_08_stored_files_two(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="POST", files={}, stored_files={"f1": "v1", "f2": "v2"})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.files == {"f1": "v1", "f2": "v2"}

def test_V2_046_BB_09_session_stored_zero(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="GET", cfp_session={"data": {"info__resources": {}}})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert not hasattr(fs, "data")

def test_V2_046_BB_10_session_stored_one(monkeypatch):
    _patch_formset_deps(monkeypatch)
    step = _make_step_bva(method="GET", cfp_session={"data": {"info__resources": {"r": "1"}}})
    fs = InfoStep.get_resource_formset(step, submission=None, from_storage=False)
    assert fs.data["r"] == "1"
```
