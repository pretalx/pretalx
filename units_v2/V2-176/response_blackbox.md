# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-176` (`TrackView.get_generic_title`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_176_TrackView_get_generic_title.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-176-BB-01` | Phân hoạch yếu | instance: P1; self.action: P2 | self.action="update" | instance=SimpleNamespace(name="Security") | f"{phrases.submission.track} {phrases.base.quotation_open}Security{phrases.base.quotation_close}" | Đúng như kết quả mong đợi | **Pass** |
| `V2-176-BB-02` | Phân hoạch yếu | instance: P2; self.action: P1 | self.action="create" | instance=None | "New track" (_("New track")) | Đúng như kết quả mong đợi | **Pass** |
| `V2-176-BB-03` | Phân hoạch yếu | instance: P2; self.action: P2 | self.action="list" | instance=None | "Tracks" (_("Tracks")) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_176_TrackView_get_generic_title.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_176_TrackView_get_generic_title.py
"""V2-176 (TrackView.get_generic_title) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.text.phrases import phrases

from pretalx.orga.views.cfp import TrackView

def test_V2_176_BB_01_with_instance_returns_quoted_track_name():
    view = SimpleNamespace(action="update")
    instance = SimpleNamespace(name="Security")

    result = TrackView.get_generic_title(view, instance=instance)

    expected = (
        phrases.submission.track
        + f" {phrases.base.quotation_open}Security{phrases.base.quotation_close}"
    )
    assert str(result) == str(expected)

def test_V2_176_BB_02_no_instance_create_action_returns_new_track():
    view = SimpleNamespace(action="create")

    result = TrackView.get_generic_title(view, instance=None)

    assert str(result) == "New track"

def test_V2_176_BB_03_no_instance_other_action_returns_tracks():
    view = SimpleNamespace(action="list")

    result = TrackView.get_generic_title(view, instance=None)

    assert str(result) == "Tracks"
```
