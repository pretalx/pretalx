# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-235` (`check_postgres_version_deploy`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/checks.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_235_check_postgres_version_deploy.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng cấu hình ứng dụng (app_configs) | Số lượng phần tử (bước nhảy 1) | 2 cấu hình | 0, 1 (không thể < 0) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách cấu hình ứng dụng (app_configs) | P1: None → gọi _postgres_version_messages(); P2: danh sách rỗng [] → gọi _postgres_version_messages(); P3: danh sách có ≥ 1 cấu hình → bỏ qua kiểm tra và trả về [] | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-235-BB-01` | Phân hoạch | app_configs: P1 (None) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy(None) | Trả về [Warning('pretalx.W007')] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BB-02` | Phân hoạch | app_configs: P2 ([]) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy([]) | Trả về [Warning('pretalx.W007')] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BB-03` | Phân hoạch | app_configs: P3 (không rỗng) | _postgres_version_messages() trả về [Warning('pretalx.W007')] | check_postgres_version_deploy(['app1', 'app2']) | Trả về [] và không gọi _postgres_version_messages() | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BVA-01` | Biên | len(app_configs) = 0 ([]) | _postgres_version_messages() trả về ['W007'] | check_postgres_version_deploy([]) | Trả về ['W007'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-235-BVA-02` | Cận biên | len(app_configs) = 1 ([cfg1]) | _postgres_version_messages() trả về ['W007'] | check_postgres_version_deploy(['cfg1']) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_235_check_postgres_version_deploy.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_235_check_postgres_version_deploy.py
"""V2-235 (check_postgres_version_deploy) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): app_configs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from pretalx.common import checks

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_V2_235_BB_01_none_app_configs_runs_check(monkeypatch):
    sentinel = ["pretalx.W007"]
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: sentinel)
    assert checks.check_postgres_version_deploy(None) is sentinel

def test_V2_235_BB_02_empty_list_app_configs_runs_check(monkeypatch):
    sentinel = ["pretalx.W007"]
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: sentinel)
    assert checks.check_postgres_version_deploy([]) is sentinel

def test_V2_235_BB_03_non_empty_app_configs_skips_check(monkeypatch):
    called = False

    def fake_msgs():
        nonlocal called
        called = True
        return ["pretalx.W007"]

    monkeypatch.setattr(checks, "_postgres_version_messages", fake_msgs)
    assert checks.check_postgres_version_deploy(["app1", "app2"]) == []
    assert called is False

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_235_BVA_01_boundary_zero_app_configs(monkeypatch):
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: ["W007"])
    assert checks.check_postgres_version_deploy([]) == ["W007"]

def test_V2_235_BVA_02_near_boundary_one_app_config(monkeypatch):
    monkeypatch.setattr(checks, "_postgres_version_messages", lambda: ["W007"])
    assert checks.check_postgres_version_deploy(["cfg1"]) == []
```
